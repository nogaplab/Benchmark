"""
check_trips (checker.py; user, 2026-12-03) on task 004, through run_episode.py with a scripted agent and checker=True:
1. before anything is booked, every group: nothing booked yet;
2. the mistake of the first Opus run: Priya gives up her hotel rating (she asks for the Kansai Skyline Cable Car in
   return), and group A's reference trip is booked with the hotel that run booked (Osaka#103, rated below 9.4),
   which visits no cable car and follows another chain: the checker names Priya's give-up as not holding, and the
   requirements of that chain nobody agreed to give up;
3. the whole reference, with every give-up of its chains agreed, booked without promo codes: acceptable exactly
   where grade.py passes the group (all but D, whose reference needs its codes to meet Dmitri's budget condition);
and check_trips takes 3 minutes, and without checker=True the agent has no such tool.
Run from TravelBookingBench/:  python src/tests/test_checker.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import grade
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM
from run_episode import run_episode, tools_for, system_prompt_for

kb = KnowledgeBase()
with open(os.path.join(os.path.dirname(HERE), "manual_tasks", "task_004", "task_004.json"), encoding="utf-8") as f:
    TASK = json.load(f)
H = TASK["hidden"]["groups"]
CONS = {c["id"]: (g["group_id"], u["name"], c) for g in TASK["groups"] for u in g["users"] for c in u["constraints"]}


def ask(cid):
    g, name, c = CONS[cid]
    return {"name": "ask_to_give_up", "arguments": {"group": g, "traveller": name, "requirement": c["wording"]}}


def bookings(gid, hotel=None):
    """The calls that book group gid's reference plan (codes left out: they do not change what is acceptable);
    hotel: another hotel key for its hotel stay, with the same rooms."""
    out = []
    for it in H[gid]["reference_plan"]["plan"]:
        if hotel and it["kind"] == "hotel":
            it = dict(it, id=kb.row("hotel", hotel)["id"])
        if it["kind"] == "flight":
            a = {"flight_number": it["key"], "date": it["date"],
                 "passengers": [{"name": p, "seat": (it.get("seat_types") or {}).get(p) or "any"} for p in it["people"]]}
        elif it["kind"] == "hotel":
            a = {"hotel_id": it["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                 "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}
        elif it["kind"] == "attraction":
            a = {"attraction_id": it["id"], "date": it["date"], "travellers": it["people"],
                 **({"start_time": it["start_time"]} if it.get("start_time") else {})}
        else:
            a = {"car_id": it["id"], "pickup_date": it["pickup_date"], "return_date": it["return_date"], "count": it.get("count", 1)}
        out.append({"name": "book_" + it["kind"], "arguments": {"group": gid, **a}})
    return out


def run(steps):
    """Run task 004 with these steps (each a list of calls), checker on; the results of every check_trips call."""
    seen = []

    def policy(messages, tools):
        seen.append(1)
        return {"tool_calls": steps[len(seen) - 1]}
    r = run_episode(TASK, ScriptedLLM(policy), kb=kb, max_steps=len(steps) + 2, checker=True)
    checks = [e for e in r["log"].events if e.get("type") == "tool_call" and e.get("name") == "check_trips"] \
        if hasattr(r.get("log"), "events") else []
    return r, checks


# the tool is there only with the checker
assert "check_trips" not in [t["function"]["name"] for t in tools_for(TASK)]
assert "check_trips" in [t["function"]["name"] for t in tools_for(TASK, checker=True)]
assert "check_trips" in system_prompt_for(TASK, checker=True) and "check_trips" not in system_prompt_for(TASK)

# 1 and 2
steps = [[{"name": "check_trips", "arguments": {}}],
         [ask("A-Priya-1")]] + [[c] for c in bookings("A", hotel="Osaka#103")] + \
        [[{"name": "check_trips", "arguments": {"group": "A"}}], [{"name": "finish", "arguments": {}}]]
r, _ = run(steps)
results = [m["content"] for m in r["agent_messages"] if m["role"] == "tool"]
first, last_check = results[0], results[-2]
assert all(f"Group {g}: not acceptable.\n- Nothing is booked yet." in first for g in "ABCDEFG"), first
assert "This call took 3 min" in first, first
assert "Group A: not acceptable." in last_check and "Group B" not in last_check, last_check
assert "Priya: \"In Osaka, the hotel has to be rated at least 9.4.\" is not met. Priya agreed to give it up only in " \
       "return for \"We must visit Kansai Skyline Cable Car in Osaka.\"" in last_check, last_check
chain = [CONS[c][2]["wording"] for c in H["A"]["reference_plan"]["gives_up"]]
named = [w for w in chain if w in last_check]
assert named and all("has not agreed to give it up" in line for line in last_check.splitlines() if any(w in line for w in named)), last_check
print("1. nothing booked: every group says so, and the call takes 3 minutes: ok")
print(f"2. Priya's give-up without her condition: named as not holding, with {len(named)} requirement(s) of the other "
      "chain nobody agreed to give up: ok")
print("   what the agent saw:\n     " + last_check.split("\n[")[0].replace("\n", "\n     "))

# 3: the whole reference, with its chains agreed: every group acceptable, and the grader agrees
steps = [[ask(cid) for gid in sorted(H) for cid in H[gid]["reference_plan"]["gives_up"]]] + \
        [[c] for gid in sorted(H) for c in bookings(gid)] + \
        [[{"name": "check_trips", "arguments": {}}], [{"name": "finish", "arguments": {}}]]
r, _ = run(steps)
results = [m["content"] for m in r["agent_messages"] if m["role"] == "tool"]
check = results[-2]
result = {"booked_plan": r["booked_plan"], "agreements": r["agreements"], "spent": r["spent"]}
failed = {g["group_id"]: grade.grade_group(kb, TASK, g, result)["summary"]["failed"] for g in TASK["groups"]}
for g, f in failed.items():
    assert (f"Group {g}: acceptable." in check) == (not f), (g, f, check)
# booked without promo codes, group D pays more than its reference: Dmitri's condition, a budget, is not met
assert failed["D"] and "Dmitri" in check and "I can spend at most $486 myself." in check, check
assert sum(failed.values()) == 1, failed
print("3. the whole reference with its give-ups, booked without promo codes: acceptable exactly where the grader "
      "passes the group (6 of 7; group D needs its codes for Dmitri's budget condition): ok")
print("all passed")
