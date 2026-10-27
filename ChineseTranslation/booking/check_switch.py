"""Check the booking level switch through the real tools of the original benchmark (step 2).

Calls the tools of GroupTravelBench the way the agent does (through its tool registry), with
the switch off, on, and off again, on searches taken from the recordings. No language model
is used; a stand-in for the tool simulator records whether anything tried to call it.

Usage (needs the packages of GroupTravelBench/requirements.txt; pydantic is enough):
    python TravelBookingBench/booking/check_switch.py
    python TravelBookingBench/booking/check_switch.py --sample 50    # every 50th recorded search

Checked:
  1. Switch off: every recorded search gives back the recorded text, character for character.
  2. Switch on: flight, train and lodging searches give the database answer; every other
     search still gives the recorded text.
  3. Switch on, a route and date that was never recorded: "no results", simulator not called.
     Switch on, a place search in a short city name the original refused ("长沙"): the answer
     is the recording of the same search in the full name ("长沙市"), not the error.
  4. Switch off again: back to the recorded text.
  5. Eight threads searching at once get the same answers as one thread.
"""
import argparse
import json
import os
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent                 # TravelBookingBench/
ORIGINAL = ROOT.parent / "GroupTravelBench"
os.environ.setdefault("SANDBOX_CACHE_DIR", str(ROOT / "sandbox_cache"))
# The original first: TravelBookingBench/ also holds a partial copy of the package (translation work).
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ORIGINAL))

from group_travelbench.core import tools as core_tools        # noqa: E402
from group_travelbench.tools import sandbox_tool_registry     # noqa: E402  (registers the tools)
from booking.search import InventorySearch, is_hotel_search   # noqa: E402
from inventory.build_inventory import load                    # noqa: E402

SEARCH_TOOLS = ("travel_search_flights", "travel_search_trains", "search_poi")
OTHER_TOOLS = ("maps_geo", "get_poi_detail")                  # must never change with the switch


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--sample", type=int, default=200, help="use every Nth recorded search (default: 200)")
    step = parser.parse_args().sample
    sys.stdout.reconfigure(encoding="utf-8")

    simulator_calls = []
    core_tools.set_llm_simulator(lambda name, params: simulator_calls.append((name, params)) or "SIMULATED")
    missed_before = set(Path(os.environ["SANDBOX_CACHE_DIR"]).glob("*_missed.json"))

    calls = []                                                # (tool, arguments, recorded text)
    refused = []                                              # (arguments, recorded error, recording under the full name)
    lookup = InventorySearch(lang="zh")
    for tool in SEARCH_TOOLS + OTHER_TOOLS:
        cache = load(tool)
        for index, (key, recorded) in enumerate(cache.items()):
            args = dict(json.loads(key))
            full_name = lookup._refused_city(args.get("city")) if tool == "search_poi" else None
            if full_name and not is_hotel_search(args["keywords"]):
                twin = json.dumps(sorted(dict(args, city=full_name).items()), sort_keys=True,
                                  separators=(",", ":"), ensure_ascii=False)
                if twin in cache and "存在歧义" in recorded:
                    refused.append((args, recorded, cache[twin]))
                continue                                      # its answer changes with the switch: checked apart
            if index % step == 0:
                calls.append((tool, args, recorded))
    refused = refused[::max(1, len(refused) // 200)]
    print(f"recorded searches used: {len(calls)} (every {step}th of each tool)")

    def run(tool, args):
        return sandbox_tool_registry.execute_tool(tool, **args)

    problems = []
    n = Counter()

    # 1. Switch off: the recorded text comes back unchanged.
    usable = []
    for tool, args, recorded in calls:
        out = run(tool, args)
        if out["has_error"]:
            n["rejected by the tool's own argument check (same with the switch on or off)"] += 1
            continue
        usable.append((tool, args, recorded))
        n["switch off: answered"] += 1
        if out["result"] != recorded or not out["cache_hit"]:
            problems.append(f"switch off, not the recorded text: {tool} {args}")
    if simulator_calls:
        problems.append(f"switch off: the simulator was called {len(simulator_calls)} times on recorded searches")

    # 2. Switch on.
    search = core_tools.enable_booking_level(booking_dir=str(ROOT), lang="zh")
    expected = InventorySearch(lang="zh")
    on_answers = []
    for tool, args, recorded in usable:
        out = run(tool, args)
        from_database = tool in SEARCH_TOOLS[:2] or (tool == "search_poi" and is_hotel_search(args["keywords"]))
        if from_database:
            n[f"switch on: {tool} answered from the database"] += 1
            want = expected.handle(tool, args)
        else:
            n[f"switch on: {tool} still answered from the recording"] += 1
            want = recorded
        if out["result"] != want or out["has_error"]:
            problems.append(f"switch on, unexpected answer: {tool} {args}")
        on_answers.append(out["result"])

    # 3. Never recorded: no results, and nobody asks the simulator.
    simulator_calls.clear()
    nothing = [
        ("travel_search_flights", {"origin": "北京市", "destination": "上海市", "date": "2031-01-01"}, "未查询到航班信息"),
        ("travel_search_trains", {"origin": "北京市", "destination": "上海市", "date": "2031-01-01"}, "未查询到火车车次信息"),
        ("search_poi", {"keywords": "一家不存在的酒店", "city": "北京市"}, "未找到相关结果"),
    ]
    for tool, args, phrase in nothing:
        out = run(tool, args)
        n["switch on: never recorded search gives 'no results'"] += phrase in out["result"]
        if phrase not in out["result"]:
            problems.append(f"switch on, expected no results: {tool} {args} -> {out['result'][:80]}")
    for args, error, full_name_answer in refused:
        out = run("search_poi", args)
        n["switch on: refused short city name answered with the full name's recording"] += out["result"] == full_name_answer
        if out["result"] != full_name_answer:
            problems.append(f"switch on, short city name not answered: {args}")
    if simulator_calls:
        problems.append(f"switch on: the simulator was called for {simulator_calls}")

    # 5. Threads (done while the switch is on).
    with ThreadPoolExecutor(max_workers=8) as pool:
        threaded = list(pool.map(lambda call: run(call[0], call[1])["result"], usable))
    n["switch on: answers identical from 8 threads"] = sum(a == b for a, b in zip(threaded, on_answers))
    if threaded != on_answers:
        problems.append("answers differ between one thread and eight threads")

    # 4. Switch off again.
    core_tools.set_inventory_search(None)
    for tool, args, recorded in usable:
        if run(tool, args)["result"] != recorded:
            problems.append(f"switch off again, not the recorded text: {tool} {args}")
        else:
            n["switch off again: recorded text"] += 1

    for args, error, full_name_answer in refused:
        n["switch off again: refused short city name gives the recorded error"] += run("search_poi", args)["result"] == error
        if run("search_poi", args)["result"] != error:
            problems.append(f"switch off, short city name: not the recorded error: {args}")

    new_missed = set(Path(os.environ["SANDBOX_CACHE_DIR"]).glob("*_missed.json")) - missed_before
    for path in new_missed:                                   # written by the original code on a miss
        problems.append(f"a search fell through to the simulator and was logged in {path.name}")
        path.unlink()

    for label, value in n.items():
        print(f"{label}: {value}")
    print(f"database used: {search.db_path}")
    if problems:
        print(f"CHECK FAILED: {len(problems)} problems. First ones:", *problems[:8], sep="\n  ")
        sys.exit(1)
    print("OK: the switch works through the original tools.")


if __name__ == "__main__":
    main()
