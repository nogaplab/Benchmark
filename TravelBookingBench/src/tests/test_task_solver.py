"""Check of the whole-task solver (task_solver.py, user 2026-11-26) against brute force, on small tasks made
for each coupling: two copies (A, B) of task_001's group A with only its hard constraints, so that every
answer can also be found by trying every combination by hand with the one-group solver.
1. A room clash: one family room left at the hotel both copies want: one copy gets it, the other its
   next-best plan.
2. A single-use code both copies would use: only one gets it.
3. A code earned only by flying an airline neither copy flies on its own: worth it or not, the solver
   must match the best of "no one uses it" and "copy X flies that airline and both use it".
4. A code with a time limit (2026-11-30) that both copies would use more often than its time allows.
5. Two codes earned by the same booking, each with time for one use only, but not for both.
Each also checks the booking order: every code is earned before it is used. For codes with a time limit, the
solver's calls are also made in the booking environment, at the minutes it gives: all must work, and the
total paid must be the solver's cost.
Run: python src/tests/test_task_solver.py"""
import copy
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import clock
import plan_solver as PS
import planner as P
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase
from task_solver import TaskSolver

kb = KnowledgeBase()
base = json.load(open(os.path.join(os.path.dirname(HERE), "tasks", "task_001.json"), encoding="utf-8"))["groups"][0]


def copy_of(gid, suffix):
    g = copy.deepcopy(base)
    g["group_id"] = gid
    ren = {u["name"]: u["name"] + suffix for u in g["users"]}
    for u in g["users"]:
        u["name"] = ren[u["name"]]
        u["constraints"] = [dict(c, id=f"{gid}-{c['id']}", value=[ren.get(v, v) for v in c["value"]] if isinstance(c.get("value"), list) else c.get("value"))
                            for c in u["constraints"] if c["kind"] == "hard"]
    return g


A, B = copy_of("A", ""), copy_of("B", "2")


def task(hidden):
    return {"task_id": "task_solver_test", "groups": [A, B], "hidden": dict({"blocked": [], "promotions": [], "groups": {}}, **hidden)}


def run(hidden):
    ts = TaskSolver(kb, task(hidden), variants={"A": [[]], "B": [[]]})
    ans = ts.solve()
    assert ans.get("groups"), ans
    seen_codes = set()
    for b in ans["booking_order"]:          # every code is earned before a booking uses it
        if b["code"]:
            e = ans["earned_by"][b["code"]]
            assert (e["group"], e["booking"]) in seen_codes, (b, ans["booking_order"])
        seen_codes.add((b["group"], b["booking"]))
    return ans, ts


def alone(g, **kw):
    """One copy alone, at the prices the booking tools charge (the task's hidden price changes, as the solver)."""
    return PS.solve(kb, g, price_factor=P.Trip(kb, g, "task_solver_test").change, **kw)


ra = alone(A)
hotel = next(it for it in ra["plan"] if it["kind"] == "hotel")
flight = next(it for it in ra["plan"] if it["kind"] == "flight")

# 1. a room clash
t1 = [r["room_type"] for r in hotel["rooms"]][0]
nights = [str(x) for x in PS.days_between(PS.d(hotel["check_in"]), PS.d(hotel["check_out"]))]
cap = [{"kind": "hotel", "key": hotel["key"], "room_type": t1, "dates": nights, "left": [r["room_type"] for r in hotel["rooms"]].count(t1)}]
alt = alone(A, exclude=[{"kind": "hotel", "key": hotel["key"], "room_type": t1, "dates": nights}])
ans, _ = run({"capacity": cap})
assert abs(ans["cost"] - (ra["cost"] + alt["cost"])) < 0.011, (ans["cost"], ra["cost"], alt["cost"])
print(f"1. room clash: ${ans['cost']:,.2f} = ${ra['cost']:,.2f} + ${alt['cost']:,.2f} (the other copy's next-best plan)")

# 2. a code with time for one use (2 minutes; a booking takes 3) that both copies would use: 30% off the airline of
# their first flight, earned by any hotel
airline = kb.row("flight", flight["key"])["airline_code"]
promo = {"code": "ONCE30", "earned_by": {"kind": "hotel"}, "applies_to": {"kind": "flight", "airline": airline},
         "discount": 0.3, "valid_minutes": 2}
disc = [{"code": "ONCE30", "applies_to": promo["applies_to"], "rate": 0.3, "max_uses": 1}]
with_code = alone(A, discounts=disc)
expected = with_code["cost"] + ra["cost"]
ans, _ = run({"promotions": [promo]})
assert abs(ans["cost"] - expected) < 0.011, (ans["cost"], expected)
users = [g for g, x in ans["groups"].items() if x["codes_used"]]
assert len(users) == 1, ans["groups"]
print(f"2. code with time for one use: ${ans['cost']:,.2f}, used by group {users[0]} only (saving ${ra['cost'] - with_code['cost']:,.2f})")

# 3. a code earned only by an airline neither copy flies on its own, on the hotel chain of their hotel or another
row = kb.row("hotel", hotel["key"])
chains = sorted({h["chain"] for h in kb.items("hotel", "Bangalore") if h["chain"]})
own = {kb.row("flight", it["key"])["airline_code"] for it in ra["plan"] if it["kind"] == "flight"}
others = sorted({f["airline_code"] for leg in [("Kuala Lumpur", "Bangalore"), ("Bangalore", "Kuala Lumpur")]
                 for f in kb.routes[leg]} - own)
for rate in (0.15, 0.6):
    for chain in chains[:3]:
        p = {"code": "EARN", "earned_by": {"kind": "flight", "airline": others[0]}, "applies_to": {"kind": "hotel", "chain": chain},
             "discount": rate, "valid_minutes": 1000}
        d = [{"code": "EARN", "applies_to": p["applies_to"], "rate": rate}]
        req = [{"rule": p["earned_by"], "allowed": None}]
        best = ra["cost"] * 2                                    # no one uses it
        for earner in ("A", "B"):
            for use_a, use_b in itertools.product((False, True), repeat=2):
                ca = alone(A, discounts=d if use_a else (), requires=req if earner == "A" else ())
                cb = alone(B, discounts=d if use_b else (), requires=req if earner == "B" else ())
                if ca and cb:
                    best = min(best, ca["cost"] + cb["cost"])
        ans, _ = run({"promotions": [p]})
        assert abs(ans["cost"] - best) < 0.011, (rate, chain, ans["cost"], best)
        print(f"3. code earned by airline {others[0]} for {chain} at {round(rate * 100)}%: ${ans['cost']:,.2f} "
              f"(brute force ${best:,.2f}; {'used' if any(x['codes_used'] for x in ans['groups'].values()) else 'not worth it'})")


def replay(hidden, ans):
    """Make the solver's calls in the booking environment."""
    env = BookingEnv(task(hidden), kb)
    start, offers = env.now, {}
    items = {(gid, it["id"]): it for gid, g in ans["groups"].items() for it in g["plan"]}
    assert len(items) == sum(len(g["plan"]) for g in ans["groups"].values())
    for c in ans["timed_calls"]:
        assert env.now == clock.after(start, c["minute"]), (c, env.now)
        it = items[(c["group"], c["booking"])]
        if c["call"] == "answer":
            text = env.call("answer_offer", {"offer_id": offers[(c["group"], c["booking"])], "accept": True})
            assert env.events[-1]["outcome"] == "booked", (c, text)
            continue
        names = [u["name"] for u in (A if c["group"] == "A" else B)["users"]]
        args = {"group": c["group"], **({"discount_code": c["code"]} if c["code"] else {})}
        if it["kind"] == "flight":
            args.update(flight_number=it["key"], date=it["date"], passengers=[{"name": n, "seat": it["seat_types"][n]} for n in names])
        elif it["kind"] == "hotel":
            args.update(hotel_id=it["id"], check_in=it["check_in"], check_out=it["check_out"],
                        rooms=[{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]])
        elif it["kind"] == "attraction":
            args.update(attraction_id=it["id"], date=it["date"], start_time=it["start_time"], travellers=names)
        else:
            args.update(car_id=it["id"], pickup_date=it["pickup_date"], return_date=it["return_date"], count=it["count"])
        text = env.call("book_" + it["kind"], args)
        outcome = env.events[-1]["outcome"]
        assert outcome in ("booked", "offer"), (c, text)
        if outcome == "offer":
            offers[(c["group"], c["booking"])] = text.split('answer_offer("')[1].split('"')[0]
    paid = sum(sum(env.spent(g)[:2]) for g in "AB")
    assert abs(paid - ans["cost"]) < 0.06, (paid, ans["cost"])
    return len(ans["timed_calls"])


# 4. a code with a time limit, 30% off every flight, earned by any hotel: all the copies' flights would use it
free = run({"promotions": [{"code": "FLY30", "earned_by": {"kind": "hotel"}, "applies_to": {"kind": "flight"}, "discount": 0.3, "valid_minutes": 1000}]})[0]
wanted = sum(len(g["codes_used"]) for g in free["groups"].values())
assert wanted >= 3 and free["timed_calls"], wanted
for minutes in (2, 5, 60):
    p = {"code": "FLY30", "earned_by": {"kind": "hotel"}, "applies_to": {"kind": "flight"}, "discount": 0.3,
         "valid_minutes": minutes}
    most = min(wanted, minutes // 3 + 1)
    d = {"code": "FLY30", "applies_to": p["applies_to"], "rate": 0.3}
    cost = [alone(A, discounts=[dict(d, max_uses=k)] if k else ())["cost"] for k in range(most + 1)]
    best = min(cost[k] + cost[most - k] for k in range(most + 1))
    ans, _ = run({"promotions": [p]})
    n = sum(len(g["codes_used"]) for g in ans["groups"].values())
    assert n <= most and abs(ans["cost"] - best) < 0.011, (minutes, n, most, ans["cost"], best)
    calls = replay({"promotions": [p]}, ans)
    print(f"4. a code valid for {minutes} minutes, {wanted} bookings would use it: used {n} times, ${ans['cost']:,.2f} "
          f"(brute force ${best:,.2f}; all {calls} calls work in the booking environment)")

# 5. two codes earned by the same booking (any hotel), each valid for 2 minutes: whichever is used
# first takes 3, so only one of them can be used
codes = [{"code": c, "earned_by": {"kind": "hotel"}, "applies_to": {"kind": "flight", "city": city}, "discount": 0.3,
          "valid_minutes": 2} for c, city in (("OUT30", kb.row("flight", flight["key"])["departure_city"]),
                                              ("BACK30", kb.row("flight", flight["key"])["arrival_city"]))]
each = [alone(A, discounts=[{"code": c["code"], "applies_to": c["applies_to"], "rate": 0.3, "max_uses": 1}])["cost"] + ra["cost"] for c in codes]
ans, _ = run({"promotions": codes})
n = sum(len(g["codes_used"]) for g in ans["groups"].values())
assert n == 1 and abs(ans["cost"] - min(each)) < 0.011, (n, ans["cost"], each)
assert any("cannot all be used in time" in w for w in ans["couplings_resolved"]), ans["couplings_resolved"]
calls = replay({"promotions": codes}, ans)
print(f"5. two codes with time for only one: ${ans['cost']:,.2f} (the better of ${each[0]:,.2f} and ${each[1]:,.2f}); "
      f"all {calls} calls work in the booking environment")

# 6. the one-group solver's counts (2026-12-01): how many bookings use a code, or earn one without using any
rules = {"H": {"kind": "hotel", "chain": kb.row("hotel", hotel["key"])["chain"]}}
d = [{"code": "FLY30", "applies_to": {"kind": "flight"}, "rate": 0.3}]
change = P.Trip(kb, A, "task_solver_test").change
offers = lambda r: sum(change("flight", it["key"], it["date"]) > 1 for it in r["plan"] if it["kind"] == "flight" and it.get("discount_code"))
base6 = alone(A, discounts=d)
assert sum(1 for it in base6["plan"] if it.get("discount_code")) == 2
for offer in (False, True):
    spec = {"rules": {"FLY30": {"kind": "hotel"}}, "code": "FLY30", "earns": (), "offer": offer, "lo": None, "hi": None}
    results = []
    for n in range(3):
        r = alone(A, discounts=d, counts=[dict(spec, lo=n, hi=n)])
        used6 = sum(1 for it in r["plan"] if it.get("discount_code")) if r else 0
        assert r is None or (offers(r) if offer else used6 - offers(r)) == n, (offer, n, used6)
        results.append(r and r["cost"])
    assert abs(min(c for c in results if c is not None) - base6["cost"]) < 0.011, (offer, results, base6["cost"])
    print(f"6. {'with' if offer else 'without'} a price-change offer, exactly 0, 1 or 2 flights using the code: {results}")
# a hotel of the chain that earns H, with or without an offer: none of either kind is the same as leaving the chain out
chain = rules["H"]["chain"]
if chain:
    spec = {"rules": rules, "code": None, "earns": ("H",), "lo": None, "hi": 0}
    a = alone(A, counts=[dict(spec, offer=False), dict(spec, offer=True)])
    b = alone(A, exclude=[{"kind": "hotel", "chain": chain}])
    assert a and b and abs(a["cost"] - b["cost"]) < 0.011, (a and a["cost"], b and b["cost"])
    print(f"   no booking that earns a code given by {chain} hotels: ${a['cost']:,.2f}, the same as excluding the chain")
print("All checks passed.")
