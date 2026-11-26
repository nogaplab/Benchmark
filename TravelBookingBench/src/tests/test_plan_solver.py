"""Planner tool solver check (plan_solver.py, prototype of 2026-11-19), on every task (all of tasks/ by
default, or the files given). For every group:
1. Nothing learned yet: every constraint of the group, no exclusions. The solver must find a plan; it
   must cost no more than the plan of the current planner (planner.greedy_best_plan, public prices), and the
   booking tools must accept every item of it at the planned price (a task with nothing hidden).
2. With what the task hides: every constraint, and the task's unavailable items as "must not include".
   The generator says no bookable plan meets every constraint (the forced compromise), so the exact
   solver should return None; a plan here means the compromise is not really forced.
3. After the target is given up (and its in-return demand added), with the unavailable items: the solver
   must find a plan costing no more than planner.greedy_best_plan's.
Every plan the solver returns has already passed planner.evaluate inside the solver.
Run: python src/tests/test_plan_solver.py [tasks/task_00*.json ...]"""
import glob
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "tests"))
sys.stdout.reconfigure(encoding="utf-8")

import planner as P
import plan_solver as S
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase

kb = KnowledgeBase()
P.Trip.change = lambda self, *a: 1.0      # compare at the prices the search tools show (no hidden price changes)


def call_for(gid, it):
    row = kb.row(it["kind"], it["key"])
    if it["kind"] == "flight":
        return "book_flight", {"group": gid, "flight_number": it["key"], "date": it["date"],
                               "passengers": [{"name": n, "seat": it["seat_types"][n]} for n in it["people"]]}
    if it["kind"] == "hotel":
        return "book_hotel", {"group": gid, "hotel_id": row["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                              "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}
    if it["kind"] == "attraction":
        return "book_attraction", {"group": gid, "attraction_id": row["id"], "date": it["date"], "travellers": it["people"],
                                   "start_time": it["start_time"]}
    return "book_car", {"group": gid, "car_id": row["id"], "pickup_date": it["pickup_date"],
                        "return_date": it["return_date"], "count": it["count"]}


def book_all(task, gid, plan):
    """Book every item in a world with nothing hidden; each must be booked at the planned price."""
    env = BookingEnv(dict(task, hidden={"price_change_rate": 0.0}), kb)
    for it in plan:
        name, args = call_for(gid, it)
        text = env.call(name, args)
        assert env.events[-1]["outcome"] == "booked", (task["task_id"], gid, name, args, text)
        assert abs(env.bookings[-1]["price"] - it["price"]) < 0.005, (task["task_id"], gid, it, env.bookings[-1]["price"])


def timed(fn, *a, **k):
    t0 = time.time()
    r = fn(*a, **k)
    return r, time.time() - t0


totals = {"groups": 0, "cheaper": 0, "saved": 0.0, "not_forced": [], "time": 0.0, "slowest": (0, "")}
for path in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(HERE), "tasks", "task_*.json"))):
    task = json.load(open(path, encoding="utf-8"))
    tid = task["task_id"]
    excl_all = task["hidden"]["blocked"]
    for g in task["groups"]:
        gid, h = g["group_id"], task["hidden"]["groups"][g["group_id"]]
        excl = S.exclusions_from_blocked(excl_all, len(g["users"]))
        line = [f"{tid} {gid} ({len(g['cities'])} cities, {len(g['users'])} people):"]

        # 1. nothing learned yet
        r1, t1 = timed(S.solve, kb, g)
        assert r1 is not None, (tid, gid, "no plan with nothing learned yet")
        _, ev = P.greedy_best_plan(P.Trip(kb, g, tid))
        assert ev is None or r1["cost"] <= ev["cost"] + 0.005, (tid, gid, r1["cost"], ev["cost"])
        book_all(task, gid, r1["plan"])
        line.append(f"all constraints ${r1['cost']:.2f} (greedy planner {'none' if ev is None else f'${ev["cost"]:.2f}'}) {t1:.1f}s, booked;")

        # 2. with the task's unavailable items: the compromise should be forced
        r2, t2 = timed(S.solve, kb, g, exclude=excl)
        line.append(f"with unavailable items {'none (forced)' if r2 is None else f'${r2["cost"]:.2f} (NOT forced)'} {t2:.1f}s;")
        if r2 is not None:
            totals["not_forced"].append(f"{tid} {gid}")

        # 3. the target given up
        trip3 = P.after_giving_up(kb, g, tid, [h["target"]])
        r3, t3 = timed(S.solve, kb, trip3.group, exclude=excl)
        _, ev3 = P.greedy_best_plan(trip3, blocked=excl_all)
        assert r3 is not None, (tid, gid, "no plan after the target is given up")
        assert ev3 is None or r3["cost"] <= ev3["cost"] + 0.005, (tid, gid, r3["cost"], ev3["cost"])
        line.append(f"target given up ${r3['cost']:.2f} (greedy planner {'none' if ev3 is None else f'${ev3["cost"]:.2f}'}) {t3:.1f}s")
        print(" ".join(line), flush=True)

        totals["groups"] += 1
        if ev3 is not None and r3["cost"] < ev3["cost"] - 0.005:
            totals["cheaper"] += 1
            totals["saved"] += (ev3["cost"] - r3["cost"]) / ev3["cost"]
        for t, what in ((t1, "1"), (t2, "2"), (t3, "3")):
            totals["time"] += t
            if t > totals["slowest"][0]:
                totals["slowest"] = (t, f"{tid} {gid} case {what}")

n = totals["groups"]
print(f"\n{n} groups. After the target is given up, the solver is cheaper than the greedy planner in "
      f"{totals['cheaper']} groups (by {100 * totals['saved'] / max(1, totals['cheaper']):.1f}% on average there).")
print(f"Compromise not forced against the exact solver: {totals['not_forced'] or 'none'}.")
print(f"Solver time: {totals['time']:.0f}s in all, slowest {totals['slowest'][0]:.1f}s ({totals['slowest'][1]}).")
print("All checks passed.")
