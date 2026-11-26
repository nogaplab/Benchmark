"""Check of planner.unneeded_bookings (user, 2026-11-24: everything not needed must be cancelled, and
the checks must report when it is not). On every task's reference plans (all of tasks/ by default, or
the files given): nothing is reported. Then leftovers are added to each reference plan, one at a time,
and each must be reported: a second hotel for the same nights, an extra room, a night outside the stay,
a second car in the same city, a rental day outside the stay, a car where no one needs one, the same
attraction booked again, a visit outside the stay.
Run: python src/tests/test_unneeded.py [tasks/task_00*.json ...]"""
import copy
import datetime as dt
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import planner as P
from knowledge_base import KnowledgeBase

kb = KnowledgeBase()
DAY = dt.timedelta(days=1)


def shifted(x, days):
    return str(P.d(x) + days * DAY)


def leftovers(trip, plan):
    """(label, plan with one leftover added), for each kind of leftover the plan allows."""
    out = []
    hotels = [it for it in plan if it["kind"] == "hotel"]
    cars = [it for it in plan if it["kind"] == "car"]
    atts = [it for it in plan if it["kind"] == "attraction"]
    if hotels:
        h = hotels[0]
        other = next(r for r in kb.items("hotel", P.item_city(kb, h)) if r["key"] != h["key"])
        out.append(("second hotel, same nights", plan + [dict(copy.deepcopy(h), key=other["key"])]))
        h2 = copy.deepcopy(h)
        h2["rooms"].append(copy.deepcopy(h2["rooms"][0]))
        out.append(("extra room", [h2 if it is h else it for it in plan]))
        h3 = dict(copy.deepcopy(h), check_in=shifted(h["check_in"], -1))
        out.append(("night before the stay", [h3 if it is h else it for it in plan]))
    if cars:
        c = cars[0]
        out.append(("second car, same days", plan + [copy.deepcopy(c)]))
        c2 = dict(copy.deepcopy(c), return_date=shifted(c["return_date"], 1))
        out.append(("rental day after the stay", [c2 if it is c else it for it in plan]))
    need = {x["value"] for x in trip.constraints if x["field"] == P.CAR and x["operator"] == "needs a car in"}
    free = [city for city in P.city_stays(trip, plan) if city not in need]
    if free:
        car = kb.items("car", free[0])[0]
        first, leave = P.city_stays(trip, plan)[free[0]]
        out.append(("car where no one needs one", plan + [{"kind": "car", "key": car["key"], "pickup_date": str(first),
                                                           "return_date": str(leave), "count": 1, "price": 50.0}]))
    if atts:
        a = atts[0]
        out.append(("same attraction again", plan + [dict(copy.deepcopy(a), date=shifted(a["date"], 1))]))
        out.append(("visit outside the stay", plan + [dict(copy.deepcopy(a), date=shifted(a["date"], 30))]))
    return out


checked = 0
for path in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(HERE), "tasks", "task_*.json"))):
    task = json.load(open(path, encoding="utf-8"))
    for g in task["groups"]:
        trip = P.Trip(kb, g, task["task_id"])
        plan = task["hidden"]["groups"][g["group_id"]]["reference_plan"]["plan"]
        assert not P.completeness(trip, plan), (task["task_id"], g["group_id"])
        found = P.unneeded_bookings(trip, plan)
        assert not found, (task["task_id"], g["group_id"], found)
        for label, bad in leftovers(trip, plan):
            found = P.unneeded_bookings(trip, bad)
            assert len(found) == 1, (task["task_id"], g["group_id"], label, found)
            checked += 1
    print(f"{task['task_id']}: reference plans clean; every leftover reported")
print(f"All checks passed ({checked} leftovers reported).")
