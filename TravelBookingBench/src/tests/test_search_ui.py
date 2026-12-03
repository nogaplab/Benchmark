"""
Checks that the search page (search_ui.py) gives the same results as the agent's search tools
(BookingEnv.search_*): the same items in the same order, at the same prices.
Run: python src/tests/test_search_ui.py
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

from booking_env import money
from search_ui import Searcher

s = Searcher()
fails = 0

ID = {"flight": r"^([A-Z0-9]{2} \d{4}) ·", "hotel": r"^(H-[A-Z]{3}-\d+) ·",
      "attraction": r"^(A-[A-Z]{3}-\d+) ·", "car": r"^(C-[A-Z]{3}-\d+) ·"}


def price_of(kind, r):
    if kind == "hotel":
        return r["rooms"][0]["total"]
    return r["total"] if kind == "car" else r["price"]


def check(kind, **p):
    global fails
    p.setdefault("top_k", 10)
    res = s.search(kind, dict(p))
    text = res["agent_text"]
    agent_ids = re.findall(ID[kind], text, flags=re.M)
    ui_ids = [r["id"] for g in res["groups"] for r in g["rows"]]
    ok = agent_ids == ui_ids
    for g in res["groups"]:
        for r in g["rows"]:
            if "$" + money(price_of(kind, r)) not in text:
                ok = False
    total_ok = all(f"{g['total']} result(s)" in text for g in res["groups"] if g["total"])
    ok = ok and total_ok
    fails += not ok
    print(("ok  " if ok else "FAIL"), kind, p, f"{len(ui_ids)} shown")
    if not ok:
        print("   agent:", agent_ids, "\n   page: ", ui_ids)


check("flight", origin="Seoul", destination="Chongqing", date="2027-06-02")
check("flight", origin="Chongqing", destination="Xi'an", date="2027-06-04", sort_by="departure_time", top_k=30)
check("flight", origin="Chongqing", destination="Xi'an", date="2027-12-25", depart_after="09:00", depart_before="12:00", max_price=300)
check("hotel", city=["Chongqing"], check_in="2027-06-02", check_out="2027-06-05")
check("hotel", city=["Chongqing", "Xi'an"], check_in="2027-06-04", check_out="2027-06-06", sort_by="price", min_stars=4)
check("hotel", city=["Xi'an"], check_in="2027-06-04", check_out="2027-06-06", sort_by="stars",
      amenities=["Pet-friendly", "parking"], max_price_per_night=150, top_k=200)
check("attraction", city=["Chongqing"], date="2027-06-03")
check("attraction", city=["Xi'an"], date="2027-06-05", type="museum", sort_by="price", min_rating=4.3)
check("attraction", city=["Chongqing", "Xi'an"], date="2027-06-05", sort_by="duration", facilities=["Ramps"], top_k=50)
# every type, by its full name and by a word; "theme park" was read as nature before 2026-11-26
from booking_env import attraction_type
for value, meant in [("Theme Park/Amusement Park", "Theme Park/Amusement Park"), ("theme park", "Theme Park/Amusement Park"),
                     ("amusement park", "Theme Park/Amusement Park"), ("Nature/Scenery/Park", "Nature/Scenery/Park"),
                     ("park", "Nature/Scenery/Park"), ("nature", "Nature/Scenery/Park"),
                     ("Historic Site/Landmark", "Historic Site/Landmark"), ("landmark", "Historic Site/Landmark"),
                     ("Museum/Art Gallery", "Museum/Art Gallery"), ("art gallery", "Museum/Art Gallery")]:
    got = attraction_type(value)
    fails += got != meant
    print(("ok  " if got == meant else "FAIL"), f"type {value!r} -> {got!r}")
for t in ["Theme Park/Amusement Park", "Nature/Scenery/Park", "Historic Site/Landmark", "Museum/Art Gallery"]:
    res = s.search("attraction", {"city": ["Chongqing"], "date": "2027-06-03", "type": t})
    types = {r["type"] for g in res["groups"] for r in g["rows"]}
    fails += types != {t}
    print(("ok  " if types == {t} else "FAIL"), f"search type {t!r} gives {sorted(types)}")
check("attraction", city=["Chongqing"], date="2027-06-03", type="Theme Park/Amusement Park", top_k=50)

check("car", city=["Chongqing"], pickup_date="2027-06-02", return_date="2027-06-05")
check("car", city=["Xi'an"], pickup_date="2027-06-05", return_date="2027-06-09", sort_by="seats", min_seats=5,
      extra_services=["Child seats"], top_k=30)
check("car", city=["Chongqing"], pickup_date="2027-06-05", return_date="2027-06-07", car_type="suv", max_price_per_day=200)

print("all passed" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
