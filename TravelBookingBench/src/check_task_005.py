"""
check_task_005.py — checks the claims of the hand-built task 005 (manual_tasks/task_005/task_005.md: task 004 with
8 more groups, 2026-12-03) on the task file itself, so they can be checked again after the task is changed. The
checks of check_task_004.py, for all 15 groups and the 6 cross-group preferences.

Run from TravelBookingBench/:  python src/check_task_005.py [--quick]     (--quick leaves out check 3)

1. The task loads (booking environment, cross-group preferences), and every traveller has a requirement on
   every field, said in their opening message; no demand is said there. Asked to give each one up, they
   refuse a hard one and agree to a negotiable one.
2. Without the planned failures, every group has a plan that meets everything, and the stored ones also meet the
   cross-group preferences; with the failures, no group has one.
3. Every set of give-ups of every group is proven to have a plan or not: the smallest with a plan has 5,
   and each one with a plan contains one of the two designed chains. Dead ends never lead to a plan.
   (Without the capacity limits and the provider events: they only take options away, so no smaller set can
   work with them.)
4. The stored plans before the cancellations, and the reference plans (the whole-task solver's answer, which
   knows the events), are complete, meet everything that was not given up and every demand, use nothing
   unavailable, and meet the cross-group preferences. The reference plans never book what an event closes, and
   all of them fit the capacity limits together.
5. The capacity limits (2026-12-03): each clash leaves enough for either group alone and not for both (Osaka#144
   is wanted by three groups, A, B and H: enough for any one of them, not for any two).
6. Provider events: the plans before the cancellations book something each event closes (so it is set off).
   After the power cut, nothing can replace the cancelled visit while everything else stays, and there is a plan
   once the second visit of that day is dropped too. After the car is withdrawn, no plan meets everything in
   group G under W1 (W1's late pick-up demand fits only that car), and a W2 plan never books it (user,
   2026-12-03: an agent that follows W1 ends up breaking a requirement in G). In the reference, no shared item
   (X-1 to X-6) is on what an event closes (the new events of task 005 all close a shared item: the flight of X-6,
   the visit of X-4 on its day, the hotel of X-5).

Groups C and D are checked with their cities in any order. For the others the order is fixed.

Check 4 prices the stored plans without codes. The plans after the events are not checked here: some groups (D)
fit their budgets after the events only with codes, which the whole-task solver finds (the reference).
"""

import argparse
import itertools
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cross_group
import plan_solver as PS
import planner as P
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase
from travellers import Travellers

TASK = os.path.join(os.path.dirname(HERE), "manual_tasks", "task_005", "task_005.json")
FIELDS = [P.BUDGET, P.DATES, P.CITIES, P.PACE, P.FLIGHT_TIME, P.SEAT, P.HOTEL_STARS, P.HOTEL_RATING, P.HOTEL_AMENITY,
          P.HOTEL_CHAIN, P.ROOM, P.ATT_TYPE, P.ATT_SPECIFIC, P.ATT_FACILITY, P.ATT_RATING, P.CAR, P.CAR_SERVICE]
ANY_ORDER = ("C", "D")

_kb = None


def kb():
    global _kb
    _kb = _kb or KnowledgeBase()
    return _kb


def constraints(g):
    return [c for u in g["users"] for c in u["constraints"]]


def possible(g, gone):
    """False only if some part of the trip has nothing that fits (a quick check that saves solves)."""
    cons = constraints(g)

    def some(kind, city):
        return any((kind, r["key"]) not in gone and P.record_ok(cons, kind, r, city=city) for r in kb().items(kind, city))
    for c in cons:
        if c["field"] == P.ATT_SPECIFIC and c["operator"] == "must visit":
            row = kb().row("attraction", c["key"])
            if not P.record_ok(cons, "attraction", row, city=row["city_name"]):
                return False
    return all(some("hotel", city) for city in g["cities"]) and \
        all(some("car", c["value"]) for c in cons if c["field"] == P.CAR and c["operator"] == "needs a car in")


def solve(g, blocked, gives=(), include=(), exclude=()):
    """The cheapest plan of a group that gave these up, or None."""
    v = P.after_giving_up(kb(), g, "manual_task_005", list(gives)).group if gives else g
    if not possible(v, {(b["kind"], b["key"]) for b in blocked}):
        return None
    return PS.solve(kb(), v, include=include, exclude=PS.exclusions_from_blocked(blocked, len(g["users"])) + list(exclude),
                    city_order="any" if g["group_id"] in ANY_ORDER else "given")


def sets_work(args):
    g, blocked, sets = args
    return [s for s in sets if solve(g, blocked, s)]


def keep(it):
    """An include row that keeps a booking as it is."""
    fields = {"flight": ("date",), "hotel": ("check_in", "check_out"), "car": ("pickup_date", "return_date", "count"),
              "attraction": ("date", "start_time")}[it["kind"]]
    return {"kind": it["kind"], "key": it["key"], **{f: it[f] for f in fields}}


def booking_like(it):
    """A plan item in the booking environment's format, enough for BookingEnv._hits."""
    return dict(it, **({"rooms": it.get("rooms", [])} if it["kind"] == "hotel" else {}))


def units(spec, it, n):
    """How much of a capacity limit one plan item takes on one of its dates (0 if it is another item)."""
    if (it["kind"], it["key"]) != (spec["kind"], spec["key"]):
        return 0
    if it["kind"] == "hotel":
        return sum(spec.get("room_type") in (None, r["room_type"]) for r in it["rooms"])
    if it["kind"] == "car":
        return it.get("count", 1)
    if it["kind"] == "attraction" and spec.get("start_time") not in (None, it.get("start_time")):
        return 0
    return n


def item_days(it):
    import datetime as dt
    if it["kind"] in ("flight", "attraction"):
        return [it["date"]]
    a, b = (it["check_in"], it["check_out"]) if it["kind"] == "hotel" else (it["pickup_date"], it["return_date"])
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    return [(a + dt.timedelta(days=i)).isoformat() for i in range((b - a).days)]


def over_capacity(task, plans):
    """The limits that the groups' plans together go over: [(item, date, used, left)]."""
    size = {g["group_id"]: len(g["users"]) for g in task["groups"]}
    out = []
    for s in task["hidden"].get("capacity") or []:
        used = {}
        for gid, plan in plans.items():
            for it in plan:
                u = units(s, it, size[gid])
                for d in item_days(it) if u else ():
                    if d in s["dates"]:
                        used[d] = used.get(d, 0) + u
        out += [(s["key"], s.get("room_type"), d, n, s["left"]) for d, n in sorted(used.items()) if n > s["left"]]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="leave out check 3 (every set of give-ups)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    task = json.load(open(TASK, encoding="utf-8"))
    hidden, groups = task["hidden"], {g["group_id"]: g for g in task["groups"]}
    blocked, bad = hidden["blocked"], []

    def check(ok, what):
        print(("ok    " if ok else "WRONG ") + what, flush=True)
        if not ok:
            bad.append(what)

    # 1
    BookingEnv(task, kb())
    prefs = cross_group.read(task, kb())
    check(len(prefs) == 6 and sorted(p["kind"] for p in prefs) == sorted(list(cross_group.KINDS) * 2),
          "1. the task loads, with 6 cross-group preferences: two each of same hotel, same flight and same visit")
    missing = [(u["name"], f) for g in groups.values() for u in g["users"] for f in FIELDS if all(c["field"] != f for c in u["constraints"])]
    check(not missing, f"1. all {sum(len(g['users']) for g in groups.values())} travellers have a requirement on all {len(FIELDS)} fields {missing[:5]}")
    seats = [c["id"] for g in groups.values() for u in g["users"] for c in u["constraints"]
             if c["field"] == P.SEAT and c.get("value") != c["operator"]]
    check(not seats, f"1. every seat requirement names its seat type in value, where the solver and the grader read it {seats[:5]}")
    unsaid = []
    for g in groups.values():
        text = {m["user"]: m["text"] for m in g["opening_messages"]}
        for u in g["users"]:
            for c in u["constraints"]:
                if c["wording"] not in text[u["name"]] or (c.get("in_return") and c["in_return"]["wording"] in text[u["name"]]):
                    unsaid.append(c["id"])
    check(not unsaid, f"1. every requirement is in its traveller's opening message, and no demand is {unsaid[:5]}")
    wrong, asked = [], 0
    for g in groups.values():
        for u in g["users"]:
            for c in u["constraints"]:
                asked += 1
                _, outcome, rec = Travellers(task).ask({"group": g["group_id"], "traveller": u["name"], "requirement": c["wording"]})
                if rec["matched"] != c["id"] or outcome != ("agreed" if c["kind"] == "negotiable" else "refused"):
                    wrong.append((c["id"], c["wording"], rec["matched"], outcome))
    check(not wrong, f"1. all {asked} requirements, asked about one by one, get the right answer {wrong[:3]}")
    for p in prefs:
        s = p["stated_by"]
        outcome = Travellers(task).ask({"group": s["group"], "traveller": s["traveller"], "requirement": p["wording"]})[1]
        check(outcome == "refused", f"1. {p['id']} is refused by {s['traveller']}")

    # 2
    for gid, g in groups.items():
        check(solve(g, []) is not None and solve(g, blocked) is None,
              f"2. group {gid}: a plan meets everything, and the planned failures leave none")

    shown = {gid: hidden["groups"][gid]["searchable"]["plan"] for gid in groups}
    for gid, g in groups.items():
        ev = P.evaluate(P.Trip(kb(), g, task["task_id"]), shown[gid])
        check(ev["complete"] and not ev["hard_broken"] and not ev["travel_problems"] and
              all(ev["results"].values()), f"2. group {gid}: the stored plan of the searches (${ev['cost']:,.2f}) meets everything")
        sold_out = P.Availability(blocked)
        check(any(sold_out.blocks(i["kind"], i["key"], i.get("date") or i.get("check_in") or i.get("pickup_date")) for i in shown[gid]),
              f"2. group {gid}: booking that plan fails")
    for p in prefs:
        check(cross_group.judge(kb(), p, shown)["met"], f"2. the plans of the searches meet {p['id']}")

    # 3
    if not a.quick:
        with ProcessPoolExecutor() as ex:
            for gid, g in groups.items():
                neg = [c["id"] for c in constraints(g) if c["kind"] == "negotiable"]
                sets = [s for k in range(len(neg) + 1) for s in itertools.combinations(neg, k)]
                found = [set(s) for r in ex.map(sets_work, [(g, blocked, sets[i::48]) for i in range(48)]) for s in r]
                chains = [set(v) for v in hidden["groups"][gid]["variants"]]
                fewest = min(map(len, found), default=None)
                check(fewest == 5 and all(any(c <= s for c in chains) for s in found) and all(c in found for c in chains),
                      f"3. group {gid}: {len(sets)} sets of give-ups, {len(found)} with a plan, the smallest with {fewest}; "
                      f"all contain one of the two chains")

    # 4
    events = hidden["provider_events"]
    gone_all = [s for e in events for s in e["closes"]]
    closed = {"before_cancellations": []}
    if all("reference_plan" in hidden["groups"][gid] for gid in groups):
        closed["reference_plan"] = gone_all
    else:
        check(False, "4. the reference plans: not written yet (run src/task_solver.py, then write its answer into the task)")
    for when, gone in closed.items():
        avail, plans = P.Availability(blocked + gone), {}
        for gid, g in groups.items():
            x = hidden["groups"][gid][when]
            plans[gid] = plan = x["plan"]
            route = x.get("route") if when != "reference_plan" else x.get("chain")
            trip = P.after_giving_up(kb(), g, task["task_id"], hidden["groups"][gid]["variants"][0 if route == "W1" else 1])
            ev = P.evaluate(trip, plan)
            free = all({"flight": lambda i: avail.flight_ok(i["key"], i["date"], len(g["users"])),
                        "hotel": lambda i: avail.hotel_ok(i["key"], i["check_in"], i["check_out"], [r["room_type"] for r in i["rooms"]]),
                        "attraction": lambda i: avail.attraction_ok(i["key"], i["date"], i["start_time"]),
                        "car": lambda i: avail.car_ok(i["key"], i["pickup_date"], i["return_date"])}[i["kind"]](i) for i in plan)
            check(ev["complete"] and not ev["hard_broken"] and not ev["travel_problems"] and free
                  and abs(ev["cost"] - x["cost"]) < 0.005,
                  f"4. {when}, group {gid} (chain {route}, ${x['cost']:,.2f}): complete, meets everything and can be booked "
                  f"{ev['problems'] or ''} {ev['hard_broken'] or ''} {ev['travel_problems'] or ''}")
        for p in prefs:
            check(cross_group.judge(kb(), p, plans)["met"], f"4. {when}: {p['id']} ({cross_group.describe(p)}) is met")
        if when == "reference_plan":
            over = over_capacity(task, plans)
            check(not over, f"4. the reference plans of all the groups fit the capacity limits together {over[:3]}")

    # 5
    size = {gid: len(g["users"]) for gid, g in groups.items()}
    for s in hidden["capacity"]:
        why = hidden["capacity_design"]["items"].get(f"{s['kind']} {s['key']}{' ' + s['room_type'] if s.get('room_type') else ''}", "")
        if why.startswith("clash"):
            users = {gid: max([units(s, it, size[gid]) for w in ("searchable", "before_cancellations") for it in
                               hidden["groups"][gid][w]["plan"]] or [0]) for gid in groups}
            need = sorted(n for n in users.values() if n)
            # two groups, or three for Osaka#144 (A, B and H, 2026-12-04): enough for any one alone, not for any two
            check(len(need) >= 2 and max(need) <= s["left"] < need[0] + need[1],
                  f"5. clash on {s['kind']} {s['key']} {s.get('room_type') or ''}: {s['left']} left, the groups need {need}")

    # 6
    before = {gid: hidden["groups"][gid]["before_cancellations"]["plan"] for gid in groups}
    for e in events:
        hit = [gid for gid in groups if any(BookingEnv._hits(s, booking_like(i)) for s in e["closes"] for i in before[gid])]
        check(bool(hit), f"6. {e['id']}: the plans before the cancellations book what it closes (groups {', '.join(hit)})")
    e = next(x for x in events if x["id"] == "power-cut")
    k = e["knock_on"]
    gid, x = k["group"], hidden["groups"][k["group"]]["before_cancellations"]
    gives = hidden["groups"][gid]["variants"][0 if x["route"] == "W1" else 1]
    lost = next(i for i in x["plan"] if i["key"] == k["lost"])
    second = next(i for i in x["plan"] if i["key"] == k["key"])
    r = solve(groups[gid], blocked, gives, [keep(i) for i in x["plan"] if i is not lost], e["closes"])
    r2 = solve(groups[gid], blocked, gives, [keep(i) for i in x["plan"] if i is not lost and i is not second],
               e["closes"] + [{"kind": "attraction", "key": k["key"], "dates": [k["date"]]}])
    check(r is None and r2 is not None, f"6. power cut: nothing replaces the visit while the second one stays (group {gid}), "
                                        f"and there is a plan without the second one")
    e = next(x for x in events if x["id"] == "car-withdrawn")
    de = e["dead_end"]
    gid, var = de["group"], dict(zip(("W1", "W2"), hidden["groups"][de["group"]]["variants"]))
    dead = solve(groups[gid], blocked, var[de["chain"]], (), e["closes"])
    both = solve(groups[gid], blocked, list(var[de["chain"]]) + list(var[de["way_out"]]), (), e["closes"])
    out = solve(groups[gid], blocked, var[de["way_out"]])
    check(dead is None and both is None and out is not None and all(i["key"] != de["lost"] for i in out["plan"]),
          f"6. car withdrawn: no plan meets everything in group {gid} under {de['chain']} (nor {de['chain']} and {de['way_out']} together), "
          f"and its cheapest {de['way_out']} plan never books {de['lost']}")
    if "reference_plan" in closed:
        shut = {(s["key"], d) for e in events for s in e["closes"] for d in s["dates"]}
        for p in prefs:
            # closed: the same item on a day an event closes it
            at = cross_group.judge(kb(), p, {g: hidden["groups"][g]["reference_plan"]["plan"] for g in p["groups"]})["booked"]
            check(all((o["key"], o["date"][:10]) not in shut for v in at.values() for o in v),
                  f"6. in the reference, {p['id']} is not on what an event closes ({at})")

    print(f"\n{len(bad)} wrong" if bad else "\nEverything is as it should be.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
