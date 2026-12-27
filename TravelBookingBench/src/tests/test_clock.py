"""
Test of time in the benchmark (clock.py and booking_env.py, user 2026-11-30): what calls cost, thinking and writing
time, calls that run together, the time line, promo codes and offers that expire, free cancellation that ends, and discounts that are taken back.
Run: python src/tests/test_clock.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

import clock
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase
from run_episode import system_prompt_for, tools_for

kb = KnowledgeBase()
hotels = [h for h in kb.items("hotel", "Lisbon") if "standard double" in h["room_types"]]
free_hotel = next(h for h in hotels if h["cancellation"] == "free")
fee_hotel = next(h for h in hotels if h["cancellation"] != "free")
car = kb.items("car", "Lisbon")[0]
by_airline = {}
for f in kb.flights:
    by_airline.setdefault(f["airline_code"], []).append(f)
airline, flights = next((a, v) for a, v in by_airline.items() if sum(f["cancellation"] == "free" for f in v) >= 4)
F = [f for f in flights if f["cancellation"] == "free"][:4]
NR = next(f for f in kb.flights if f["cancellation"] == "non-refundable" and f["airline_code"] != airline)


def env_for(promotions=(), free=(), rate=0.0, blocked=(), **task):
    return BookingEnv(dict({"task_id": "test_clock", "today": "2027-03-01",
                            "groups": [{"group_id": "A", "users": [{"name": "Noa"}]}, {"group_id": "B", "users": [{"name": "Avi"}]}],
                            "hidden": {"price_change_rate": rate, "promotions": list(promotions), "blocked": list(blocked),
                                       "free_cancellation": list(free)}}, **task), kb)


def call(env, tool, outcome=None, /, **args):
    text = env.call(tool, args)
    assert outcome is None or env.events[-1]["outcome"] == outcome, (tool, args, env.events[-1])
    return text


def flight(env, f, code=None, outcome="booked", group="A", seat="any"):
    extra = {"discount_code": code} if code else {}
    return call(env, "book_flight", outcome, group=group, flight_number=f["flight_number"], date="2027-06-02",
                passengers=[{"name": "Noa" if group == "A" else "Avi", "seat": seat}], **extra)


def hotel(env, h, code=None, outcome="booked"):
    extra = {"discount_code": code} if code else {}
    return call(env, "book_hotel", outcome, group="A", hotel_id=h["id"], check_in="2027-06-02", check_out="2027-06-04",
                rooms=[{"room_type": "standard double", "guests": ["Noa"]}], **extra)


def rent(env, code=None, outcome="booked"):
    extra = {"discount_code": code} if code else {}
    return call(env, "book_car", outcome, group="A", car_id=car["id"], pickup_date="2027-06-02", return_date="2027-06-04", **extra)


def wait(env, minutes):
    """Let time pass, as other calls would."""
    env.now = clock.after(env.now, minutes)


def now(env):
    return clock.show(env.now)[-8:]


def offer_id(text):
    return text.split('answer_offer("')[1].split('"')[0]


# --- what calls cost
env = env_for()
assert clock.show(env.now) == "2027-03-01 09:00:00"
assert clock.show(env_for(start_time="23:50").now) == "2027-03-01 23:50:00"
t = call(env, "search_hotels", "ok", city="Lisbon", check_in="2027-06-02", check_out="2027-06-04", top_k=10)
assert t.endswith("\n[This call took 2 min. Time now: 2027-03-01 09:02:00]"), t[-80:]
for args, minutes in (({"city": "Lisbon", "top_k": 11}, 3), ({"city": "Lisbon", "top_k": 20}, 3), ({"city": "Lisbon", "top_k": 21}, 4),
                      # several cities: as long as the longest one (user, 2026-12-01)
                      ({"city": "Lisbon, Prague", "top_k": 5}, 2), ({"city": ["Lisbon", "Prague"], "top_k": 12}, 3),
                      ({"city": "Lisbon", "top_k": 500, "name": free_hotel["name"]}, 2),    # only what is shown counts
                      ({"city": "Lisbonn, Prague"}, 2)):                                    # a failed search takes time too
    call(env, "search_hotels", check_in="2027-06-02", check_out="2027-06-04", **args)
    assert env.events[-1]["minutes"] == minutes, (args, env.events[-1]["minutes"])
before = env.now
for name, args in (("list_bookings", {}), ("list_room_types", {}), ("write_note", {"text": "x"}), ("no_such_tool", {}),
                   ("plan_trips_together", {"groups": []})):      # not given in this run, so unknown
    assert "\n[This call took 0 s. Time now: " in call(env, name, **args)
env.call("finish", {}, alone=False)
assert env.now == before and env.events[-1]["outcome"] == "invalid"
call(env, "book_car", "invalid", group="A")                       # a mistake takes as long as a booking
assert env.events[-1]["minutes"] == 3
assert clock.call_minutes("plan_trip") == clock.call_minutes("ask_to_give_up") == 5
assert clock.call_minutes("plan_trips_together", {"groups": [{}, {}, {}]}) == 15
env = env_for(start_time="23:58")
assert "Time now: 2027-03-02 00:01:00]" in rent(env)              # past midnight
# every tool the agent can get has a cost; the prompt gives the start time but no costs, and neither do the
# tool definitions: the agent learns them from the results (user, 2026-12-01)
task3 = {"task_id": "x", "today": "2027-03-01", "groups": [{"group_id": g, "users": []} for g in "ABC"]}
assert {t["function"]["name"] for t in tools_for(task3, True, checker=True)} == set(clock.COSTS)   # with every optional tool
assert "check_trips" not in {t["function"]["name"] for t in tools_for(task3, True)}               # check_trips only with --checker
prompt = system_prompt_for(task3)
assert "It is 2027-03-01 09:00:00." in prompt and "how long its call took" in prompt
assert "Time passes while you think and write" in prompt and "thinking takes no time" not in prompt
time_rules = prompt[prompt.index("Time passes while"):prompt.index("It is 2027-03-01")]
assert not any(ch.isdigit() for ch in time_rules), time_rules
assert "minutes" not in json.dumps(tools_for(task3, True))
# the prompt says which calls run together and which one at a time, as the code has it
together, alone = (next(x for x in system_prompt_for(task3, checker=True).splitlines() if x.startswith(start))   # with check_trips
                   for start in ("- These can run at the same time:", "- These run one at a time:"))
assert all(name in alone and name not in together for name in clock.ONE_AT_A_TIME)
rest = {x for x in clock.COSTS if x not in clock.ONE_AT_A_TIME and not x.startswith(("search_", "plan_"))} - {"finish"}
assert all(name in together and name not in alone for name in rest) and "searches, planning" in together, together
assert "only when all its calls have finished" in prompt and "you may miss something" in prompt

# --- several calls in one message (the mix; user, 2026-12-01): which run together
for names, want in (("search_flights search_hotels plan_trip", [3]),
                    ("book_flight book_hotel cancel_booking answer_offer", [1, 1, 1, 1]),
                    ("search_flights book_flight search_flights", [1, 1, 1]),
                    ("ask_to_give_up list_bookings no_such_tool finish ask_to_give_up", [5]),       # no time: no split
                    ("plan_trips_together ask_to_give_up book_car write_note compute_travel_time", [2, 1, 2]), ("", [])):
    calls = [{"name": x, "n": i} for i, x in enumerate(names.split())]
    got = clock.batches(calls)
    assert [len(b) for b in got] == want and [c for b in got for c in b] == calls, (names, got)
# calls that run together start at the same time and take as long as the longest; all show the time when it ended
env = env_for()
env.think(30)
ran = [env.start_call(name, args) for name, args in (
    ("search_cars", {"city": "Lisbon", "pickup_date": "2027-06-02", "return_date": "2027-06-04"}),
    ("plan_trip", {"group": "Z", "constraints": []}), ("list_bookings", {}))]
assert clock.show(env.now) == "2027-03-01 09:00:30"               # the clock moves when the batch ends
env.end_batch(ran)
assert [r["result"].rsplit("\n", 1)[1] for r in ran] == [
    "[Your thinking and writing took 30 s. This call took 2 min. Time now: 2027-03-01 09:05:30]",
    "[This call took 5 min. Time now: 2027-03-01 09:05:30]", "[This call took 0 s. Time now: 2027-03-01 09:05:30]"], ran
assert [(r["started"][-8:], r["ended"][-8:]) for r in ran] == [
    ("09:00:30", "09:02:30"), ("09:00:30", "09:05:30"), ("09:00:30", "09:00:30")]
assert ran == env.events

# --- thinking and writing take their real seconds, before the first call of the message (user, 2026-12-01)
assert [clock.length(x) for x in (0, 45, 60, 72, 180)] == ["0 s", "45 s", "1 min", "1 min 12 s", "3 min"]
env = env_for()
assert env.think(44.6) == {"seconds": 45, "started": "2027-03-01 09:00:00", "ended": "2027-03-01 09:00:45"}
t = rent(env)
assert t.endswith("\n[Your thinking and writing took 45 s. This call took 3 min. Time now: 2027-03-01 09:03:45]"), t
assert (env.events[-1]["started"], env.events[-1]["ended"]) == ("2027-03-01 09:00:45", "2027-03-01 09:03:45")
t = rent(env)                                                     # the next call of the same message: only its own time
assert t.endswith("\n[This call took 3 min. Time now: 2027-03-01 09:06:45]"), t
# the reply to a message with no tool call shows the time too, and the next response does not repeat the thinking
env.think(70.2)
assert env.respond("text") == "text\n[Your thinking and writing took 1 min 10 s. Time now: 2027-03-01 09:07:55]"
assert "thinking" not in call(env, "list_bookings", "ok")
# a call that never runs still says how long the message took to think and write
env.think(5)
t = call(env, "no_such_tool", "invalid")
assert t.endswith("\n[Your thinking and writing took 5 s. This call took 0 s. Time now: 2027-03-01 09:08:00]"), t
assert env.thinking_seconds == 120

# --- a code with a time limit: 15 minutes from the end of the booking that earns it
CODE = {"code": "CAR40", "earned_by": {"kind": "flight", "airline": airline}, "applies_to": {"kind": "car"},
        "discount": 0.4, "valid_minutes": 15}
env = env_for([CODE])
t = flight(env, F[0])
assert "The code is valid for 15 minutes, until 2027-03-01 09:18:00." in t, t
wait(env, 15)
assert now(env) == "09:18:00"
assert "CAR40 applied" in rent(env, "CAR40")                      # starts exactly at the deadline: in time
t = rent(env, "CAR40", "code_expired")
assert "promo code CAR40 expired at 2027-03-01 09:18:00." in t, t
# thinking before the call counts: 60 seconds end exactly at the deadline, 61 are too many
for seconds, outcome in ((60, "booked"), (61, "code_expired")):
    env = env_for([CODE])
    flight(env, F[0])
    wait(env, 14)                                                 # 09:17:00
    env.think(seconds)
    rent(env, "CAR40", outcome)
# a call that starts in time but after another call of the same message: the times add up
env = env_for([CODE])
flight(env, F[0])
wait(env, 14)
call(env, "search_cars", "ok", city="Lisbon", pickup_date="2027-06-02", return_date="2027-06-04")
rent(env, "CAR40", "code_expired")                                # would start at 09:19
# in its time a code can be used any number of times, by any group (user, 2026-12-01)
env = env_for([CODE])
flight(env, F[0], group="B")
for _ in range(6):                                                # the last one starts exactly at the deadline
    rent(env, "CAR40")
rent(env, "CAR40", "code_expired")

# --- a code is given once: never again after the booking that earned it is cancelled (user, 2026-12-01), even if
#     the same item is booked again
env = env_for([CODE])
flight(env, F[0])
assert "CAR40 no longer works" in call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert "no longer works" in rent(env, "CAR40", "invalid")
for f in (F[0], F[1]):
    assert "CAR40" not in flight(env, f) and "CAR40" not in env.earned
assert "no longer works" in rent(env, "CAR40", "invalid")
# the code ends with the booking that earned it, even if another booking would have earned it too
env = env_for([CODE])
flight(env, F[0])
assert "CAR40" not in flight(env, F[1])                           # the first booking earned it, not this one
assert "no longer works" not in call(env, "cancel_booking", "cancelled", booking_id="B-0002") and "CAR40" in env.earned
flight(env, F[2])
assert "CAR40 no longer works" in call(env, "cancel_booking", "cancelled", booking_id="B-0001")
rent(env, "CAR40", "invalid")

# --- offers are open for 10 minutes, and keep their code that long
env = env_for([CODE])
flight(env, F[0])
env.change_rate = 1.0
wait(env, 15)                                                     # 09:18:00, the code's deadline
t = rent(env, "CAR40", "offer")                                   # 09:21:00
assert "The offer is open until 2027-03-01 09:31:00." in t, t
wait(env, 10)
assert "CAR40 applied" in call(env, "answer_offer", "booked", offer_id=offer_id(t), accept=True)
t = rent(env, outcome="offer")
wait(env, 11)
assert "expired at" in call(env, "answer_offer", "offer_expired", offer_id=offer_id(t), accept=True)
assert "expired at" in call(env, "answer_offer", "offer_expired", offer_id=offer_id(t), accept=False)
assert sum(b["kind"] == "car" for b in env.bookings) == 1
# an offer holds no seats (user, 2026-12-01): two groups can be offered the same seat. The first to accept gets it;
# for the other, nothing is booked and it is told which seat was taken, although other window seats are left
env = env_for(rate=1.0)
offers = {g: flight(env, F[0], outcome="offer", seat="window", group=g) for g in "AB"}
assert not any(env.taken_seats.values())
seats = {g: list(env.offers[offer_id(x)]["seats"].values())[0] for g, x in offers.items()}
assert seats["A"] == seats["B"], seats
assert seats["B"] + " (window)" in call(env, "answer_offer", "booked", offer_id=offer_id(offers["B"]), accept=True)
t = call(env, "answer_offer", "unavailable", offer_id=offer_id(offers["A"]), accept=True)
assert t.startswith(f"Not booked: seat(s) {seats['A']} (window) on {F[0]['flight_number']} on 2027-06-02 have been taken."), t
held = env.taken_seats[(F[0]["flight_number"], "2027-06-02")]
assert len(env.bookings) == 1 and set(held) == {seats["B"]} and not env.offers
# it can try again, and is then offered another seat
t = flight(env, F[0], outcome="offer", seat="window")
call(env, "answer_offer", "booked", offer_id=offer_id(t), accept=True)
got = env.bookings[1]["seats"]["Noa"]
assert got != seats["B"] and env.bookings[1]["seat_types"]["Noa"] == "window" and held[got] == ("B-0002", "A")
# the seat stays as offered when nobody took it
env = env_for(rate=1.0)
t = flight(env, F[0], outcome="offer", seat="aisle")
offered = env.offers[offer_id(t)]["seats"]["Noa"]
assert offered + " (aisle)" in call(env, "answer_offer", "booked", offer_id=offer_id(t), accept=True)
# the last seat, or the last one of the type, taken before the offer is accepted: not booked
for left in ({"seats_left": 1}, {"seat_types_left": {"window": 1}}):
    env = env_for(rate=1.0, blocked=[{"kind": "flight", "key": F[0]["flight_number"], "dates": ["2027-06-02"], **left}])
    first, second = (flight(env, F[0], outcome="offer", seat="window") for _ in range(2))
    call(env, "answer_offer", "booked", offer_id=offer_id(first), accept=True)
    t = call(env, "answer_offer", "unavailable", offer_id=offer_id(second), accept=True)
    assert "(window)" in t and "have been taken" in t and len(env.bookings) == 1, t
    assert len(env.taken_seats[(F[0]["flight_number"], "2027-06-02")]) == 1
# the offered seat itself is free, but the group has booked the last seat it can: the same answer as for a new booking
last = {"kind": "flight", "key": F[0]["flight_number"], "dates": ["2027-06-02"]}
env = env_for(rate=1.0, blocked=[dict(last, seats_left=1)])
window, aisle = (flight(env, F[0], outcome="offer", seat=x) for x in ("window", "aisle"))
call(env, "answer_offer", "booked", offer_id=offer_id(aisle), accept=True)
t = call(env, "answer_offer", "unavailable", offer_id=offer_id(window), accept=True)
assert f"Not booked: {F[0]['flight_number']} is sold out on 2027-06-02." in t and len(env.bookings) == 1, t
# all the groups share the seats (user, 2026-11-25): the same when the other group booked the last one
env = env_for(rate=1.0, blocked=[dict(last, seats_left=1)])
window = flight(env, F[0], outcome="offer", seat="window", group="A")
aisle = flight(env, F[0], outcome="offer", seat="aisle", group="B")
call(env, "answer_offer", "booked", offer_id=offer_id(aisle), accept=True)
t = call(env, "answer_offer", "unavailable", offer_id=offer_id(window), accept=True)
assert f"Not booked: {F[0]['flight_number']} is sold out on 2027-06-02." in t and len(env.bookings) == 1, t
# a cancellation gives the seat back to every group
call(env, "cancel_booking", "cancelled", booking_id="B-0001")
t = flight(env, F[0], outcome="offer", group="A")
call(env, "answer_offer", "booked", offer_id=offer_id(t), accept=True)
# refusing an offer, or letting it expire, leaves seats booked meanwhile alone
for end in ("refuse", "expire"):
    env = env_for(rate=1.0)
    first, second = (flight(env, F[0], outcome="offer", seat="window", group=g) for g in "AB")
    call(env, "answer_offer", "booked", offer_id=offer_id(first), accept=True)
    if end == "refuse":
        call(env, "answer_offer", "declined", offer_id=offer_id(second), accept=False)
    else:
        wait(env, 11)
        call(env, "list_bookings", "ok")
        assert not env.offers
    assert len(env.taken_seats[(F[0]["flight_number"], "2027-06-02")]) == 1, end
# an offer whose code is revoked cannot be accepted (before 2026-11-30 this crashed the episode)
env = env_for([CODE])
flight(env, F[0])
env.change_rate = 1.0
t = rent(env, "CAR40", "offer")
call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert "CAR40 no longer works" in call(env, "answer_offer", "invalid", offer_id=offer_id(t), accept=True)

# --- free cancellation for a while, then the usual terms
window = [{"kind": "flight", "key": NR["flight_number"], "minutes": 30}, {"kind": "hotel", "key": fee_hotel["key"], "minutes": 60}]
for late in (0, 1):
    env = env_for(free=window)
    t = flight(env, NR)
    assert "Free cancellation until 2027-03-01 09:33:00; after that: Non-refundable" in t, t
    wait(env, 30)
    env.think(late)                                               # exactly at the deadline, or one second after it
    # the list takes no time and never shows when the free cancellation ends (user, 2026-12-01); its last line is the clock
    listed = call(env, "list_bookings", "ok").rsplit("\n", 1)[0]
    assert "B-0001" in listed and "09:33" not in listed and "free cancellation" not in listed.lower(), listed
    t = call(env, "cancel_booking", "cancelled", booking_id="B-0001")
    b = env.bookings[0]
    if late:
        assert "(non-refundable)" in t and b["fee"] == b["price"] and b["missed_free_cancellation"]
    else:
        assert "Fee charged: $0.00" in t and "non-refundable" not in t
        assert b["fee"] == 0 and not b["missed_free_cancellation"]
# a search shows only the usual terms, whether the task sets a period or not (user, 2026-12-01)
for tool, shown, args in (
        ("search_hotels", fee_hotel["id"], {"city": "Lisbon", "check_in": "2027-06-02", "check_out": "2027-06-04", "name": fee_hotel["name"]}),
        ("search_flights", NR["flight_number"], {"origin": NR["departure_city"], "destination": NR["arrival_city"],
                                                 "date": "2027-06-02", "top_k": 500})):
    t = call(env_for(free=window), tool, "ok", **args)
    assert shown in t and t == call(env_for(), tool, "ok", **args), t
env = env_for(free=window)
hotel(env, fee_hotel)
wait(env, 61)
call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert env.bookings[0]["fee"] > 0 and env.bookings[0]["missed_free_cancellation"]
# booked by accepting an offer: the window starts when the answer ends
env = env_for(free=window, rate=1.0)
t = flight(env, NR, outcome="offer")
call(env, "answer_offer", "booked", offer_id=offer_id(t), accept=True)
assert (env.bookings[0]["booked_at"], env.bookings[0]["free_until"]) == ("2027-03-01 09:04:00", "2027-03-01 09:34:00")
# items that are always free to cancel need no period, cars too, even if the task sets one
env = env_for(free=[{"kind": "hotel", "key": free_hotel["key"], "minutes": 30}, {"kind": "car", "key": car["key"], "minutes": 30}])
assert env.free_minutes("hotel", free_hotel) is None and env.free_minutes("car", car) is None
hotel(env, free_hotel)
wait(env, 5000)
call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert env.bookings[0]["fee"] == 0
# no item has a period unless its task sets one (user, 2026-12-01)
env = env_for()
assert all(env.free_minutes("flight", f) is None for f in kb.flights)
assert all(env.free_minutes(kind, x) is None for kind in ("hotel", "attraction") for c in kb.city_facts for x in kb.items(kind, c))
assert "after that" not in flight(env, NR) and env.bookings[0]["free_until"] is None
call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert env.bookings[0]["fee"] == env.bookings[0]["price"] and not env.bookings[0]["missed_free_cancellation"]

# --- the discount is taken back when the code's earning booking is cancelled
env = env_for([dict(CODE, code="HOTEL25", applies_to={"kind": "hotel"}, discount=0.25)])
flight(env, F[0])
hotel(env, fee_hotel, "HOTEL25")
b = env.bookings[1]
full, discount = b["list_price"], b["discount"]
assert discount > 0 and abs(b["price"] + discount - full) < 0.011
t = call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert f"The discount of ${discount:,.2f} on B-0002 (group A) was taken back: it now costs ${full:,.2f}." in t, t
assert b["price"] == full and b["discount"] == 0 and b["discount_code"] is None
assert abs(sum(r["paid"] for r in b["rooms"]) - full) < 0.011 and env.spent("A")[0] == full
assert env.taken_back == [{"code": "HOTEL25", "booking_id": "B-0002", "group": "A", "amount": discount}]
# the loophole found on 2026-11-30: earn a code, use it, cancel the earning booking for free. The discount is taken
# back, whether the other booking would also earn the code or not, and whoever made it.
SAME = dict(CODE, code="AIR40", applies_to={"kind": "flight", "airline": airline})
for extra in (False, True):
    env = env_for([SAME])
    flight(env, F[0])
    flight(env, F[1], "AIR40", group="B")
    if extra:
        flight(env, F[2])                                         # would have earned it too: changes nothing (2026-12-01)
    t = call(env, "cancel_booking", "cancelled", booking_id="B-0001")
    assert "was taken back" in t and "AIR40 no longer works" in t and env.bookings[1]["price"] == env.bookings[1]["list_price"]
# only the codes of the cancelled booking end: X is earned by a flight and used by the hotel; the hotel earns Y, used
# by another flight. Cancelling the first flight ends X; the hotel is still booked, so Y stays.
X = dict(CODE, code="X", applies_to={"kind": "hotel"})
Y = {"code": "Y", "earned_by": {"kind": "hotel"}, "applies_to": {"kind": "flight"}, "discount": 0.5, "valid_minutes": 15}
env = env_for([X, Y])
flight(env, F[0])
hotel(env, free_hotel, "X")
flight(env, F[1], "Y")
t = call(env, "cancel_booking", "cancelled", booking_id="B-0001")
assert "Promo code X no longer works" in t and env.bookings[1]["discount"] == 0
assert env.bookings[2]["discount"] > 0 and env.earned["Y"]["booking_id"] == "B-0002"

# --- mistakes in a task are reported when it is loaded
for bad in ({"promotions": [dict(CODE, valid_minutes=0)]}, {"promotions": [dict(CODE, valid_minutes="15")]},
            {"promotions": [{k: v for k, v in CODE.items() if k != "valid_minutes"}]},    # every code has a time limit
            {"promotions": [dict(CODE, use="once")]},                                     # and none is single-use
            {"free": [{"kind": "flight", "key": "X", "minutes": -5}]}, {"free": [{"kind": "flight", "key": "X", "minutes": 0}]},
            {"free_cancellation": [{"kind": "flight", "key": "X", "minutes": 30}]}):      # not in the hidden part
    try:
        env_for(**bad)
        raise AssertionError(f"not refused: {bad}")
    except ValueError:
        pass
print("All checks passed.")
