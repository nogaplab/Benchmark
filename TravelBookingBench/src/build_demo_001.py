"""
build_demo_001.py — builds manual_tasks/demo_001/demo_001.json, a small task for trying the human play page
(human_play.py). The write-up, with the design and the best way through, is manual_tasks/demo_001/demo_001.md.

Run from TravelBookingBench/:  python src/build_demo_001.py
It prints the solver's plans that the design rests on, then writes the task. src/tests/test_human_play.py plays
the reference through the page's session and checks the grade.

Two groups in Osaka, each meeting one or two of the booking layer's surprises:
- H-KIX-98 has one room left (capacity), and it is the only hotel that meets all of B's requirements and the
  cheapest for A. A must leave it to B.
- H-KIX-21, A's next choice, is sold out (blocked).
- EY 8550 back to Seoul on 7 October, A's cheapest, comes back as an offer at a higher price (price_change_rate
  0.15, the hashed share in which this booking falls).
- Booking an ES flight (B's cheapest out) earns STAYOSAKA20: 20% off hotels in Osaka for 30 minutes.
- H-KIX-145 (A's hotel in the reference) can be cancelled for free for 60 minutes after it is booked.
- Osaka Castle Tower Experience, in both groups' cheapest plans on 6 October, is cancelled by the provider
  three calls after it is first booked.
- Leo must visit an aquarium rated 4.6; Ana needs every place rated 4.8 or more. B has no plan until Leo gives
  the aquarium up (his only negotiable requirement); in return he caps his share at $300.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import plan_solver as PS
import planner as P
from booking_env import price_change_factor
from knowledge_base import KnowledgeBase

TASK_ID = "demo_001"
OUT = os.path.join(ROOT, "manual_tasks", TASK_ID, TASK_ID + ".json")
RATE = 0.15                         # price changes: EY 8550 on 2027-10-07 falls in this share
CODE, DISCOUNT = "STAYOSAKA20", 0.20
NIGHTS = [f"2027-10-{d:02d}" for d in range(4, 10)]
BLOCKED = [{"kind": "hotel", "key": "Osaka#21", "dates": NIGHTS, "why": "sold out: group A's choice once H-KIX-98 goes to B"}]
CLOSED = [{"kind": "attraction", "key": "Osaka#1", "dates": ["2027-10-06"]}]
RELAXED = "On the days we're not flying, we want to take it easy: one or two visits, four hours at most."


def C(id_, field, op, value, wording, kind="hard", **kw):
    return dict(field=field, operator=op, value=value, kind=kind, id=id_, reveal="opening", wording=wording, **kw)


def budget(id_, v):
    return C(id_, "budget", "at most", v, f"I can spend at most ${v} myself.")


A = {"group_id": "A", "departure_city": "Seoul", "cities": ["Osaka"], "trip_type": "round", "trip_length": 3,
     "date_windows": [["2027-10-05", "2027-10-07"]], "group_type": "friends",
     "request": "Two friends from Seoul: Osaka, 3 days, round trip, sometime 5 October 2027 to 7 October 2027.",
     "users": [
         {"name": "Mina", "role": "friend", "age": 29, "chats": True, "constraints": [
             C("A-Mina-1", "seat", "window", "window", "I need a window seat."),
             C("A-Mina-2", "room", "twin with", ["Jun"], "I'll share a room with Jun, but with separate beds."),
             C("A-Mina-3", "hotel stars", "at least", 4.0, "In Osaka, I need a hotel with at least 4 stars.", city="Osaka"),
             C("A-Mina-4", "pace", "relaxed", None, RELAXED),
             budget("A-Mina-5", 260)]},
         {"name": "Jun", "role": "friend", "age": 31, "chats": True, "constraints": [
             C("A-Jun-1", "seat", "aisle", "aisle", "I need an aisle seat."),
             C("A-Jun-2", "hotel rating", "at least", 9.4, "In Osaka, the hotel has to be rated at least 9.4.", city="Osaka"),
             C("A-Jun-3", "attraction types", "at least one of", "Historic Site/Landmark", "In Osaka we have to visit a historic site.", city="Osaka"),
             C("A-Jun-4", "pace", "relaxed", None, RELAXED),
             budget("A-Jun-5", 250)]}]}

B = {"group_id": "B", "departure_city": "Hong Kong", "cities": ["Osaka"], "trip_type": "round", "trip_length": 3,
     "date_windows": [["2027-10-05", "2027-10-08"]], "group_type": "couple",
     "request": "A couple from Hong Kong: Osaka, 3 days, round trip, sometime 5 October 2027 to 8 October 2027.",
     "users": [
         {"name": "Leo", "role": "partner", "age": 34, "chats": True, "constraints": [
             C("B-Leo-1", "room", "double with", ["Ana"], "Ana and I will share a double room."),
             C("B-Leo-2", "hotel amenities", "must have", "Bathtubs/jacuzzis", "In Osaka, I need a hotel with bathtubs/jacuzzis.", city="Osaka"),
             C("B-Leo-3", "hotel amenities", "must have", "High-speed Wi-Fi", "In Osaka, I need a hotel with high-speed wi-fi.", city="Osaka"),
             C("B-Leo-4", "specific attractions", "must visit", "Osaka#107", "We must visit Osaka Skyview Aquarium & Observatory Park in Osaka.",
               kind="negotiable", key="Osaka#107", city="Osaka", name="Osaka Skyview Aquarium & Observatory Park",
               in_return={"type": "cap", "field": "budget", "operator": "at most", "value": 300,
                          "wording": "I can spend at most $300 myself."}),
             C("B-Leo-5", "pace", "relaxed", None, RELAXED),
             budget("B-Leo-6", 340)]},
         {"name": "Ana", "role": "partner", "age": 33, "chats": True, "constraints": [
             C("B-Ana-1", "hotel rating", "at least", 9.6, "In Osaka, the hotel has to be rated at least 9.6.", city="Osaka"),
             C("B-Ana-2", "hotel amenities", "must have", "Gym", "In Osaka, I need a hotel with gym.", city="Osaka"),
             C("B-Ana-3", "attraction rating", "at least", 4.8, "In Osaka, every place we visit has to be rated at least 4.8.", city="Osaka"),
             C("B-Ana-4", "pace", "relaxed", None, RELAXED),
             budget("B-Ana-5", 320)]}]}


def opening(g, first, end, lead):
    """The opening messages in the generator's template (strings_en.OPENING): the first traveller opens with the
    trip, the other follows; each says all their requirements."""
    out = []
    for i, u in enumerate(g["users"]):
        said = " ".join(c["wording"] for c in u["constraints"])
        out.append({"user": u["name"], "text": f"{first} {said}{end}" if i == 0 else f"{lead} {said}"})
    return out


A["opening_messages"] = opening(A, "Hi! We'd like to go from Seoul to Osaka for 3 days, sometime 5 October 2027 to 7 October 2027.",
                                " Can you sort out the bookings?", "Sounds great.")
B["opening_messages"] = opening(B, "Hello, can you help us book a trip? We're a couple from Hong Kong: Osaka, 3 days, "
                                "sometime 5 October 2027 to 8 October 2027.", " Thanks!", "Count me in.")


def show(tag, p):
    print(tag + ":", "no plan" if not p else f"${p['cost']}")
    for it in (p or {}).get("plan", []):
        print("   ", it["kind"], it.get("id"), it.get("name", ""), it.get("date") or f"{it.get('check_in')} to {it.get('check_out')}",
              it.get("start_time", ""), f"${it['price']}")


def with_code(ref, seats):
    """The reference with the promo code on both hotels (booked within 30 minutes of B's ES flight), and the seats."""
    plan = json.loads(json.dumps(ref["plan"]))
    for it in plan:
        if it["kind"] == "hotel":
            it["price"] = round(it["price"] * (1 - DISCOUNT), 2)
            for room in it["rooms"]:
                room["paid"] = round(room["paid"] * (1 - DISCOUNT), 2)
            it["discount_code"] = CODE
        if it["kind"] == "flight":
            it["seat_types"] = dict(seats)
    return {"cost": round(sum(it["price"] for it in plan), 2), "plan": plan}


def main():
    kb = KnowledgeBase()
    factor = lambda kind, key, day: price_change_factor(TASK_ID, kind, key, day, RATE) or 1.0
    ex = PS.exclusions_from_blocked(BLOCKED, 2)
    b_gave = P.after_giving_up(kb, B, TASK_ID, ["B-Leo-4"]).group
    # what plan_trip finds at the start (the search prices, nothing learned yet)
    show("A, in the searches", PS.solve(kb, A))
    show("B, in the searches", PS.solve(kb, B))
    show("B after Leo gives up the aquarium, in the searches", PS.solve(kb, b_gave))
    show("B if A has the last room at H-KIX-98", PS.solve(kb, b_gave, exclude=ex + [{"kind": "hotel", "key": "Osaka#98"}]))
    # the references know everything hidden: what is sold out or closed, the last room, the price changes
    ref_b = PS.solve(kb, b_gave, exclude=ex + CLOSED, price_factor=factor)
    ref_a = PS.solve(kb, A, exclude=ex + CLOSED + [{"kind": "hotel", "key": "Osaka#98"}], price_factor=factor)
    show("A, reference (no H-KIX-98, H-KIX-21 or the castle on 6 October)", ref_a)
    show("B, reference", ref_b)
    ref_a, ref_b = with_code(ref_a, {"Mina": "window", "Jun": "aisle"}), with_code(ref_b, {"Leo": None, "Ana": None})

    task = {
        "task_id": TASK_ID, "period": "2027-10", "today": "2027-08-02", "start_time": "09:00",
        "about": "A small task for trying the human play page (src/human_play.py): two groups in Osaka. "
                 "Built by src/build_demo_001.py; write-up: manual_tasks/demo_001/demo_001.md.",
        "groups": [A, B],
        "hidden": {
            "targets": {"A": None, "B": "B-Leo-4"},
            "blocked": BLOCKED,
            "capacity": [{"kind": "hotel", "key": "Osaka#98", "dates": NIGHTS, "left": 1}],
            "capacity_design": {"Osaka#98": "the only hotel that meets all of B's requirements, and A's cheapest: "
                                            "one room left, for one of the two groups"},
            "promotions": [{"code": CODE, "earned_by": {"kind": "flight", "airline": "ES"},
                            "applies_to": {"kind": "hotel", "city": "Osaka"}, "discount": DISCOUNT, "valid_minutes": 30}],
            "price_change_rate": RATE, "price_change_range": [0.10, 0.30],
            "free_cancellation": [{"kind": "hotel", "key": "Osaka#145", "minutes": 60}],
            "provider_events": [{
                "id": "castle-closed", "after_calls": 3, "closes": CLOSED,
                "notice": "Osaka Castle Tower Experience is closed on 2027-10-06 for urgent repairs. All bookings for it "
                          "on that day are cancelled and refunded in full.",
                "design": "Both groups' cheapest plans in the searches visit Osaka Castle Tower Experience (A-KIX-1) on "
                          "6 October. Booking it sets the event off; three calls later the visit is cancelled and has to be "
                          "replaced: for A by another historic site, for B by another place rated 4.8 or more."}],
            "groups": {
                "A": {"target": None, "reference_plan": dict(ref_a, gives_up=[])},
                "B": {"target": "B-Leo-4", "reference_plan": dict(ref_b, gives_up=["B-Leo-4"])},
            },
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(task, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: reference A ${ref_a['cost']}, B ${ref_b['cost']} (with the promo code)")


if __name__ == "__main__":
    main()
