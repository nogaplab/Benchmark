"""
Tests of what task 004 needs (2026-12-03), on task 004 itself: provider cancellations (booking_env.py,
provider_events), the shared visit (cross_group.py, "same visit") in the grader's judge and in the one-group
solver, and the counting of calls for the events. Run from TravelBookingBench/:
  python src/tests/test_task_004_events.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import cross_group
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase

kb = KnowledgeBase()
with open(os.path.join(ROOT, "manual_tasks", "task_004", "task_004.json"), encoding="utf-8") as f:
    TASK = json.load(f)
MEMBERS = {g["group_id"]: [u["name"] for u in g["users"]] for g in TASK["groups"]}
EVENTS = {e["id"]: e for e in TASK["hidden"]["provider_events"]}


def att(key):
    return kb.row("attraction", key)


def book_visit(env, group, key, date, start=None):
    a = att(key)
    start = start or (a["slot_starts"][0] if a["slot_starts"] else None)
    return env.call("book_attraction", {"group": group, "attraction_id": a["id"], "date": date,
                                        "travellers": MEMBERS[group], **({"start_time": start} if start else {})})


def wait(env, n):
    """n calls that change nothing (list_bookings); returns their results."""
    return [env.call("list_bookings", {}) for _ in range(n)]


def booking(env, bid):
    return next(b for b in env.bookings if b["id"] == bid)


# 1. a provider event comes after_calls calls after the booking that sets it off, cancels every booking of what it
#    closes (any group), refunds in full, and what it closes cannot be booked afterwards
env = BookingEnv(TASK, kb)
n = EVENTS["power-cut"]["after_calls"]
r = book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
assert "Booking ID: B-0001" in r, r
r = book_visit(env, "F", "Fukuoka#65", "2027-10-09")            # also closed that day: another group is hit too
assert "Booking ID: B-0002" in r, r
before = wait(env, n - 2)
assert not any("NOTICE" in x for x in before), "came too early"
last = wait(env, 1)[0]
assert "NOTICE FROM A PROVIDER" in last and "B-0001" in last and "B-0002" in last, last
# only the bookings it cancelled: not why, nor what else closes (user, 2026-12-03)
assert "power" not in last.lower() and "Kodo Cultural Center" not in last, last
for bid in ("B-0001", "B-0002"):
    b = booking(env, bid)
    assert b["status"] == "cancelled" and b["fee"] == 0 and b["cancelled_by_provider"] == "power-cut", b
assert env.spent("E")[1] == 0 and env.spent("E")[0] == 0
r = book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
assert "Booked" not in r, r
r = env.call("list_bookings", {"group": "E"})
assert "cancelled by the provider" in r, r
assert not any("NOTICE" in x for x in wait(env, 20)), "an event came twice"
print("1. power cut: comes after", n, "calls, hits two groups, refunds in full, closes the places: ok")

# 2. finish before the event is due: the event comes with finish, and the episode goes on
env = BookingEnv(TASK, kb)
book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
r = env.call("finish", {})
assert "NOTICE FROM A PROVIDER" in r and "finish was not accepted" in r and not env.finished, r
assert env.events[-1]["outcome"] == "interrupted"
assert booking(env, "B-0001")["status"] == "cancelled"
r = env.call("finish", {})
assert env.finished and "Episode finished" in r, r
print("2. finish before the event: the event comes, finish is not accepted, the next finish ends: ok")

# 2b. an event that cancels none of the agent's bookings (it cancelled the one that set it off) says nothing: no
#     notice, finish ends the episode, and what it closes still cannot be booked
env = BookingEnv(TASK, kb)
book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
env.call("cancel_booking", {"booking_id": "B-0001"})
assert not any("NOTICE" in x for x in wait(env, n + 2))
assert EVENTS["power-cut"]["id"] in [e["id"] for e in env.provider_events if e["state"] == "came"]
r = book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
assert "Booking ID" not in r and "NOTICE" not in r, r
env2 = BookingEnv(TASK, kb)
book_visit(env2, "E", "Fukuoka#18", "2027-10-09", "15:00")
env2.call("cancel_booking", {"booking_id": "B-0001"})
r = env2.call("finish", {})
assert env2.finished and "NOTICE" not in r, r
print("2b. an event that cancels none of the agent's bookings: no notice, finish ends: ok")

# 3. calls outside the environment (ask_to_give_up) count too
env = BookingEnv(TASK, kb)
book_visit(env, "E", "Fukuoka#18", "2027-10-09", "15:00")
records = [{"result": "answer"} for _ in range(n)]
for rec in records:
    env.after_call(rec)
assert "NOTICE" in records[-1]["result"] and not any("NOTICE" in x["result"] for x in records[:-1])
print("3. ask_to_give_up counts as a call: ok")

# 4. the typhoon: set off by the first of the two groups' bookings; the second group's booking before it comes
#    is cancelled too, and after it every flight from Fukuoka to Naha that day is closed
env = BookingEnv(TASK, kb)
pax = lambda g: [{"name": x} for x in MEMBERS[g]]
r = env.call("book_flight", {"group": "E", "flight_number": "DL 9010", "date": "2027-10-11", "passengers": pax("E")})
assert "Booking ID: B-0001" in r, r
r = env.call("book_flight", {"group": "F", "flight_number": "DL 9010", "date": "2027-10-11", "passengers": pax("F")})
assert "Booking ID: B-0002" in r, r
out = wait(env, EVENTS["typhoon"]["after_calls"] - 1)
assert "NOTICE" in out[-1] and all(booking(env, b)["status"] == "cancelled" for b in ("B-0001", "B-0002")), out[-1]
other = EVENTS["typhoon"]["closes"][1]["key"]
r = env.call("book_flight", {"group": "F", "flight_number": other, "date": "2027-10-11", "passengers": pax("F")})
assert "Booked" not in r, r
print("4. typhoon: counted from the first group's booking, cancels both, closes the route that day: ok")

# 5. the hotel fire: a code earned by the cancelled booking stops working, and its discounts are taken back
env = BookingEnv(TASK, kb)
h120, h196 = kb.row("hotel", "Osaka#120"), kb.row("hotel", "Fukuoka#196")
singles = lambda g: [{"room_type": "single", "guests": [x]} for x in MEMBERS[g]]
r = env.call("book_hotel", {"group": "C", "hotel_id": h120["id"], "check_in": "2027-10-05", "check_out": "2027-10-07",
                            "rooms": singles("C")})
assert "Booking ID: B-0001" in r and "EASYREST12" in r, r
r = env.call("book_hotel", {"group": "C", "hotel_id": h196["id"], "check_in": "2027-10-07", "check_out": "2027-10-11",
                            "rooms": singles("C"), "discount_code": "EASYREST12"})
assert "Booking ID: B-0002" in r and booking(env, "B-0002")["discount"] > 0, r
paid = booking(env, "B-0002")["price"]
out = wait(env, EVENTS["hotel-fire"]["after_calls"] - 1)
assert "NOTICE" in out[-1] and "EASYREST12" in out[-1], out[-1]
assert booking(env, "B-0001")["status"] == "cancelled" and booking(env, "B-0002")["status"] == "active"
assert booking(env, "B-0002")["price"] > paid and booking(env, "B-0002")["discount"] == 0
r = env.call("book_hotel", {"group": "D", "hotel_id": h120["id"], "check_in": "2027-10-05", "check_out": "2027-10-07",
                            "rooms": [{"room_type": "standard double", "guests": MEMBERS["D"][:2]},
                                      {"room_type": "standard double", "guests": MEMBERS["D"][2:]}]})
assert "Booked" not in r, r
print("5. hotel fire: code revoked, discount taken back, hotel closed for the other group too: ok")

# 6. an event that is never set off never comes
env = BookingEnv(TASK, kb)
assert not any("NOTICE" in x for x in wait(env, 30))
assert env.call("finish", {}) and env.finished
print("6. no booking of what an event closes: nothing comes: ok")

# 8. the clashes (user, 2026-12-03): only enough for one of the two groups, and either can be that group
def rooms_144(g):
    m = MEMBERS[g]
    if g == "A":
        return [{"room_type": "standard twin", "guests": m[:2]}, {"room_type": "standard twin", "guests": m[2:]}]
    return [{"room_type": "single", "guests": [m[0]]}, {"room_type": "standard double", "guests": m[1:3]},
            {"room_type": "single", "guests": [m[3]]}]
h144 = kb.row("hotel", "Osaka#144")
for first, second in (("A", "B"), ("B", "A")):
    env = BookingEnv(TASK, kb)
    r1 = env.call("book_hotel", {"group": first, "hotel_id": h144["id"], "check_in": "2027-10-05", "check_out": "2027-10-08",
                                 "rooms": rooms_144(first)})
    r2 = env.call("book_hotel", {"group": second, "hotel_id": h144["id"], "check_in": "2027-10-05", "check_out": "2027-10-08",
                                 "rooms": rooms_144(second)})
    assert "Booking ID" in r1 and "Booking ID" not in r2 and "left" in r2, (first, r1, r2)
# attractions: limits per day (an attraction open on one day only was tried on 2026-12-03 and undone: it left
# groups C and D with no plan together)
for key, a, b in (("Osaka#74", "A", "C"), ("Osaka#165", "B", "D"), ("Fukuoka#118", "C", "F")):
    for first, second in ((a, b), (b, a)):
        env = BookingEnv(TASK, kb)
        r1, r2 = book_visit(env, first, key, "2027-10-07"), book_visit(env, second, key, "2027-10-07")
        assert "Booking ID" in r1 and "Booking ID" not in r2, (key, first, r1, r2)
print("8. clashes: the first group gets the item, the second does not, in either order: ok")

# 7. the shared visit (X-3): judged on the date and start time; the one-group solver keeps the time the facts allow
x3 = next(p for p in cross_group.read(TASK, kb) if p["id"] == "X-3")
visit = lambda t: [{"kind": "attraction", "key": "Osaka#172", "date": "2027-10-07", "start_time": t}]
assert cross_group.judge(kb, x3, {"A": visit("12:00"), "B": visit("12:00")})["met"]
assert not cross_group.judge(kb, x3, {"A": visit("12:00"), "B": visit("09:00")})["met"]
assert not cross_group.judge(kb, x3, {"A": visit("12:00"), "B": []})["met"]
try:
    import plan_solver as PS        # needs HiGHS (highspy)
    import planner as P
except ImportError as e:
    print(f"7. same visit in the judge: ok; in the solver: NOT RUN, the solver cannot be loaded ({e})")
    print("all passed that could run")
    sys.exit(0)
g = next(x for x in TASK["groups"] if x["group_id"] == "A")
variant = P.after_giving_up(kb, g, TASK["task_id"], TASK["hidden"]["groups"]["A"]["variants"][1]).group
links = cross_group.links([x3], "A", {("X-3", "date", True, "2027-10-07 12:00")})
res = PS.solve(kb, variant, exclude=PS.exclusions_from_blocked(TASK["hidden"]["blocked"], len(g["users"])), links=links)
assert res and any(it["key"] == "Osaka#172" and (it["date"], it["start_time"]) == ("2027-10-07", "12:00") for it in res["plan"]), res
links = cross_group.links([x3], "A", {("X-3", "date", False, "2027-10-07 12:00")})
res = PS.solve(kb, variant, exclude=PS.exclusions_from_blocked(TASK["hidden"]["blocked"], len(g["users"])), links=links)
assert res is None or not any(it["key"] == "Osaka#172" and (it["date"], it["start_time"]) == ("2027-10-07", "12:00")
                              for it in res["plan"])
print("7. same visit: judged on date and time; the solver keeps the time the facts allow: ok")
print("all passed")
