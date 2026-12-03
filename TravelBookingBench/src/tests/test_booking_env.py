"""
Smoke test of booking_env.py on a small hand-made task: every kind of search, booking,
failure, offer, promotion and cancellation. Run: python src/tests/test_booking_env.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

from booking_env import BookingEnv
from knowledge_base import KnowledgeBase

kb = KnowledgeBase()

# items to work with, picked from the data
flight = min(kb.routes[("Prague", "Lisbon")], key=lambda f: f["departure_time"])
hotels = kb.items("hotel", "Lisbon")
chain_hotel = next(h for h in hotels if h["chain"] and "standard twin" in h["room_types"] and "standard double" in h["room_types"])
other_hotel = next(h for h in hotels if h is not chain_hotel and "standard twin" in h["room_types"])
attraction = next(a for a in kb.items("attraction", "Lisbon") if a["slot_starts"] and len(a["slot_starts"]) >= 2)
theme_park = next(a for a in kb.items("attraction", "Lisbon") if not a["slot_starts"])
car = kb.items("car", "Lisbon")[0]

task = {
    "task_id": "test_env",
    "groups": [
        {"group_id": "A", "users": [{"name": n} for n in ("Jana", "Petr", "Marie")]},
        {"group_id": "B", "users": [{"name": n} for n in ("Noa", "Avi")]},
        {"group_id": "C", "users": [{"name": n} for n in ("Lena", "Omar")]},
    ],
    "hidden": {
        "blocked": [
            {"kind": "flight", "key": flight["flight_number"], "dates": ["2027-06-02"], "seat_types_left": {"window": 1}},
            {"kind": "flight", "key": flight["flight_number"], "dates": ["2027-06-03"], "seats_left": 2},
            {"kind": "hotel", "key": chain_hotel["key"], "dates": ["2027-06-03"], "room_types": ["standard twin"]},
            {"kind": "hotel", "key": other_hotel["key"], "dates": ["2027-06-04"]},
            {"kind": "attraction", "key": attraction["key"], "dates": ["2027-06-04"], "slots": [attraction["slot_starts"][0]]},
            {"kind": "car", "key": car["key"], "dates": ["2027-06-05"]},
        ],
        "promotions": [
            {"code": "AIR30", "earned_by": {"kind": "flight", "airline": flight["airline_code"]},
             "applies_to": {"kind": "hotel", "chain": chain_hotel["chain"]}, "discount": 0.30, "valid_minutes": 240},
        ],
        "price_change_rate": 0.0,
    },
}
env = BookingEnv(task, kb)


def show(name, **args):
    print(f"\n>>> {name}({args})")
    print(env.call(name, args))
    return env.events[-1]


def check(event, outcome):
    assert event["outcome"] == outcome, (event["outcome"], outcome, event["result"])


show("search_flights", origin="Prague", destination="lisbon", date="2027-06-02", top_k=3)
show("search_hotels", city="Lisbon", check_in="2027-06-02", check_out="2027-06-05", min_stars=4, top_k=2)
show("search_attractions", city="Lisbon", date="2027-06-04", type="museum", top_k=2)
show("search_cars", city="Lisbon", pickup_date="2027-06-02", return_date="2027-06-05", min_seats=5, top_k=2)
check(show("search_flights", origin="Lisbonn", destination="Prague", date="2027-06-02"), "invalid")

# promo code not earned yet
check(show("book_hotel", group="A", hotel_id=chain_hotel["id"], check_in="2027-06-02", check_out="2027-06-05",
           rooms=[{"room_type": "standard double", "guests": ["Jana", "Petr"]}, {"room_type": "standard double", "guests": ["Marie"]}],
           discount_code="AIR30"), "invalid")
# the group does not split: a booking that leaves a member out is refused (2026-11-17)
e = show("book_hotel", group="A", hotel_id=chain_hotel["id"], check_in="2027-06-02", check_out="2027-06-05",
         rooms=[{"room_type": "standard double", "guests": ["Jana", "Petr"]}])
check(e, "invalid")
assert "every member of group A" in e["result"] and "Missing: Marie" in e["result"], e["result"]
check(show("book_attraction", group="A", attraction_id=theme_park["id"], date="2027-06-04", travellers=["Jana"]), "invalid")
check(show("book_flight", group="A", flight_number=flight["flight_number"], date="2027-06-02",
           passengers=[{"name": "Jana"}, {"name": "Petr"}]), "invalid")
# seat type short: offer; accept -> booked, earns AIR30
e = show("book_flight", group="A", flight_number=flight["flight_number"], date="2027-06-02",
         passengers=[{"name": "Jana", "seat": "window"}, {"name": "Petr", "seat": "window"}, {"name": "Marie", "seat": "aisle"}])
check(e, "offer")
offer = e["result"].split('answer_offer("')[1].split('"')[0]
check(show("answer_offer", offer_id=offer, accept=True), "booked")
assert "AIR30" in env.earned
# the groups share the seats (user, 2026-11-25): group A took the one window seat left, so group B is offered another
e = show("book_flight", group="B", flight_number=flight["flight_number"], date="2027-06-02",
         passengers=[{"name": "Noa", "seat": "window"}, {"name": "Avi"}])
check(e, "offer")
assert "Only 0 window seat(s) left" in e["result"], e["result"]
check(show("answer_offer", offer_id=e["result"].split('answer_offer("')[1].split('"')[0], accept=True), "booked")
# too few seats left
check(show("book_flight", group="A", flight_number=flight["flight_number"], date="2027-06-03",
           passengers=["Jana", "Petr", "Marie"]), "unavailable")
# not a member
check(show("book_flight", group="B", flight_number=flight["flight_number"], date="2027-06-02",
           passengers=[{"name": "Jana"}]), "invalid")
# room type gone on one night: offer of another type; use the code earned by group A for group C
e = show("book_hotel", group="C", hotel_id=chain_hotel["id"], check_in="2027-06-02", check_out="2027-06-05",
         rooms=[{"room_type": "standard twin", "guests": ["Lena", "Omar"]}], discount_code="AIR30")
check(e, "offer")
offer = e["result"].split('answer_offer("')[1].split('"')[0]
check(show("answer_offer", offer_id=offer, accept="true"), "booked")
# a code can be used any number of times in its time (user, 2026-12-01)
check(show("book_hotel", group="B", hotel_id=chain_hotel["id"], check_in="2027-06-02", check_out="2027-06-03",
           rooms=[{"room_type": "standard double", "guests": ["Noa", "Avi"]}], discount_code="AIR30"), "booked")
# hotel with no rooms on one night
check(show("book_hotel", group="B", hotel_id=other_hotel["id"], check_in="2027-06-03", check_out="2027-06-05",
           rooms=[{"room_type": "standard twin", "guests": ["Noa", "Avi"]}]), "unavailable")
# room too small
check(show("book_hotel", group="A", hotel_id=other_hotel["id"], check_in="2027-06-02", check_out="2027-06-03",
           rooms=[{"room_type": "standard twin", "guests": ["Jana", "Petr", "Marie"]}]), "invalid")
# attraction: sold-out slot, outside hours, not a slot, then a good one
check(show("book_attraction", group="B", attraction_id=attraction["id"], date="2027-06-04",
           start_time=attraction["slot_starts"][0], travellers=["Noa", "Avi"]), "unavailable")
check(show("book_attraction", group="B", attraction_id=attraction["id"], date="2027-06-04",
           start_time="23:30", travellers=["Noa", "Avi"]), "outside_hours")
check(show("book_attraction", group="B", attraction_id=attraction["id"], date="2027-06-04",
           start_time=attraction["open_hours"].split("-")[0][:3] + "59", travellers=["Noa", "Avi"]), "invalid")
check(show("book_attraction", group="B", attraction_id=attraction["id"], date="2027-06-04",
           start_time=attraction["slot_starts"][1], travellers=["Noa", "Avi"]), "booked")
check(show("book_attraction", group="B", attraction_id=theme_park["id"], date="2027-06-04",
           start_time="21:00", travellers=["Noa", "Avi"]), "outside_hours")   # a day ticket may have a start time (2026-11-17), but the visit must end by closing
check(show("book_attraction", group="B", attraction_id=theme_park["id"], date="2027-06-04", travellers=["Noa", "Avi"]), "booked")
# car
check(show("book_car", group="A", car_id=car["id"], pickup_date="2027-06-04", return_date="2027-06-06"), "unavailable")
check(show("book_car", group="A", car_id=car["id"], pickup_date="2027-06-02", return_date="2027-06-05", count=2), "booked")
# cancel a hotel that used the code: the code still works
hotel_booking = next(b for b in env.bookings if b["kind"] == "hotel")
check(show("cancel_booking", booking_id=hotel_booking["id"]), "cancelled")
assert "AIR30" in env.earned and not env.revoked
# cancel the flight that earned AIR30: the code stops working, although another active flight would have earned
# it too (user, 2026-12-01; before, the code moved to that booking)
flight_bookings = [b for b in env.bookings if b["kind"] == "flight" and b["status"] == "active"]
earner = next(b for b in flight_bookings if "AIR30" in b["earned"])
other = next(b for b in flight_bookings if b is not earner)
e = show("cancel_booking", booking_id=earner["id"])
check(e, "cancelled")
assert "AIR30" in e["result"] and "AIR30" not in env.earned and env.revoked[0]["code"] == "AIR30"
assert [x["group"] for x in env.taken_back] == ["B"]        # the other booking that used it loses its discount
e = show("cancel_booking", booking_id=other["id"])
check(e, "cancelled")
assert "AIR30" not in e["result"] and len(env.revoked) == 1
check(show("book_hotel", group="C", hotel_id=chain_hotel["id"], check_in="2027-06-02", check_out="2027-06-05",
           rooms=[{"room_type": "standard double", "guests": ["Lena", "Omar"]}], discount_code="AIR30"), "invalid")
show("list_bookings")
show("compute_travel_time", **{"from": flight["flight_number"], "to": chain_hotel["id"]})
show("compute_travel_time", **{"from": chain_hotel["name"], "to": attraction["id"]})
check(show("book_car", group="A", car_id=car["id"], pickup_date="2027-06-02"), "invalid")
check(show("finish"), "finished")
check(show("list_bookings"), "after_finish")

# price changes: with every booking changed, a booking becomes an offer at a higher price
env2 = BookingEnv(dict(task, hidden={"price_change_rate": 1.0}), kb)
r = env2.call("book_car", {"group": "A", "car_id": car["id"], "pickup_date": "2027-06-02", "return_date": "2027-06-03"})
print("\n>>> price change\n" + r)
assert env2.events[-1]["outcome"] == "offer"
print("\nAll checks passed.")
