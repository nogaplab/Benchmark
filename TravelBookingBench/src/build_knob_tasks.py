"""
build_knob_tasks.py — the train and test tasks (user, 2026-12-12; docs/BOOKING_LAYER_PLAN.md, "Train and test tasks:
five knobs"): every combination of five on/off knobs, 32 kinds of task, 3 tasks of each kind (2 in train_tasks/, 1 in
test_tasks/), each with 15 groups of 4 travellers, built in the way of tasks 008-013 (build_light_tasks.py).

The knobs, in the order of a task's name (k<five digits>_<1-3>, 1 on and 0 off; _1 and _2 are train, _3 is test):
  1 cancellations  bookings cancelled by the provider (at least 3 events, each with its knock-ons)
  2 take_back      take-back chains (one per city)
  3 rebook         codes earned by what is booked late (visits, cars) for what is booked early (hotels, flights): to use
                   one, the agent cancels a booking and makes it again with the code (or books in another order)
  4 share          a resource two groups both want, with room for one, which one of them needs more (a clash)
  5 together       something two groups do together (a shared hotel and a shared flight)

One task, in its own work folder, each step a process of its own with its output in build.log:
  1. stages A and B of build_light_tasks.py with the knobs (the groups and their proofs; the design; the task file);
  2. light_reference.py: the reference by design (exact per cluster, the union checked), limits, the replay;
  3. rescope_codes.py: codes for chains, airlines and 2 of the 4 attraction types, decoys that take a search to rule
     out (user, 2026-12-10); the reference built again and replayed;
  4. check_light_task.py, all of it (check 0: the knobs; check 2: every set of give-ups of every group);
  5. light_task_md.py: the write-up.
A task is kept only if every check passes. If a step fails, the task is drawn again with another salt (up to SALTS).

  python src/build_knob_tasks.py one k11111_1 <work folder>          one task
  python src/build_knob_tasks.py all <work folder> [--jobs N] [name ...]   every task not built yet (or those named), N at once
  python src/build_knob_tasks.py report                              docs/KNOB_TASKS_BUILD.md from the task files
"""

import itertools
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

KNOB_NAMES = ["cancellations", "take_back", "rebook", "share", "together"]
SALTS = 20      # 5 until 2026-12-16, when k11011_1 failed all 5 draws (no clash twice, 2 events of 3 twice, a crash in the checks once); 10 until 2026-12-17 (k01010_2)


# The cities of the test tasks (user, 2026-12-17: train and test must be really different). Every train task is in Osaka,
# Fukuoka and Naha, from Seoul, Hong Kong, Shanghai and Tokyo (the defaults of build_light_tasks.py); no city of a test
# task, to visit or to leave from, is one of those. The chains need many hotels and places described in detail: in most
# of the 372 cities a hotel has half the amenities, and no group can be built (tried 2026-12-17); these ten have enough.
# Each with the cities its groups leave from: at least 10 flights a day each way, none overnight.
TEST_CITIES = {
    "Bangkok": ["Chiang Mai", "Kuala Lumpur", "Ho Chi Minh", "Hanoi"],
    "Singapore": ["Kuala Lumpur", "Jakarta", "Denpasar", "Manila"],
    "Guangzhou": ["Chongqing", "Hangzhou", "Beijing", "Chengdu"],
    "Phuket": ["Bangkok", "Singapore", "Kuala Lumpur"],
    "London": ["Dublin", "Madrid", "Geneva", "Amsterdam"],
    "Dubai": ["Riyadh", "Kuwait City", "Muscat", "Doha"],
    "Sacramento": ["Las Vegas", "Phoenix", "Los Angeles", "San Diego"],
    "Salt Lake": ["Phoenix", "Denver", "Las Vegas", "San Diego"],
    "Sapporo": ["Nagoya", "Sendai", "Taoyuan"],
    "Nagoya": ["Sapporo", "Sendai", "Taoyuan"],
}
TEST_WORLDS = [
    ["Bangkok", "Sacramento", "Dubai"], ["Singapore", "London", "Sapporo"], ["Guangzhou", "Salt Lake", "Phuket"],
    ["Bangkok", "London", "Nagoya"], ["Singapore", "Sacramento", "Guangzhou"], ["Dubai", "Salt Lake", "Sapporo"],
    ["Bangkok", "Guangzhou", "London"], ["Singapore", "Dubai", "Nagoya"],
]


def world_of(name, salt):
    """The three cities of a test task (None: a train task, the defaults). Each set is first choice for 4 of the
    32 tasks, in no relation to a single knob; a draw that fails moves on to the next set."""
    if not name.endswith("_3"):
        return None
    k = int(name[1:6], 2)
    return TEST_WORLDS[(k % 8 + 3 * (k // 8) + salt) % len(TEST_WORLDS)]


def all_names():
    return [f"k{''.join(map(str, bits))}_{i}" for bits in itertools.product((0, 1), repeat=5) for i in (1, 2, 3)]


def parse(name):
    bits, inst = name[1:6], int(name[7:])
    return dict(zip(KNOB_NAMES, (b == "1" for b in bits))), inst


def number(name):
    """The number the builder's random draws start from: 100-415, different for every task."""
    bits, inst = name[1:6], int(name[7:])
    return str(100 + int(bits, 2) * 10 + inst)


def folder(name):
    return os.path.join(ROOT, "test_tasks" if name.endswith("_3") else "train_tasks", name)


def stage(name, salt, work):
    """Stages A and B and the task file, in this process (called as a step)."""
    import build_light_tasks as B
    knobs, _ = parse(name)
    B.KNOBS, B.SALT, B.TASK_ID, B.TASK_PATH = knobs, (f"-s{salt}" if salt else ""), name, os.path.join(work, "first", f"{name}.json")
    B.SHUFFLE_LETTERS = True
    world = world_of(name, salt)
    if world:
        B.CITIES, B.DEPS = world, TEST_CITIES
        B.FEW_FACILITIES = {"London", "Dubai", "Sacramento", "Salt Lake"}
    no = number(name)
    path = os.path.join(work, f"light_{no}_A.json")
    for round_ in range(4):
        state = B.stage_a(no, work)
        bad = [g for g, v in state["groups"].items() if not v["final_proof"]["ok"]]
        if len(state["groups"]) != 15:
            sys.exit(f"stage A: {len(state['groups'])} groups built")
        if not bad:
            break
        # a group that the other groups' sold-out items broke is built again in the world of all the others (stage A
        # keeps the groups in its state file and builds those that are missing); with it, the other group of its
        # take-back, since X is built around Y's hotel
        for g in list(bad):
            r = state["roles"][g]
            if r["role"].startswith("takeback"):
                bad.append(r["partner"])
        B.log(f"round {round_}: built again, broken in the final world: {sorted(set(bad))}")
        for g in set(bad):
            del state["groups"][g]
        json.dump(state, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    else:
        sys.exit(f"stage A: still broken in the final world after 4 rounds: {bad}")
    B.stage_b(no, work)
    B.write_task(no, work)


def run(cmd, log):
    with open(log, "a", encoding="utf-8") as f:
        f.write(f"\n===== {time.strftime('%H:%M:%S')} {' '.join(cmd[1:])}\n")
        f.flush()
        t = time.time()
        r = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        f.write(f"===== exit {r.returncode}, {time.time() - t:.0f} s\n")
    return r.returncode == 0


def build_one(name, work_root):
    py, src = sys.executable, lambda f: os.path.join(HERE, f)
    out = folder(name)
    final = os.path.join(out, f"{name}.json")
    if os.path.exists(final):
        return {"name": name, "ok": True, "skipped": True}
    t0 = time.time()
    for salt in range(SALTS):
        work = os.path.join(work_root, name, f"salt{salt}")
        if os.path.exists(os.path.join(work, "FAILED")):
            continue
        os.makedirs(work, exist_ok=True)
        log = os.path.join(work, "build.log")
        first = os.path.join(work, "first", f"{name}.json")
        done = os.path.join(work, "final", f"{name}.json")
        steps = [("build", [py, src("build_knob_tasks.py"), "stage", name, str(salt), work]),
                 ("reference", [py, src("light_reference.py"), first, work]),
                 ("rescope", [py, src("rescope_codes.py"), "--file", name, first, done, os.path.join(work, "replay_final")]),
                 ("check", [py, src("check_light_task.py"), done]),
                 ("write-up", [py, src("light_task_md.py"), done])]
        failed = next((s for s, cmd in steps if not run(cmd, log)), None)
        if failed is None:
            task = json.load(open(done, encoding="utf-8"))
            task["hidden"]["built_by"].update(script="src/build_knob_tasks.py", salt=salt, minutes=round((time.time() - t0) / 60))
            json.dump(task, open(done, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            os.makedirs(out, exist_ok=True)
            shutil.copy(os.path.splitext(done)[0] + ".md", os.path.join(out, f"{name}.md"))
            shutil.copy(done, final)
            return {"name": name, "ok": True, "salt": salt, "minutes": round((time.time() - t0) / 60, 1)}
        open(os.path.join(work, "FAILED"), "w").write(failed)
        print(time.strftime("%H:%M:%S"), f"{name}: salt {salt} failed at {failed}", flush=True)
    return {"name": name, "ok": False, "minutes": round((time.time() - t0) / 60, 1)}


def report():
    """docs/KNOB_TASKS_BUILD.md: every task that is built, from its file."""
    rows, changes, missing = [], [], []
    for name in all_names():
        p = os.path.join(folder(name), f"{name}.json")
        if not os.path.exists(p):
            missing.append(name)
            continue
        t = json.load(open(p, encoding="utf-8"))
        h = t["hidden"]
        kn, ref = h["knobs"], h["reference"]
        late = [d for d in h["codes_design"] if d["role"] == "late_for_early"]
        early = [d for d in h["codes_design"] if d["role"] == "early_for_late"]
        yn = lambda k: "yes" if kn[k] else "no"
        rows.append(f"| `{name}` | {'test' if name.endswith('_3') else 'train'} | {', '.join(sorted({c for g in t['groups'] for c in g['cities']}))} | " + " | ".join(yn(k) for k in KNOB_NAMES)
                    + f" | {len(h.get('provider_events') or [])} | {len(h.get('take_backs') or [])} "
                      f"| {sum(bool(d.get('uses')) for d in late)} of {len(late)} | {sum(bool(d.get('uses')) for d in early)} of {len(early)} "
                      f"| {len(h.get('clash_candidates') or [])} | {len(t.get('cross_group') or [])} "
                      f"| ${ref['cost']:,.2f} | {ref['replay']['calls']} | {ref['replay']['minutes']} | {h['built_by'].get('salt', 0)} |")
        for c in t.get("data_changes") or []:
            changes.append(f"| `{name}` | {c['key']} | {c['set']['chain']} ({c['set']['brand']}) |")
    out = ["# Train and test tasks: what was built", "",
           "Written by `python src/build_knob_tasks.py report` from the task files in `train_tasks/` and `test_tasks/`. The design "
           "and the decisions are in `BOOKING_LAYER_PLAN.md`, \"Train and test tasks: five knobs\".", "",
           f"**Built: {len(rows)} of {len(all_names())} tasks.**" + (f" Not built yet: {', '.join(missing)}." if missing else ""), "",
           "Every task listed passed every check of `check_light_task.py` (the knobs, every group's chains by solving every set of "
           "give-ups, take-backs, clashes, events and knock-ons, codes, the reference) and its reference was replayed through "
           "`run_episode.py` call by call and graded.", "",
           "Columns: the cities visited (no test task shares a city with a train task); the five knobs; then what the task holds: provider events, take-back chains, codes earned late for early "
           "bookings that the reference uses, codes earned early for late bookings that it uses, clashes, things done together; "
           "the reference price (proven the cheapest by design); the replay's calls and minutes on the clock; the draw (salt) that passed.", "",
           "| Task | Set | Cities | Cancellations | Take-back | Rebook | Share | Together | Events | Take-backs | Late codes used | Early codes used "
           "| Clashes | Together | Reference | Calls | Minutes | Salt |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|", *rows, "",
           "## Data changed per task", "",
           "Hotels in no chain that a chain code is used on, put in a chain for that task only (`data_changes` in the task file; "
           "the shared `data/` is unchanged; rule in `BOOKING_LAYER_PLAN.md`, \"New versions of 008–013 with rescoped codes\").", "",
           "| Task | Hotel | Chain (brand) |", "|---|---|---|", *(changes or ["| — | none | |"]), ""]
    open(os.path.join(ROOT, "docs", "KNOB_TASKS_BUILD.md"), "w", encoding="utf-8").write("\n".join(out))
    print(f"written docs/KNOB_TASKS_BUILD.md: {len(rows)} built, {len(missing)} missing")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1]
    if cmd in ("one", "all") and os.name == "nt":
        # the build takes many hours: keep the computer from going to sleep while this process runs (2026-12-13: it
        # slept 3.5 hours into the first build). Ends with the process; closing the lid may still put it to sleep.
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)
    if cmd == "stage":
        stage(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif cmd == "one":
        print(build_one(sys.argv[2], sys.argv[3]), flush=True)
    elif cmd == "all":
        args = sys.argv[3:]
        jobs = 1
        if "--jobs" in args:        # tasks built at the same time, each with its own share of the workers (user, 2026-12-17)
            i = args.index("--jobs")
            jobs = int(args[i + 1])
            del args[i:i + 2]
            os.environ.setdefault("BUILD_WORKERS", str(max(2, 20 // jobs)))     # memory: about 0.75 GB a worker
        names = args or all_names()
        # one task of every kind first (the test task, then the two train tasks), so that every kind exists early
        names.sort(key=lambda n: ({"3": 0, "1": 1, "2": 2}[n[-1]], n))
        # tasks with many failed draws last, so that they do not hold up the others
        names.sort(key=lambda n: sum(os.path.exists(os.path.join(sys.argv[2], n, f"salt{s}", "FAILED")) for s in range(SALTS)) >= 5)
        with ThreadPoolExecutor(jobs) as ex:
            futures = {ex.submit(build_one, n, sys.argv[2]): n for n in names}
            for f in as_completed(futures):
                try:
                    r = f.result()
                except Exception as e:      # one task's error does not stop the others
                    r = {"name": futures[f], "ok": False, "error": repr(e)}
                if not r.get("skipped"):
                    print(time.strftime("%H:%M:%S"), r, flush=True)
                    report()
    elif cmd == "report":
        report()
