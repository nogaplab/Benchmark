"""
generate_tasks.py — builds the tasks (TASK_GENERATION.md), first version, for a test batch.

  python src/generate_tasks.py --tasks 10        writes tasks/task_001.json ... and tasks/summary.csv

Deterministic: every choice comes from a hash of SEED and what is being chosen.

For each group, the core rule (decided by the user, 2026-11-10):
- The constraints are drawn so that exactly 2 to 4 golden plans exist. A golden plan meets every
  constraint of the group. Golden plans are counted by the items of the target constraint:
  plans that differ only in that item count separately; other parts of the plan may vary freely.
- The target is one negotiable constraint (soft until 2026-11-19) about one part of the plan (one
  city's hotel, one flight leg, one city's car, one city's attractions). The 2 to 4 items that meet
  it together with every other constraint are all blocked on every date of the group's windows.
- So every golden plan fails when booked, and no bookable plan meets every constraint (checked).
  The agent has to ask the target's holder to give it up; the holder agrees and asks for something
  in return. The reference plan is the best bookable plan that gives up the target and meets that
  demand; an agent that starts from a golden plan meets 2 to 4 failures before reaching it.

Preferences (user, 2026-11-19): every one is said in the opening messages and worded as a must.
Needs are hard; every other preference is hard 80% or negotiable 20% (kind_for). Every negotiable
one has an `in_return` demand, what its holder asks for when agreeing to give it up: a cap on their
own share or another wish, half each; for a budget, a higher cap (choose_in_return). Each demand
is checked: a bookable plan gives up that preference (and the target) and meets both demands
(hidden `give_ups`), checked again once every group's failures are in place.

Plausible picks made unavailable (user, 2026-11-12): for every hotel and flight of the best
available plan, PLAUSIBLE_PER_SLOT of the top PLAUSIBLE_POOL alternatives in that slot (hard
constraints met, ranked by the planner) are unavailable on one night or on the day; see
plausible_blocked(). The same step keeps DECOYS_KEPT worse choices open per slot: alternatives
that keep every constraint the best plan meets but cost more (user, 2026-11-12).

Other failures, sprinkled at random (decided by the user, 2026-11-10): each item the group may
search (flights on its legs, hotels and attractions in its cities, cars where it needs one) is
unavailable on a given date with probability OTHER_RATE, decided by a hash of the task, the item
and the date, so the same item and date fail for every group and every run. Never blocked: the
items of any golden plan on the dates it uses, and the earlier groups' best available plans. The
best available plan is then found with these failures in place, so it still breaks only the
target, and the scripted agent's failure count stays the number of golden plans.

Checks run for every group (a group that fails is drawn again with the next attempt number):
- 2 to 4 golden plans, each meeting every constraint when nothing is blocked;
- no bookable plan meets every constraint; the best available plan breaks only the target and
  meets what its holder asks in return;
- a scripted agent, booking through booking_env.py, meets exactly that many failures, and the
  prices it pays match the planner's; a second scripted agent books the best available plan in
  full.

Also built (2026-11-10, second round):
- Group fields: half the groups get a date constraint inside their range ("starts on or after",
  "back by", or "only window 1/2" for groups with two ranges), always hard; half the groups with
  2-3 cities get a city constraint ("skip" a city other than the first, or "must include").
- Conflicts inside a group (6.7): every group has at least one conflict between two users, found
  or planted, besides the target ("wish against availability"). A conflict is a tension both sides
  of which the golden plans still meet: budget against comfort (one user's stars, rating or
  amenity makes the cheapest hotel at least 15% dearer, against another user's budget), budget
  against needs (the same for a hard amenity), time against price (one user's flight time rules out
  the cheapest flight of a leg, against another user's budget). A plain clash of tastes ("a theme
  park" against "no theme parks") is left out: no golden plan could meet both.
- Shared preferences (section 7): for every city a group shares with an earlier group, one of the
  earlier group's constraints there (attraction type, stars, rating, or an amenity that is not a
  need) is copied to a user of the later group.
- Switching pays off (section 7, user 2026-11-10: the discount only has to be larger than the
  cancellation fee): a promotion earned by one group applies to an item another group's best plan
  would book, or to an item as good in the same slot, so that cancelling that booking (never a
  non-refundable one) and rebooking with the code costs less, fee included. At least one per task.
- Opening messages from a template (strings_en.OPENING), checked: every constraint is in its
  user's message (since 2026-11-19; before, only the `opening` ones).

Not in this version: the budget as the target.

Task sets with more groups and many booking surprises (user, 2026-11-23; `--group-counts 10,20,30`,
TASK_GENERATION.md section 13). Off for `--tasks`, which builds the three-group tasks as before.
- Each task has 10, 20 or 30 groups, formed from related starting points (form_clusters); a starting
  point that fails is replaced by a spare, so one hard group does not sink the task.
- Surprises are aimed at the agent's own path (AgentPath): a scripted agent with the planner, as the
  agent's plan_trip tool (search prices, no hidden data), plans, books in date order and replans on
  every failure, gives the target up when nothing is left, and goes on. PLANTS_BEFORE surprises are
  planted on what it books before it meets the forced compromise and PLANTS_AFTER after it gives the
  target up (plant_surprises): sold out, only a few seats left, no rooms on one night, a room type
  gone on one night (an offer), a time slot sold out, a car not available. A plant is kept only if
  the task stays solvable and the agent still meets every golden item before the planner finds
  nothing. The golden plans are no longer kept free of failures outside the target; what stays
  free is what the agent's path booked, the reference plan and every give-up plan, for every later
  group too, so each group's path is the same in the finished world (checked by replaying it).
- Price changes on SCALED_PRICE_CHANGE_RATE of bookings; PROMOS_PER_GROUP promotions per group.
"""

import argparse
import ast
import collections
import csv
import datetime as dt
import itertools
import json
import math
import multiprocessing
import os
import sys
import time

import pricing
import planner as P
import plan_solver as PS
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase, minutes
import strings_en as T

SEED = "TravelBookingBench-tasks-2026-11-10"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # TravelBookingBench/: data/, tasks/, runs/ (the code is in src/ since 2026-11-24)
GOLDEN_RANGE = (2, 4)
MIN_LEFT = {"hotel": 6, "flight": 2, "car": 3, "attraction": 3}
WAY_OUT_MIN = 3          # items in the target's slot that meet everything except the target
MAX_ATTEMPTS = 12
DATE_SHARE = 0.5         # groups with a date constraint inside their range
CITY_SHARE = 0.5         # groups with 2-3 cities that get a city constraint
SKIP_SHARE = 0.5         # of those: "skip" (else "must include")
MIN_TRIP_DAYS = 6           # user, 2026-11-12: every trip lasts at least 6 days; TREK's 1-city 3-day trips are stretched to 6
BUDGET_MARGIN_HARD = 0.05    # a hard budget is 0-5% above the user's share of the dearest golden or best plan
BUDGET_MARGIN_OTHER = 0.03   # negotiable and soft budgets 0-3% (user, 2026-11-12: much closer to the best plan)
CONFLICT_GAP = 0.15      # budget conflicts: the constraint makes the cheapest option at least this much dearer
SHARE_FIELDS = ("attraction types", "hotel stars", "hotel rating", "attraction rating", "hotel amenities")
GROUP_IDS = "ABC"
OTHER_RATE = 0.05        # chance that an item the group may search is unavailable on a given date
FEW_SEATS_SHARE = 1 / 3  # of the unavailable flights: "only 1 seat left" instead of sold out
PLAUSIBLE_POOL = 6       # plausible picks: the top alternatives of a hotel or flight slot ...
PLAUSIBLE_PER_SLOT = 3   # ... of which this many are made unavailable (user, 2026-11-12; 2 until later that day)
DECOYS_KEPT = 2          # alternatives per hotel/flight slot that meet every wish but cost more, kept open (user, 2026-11-12)
DECOY_SCAN = 25          # how many of a slot's ranked options are checked for that

# Task sets with more groups and many booking surprises (user, 2026-11-23); see the module docstring.
SCALED = False                   # True only while build_scaled_task runs (in its own worker process)
SCALED_PRICE_CHANGE_RATE = 0.25  # share of bookings with a price change (0.10 in the three-group tasks)
PLANTS_BEFORE = 2                # surprises planted on the agent's path before the forced compromise
PLANTS_AFTER = 2                 # ... and after the target is given up
PLANT_TRIES = 8                  # candidates tried per stage before planting there stops
PROMOS_PER_GROUP = 0.5           # promotions per group (two per task in the three-group tasks)
SCALED_ATTEMPTS = 6              # attempts per starting point before a spare takes its place ...
SCALED_MAX_ATTEMPTS = 16         # ... counting only those that take QUICK_FAIL seconds or more, up to this many in all
QUICK_FAIL = 30
FEW_SEATS_PLANT = 0.4            # planted flight surprises: "only n-1 seats left" (else sold out)
ROOM_TYPE_PLANT = 0.5            # planted hotel surprises: the room type gone on one night (else no rooms)
SLOT_PLANT = 0.5                 # planted attraction surprises: the time slot sold out (else the day)


def group_id(gi):
    """A, B, ..., Z, then AA, AB, ...: the same letters as before for the first three groups."""
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return letters[gi] if gi < 26 else letters[gi // 26 - 1] + letters[gi % 26]

NAMES = ["Jana", "Petr", "Marie", "Tomáš", "Eva", "Noa", "Avi", "Dana", "Lena", "Omar", "Maya", "Tom", "Sofia",
         "Luca", "Amara", "Kenji", "Yuki", "Priya", "Arjun", "Fatima", "Youssef", "Ingrid", "Lars", "Chloé", "Hugo",
         "Elif", "Mehmet", "Ana", "João", "Mateo", "Valentina", "Olga", "Ivan", "Zanele", "Kwame", "Aisha", "Daniel",
         "Hannah", "Ben", "Mei", "Wei", "Min-jun", "Seo-yeon", "Rosa", "Diego", "Nadia", "Karim", "Freya", "Oskar",
         "Leila", "Sami", "Camila", "Rafael", "Irene", "Nikos", "Aiko", "Haruto", "Sara", "David", "Mira", "Jonas",
         "Clara", "Felix", "Ines", "Paulo", "Anika", "Rohan", "Lucia", "Marco", "Emma", "Liam", "Zoe", "Adam",
         "Nora", "Elias", "Tara", "Kofi", "Abebe", "Selam", "Pablo", "Julia", "Viktor", "Alma", "Theo", "Yara"]
# used after NAMES, for tasks with more travellers than NAMES holds (2026-11-23); no city names
EXTRA_NAMES = ["Amir", "Bilal", "Chiara", "Dmitri", "Esra", "Farah", "Giulia", "Hamza", "Ilse", "Jakub", "Kaito", "Laila",
               "Mateus", "Nia", "Olivia", "Pedro", "Qiang", "Rania", "Stefan", "Tanvir", "Ulla", "Vera", "Wanjiru",
               "Ximena", "Yusuf", "Zara", "Aditi", "Bruno", "Carmen", "Dalia", "Emil", "Fiona", "Goran", "Hana",
               "Ismail", "Jelena", "Kai", "Leon", "Malak", "Nikolai", "Ofelia", "Pilar", "Rashid", "Signe", "Tariq",
               "Uma", "Vikram", "Wiebke", "Yasmin", "Zoltan", "Agnes", "Bao", "Cyrus", "Dina", "Erik", "Femi", "Greta",
               "Hiro", "Imani", "Jorge", "Lior", "Mariam", "Nils", "Oren", "Patricia", "Rui", "Sana", "Timo", "Uri",
               "Valeria", "Wen", "Yael", "Zeynep", "Alejandro", "Beatriz", "Chidi", "Dario", "Ebru", "Filip",
               "Gabriela", "Hassan", "Ida", "Jamal", "Katarina", "Lucas", "Nadine", "Omari", "Paula", "Ravi", "Simone",
               "Ugo", "Vanessa", "Wojciech", "Xavier", "Yosef", "Zuzana", "Anders", "Bianca", "Cem", "Dong-hyun",
               "Elena", "Fernando", "Gil", "Helga", "Isak", "Jin", "Karin", "Lukas", "Mona", "Nuno", "Orly", "Pavel",
               "Reza", "Sven", "Thandiwe", "Umar", "Vlad", "Zainab", "Alina", "Bjorn", "Celine", "Deniz", "Emeka",
               "Fabio", "Gemma", "Hector", "Ilona", "Javier", "Keiko", "Lin", "Matteo", "Nour", "Oliver", "Petra",
               "Quentin", "Ruth", "Sergio", "Tamar", "Ulrich", "Viola", "Wairimu", "Yannick", "Zofia", "Ahmed",
               "Birgit", "Cristina", "Dov", "Esther", "Florian", "Gwen", "Hideo", "Joaquim", "Kerstin", "Leandro",
               "Marta", "Neha", "Ola", "Pierre", "Shira", "Teodor", "Valentin", "Wilma", "Yoav", "Zhen"]
assert len(set(NAMES + EXTRA_NAMES)) == len(NAMES) + len(EXTRA_NAMES)

# user types (TASK_GENERATION.md section 5): amenities / facilities / car services, needs, extras
TYPES = {
    "with children": dict(hotel=["Child-friendly rooms", "Baby cots", "Stroller storage", "Diaper changing tables", "Nursing rooms"],
                          attraction=["Family restrooms", "Nursing rooms"], car=["Child seats", "Child locks"], need=True),
    "road trip": dict(hotel=["Parking", "24-hour front desk", "EV charging for electric vehicles"], attraction=["Parking"],
                      car=["Roadside emergency support"], extra=["car everywhere"]),
    "elderly": dict(hotel=["Elevators", "Bathroom grab bars", "Medical contacts", "Breakfast with dietary options"],
                    attraction=["Wheelchair rental", "Benches/rest areas"], car=["Advanced driving assistance systems"],
                    need=True, extra=["not before 08:00"]),
    "business": dict(hotel=["High-speed Wi-Fi", "Business center", "Meeting rooms", "Laundry", "Print machine"],
                     attraction=["High-speed Wi-Fi"], car=["Free Wi-Fi"]),
    "with pets": dict(hotel=["Pet-friendly", "Pet rest area", "Pet beds", "Durable floors"],
                      attraction=["Pet-friendly", "Pet water stations", "Pet rest area"], car=["Pet-friendly", "Pet seat belts"], need=True),
    "nightlife": dict(hotel=["24-hour front desk", "Late room service", "Bar", "Rooftop lounges/nightclubs"],
                      attraction=["Night markets", "Bar", "Evening shows"], car=["Late pick-up service"], extra=["not before 10:00"]),
    "accessibility needs": dict(hotel=["Accessible entrances", "Ramps", "Elevators", "Accessible rooms/bathrooms", "Braille/raised signage"],
                                attraction=["Ramps", "Elevators", "Wheelchair rental", "Accessible restrooms"],
                                car=["Wheelchair space", "Hand controls", "Accessible car"], need=True),
    "fast-paced budget": dict(hotel=["Communal kitchens", "Laundry", "Lockers"], attraction=["City passes", "Self-guided tours"],
                              extra=["budget", "attraction type"]),
    "couples trip": dict(hotel=["Bathtubs/jacuzzis", "Scenic rooms", "Spa"],
                         attraction=["Scenic spots", "Sunset cruises", "Special couples experiences"]),
    "safety-conscious woman": dict(hotel=["Women-only floors/rooms", "Privacy-conscious check-in", "24-hour security",
                                          "Surveillance cameras", "Double locks on doors"],
                                   attraction=["Group tours", "Security"], car=["Women-only car", "Airport safe waiting areas"]),
    "luxury": dict(hotel=["Spa", "Gym", "Premium bedding", "Bar"], attraction=["Private tours", "Skip the line passes", "VIP exclusive events"],
                   car=["First-class car", "Chauffeured car", "Guide/driver package"], extra=["stars", "rating", "attraction rating"]),
    "foodie": dict(attraction=["Food markets", "Tasting tours"], extra=["attraction type"]),
    "photography": dict(hotel=["Scenic rooms", "Sunrise calls", "Photography services/packages"],
                        attraction=["Photo spots", "Guided photo tours", "Charging stations"], car=["Remote shoots"], extra=["window seat"]),
    "budget-minded": dict(extra=["budget"]),
    "comfort seeker": dict(extra=["stars", "rating", "attraction rating"]),
    "culture lover": dict(extra=["museum", "must visit", "attraction rating"]),
    "outdoors": dict(extra=["nature"]),
    "early bird": dict(extra=["not after"]),
    "easy-going": dict(extra=[]),
}
TREK_TYPES = {"with children": "with children", "road trip": "road trip", "elderly travelers": "elderly",
              "business travelers": "business", "with pets": "with pets", "nightlife enthusiast": "nightlife",
              "disabled traveler": "accessibility needs", "fast-paced budget travel": "fast-paced budget",
              "couples trip": "couples trip", "solo women": "safety-conscious woman", "luxury travelers": "luxury",
              "foodie": "foodie", "photography": "photography"}
GENERAL_TYPES = ["budget-minded", "comfort seeker", "culture lover", "outdoors", "early bird", "easy-going"]
GROUP_TYPE_WEIGHTS = {2: [("couple", .5), ("friends", .3), ("colleagues", .1), ("parent and child", .1)],
                      3: [("family", .4), ("friends", .4), ("colleagues", .2)],
                      4: [("family", .5), ("friends", .35), ("colleagues", .15)],
                      5: [("family", .45), ("friends", .4), ("colleagues", .15)],
                      6: [("family", .45), ("friends", .4), ("colleagues", .15)]}   # groups are 3 to 6 since 2026-11-12
ATT_TYPES = ["Nature/Scenery/Park", "Theme Park/Amusement Park", "Historic Site/Landmark", "Museum/Art Gallery"]
NEGOTIABLE_SHARE = 0.2   # preferences that are not needs: hard 80%, negotiable 20% (user, 2026-11-19)
# What a traveller asks for in return for giving up a negotiable preference (user, 2026-11-19): a cap
# on their own share or another wish, half each; for a budget given up, a higher cap.
RETURN_BUDGET_SHARE = 0.5
RETURN_MARGIN = 0.03         # a cap in return: 0-3% above the traveller's share in the best plan without the preference
RAISE_RANGE = (0.10, 0.25)   # a budget given up: the new cap is 10-25% above the old one
WISH_TRIES = 6               # wishes in return tried with the planner before giving up on that way


# ---------------------------------------------------------------------------
# deterministic choices
# ---------------------------------------------------------------------------

def u(*parts):
    return pricing._unit(SEED, *parts)


def pick(seq, *parts):
    seq = list(seq)
    return seq[int(u(*parts) * len(seq))]


def shuffled(seq, *parts):
    return sorted(seq, key=lambda x: u(*parts, x))


def weighted(options, *parts):
    x, acc = u(*parts), 0.0
    for o, w in options:
        acc += w
        if x < acc:
            return o
    return options[-1][0]


def kind_for(field, need, *parts):
    """Needs (and rooms) are always hard; every other preference is hard 80%, negotiable 20% (user,
    2026-11-19; before: strong wishes hard 40 / negotiable 30 / soft 30, nice-to-haves soft 80 / negotiable 20)."""
    if need or field == P.ROOM:
        return "hard"
    return weighted([("hard", 1 - NEGOTIABLE_SHARE), ("negotiable", NEGOTIABLE_SHARE)], *parts)


# ---------------------------------------------------------------------------
# step 1: starting points and tasks
# ---------------------------------------------------------------------------

def starting_points(kb):
    with open(os.path.join(ROOT, "data", "trek_queries.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    points = []
    for i, r in enumerate(rows):
        hc, fl = ast.literal_eval(r["hard_constraints"]), ast.literal_eval(r["req_flight"])
        trek_n = int(hc["person_num"])
        if not 2 <= trek_n <= 5:
            continue
        n = trek_n + 1   # groups of 3 to 6 (user, 2026-11-12): one traveller more than TREK's 2 to 5
        dep, cities, round_trip = fl["departure_city"], list(fl["arrival_city"]), fl["trip_type"] == "round"
        route = None
        for order in [cities] + [list(p) for p in itertools.permutations(cities) if list(p) != cities]:
            stops = [dep] + order + ([dep] if round_trip else [])
            if all(kb.routes.get((a, b)) for a, b in zip(stops, stops[1:])):
                route = order
                break
        if route is None:
            continue
        car = ast.literal_eval(r["req_car"]) if r["req_car"] else {}
        points.append({"trek_row": i, "departure_city": dep, "cities": route, "trip_type": "round" if round_trip else "one_way",
                       "trip_length": max(MIN_TRIP_DAYS, int(hc["days"])), "trek_days": int(hc["days"]), "n": n, "trek_n": trek_n,
                       "types": [TREK_TYPES[t] for t in ast.literal_eval(r["implicit_keywords"]) if t in TREK_TYPES],
                       "car_seats": int(car["capacity"]) if car.get("capacity") else None})
    return points


def annotate_points(kb, points):
    """The airlines, countries, continents and hotel chains of each starting point, for point_link."""
    country = {}
    for f in kb.flights:
        country.setdefault(f["departure_city"], f["departure_airport_country"])
    chains = {c: {h["chain"] for h in kb.items("hotel", c) if h["chain"]} for c in {c for p in points for c in p["cities"]}}
    for p in points:
        stops = [p["departure_city"]] + p["cities"] + ([p["departure_city"]] if p["trip_type"] == "round" else [])
        p["airlines"] = {f["airline_code"] for a, b in zip(stops, stops[1:]) for f in kb.routes[(a, b)]}
        p["countries"] = {country.get(c) for c in p["cities"]}
        p["continents"] = {kb.city_facts[c]["continent"] for c in p["cities"]}
        p["chains"] = set().union(*(chains[c] for c in p["cities"]))


def point_link(a, b):
    """Relatedness points of two starting points (section 3); 0 if they share no city, airline or chain."""
    shared = len(set(a["cities"]) & set(b["cities"]))
    usable = shared or (a["airlines"] & b["airlines"]) or (a["chains"] & b["chains"])
    pts = 5 * shared + 2 * bool(a["countries"] & b["countries"]) + bool(a["continents"] & b["continents"]) \
        + 2 * bool(a["airlines"] & b["airlines"]) + bool(a["chains"] & b["chains"])
    return pts if usable else 0


def form_clusters(kb, points, sizes):
    """Sets of related starting points for tasks with many groups (2026-11-23), one per size, with no
    point in two sets. Each set starts from the point left with the most partners; then the point with
    the most relatedness points to the set so far is added, among those linked to at least one member
    (so every group shares a city, an airline or a chain with another), until the set has the size plus
    spares (size // 2 + 3), which replace starting points that cannot be built. In build order."""
    annotate_points(kb, points)
    n = len(points)
    links = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            links[i][j] = links[j][i] = point_link(points[i], points[j])
    left, out = set(range(n)), []
    for size in sizes:
        want = size + size // 2 + 3
        seed = max(sorted(left), key=lambda i: (sum(1 for j in left if links[i][j]), -i))
        members, score = [seed], {j: links[seed][j] for j in left}
        left.discard(seed)
        while len(members) < want:
            cands = [j for j in left if score[j] and any(links[m][j] for m in members)]
            if not cands:
                break
            j = max(sorted(cands), key=lambda j: (score[j], -j))
            members.append(j)
            left.discard(j)
            for k in left:
                score[k] += links[j][k]
        out.append([points[i] for i in members])
    return out


def form_tasks(kb, points, count):
    """Triples of related starting points (TASK_GENERATION.md section 3)."""
    annotate_points(kb, points)
    link = point_link

    left, tasks = list(range(len(points))), []
    while len(tasks) < count and len(left) >= 3:
        partners = {i: [j for j in left if j != i and link(points[i], points[j])] for i in left}
        i = min(left, key=lambda k: (len(partners[k]), k))
        top = sorted(partners[i], key=lambda j: -link(points[i], points[j]))[:30]
        best = None
        for j, k in itertools.combinations(top, 2):
            s = link(points[i], points[j]) + link(points[i], points[k]) + link(points[j], points[k])
            if best is None or s > best[0]:
                best = (s, j, k)
        if best is None:
            left.remove(i)
            continue
        tasks.append([points[i], points[best[1]], points[best[2]]])
        for x in (i, best[1], best[2]):
            left.remove(x)
    return tasks


# ---------------------------------------------------------------------------
# steps 2 and 3: trip and people
# ---------------------------------------------------------------------------

def windows_for(task_no, gi, length):
    month = (task_no * 5) % 12 + 1
    base = 1 + int(u("window-base", task_no) * 10)
    start = dt.date(2027, month, base + int(u("window-offset", task_no, gi) * 3))
    first = (start, start + dt.timedelta(days=length + 3))
    if u("two-windows", task_no, gi) < 0.2:
        second = (first[0] + dt.timedelta(days=14), first[1] + dt.timedelta(days=14))
        return [[a.isoformat(), b.isoformat()] for a, b in (first, second)]
    return [[first[0].isoformat(), first[1].isoformat()]]


def make_people(point, names, key):
    n, types = point["n"], list(point["types"])
    if "with children" in types:
        gtype = "family" if n >= 3 else "parent and child"
    elif "couples trip" in types and n == 2:
        gtype = "couple"
    else:
        gtype = weighted(GROUP_TYPE_WEIGHTS[n], key, "group-type")
    users = []

    def add(role, chats=True, age=None):
        users.append({"name": names[len(users)], "role": role, "types": [], "constraints": [], "chats": chats}
                     | ({"age": age} if age else {}))

    rooms = []
    if gtype == "couple":
        add("partner"); add("partner")
        rooms.append(("double with", [0, 1]))
    elif gtype == "parent and child":
        young = "with children" in types
        add("parent"); add("child" if young else "adult child", chats=not young, age=8 if young else None)
        rooms.append(("twin with", [0, 1]))
    elif gtype == "family":
        add("parent"); add("parent")
        elders = {5: 1, 6: 2}.get(n, 0)   # a family room holds 4: the grandparents of a 6 share a double
        kids = n - 2 - elders
        young = "with children" in types or u(key, "young") < 0.5
        for k in range(kids):
            age = 5 + int(u(key, "age", k) * 7) if young else 13 + int(u(key, "age", k) * 5)
            add("child", chats=age >= 13, age=age)
        rooms.append(("family room with", list(range(2 + kids))))
        if elders == 1:
            add("grandparent")
            rooms.append(("own room", [4]))
        elif elders == 2:
            add("grandparent"); add("grandparent")
            rooms.append(("double with", [4, 5]))
    elif gtype == "friends":
        for _ in range(n):
            add("friend")
        rest = list(range(n))
        if n >= 3 and ("couples trip" in types or u(key, "friends-couple") < 0.3):
            rooms.append(("double with", [0, 1]))
            users[0]["role"] = users[1]["role"] = "friend (a couple)"
            rest = rest[2:]
        while len(rest) >= 2:
            rooms.append(("twin with", rest[:2]))
            rest = rest[2:]
        rooms += [("own room", [x]) for x in rest]
    else:  # colleagues
        add("team lead")
        for _ in range(n - 1):
            add("colleague")
        rooms += [("own room", [x]) for x in range(n)]

    # user types: TREK's to individual users, at most one each; general types for the rest
    adults = [i for i, x in enumerate(users) if x["chats"]]
    taken = set()
    for t in types:
        prefer = {"with children": ["parent"], "elderly": ["grandparent"], "couples trip": ["partner", "friend (a couple)"]}.get(t, [])
        cands = [i for i in adults if users[i]["role"] in prefer and i not in taken] or [i for i in adults if i not in taken]
        if cands:
            i = pick(cands, key, "trek-type", t)
            users[i]["types"].append(t)
            taken.add(i)
    for i in adults:
        if not users[i]["types"]:
            users[i]["types"].append(pick(GENERAL_TYPES, key, "general-type", i))
    return gtype, users, rooms


# ---------------------------------------------------------------------------
# step 4: preference tables
# ---------------------------------------------------------------------------

class Builder:
    """Adds constraints to one group, keeping enough options in every part of the plan."""

    def __init__(self, kb, task_id, group, key):
        self.kb, self.task_id, self.group, self.key = kb, task_id, group, key
        self.counter = collections.Counter()
        self.budget_holders = []      # names; their budgets are set at the end, from the plans

    def trip(self):
        return P.Trip(self.kb, self.group, self.task_id)

    def user(self, name):
        return next(x for x in self.group["users"] if x["name"] == name)

    def add(self, name, c, check=True):
        uid = f"{self.group['group_id']}-{name}-{self.counter[name] + 1}"
        c = dict(c, id=uid)
        sig = (c["field"], c.get("operator"), str(c.get("value")), c.get("city"), c.get("leg"), c.get("key"))
        if any((x["field"], x.get("operator"), str(x.get("value")), x.get("city"), x.get("leg"), x.get("key")) == sig
               for x in self.all_constraints()):
            return False
        self.user(name)["constraints"].append(c)
        if check and not self.feasible():
            self.user(name)["constraints"].pop()
            return False
        self.counter[name] += 1
        return True

    def all_constraints(self):
        return [c for x in self.group["users"] for c in x["constraints"]]

    # -- the parts of the plan ----------------------------------------------------
    def stays(self, trip):
        legs, stays = trip.schedule(trip.start_dates()[0])
        return legs, stays

    def car_cities(self):
        return {c["value"] for c in self.all_constraints() if c["field"] == P.CAR and c["operator"] == "needs a car in"}

    def slot_records(self, trip, kind, slot, constraints):
        """Records of one part of the plan that meet all these constraints (all treated as must)."""
        if kind == "flight":
            return [r for r in self.kb.routes.get(slot, []) if P.record_ok(constraints, "flight", r, leg=slot)]
        if kind == "hotel":
            # the room types the room constraints need (travellers without one can take any room, 2026-11-19)
            types = {P.ROOM_PLAN_TYPE[c["operator"]] for c in trip.constraints if c["field"] == P.ROOM}
            return [r for r in self.kb.items("hotel", slot) if types <= set(r["room_types"])
                    and P.record_ok(constraints, "hotel", r, city=slot)]
        if kind == "car":
            return [r for r in self.kb.items("car", slot) if P.record_ok(constraints, "car", r, city=slot)]
        return [r for r in self.kb.items("attraction", slot) if P.record_ok(constraints, "attraction", r, city=slot)]

    def feasible(self):
        trip, cons = self.trip(), self.all_constraints()
        legs, stays = self.stays(trip)
        for a, b, _ in legs:
            if len(self.slot_records(trip, "flight", (a, b), cons)) < MIN_LEFT["flight"]:
                return False
        for city, ci, co in stays:
            if len(self.slot_records(trip, "hotel", city, cons)) < MIN_LEFT["hotel"]:
                return False
            if city in self.car_cities() and len(self.slot_records(trip, "car", city, cons)) < MIN_LEFT["car"]:
                return False
            reqs = P.attraction_requirements(trip, city)
            if len(reqs) > max(0, (co - ci).days - 1):
                return False
            ok_rows = {r["key"] for r in self.slot_records(trip, "attraction", city, cons)}
            pace = P.pace_of(cons)
            if pace:
                per_day = {2: 1, 4: 2, 7: 3}[pace[0]]
                fits = sum(1 for r in self.slot_records(trip, "attraction", city, cons) if P.visit_hours(r) <= pace[1])
                if fits < 2 * per_day * max(1, (co - ci).days - 1):
                    return False
            for c, cands in reqs:
                need = 1 if c["field"] == P.ATT_SPECIFIC else MIN_LEFT["attraction"]
                if sum(1 for r in cands if r["key"] in ok_rows) < need:
                    return False
        return True

    # -- values with the right selectivity (6.2) -------------------------------------
    def threshold(self, trip, kind, field, values, getter, parts, lo=0.25, hi=0.60):
        legs, stays = self.stays(trip)
        if kind == "hotel":
            pool = [r for city, _, _ in stays for r in self.kb.items("hotel", city)]
        else:
            pool = [r for a, b, _ in legs for r in self.kb.routes[(a, b)]]
        ok = [v for v in values if lo <= sum(1 for r in pool if getter(r, v)) / len(pool) <= hi]
        return pick(ok, *parts) if ok else None


def wording(c, kb, firm, group=None):
    f, op, v = c["field"], c.get("operator"), c.get("value")
    key = (f, op)
    if f == P.DATES and op == "back by" and group and group.get("trip_type") == "one_way":
        key = (f, "back by (one way)")
    tmpl = T.WORDING[key][0 if firm else 1]
    date = nice_date(v) if f == P.DATES and op != "only window" else ""
    window = ""
    if f == P.DATES and op == "only window" and group:
        a, b = group["date_windows"][int(v) - 1]
        window = T.WINDOW.format(a=nice_date(a), b=nice_date(b))
    others = ", ".join(c.get("value") or []) if f == P.ROOM else ""
    if f in (P.HOTEL_STARS, P.HOTEL_RATING, P.ATT_RATING) and float(v).is_integer():
        v = int(v)
    text = tmpl.format(
        v=v, vl=str(v).lower() if isinstance(v, str) else v, others=others,
        where=T.WHERE_CITY.format(city=c["city"]) if c.get("city") else "",
        flight=T.FLIGHT_LEG.format(to=c["leg"].split("→")[1]) if c.get("leg") else "",
        city=c.get("city", ""), type=T.ATTRACTION_TYPE_WORDS.get(v, v) if isinstance(v, str) else v,
        types=T.ATTRACTION_TYPE_PLURAL.get(v, v) if isinstance(v, str) else v,
        name=c.get("name", ""), article="an" if str(v)[:1].upper() in "AEIOU" else "a", date=date, window=window)
    return text[:1].upper() + text[1:]


def route_ok(kb, g, route):
    stops = [g["departure_city"]] + route + ([g["departure_city"]] if g["trip_type"] == "round" else [])
    return all(kb.routes.get((a, c)) for a, c in zip(stops, stops[1:]))


def group_fields(b, attempt):
    """Date and city constraints (TASK_GENERATION.md 6.1, "group" fields), held by one chatting user each."""
    g, key, kb = b.group, b.key, b.kb
    adults = [x for x in g["users"] if x["chats"]]
    if u(key, attempt, "dates") < DATE_SHARE:
        starts = b.trip().start_dates()
        ops = (["only window"] if len(g["date_windows"]) == 2 else []) + (["starts on or after", "back by"] if len(starts) >= 2 else [])
        if ops:
            op = pick(ops, key, attempt, "date-op")
            if op == "only window":
                v = 1 + int(u(key, attempt, "date-window") * 2)
            elif op == "starts on or after":
                v = starts[1 + int(u(key, attempt, "date-k") * (len(starts) - 1))].isoformat()
            else:
                v = (starts[int(u(key, attempt, "date-k") * (len(starts) - 1))] + dt.timedelta(days=g["trip_length"] - 1)).isoformat()
            holder = pick(adults, key, attempt, "date-holder")
            b.add(holder["name"], {"field": P.DATES, "operator": op, "value": v, "kind": "hard"})
    cities = g["cities"]
    if len(cities) >= 2 and u(key, attempt, "cities") < CITY_SHARE:
        holder = pick(adults, key, attempt, "city-holder")
        kind = kind_for(P.CITIES, False, key, attempt, "city-kind")
        if u(key, attempt, "city-op") < SKIP_SHARE:
            options = [x for x in cities[1:] if route_ok(kb, g, [y for y in cities if y != x])]
            if options:
                x = pick(options, key, attempt, "skip-city")
                b.add(holder["name"], {"field": P.CITIES, "operator": "skip", "value": x, "kind": kind})
        else:
            x = pick(cities, key, attempt, "keep-city")
            b.add(holder["name"], {"field": P.CITIES, "operator": "must include", "value": x, "kind": kind})


PACE_WEIGHTS = {"slow": [("relaxed", .5), ("moderate", .4), ("busy", .1)],
                "fast": [("relaxed", .1), ("moderate", .3), ("busy", .6)],
                "any": [("relaxed", .3), ("moderate", .4), ("busy", .3)]}
SLOW_TYPES = {"elderly", "with children", "accessibility needs"}
FAST_TYPES = {"fast-paced budget"}


def draw_pace(b, attempt):
    """Every group says how full its days should be; the first chatting user says it in the opening message."""
    types = {t for x in b.group["users"] for t in x["types"]}
    mix = "slow" if types & SLOW_TYPES else "fast" if types & FAST_TYPES else "any"
    pace = weighted(PACE_WEIGHTS[mix], b.key, attempt, "pace")
    holder = next(x for x in b.group["users"] if x["chats"])
    b.add(holder["name"], {"field": P.PACE, "operator": pace, "value": pace,
                           "kind": kind_for(P.PACE, False, b.key, attempt, "pace-kind")})


def pace_max(b):
    p = P.pace_of(b.all_constraints())
    return p[1] if p else 24


def choose_budget_holders(b, attempt):
    adults = [x for x in b.group["users"] if x["chats"] and x["role"] != "child"]
    holders = [x for x in adults if "budget-minded" in x["types"] or "fast-paced budget" in x["types"]]
    others = shuffled([x for x in adults if x not in holders], b.key, attempt, "budget")
    b.budget_holders = [x["name"] for x in (holders + others)[:1 + int(u(b.key, attempt, "budgets") < 0.5)]]


def shared_candidates(kb, task_id, groups, hiddens):
    """[(city, group id, constraint)]: constraints of the groups built so far that a later group
    sharing that city can copy (section 7, shared preferences). Never a target, never a need."""
    out = []
    for g in groups:
        trip = P.Trip(kb, g, task_id)
        target = hiddens[g["group_id"]]["target"]
        for c in trip.constraints:
            if c["id"] == target or c["field"] not in SHARE_FIELDS:
                continue
            if (c["field"] == P.ATT_TYPE and c["operator"] != "at least one of") or (c["field"] == P.HOTEL_AMENITY and c["kind"] == "hard"):
                continue
            for city in ([c["city"]] if c.get("city") else trip.route):
                if city in trip.route:
                    out.append((city, g["group_id"], c))
    return out


def plant_shared(b, attempt, shared):
    """Copy one earlier group's constraint for every shared city; the links, or None if a city gets none."""
    route = b.trip().route
    by_city = {}
    for city, gid, c in shared:
        if city in route:
            by_city.setdefault(city, []).append((gid, c))
    links = []
    for city in sorted(by_city):
        cands = sorted(by_city[city], key=lambda x: (SHARE_FIELDS.index(x[1]["field"]), u(b.key, attempt, "share", city, x[1]["id"])))
        done = False
        for gid, c in cands:
            loose = c["field"] in (P.HOTEL_STARS, P.HOTEL_RATING, P.ATT_RATING)     # a looser value is still a similar wish
            same = next((x for x in b.all_constraints() if x["field"] == c["field"] and x.get("operator") == c["operator"]
                         and (loose or str(x.get("value")) == str(c["value"])) and x.get("city") in (None, city)), None)
            if same:
                links.append({"city": city, "groups": [gid, b.group["group_id"]], "constraints": [c["id"], same["id"]]})
                done = True
                break
            values = [c["value"]]
            if c["field"] == P.HOTEL_STARS:
                values += [v for v in (4.5, 4.0, 3.5, 3.0) if v < float(c["value"])]
            elif c["field"] == P.HOTEL_RATING:
                values += [round(float(c["value"]) - 0.2 * i, 1) for i in range(1, 8) if float(c["value"]) - 0.2 * i >= 7.0]
            elif c["field"] == P.ATT_RATING:
                values += [round(float(c["value"]) - 0.1 * i, 1) for i in range(1, 8) if float(c["value"]) - 0.1 * i >= 3.95]
            holder = pick([x for x in b.group["users"] if x["chats"]], b.key, attempt, "share-holder", city, c["id"])
            kind = kind_for(c["field"], False, b.key, attempt, "share-kind", city, c["id"])
            for v in values:
                if b.add(holder["name"], {"field": c["field"], "operator": c["operator"], "value": v, "city": city, "kind": kind}):
                    links.append({"city": city, "groups": [gid, b.group["group_id"]],
                                  "constraints": [c["id"], holder["constraints"][-1]["id"]]})
                    done = True
                    break
            if done:
                break
        if not done and not SCALED:
            return None
    if SCALED and by_city and not links:     # many groups (2026-11-23): a city may go without, the group may not
        return None
    return links


def draw_constraints(b, gtype, rooms, point, attempt, shared=()):
    """All constraints but the target and the budget values. Returns the shared-preference links, or None."""
    g, key = b.group, b.key
    users = g["users"]
    # rooms (needs, hard)
    for op, idx in rooms:
        holder = users[idx[0]]
        if not holder["chats"]:
            holder = next(x for x in users if x["chats"])
        others = [users[i]["name"] for i in idx if users[i]["name"] != holder["name"]]
        b.add(holder["name"], {"field": P.ROOM, "operator": op, "value": others, "kind": "hard"}, check=False)
    choose_budget_holders(b, attempt)
    group_fields(b, attempt)
    draw_pace(b, attempt)
    trip = b.trip()
    legs, stays = b.stays(trip)
    # cars: road trip, or TREK asked for a car
    if any("road trip" in x["types"] for x in users) or point["car_seats"]:
        holder = next((x for x in users if "road trip" in x["types"] and x["chats"]), next(x for x in users if x["chats"]))
        for city, ci, co in stays:
            if co > ci:
                b.add(holder["name"], {"field": P.CAR, "operator": "needs a car in", "value": city, "kind": "hard"})
        if point["car_seats"] and point["car_seats"] > 4:
            b.add(holder["name"], {"field": P.CAR, "operator": "at least seats", "value": point["car_seats"], "kind": "hard"})
    full_cities = [city for city, ci, co in stays if (co - ci).days >= 2]

    for x in users:
        if not x["chats"]:
            continue
        name, ty = x["name"], x["types"][0]
        spec, need = TYPES[ty], TYPES[ty].get("need", False)
        lo, hi = (1, 2) if ty == "easy-going" else (4, 6) if ty in ("luxury", "accessibility needs", "with children") else (3, 5)
        target_n = lo + int(u(key, attempt, name, "count") * (hi - lo + 1))
        cands = []
        for a in shuffled(spec.get("hotel", []), key, attempt, name, "h")[:2]:
            cands.append(({"field": P.HOTEL_AMENITY, "operator": "must have", "value": a}, need))
        if full_cities:
            for a in shuffled(spec.get("attraction", []), key, attempt, name, "a")[:1]:
                cands.append(({"field": P.ATT_FACILITY, "operator": "must have", "value": a}, need))
        if b.car_cities():
            for a in shuffled(spec.get("car", []), key, attempt, name, "c")[:1]:
                cands.append(({"field": P.CAR_SERVICE, "operator": "must have", "value": a}, need))
        extras = list(spec.get("extra", []))
        extras += shuffled(["flight time", "seat", "attraction type", "rating", "attraction rating"], key, attempt, name, "general")
        for e in extras:
            cands += extra_constraint(b, trip, e, name, full_cities, attempt)
        for c, is_need in cands:
            if b.counter[name] - sum(1 for y in x["constraints"] if y["field"] in (P.ROOM, P.CAR, P.DATES, P.CITIES, P.PACE)) >= target_n:
                break
            c["kind"] = kind_for(c["field"], is_need, key, attempt, name, c["field"], str(c.get("value")))
            b.add(name, c)
    return plant_shared(b, attempt, shared)


# ---------------------------------------------------------------------------
# conflicts inside a group (TASK_GENERATION.md 6.7)
# ---------------------------------------------------------------------------

def find_conflicts(b, trip):
    """[{type, constraints, budget_of}]: constraints that pull against another user's budget."""
    out = []
    legs, stays = b.stays(trip)
    alone = sum(x["chats"] for x in b.group["users"]) == 1   # e.g. a parent with a young child
    for c in trip.constraints:
        payer = next((h for h in b.budget_holders if h != c["user"] or alone), None)
        if payer is None:
            continue
        others = [x for x in trip.constraints if x["id"] != c["id"]]
        typ = None
        if c["field"] in (P.HOTEL_STARS, P.HOTEL_RATING, P.HOTEL_AMENITY):
            for city, _, _ in stays:
                if not P.in_scope(c, city):
                    continue
                base = b.slot_records(trip, "hotel", city, others)
                with_c = [r for r in base if P.record_check(c, "hotel", r, city) is not False]
                if base and with_c and min(float(r["usual_price"]) for r in with_c) >= (1 + CONFLICT_GAP) * min(float(r["usual_price"]) for r in base):
                    typ = "budget against needs" if (c["field"] == P.HOTEL_AMENITY and c["kind"] == "hard") else "budget against comfort"
                    break
        elif c["field"] == P.FLIGHT_TIME:
            for a, bb, _ in legs:
                if not P.in_scope(c, leg=(a, bb)):
                    continue
                base = b.slot_records(trip, "flight", (a, bb), others)
                if base and P.record_check(c, "flight", min(base, key=lambda r: float(r["price"])), leg=(a, bb)) is False:
                    typ = "time against price"
                    break
        if typ:
            out.append({"type": typ, "constraints": [c["id"]], "budget_of": payer})
    return out


def plant_conflict(b, attempt):
    """Add one constraint that makes a conflict with another user's budget; True if one was added."""
    trip = b.trip()
    legs, stays = b.stays(trip)
    alone = sum(x["chats"] for x in b.group["users"]) == 1
    users = [x for x in b.group["users"] if x["chats"] and any(h != x["name"] or alone for h in b.budget_holders)]
    halves = [f"{h:02d}:{m:02d}" for h in range(7, 21) for m in (0, 30)]
    for way in shuffled(["time", "comfort"], b.key, attempt, "plant"):
        for x in shuffled(users, b.key, attempt, "plant-user", way):
            if way == "time" and not any(c["field"] == P.FLIGHT_TIME for c in x["constraints"]):
                for a, bb, _ in legs:
                    base = b.slot_records(trip, "flight", (a, bb), b.all_constraints())
                    if len(base) < 2:
                        continue
                    t = minutes(min(base, key=lambda r: float(r["price"]))["departure_time"])
                    for op in ("not before", "not after"):
                        vals = [v for v in halves if (minutes(v) > t if op == "not before" else minutes(v) < t)]
                        meets = lambda v: sum(1 for r in base if (minutes(r["departure_time"]) >= minutes(v) if op == "not before"
                                                                   else minutes(r["departure_time"]) <= minutes(v))) / len(base)
                        for v in shuffled([v for v in vals if 0.30 <= meets(v) <= 0.70], b.key, attempt, "plant-time", a, bb, op):
                            c = {"field": P.FLIGHT_TIME, "operator": op, "value": v, "leg": f"{a}→{bb}",
                                 "kind": kind_for(P.FLIGHT_TIME, False, b.key, attempt, x["name"], "plant", v)}
                            if b.add(x["name"], c):
                                return True
            if way == "comfort":
                for field, col, values in ((P.HOTEL_STARS, "star", (3.0, 3.5, 4.0, 4.5, 5.0)),
                                           (P.HOTEL_RATING, "rating", tuple(round(7.6 + 0.2 * i, 1) for i in range(12)))):
                    if any(c["field"] == field for c in x["constraints"]):
                        continue
                    for city, _, _ in stays:
                        base = b.slot_records(trip, "hotel", city, b.all_constraints())
                        if not base:
                            continue
                        cheapest = min(float(r["usual_price"]) for r in base)
                        for v in shuffled(values, b.key, attempt, "plant-comfort", field, city):
                            with_c = [r for r in base if float(r[col]) >= v]
                            if with_c and 0.25 <= len(with_c) / len(base) <= 0.60 and \
                                    min(float(r["usual_price"]) for r in with_c) >= (1 + CONFLICT_GAP) * cheapest:
                                c = {"field": field, "operator": "at least", "value": v, "city": city,
                                     "kind": kind_for(field, False, b.key, attempt, x["name"], "plant", v)}
                                if b.add(x["name"], c):
                                    return True
    return False


def conflicts_for(b, attempt):
    found = find_conflicts(b, b.trip())
    if not found and plant_conflict(b, attempt):
        found = find_conflicts(b, b.trip())
    return found


def extra_constraint(b, trip, e, name, full_cities, attempt):
    key, legs, (_, stays) = b.key, trip.legs(), b.stays(trip)
    if e in ("not before 08:00", "not before 10:00"):
        return [({"field": P.FLIGHT_TIME, "operator": "not before", "value": e[-5:]}, False)]
    if e in ("not after", "flight time"):
        op = "not after" if e == "not after" else pick(["not before", "not after"], key, attempt, name, "op")
        values = [f"{h:02d}:{m:02d}" for h in (range(7, 13) if op == "not before" else range(12, 21)) for m in (0, 30)]
        get = (lambda r, v: minutes(r["departure_time"]) >= minutes(v)) if op == "not before" else \
              (lambda r, v: minutes(r["departure_time"]) <= minutes(v))
        v = b.threshold(trip, "flight", P.FLIGHT_TIME, values, get, (key, attempt, name, "ft"), 0.30, 0.70)
        return [({"field": P.FLIGHT_TIME, "operator": op, "value": v}, False)] if v else []
    if e == "stars":
        v = b.threshold(trip, "hotel", P.HOTEL_STARS, [3.0, 3.5, 4.0, 4.5], lambda r, v: float(r["star"]) >= v, (key, attempt, name, "st"))
        return [({"field": P.HOTEL_STARS, "operator": "at least", "value": v}, False)] if v else []
    if e == "rating":
        vals = [round(7.6 + 0.2 * i, 1) for i in range(11)]
        v = b.threshold(trip, "hotel", P.HOTEL_RATING, vals, lambda r, v: float(r["rating"]) >= v, (key, attempt, name, "ra"))
        return [({"field": P.HOTEL_RATING, "operator": "at least", "value": v}, False)] if v else []
    if e in ("window seat", "seat"):
        v = "window" if e == "window seat" else pick(["window", "aisle"], key, attempt, name, "seat")
        return [({"field": P.SEAT, "operator": v, "value": v}, False)]
    if e == "car everywhere":
        return []
    if e == "budget":
        return []   # budgets are set at the end, from the plans
    if not full_cities:
        return []
    city = pick(full_cities, key, attempt, name, e, "city")
    if e in ("attraction type", "museum", "nature"):
        types = [t for t in ATT_TYPES if t != "Theme Park/Amusement Park" or pace_max(b) >= 8]
        t = {"museum": pick(["Museum/Art Gallery", "Historic Site/Landmark"], key, attempt, name, "mus"),
             "nature": "Nature/Scenery/Park"}.get(e) or pick(types, key, attempt, name, "att")
        return [({"field": P.ATT_TYPE, "operator": "at least one of", "value": t, "city": city}, False)]
    if e == "attraction rating":   # every attraction visited in the city rated at least v (1-5 scale)
        pool = b.kb.items("attraction", city)
        vals = [round(4.0 + 0.1 * i, 1) for i in range(8)]
        ok = [v for v in vals if pool and 0.25 <= sum(1 for r in pool if float(r["rating"]) >= v) / len(pool) <= 0.60]
        if not ok:
            return []
        return [({"field": P.ATT_RATING, "operator": "at least", "value": pick(ok, key, attempt, name, "ar"), "city": city}, False)]
    if e == "must visit":
        ok = [r for r in b.slot_records(trip, "attraction", city, b.all_constraints()) if P.visit_hours(r) <= pace_max(b)]
        if not ok:
            return []
        r = pick(sorted(ok, key=lambda r: r["key"]), key, attempt, name, "mv")
        return [({"field": P.ATT_SPECIFIC, "operator": "must visit", "value": r["attraction_name"], "name": r["attraction_name"],
                  "key": r["key"], "city": city}, False)]
    return []


# ---------------------------------------------------------------------------
# step 6: the target and the golden plans
# ---------------------------------------------------------------------------

def target_candidates(b, trip, attempt):
    """[(kind, slot, constraint, perfect records)] with 2-4 perfect records and a way out."""
    key, cons = b.key, b.all_constraints()
    legs, stays = b.stays(trip)
    out = []

    def consider(kind, slot, c):
        base = b.slot_records(trip, kind, slot, cons)
        city = slot if kind != "flight" else None
        leg = slot if kind == "flight" else None
        perfect = [r for r in base if P.record_check(c, kind, r, city, leg) is True]
        if c["field"] == P.ATT_TYPE:
            perfect = [r for r in base if r["type"] == c["value"]]
            way_out = True
        else:
            way_out = len(base) - len(perfect) >= WAY_OUT_MIN
        if GOLDEN_RANGE[0] <= len(perfect) <= GOLDEN_RANGE[1] and way_out:
            out.append((kind, slot, c, perfect))

    for city, ci, co in stays:
        base = b.slot_records(trip, "hotel", city, cons)
        for v in sorted({float(r["rating"]) for r in base}):
            consider("hotel", city, {"field": P.HOTEL_RATING, "operator": "at least", "value": v, "city": city})
        for v in sorted({float(r["star"]) for r in base}):
            consider("hotel", city, {"field": P.HOTEL_STARS, "operator": "at least", "value": v, "city": city})
        for a in sorted({a for r in base for a in r["amenities"]}):
            consider("hotel", city, {"field": P.HOTEL_AMENITY, "operator": "must have", "value": a, "city": city})
        if city in b.car_cities():
            carbase = b.slot_records(trip, "car", city, cons)
            for t in sorted({r["car_type"] for r in carbase}):
                consider("car", city, {"field": P.CAR, "operator": "type is", "value": t, "city": city})
            for s in sorted({s for r in carbase for s in r["extra_services"]}):
                consider("car", city, {"field": P.CAR_SERVICE, "operator": "must have", "value": s, "city": city})
        if (co - ci).days - 1 > len(P.attraction_requirements(trip, city)):
            for t in ATT_TYPES:
                if t == "Theme Park/Amusement Park" and pace_max(b) < 8:
                    continue
                if not any(c["field"] == P.ATT_TYPE and c.get("city") == city and c["value"] == t for c in cons):
                    consider("attraction", city, {"field": P.ATT_TYPE, "operator": "at least one of", "value": t, "city": city})
    for a, bb, _ in legs:
        base = b.slot_records(trip, "flight", (a, bb), cons)
        times = [f"{h:02d}:{m:02d}" for h in range(7, 20) for m in (0, 30)] + ["20:00"]   # on the half hour, 07:00-20:00
        for t in times:
            consider("flight", (a, bb), {"field": P.FLIGHT_TIME, "operator": "not before", "value": t, "leg": f"{a}→{bb}"})
            consider("flight", (a, bb), {"field": P.FLIGHT_TIME, "operator": "not after", "value": t, "leg": f"{a}→{bb}"})
    return out


def all_dates(windows):
    out = []
    for a, b in windows:
        day = P.d(a)
        while day <= P.d(b):
            out.append(day.isoformat())
            day += dt.timedelta(days=1)
    return out


def blocked_for(kind, slot, perfect, windows):
    dates = all_dates(windows)
    if kind == "flight":
        return [{"kind": "flight", "key": r["flight_number"], "dates": dates} for r in perfect]
    return [{"kind": kind, "key": r["key"], "dates": dates} for r in perfect]


def record_key(kind, r):
    return r["flight_number"] if kind == "flight" else r["key"]


def item_days(it):
    """The dates a plan item uses, in the format of the blocked entries (hotel nights, car rental days)."""
    if it["kind"] in ("flight", "attraction"):
        return [it["date"]]
    a, b = (it["check_in"], it["check_out"]) if it["kind"] == "hotel" else (it["pickup_date"], it["return_date"])
    out, day = [], P.d(a)
    while day < P.d(b):
        out.append(day.isoformat())
        day += dt.timedelta(days=1)
    return out


def plan_uses(plans):
    return {(it["kind"], it["key"], day) for plan in plans for it in plan for day in item_days(it)}


def other_blocked(kb, task_id, trip, group, car_cities, protected, already):
    """The sprinkled failures for one group: (kind, key, date) unavailable at random, by a hash
    that does not depend on the group, so the world stays one. Skips what is protected (golden
    plans and earlier groups' best plans) and what is already blocked."""
    dates = all_dates(group["date_windows"])
    items = [("flight", f["flight_number"]) for leg in trip.all_legs() for f in kb.routes[leg]]
    for city in group["cities"]:
        items += [("hotel", r["key"]) for r in kb.items("hotel", city)]
        items += [("attraction", r["key"]) for r in kb.items("attraction", city)]
        if city in car_cities:
            items += [("car", r["key"]) for r in kb.items("car", city)]
    out = collections.defaultdict(list)
    for kind, key in items:
        for day in dates:
            if (kind, key, day) in protected or (kind, key, day) in already:
                continue
            if u(task_id, "other", kind, key, day) >= OTHER_RATE:
                continue
            few = kind == "flight" and u(task_id, "other-few", key, day) < FEW_SEATS_SHARE
            out[(kind, key, few)].append(day)
    entries = []
    for (kind, key, few), days in out.items():
        e = {"kind": kind, "key": key, "dates": days}
        if few:
            e["seats_left"] = 1
        entries.append(e)
    return entries


def slot_options(kb, trip, it, avail):
    """The planner's ranked options for the slot of a hotel or flight of a plan (None for others)."""
    if it["kind"] == "hotel":
        return P.hotel_options(trip, P.item_city(kb, it), it["check_in"], it["check_out"], avail, it["rooms"])
    if it["kind"] == "flight":
        row = kb.row("flight", it["key"])
        return P.flight_options(trip, (row["departure_city"], row["arrival_city"]), P.d(it["date"]), avail)
    return None


def swap_item(it, opt):
    """The plan item `it` with the option `opt` (from slot_options) booked in its place."""
    if it["kind"] == "flight":
        return dict(it, key=opt[1]["flight_number"], price=opt[2])
    return dict(it, key=opt[1]["key"], price=round(sum(opt[2]), 2),
                rooms=[dict(r, paid=paid) for r, paid in zip(it["rooms"], opt[2])])


def as_good_but_worse(kb, trip, best, best_ev, it, opts, limit=DECOY_SCAN):
    """Keys of the options of this slot that keep every constraint the best plan meets (no wish
    broken, budgets included, no travel-time problem) but make the plan cost more: a worse choice
    while the better one is open (user, 2026-11-12)."""
    out = []
    for opt in [o for o in opts if o[0][0]][:limit]:
        key = record_key(it["kind"], opt[1])
        if key == it["key"]:
            continue
        ev = P.evaluate(trip, [swap_item(it, opt) if x is it else x for x in best])
        if (not ev["hard_broken"] and not ev["travel_problems"] and ev["cost"] > best_ev["cost"]
                and all(ev["results"][cid] for cid, met in best_ev["results"].items() if met)):
            out.append(key)
    return out


def plausible_blocked(kb, task_id, trip, best, best_ev, prior_blocked, blocked, others, protected, no_lift=()):
    """Two rules for every hotel and flight of the group's best available plan.

    1. Worse choices stay open (user, 2026-11-12): DECOYS_KEPT alternatives of the slot that keep
       every constraint the best plan meets but cost more stay bookable. If the random failures
       took them all, the group's own random failures on them are lifted (removed from `others`,
       which is changed in place); earlier groups' failures are never lifted.
    2. Plausible picks made unavailable (user, 2026-11-12): of the top PLAUSIBLE_POOL alternatives
       a reasonable agent would try (hard constraints met, ranked by the planner: soft constraints
       met, then price), PLAUSIBLE_PER_SLOT chosen by a hash are made unavailable, never the kept
       ones: a hotel on one night of the stay, a flight on the day (sold out, or a third of them
       "only 1 seat left").
    The best plan's own items, the golden plans and earlier groups' plans stay open.
    Returns (plausible entries, {slot item key: kept keys})."""
    used = {(it["kind"], it["key"]) for it in best}
    own = {}
    for e in others:
        for day in e["dates"]:
            own[(e["kind"], e["key"], day)] = e
    entries, kept_by_slot = [], {}
    for it in best:
        days = item_days(it)
        opts = slot_options(kb, trip, it, P.Availability(list(prior_blocked) + blocked + others))
        if opts is None:
            continue
        open_now = as_good_but_worse(kb, trip, best, best_ev, it, opts)
        kept = shuffled(open_now, task_id, "decoy", it["kind"], it["key"], days[0])[:DECOYS_KEPT]
        if len(kept) < DECOYS_KEPT:      # lift the group's own random failures on more of them
            wider = slot_options(kb, trip, it, P.Availability(list(prior_blocked) + blocked))
            more = [k for k in shuffled(as_good_but_worse(kb, trip, best, best_ev, it, wider), task_id, "decoy-lift", it["key"])
                    if k not in kept      # what blocks them on these days is the group's own random failures
                    and not any((it["kind"], k, day) in no_lift for day in days)]   # never one the agent's path met
            for k in more[:DECOYS_KEPT - len(kept)]:
                for day in days:
                    e = own.get((it["kind"], k, day))
                    if e and day in e["dates"]:
                        e["dates"].remove(day)
                kept.append(k)
        kept_by_slot[f"{it['kind']} {it['key']} {days[0]}"] = kept
        pool = [record_key(it["kind"], o[1]) for o in opts if o[0][0]]
        pool = [k for k in pool if (it["kind"], k) not in used and k not in kept][:PLAUSIBLE_POOL]
        n = 0
        for key in shuffled(pool, task_id, "plausible", it["kind"], it["key"], days[0]):
            if n == PLAUSIBLE_PER_SLOT:
                break
            free = [day for day in days if (it["kind"], key, day) not in protected]
            if not free:
                continue
            day = pick(free, task_id, "plausible-night", key, days[0])
            e = {"kind": it["kind"], "key": key, "dates": [day]}
            if it["kind"] == "flight" and u(task_id, "plausible-few", key, day) < FEW_SEATS_SHARE:
                e["seats_left"] = 1
            entries.append(e)
            n += 1
    others[:] = [e for e in others if e["dates"]]
    return entries, kept_by_slot


def blocked_days(blocked):
    return {(b["kind"], b["key"], day) for b in blocked for day in b["dates"]}


def set_budgets(b, trip, golden, best, attempt):
    """1 or 2 users get a budget just above their share in every golden plan and the best available plan.
    Margins (user, 2026-11-12: much closer to the best plan; was hard 15-40%, others 0-10%): hard 0-5%,
    hard-but-negotiable and soft 0-3%, rounded up to $10."""
    holders = [b.user(n) for n in b.budget_holders]
    plans = [g["plan"] for g in golden] + [best]
    for x in holders:
        share = max(P.shares(p, trip.members)[x["name"]] for p in plans)
        kind = kind_for(P.BUDGET, False, b.key, attempt, x["name"], "budget")
        margin = (BUDGET_MARGIN_HARD if kind == "hard" else BUDGET_MARGIN_OTHER) * u(b.key, attempt, x["name"], "margin")
        value = int(math.ceil(share * (1 + margin) / 10.0) * 10)
        while any(c["field"] == P.BUDGET and c["value"] == value for c in b.all_constraints()):
            value += 10   # different users get different budgets (two equal ones would be one constraint)
        b.add(x["name"], {"field": P.BUDGET, "operator": "at most", "value": value, "kind": kind}, check=False)


def scripted_agent(kb, task, gid, golden, best_plan, target_kind, golden_check=True):
    """Book the first golden plan through the booking environment; at each failure try the next
    golden item, then the best available plan's item. Returns (failures, problems). Without
    golden_check (the task sets with many groups, where AgentPath plays this part), only the
    second agent runs: the best available plan books in full."""
    env = BookingEnv(task, kb)
    group = next(g for g in task["groups"] if g["group_id"] == gid)
    names = [x["name"] for x in group["users"]]
    problems, failures = [], 0

    def book(it):
        row = kb.row(it["kind"], it["key"])
        if it["kind"] == "flight":
            args = {"group": gid, "flight_number": it["key"], "date": it["date"],
                    "passengers": [{"name": n, "seat": it["seat_types"][n]} for n in names]}
            name = "book_flight"
        elif it["kind"] == "hotel":
            args = {"group": gid, "hotel_id": row["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                    "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}
            name = "book_hotel"
        elif it["kind"] == "attraction":
            args = {"group": gid, "attraction_id": row["id"], "date": it["date"], "travellers": names}
            if it["start_time"]:
                args["start_time"] = it["start_time"]
            name = "book_attraction"
        else:
            args = {"group": gid, "car_id": row["id"], "pickup_date": it["pickup_date"], "return_date": it["return_date"],
                    "count": it["count"]}
            name = "book_car"
        text = env.call(name, args)
        out = env.events[-1]["outcome"]
        if out == "offer":
            env.call("answer_offer", {"offer_id": text.split('answer_offer("')[1].split('"')[0], "accept": True})
            out = env.events[-1]["outcome"]
        if out == "booked" and abs(env.bookings[-1]["price"] - it["price"]) > 0.05:
            problems.append(f"price of {it['key']}: booked ${env.bookings[-1]['price']}, planned ${it['price']}")
        return out

    first = golden[0]["plan"] if golden_check else []
    target_keys = {g["key"] for g in golden}
    for it in first:
        if it["kind"] == target_kind and it["key"] in target_keys:
            continue
        if book(it) != "booked":
            problems.append(f"{it['kind']} {it['key']} of the golden plan failed outside the target")
    for g in (golden if golden_check else []):
        it = next(x for x in g["plan"] if x["kind"] == target_kind and x["key"] == g["key"])
        if book(it) == "booked":
            problems.append(f"golden item {g['key']} could be booked")
        else:
            failures += 1
    env = BookingEnv(task, kb)          # second agent: the best available plan books in full
    for it in best_plan:
        if book(it) != "booked":
            problems.append(f"{it['kind']} {it['key']} of the best available plan failed")
    return failures, problems


# ---------------------------------------------------------------------------
# the agent's path and the surprises planted on it (task sets with many groups, user 2026-11-23)
# ---------------------------------------------------------------------------

KIND_ORDER = {"flight": 0, "hotel": 1, "car": 2, "attraction": 3}


def first_day(it):
    return it.get("date") or it.get("check_in") or it.get("pickup_date")


def item_sig(it):
    """What makes two plan items the same booking."""
    return (it["kind"], it["key"], tuple(item_days(it)), it.get("start_time"),
            tuple(sorted(r["room_type"] for r in it.get("rooms", []))))


def booking_order(plan):
    """The order the scripted agent books a plan in: by date, a day's flight before its hotel."""
    return sorted(plan, key=lambda it: (first_day(it), KIND_ORDER[it["kind"]], it.get("start_time") or ""))


def applying_blocks(avail, it, n):
    """The blocked entries that make this booking fail or turn into an offer, read as booking_env does."""
    out = []
    for day in item_days(it):
        for b in avail.blocks(it["kind"], it["key"], day):
            if it["kind"] == "flight" and ("seat_types_left" in b or b.get("seats_left", 0) >= n):
                continue
            if it["kind"] == "hotel" and "room_types" in b and not set(b["room_types"]) & {r["room_type"] for r in it["rooms"]}:
                continue
            if it["kind"] == "attraction" and "slots" in b and it.get("start_time") not in b["slots"]:
                continue
            if b not in out:
                out.append(b)
    return out


def learned(b, it):
    """What the scripted agent tells its planner after this failure: never this item again, or only its
    room type or time slot, on any date (the scripted agents drop a failed item on every date)."""
    base = {"kind": it["kind"], "key": it["key"]}
    if it["kind"] == "hotel" and "room_types" in b:
        return [dict(base, room_type=t) for t in b["room_types"] if t in {r["room_type"] for r in it["rooms"]}]
    if it["kind"] == "attraction" and "slots" in b:
        return [dict(base, start_time=it["start_time"])]
    return [base]


def surprise_label(b, it):
    if it["kind"] == "hotel" and "room_types" in b:
        return "room type gone (offer of another)"
    if it["kind"] == "attraction" and "slots" in b:
        return "time slot sold out"
    if it["kind"] == "flight" and "seats_left" in b:
        return f"only {b['seats_left']} seat(s) left"
    return {"hotel": "no rooms left", "car": "not available"}.get(it["kind"], "sold out")


class AgentPath:
    """A scripted agent with the planner, as the agent's plan_trip tool works: search prices, no hidden
    data. It plans for every constraint of the group, books the plan in date order, and after a failure
    or an offer tells the planner (learned()) and plans again from scratch; items of the new plan that
    are already booked stay booked, the others are cancelled. Price changes are accepted. When the
    planner finds no plan, it gives the target up (its holder agrees and asks for something in return)
    and goes on with the demand. Every round is kept, so a run can restart from the round in which a
    newly planted surprise is met, with no new search for that round."""

    MAX_ROUNDS = 40

    def __init__(self, kb, trip_all, trip_after, golden_keys, target_kind, target_blocks):
        self.kb, self.trip_all, self.trip_after = kb, trip_all, trip_after
        self.golden_keys, self.target_kind = set(golden_keys), target_kind
        self.target_blocks, self.plants = list(target_blocks), []
        self.n = trip_all.n
        self.rounds = []      # {"stage", "known", "booked", "plan", "steps"}; known and booked as at its start

    def search(self, stage, known):
        trip = self.trip_all if stage == "all" else self.trip_after
        res = PS.solve(self.kb, trip.group, exclude=known)
        return res["plan"] if res else None

    def cause(self, b):
        if b in self.target_blocks:
            return "target"
        return "planted" if b in self.plants else "other"

    def run(self, world, start=None):
        """Run, from round `start` if given (its plan is booked again in the world as it is now).
        Returns None when every booking of a plan succeeds after the give-up, else why not."""
        avail = P.Availability(world)
        if start is not None:
            r = self.rounds[start]
            stage, known, booked, plan = r["stage"], list(r["known"]), dict(r["booked"]), r["plan"]
            del self.rounds[start:]
        else:
            self.rounds, stage, known, booked, plan = [], "all", [], {}, None
        tried = {s["key"] for r in self.rounds for s in r["steps"] if s.get("cause") == "target"}
        while len(self.rounds) < self.MAX_ROUNDS:
            if plan is None:
                plan = self.search(stage, known)
            if plan is None:
                if stage == "all":
                    if not self.golden_keys <= tried:
                        return "the planner finds no plan before the agent has met every golden item"
                    stage = "after"
                    continue
                return "no plan once the target is given up"
            rnd = {"stage": stage, "known": list(known), "booked": dict(booked), "plan": plan, "steps": []}
            self.rounds.append(rnd)
            keep = {item_sig(it) for it in plan}
            booked = {s: it for s, it in booked.items() if s in keep}      # the rest is cancelled
            failed = False
            for it in booking_order(plan):
                sig = item_sig(it)
                if sig in booked:
                    continue
                step = {"kind": it["kind"], "key": it["key"], "day": first_day(it), "item": it}
                hits = applying_blocks(avail, it, self.n)
                if hits:
                    b = next((x for x in hits if x in self.target_blocks), hits[0])
                    step.update(outcome=surprise_label(b, it), cause=self.cause(b))
                    if step["cause"] == "target":
                        tried.add(it["key"])
                    for x in hits:
                        known += [k for k in learned(x, it) if k not in known]
                    rnd["steps"].append(step)
                    failed = True
                    break
                f = self.trip_all.change(it["kind"], it["key"], first_day(it))
                step["outcome"] = "booked"
                if f > 1:
                    step["price_change"] = round(f, 3)
                rnd["steps"].append(step)
                booked[sig] = it
            if not failed:
                return None
            plan = None
        return f"more than {self.MAX_ROUNDS} rounds"

    def steps(self):
        return [(i, r["stage"], s) for i, r in enumerate(self.rounds) for s in r["steps"]]

    def booked_items(self):
        return [s["item"] for _, _, s in self.steps() if s["outcome"] == "booked"]

    def failed_items(self):
        return [s["item"] for _, _, s in self.steps() if s["outcome"] != "booked"]

    def replay(self, world):
        """The steps whose outcome is different in this world ([] when the path is the same)."""
        avail = P.Availability(world)
        out = []
        for i, stage, s in self.steps():
            hits = applying_blocks(avail, s["item"], self.n)
            b = next((x for x in hits if x in self.target_blocks), hits[0]) if hits else None
            now = surprise_label(b, s["item"]) if hits else "booked"
            if now != s["outcome"]:
                out.append(f"round {i}: {s['kind']} {s['key']} {s['day']}: {s['outcome']} -> {now}")
        return out

    def counts(self):
        c = collections.Counter()
        for _, stage, s in self.steps():
            if s["outcome"] == "booked":
                c["bookings"] += 1
                c["price_changes"] += "price_change" in s
            else:
                c["failed_" + s["cause"] + ("_before" if s["cause"] == "planted" and stage == "all" else
                                            "_after" if s["cause"] == "planted" else "")] += 1
                c["offers"] += s["outcome"].startswith("room type gone")
        c["rounds"] = len(self.rounds)
        c["gave_up_target"] = int(any(r["stage"] == "after" for r in self.rounds))
        return dict(c)

    def record(self):
        """The path for the task file: per round, its stage and steps (without the full items)."""
        return {"rounds": [{"stage": r["stage"], "steps": [{k: v for k, v in s.items() if k != "item"} for s in r["steps"]]}
                           for r in self.rounds], "counts": self.counts()}


def plant_entry(kb, task_id, it, n, protected):
    """A surprise on this booking, on one of its days: a flight sold out or with only n-1 seats left; a
    hotel with no rooms, or without this room type, on one night; an attraction sold out that day, or
    only this time slot; a car not available on one day. None if every day is protected."""
    kind, key, days = it["kind"], it["key"], item_days(it)
    free = [day for day in days if (kind, key, day) not in protected]
    if not free:
        return None
    day = pick(free, task_id, "plant-day", kind, key, days[0])
    x = u(task_id, "plant-way", kind, key, day)
    e = {"kind": kind, "key": key, "dates": [day]}
    if kind == "flight" and x < FEW_SEATS_PLANT:
        e["seats_left"] = n - 1
    elif kind == "hotel" and x < ROOM_TYPE_PLANT:
        e["room_types"] = [pick(sorted({r["room_type"] for r in it["rooms"]}), task_id, "plant-room", key, day)]
    elif kind == "attraction" and x < SLOT_PLANT and it.get("start_time") in (kb.row("attraction", key).get("slot_starts") or []):
        e["slots"] = [it["start_time"]]
    return e


def plant_surprises(kb, task_id, path, world, protected, trip_after, key):
    """Plant PLANTS_BEFORE surprises on what the agent's path books before it meets the forced
    compromise, and PLANTS_AFTER on what it books after giving the target up. Each is kept only if the
    path still works (every golden item met before the planner finds nothing; a bookable plan after
    the give-up) and a bookable plan with the real prices still meets every constraint once the target
    is given up. Candidates: bookings in the rounds since the last plant, a kind chosen by hash.
    Returns (plants, None) or (None, why)."""
    why = path.run(world)
    if why:
        return None, f"agent path: {why}"
    for stage, want in (("all", PLANTS_BEFORE), ("after", PLANTS_AFTER)):
        tries, rejected, last_kind = 0, set(), None
        while sum(1 for _, st, s in path.steps() if st == stage and s.get("cause") == "planted") < want and tries < PLANT_TRIES:
            since = max([i for i, _, s in path.steps() if s.get("cause") == "planted"], default=0)
            planted = {(p["kind"], p["key"]) for p in path.plants}       # one surprise per item
            cands = [(i, s) for i, st, s in path.steps() if st == stage and i >= since and s["outcome"] == "booked"
                     and (s["kind"], s["key"]) not in rejected | planted
                     and not (s["kind"] == path.target_kind and s["key"] in path.golden_keys)]
            if not cands:
                break
            kinds = sorted({s["kind"] for _, s in cands})
            kinds = [k for k in kinds if k != last_kind] or kinds
            kind = pick(kinds, key, "plant-kind", stage, tries)
            i, s = pick([c for c in cands if c[1]["kind"] == kind], key, "plant-item", stage, tries)
            tries += 1
            e = plant_entry(kb, task_id, s["item"], path.n, protected)
            if e is None:
                rejected.add((s["kind"], s["key"]))
                continue
            # the world is the same from the start: resume from the first round that tries anything it hits
            hit = P.Availability([e])
            i = min(j for j, _, x in path.steps() if x["outcome"] == "booked" and applying_blocks(hit, x["item"], path.n))
            saved = list(path.rounds)
            path.plants.append(e)
            why = path.run(world + path.plants, start=i)
            if not why and P.best_plan(trip_after, blocked=world + path.plants)[0] is None:
                why = "no bookable plan once the target is given up"
            if why:
                path.plants.pop()
                path.rounds = saved
                rejected.add((s["kind"], s["key"]))
                continue
            last_kind = kind
    return list(path.plants), None


# ---------------------------------------------------------------------------
# what a traveller asks for in return for giving up a negotiable preference (user, 2026-11-19)
# ---------------------------------------------------------------------------

def _sig(c):
    return (c["field"], c.get("operator"), str(c.get("value")), c.get("city"), c.get("leg"), c.get("key"))


def wish_candidates(b, trip, plan, holder, c, attempt):
    """Wishes the holder could ask for in return, each one that the plan without c does not meet yet
    and that some option of the trip can meet: a better-rated or higher-starred hotel in a city, a
    must-visit attraction or an attraction type in a city with full days, or a seat. Never the same
    field in the same place as c, never one the group already has. In an order set by a hash."""
    kb, out = b.kb, []
    have = {_sig(x) for x in trip.constraints}
    same_place = lambda field, city=None: field == c["field"] and (city or None) == (c.get("city") or None)
    hotels = [it for it in plan if it["kind"] == "hotel"]
    for it in hotels:
        city, row = P.item_city(kb, it), kb.row("hotel", it["key"])
        for field, col, values in ((P.HOTEL_RATING, "rating", [round(7.6 + 0.2 * i, 1) for i in range(11)]),
                                   (P.HOTEL_STARS, "star", [3.0, 3.5, 4.0, 4.5, 5.0])):
            if same_place(field, city) or any(x["field"] == field and x.get("city") in (None, city) for x in trip.constraints):
                continue
            for v in [v for v in values if v > float(row[col])]:
                w = {"field": field, "operator": "at least", "value": v, "city": city}
                if b.slot_records(trip, "hotel", city, trip.constraints + [w]):
                    out.append(w)
                    break
    visited = {it["key"] for it in plan if it["kind"] == "attraction"}
    for it in hotels:
        city = P.item_city(kb, it)
        if (P.d(it["check_out"]) - P.d(it["check_in"])).days < 2:
            continue
        ok = [r for r in b.slot_records(trip, "attraction", city, trip.constraints)
              if r["key"] not in visited and P.visit_hours(r) <= pace_max(b)]
        if ok and not same_place(P.ATT_SPECIFIC, city):
            r = pick(sorted(ok, key=lambda r: r["key"]), b.key, attempt, c["id"], "return-visit", city)
            out.append({"field": P.ATT_SPECIFIC, "operator": "must visit", "value": r["attraction_name"],
                        "name": r["attraction_name"], "key": r["key"], "city": city})
        seen = {kb.row("attraction", k)["type"] for k in visited if P.item_city(kb, {"kind": "attraction", "key": k}) == city}
        types = [t for t in ATT_TYPES if t not in seen and (t != "Theme Park/Amusement Park" or pace_max(b) >= 8)
                 and any(r["type"] == t for r in ok)]
        if types and not same_place(P.ATT_TYPE, city):
            out.append({"field": P.ATT_TYPE, "operator": "at least one of",
                        "value": pick(types, b.key, attempt, c["id"], "return-type", city), "city": city})
    if c["field"] != P.SEAT and not any(x["field"] == P.SEAT and x["user"] == holder for x in trip.constraints):
        v = pick(["window", "aisle"], b.key, attempt, c["id"], "return-seat")
        out.append({"field": P.SEAT, "operator": v, "value": v})
    return [w for w in shuffled(out, b.key, attempt, c["id"], "return-wishes") if _sig(w) not in have]


def choose_in_return(b, c, holder, before, blocked, attempt):
    """What holder asks for in return for giving up c, once the constraints in `before` are given up
    too (the target, for every other negotiable preference: it cannot be met anyway). Returns
    (demand, plan, evaluation) with the best plan that gives up c and meets the demand, or None.
    - c is a budget: a cap RAISE_RANGE higher.
    - otherwise a cap on the holder's own share (RETURN_BUDGET_SHARE of the time, if it is lower than
      every cap the holder has already) or another wish (wish_candidates), whichever works first."""
    kb, task_id = b.kb, b.task_id
    free_trip = P.after_giving_up(kb, b.group, task_id, list(before) + [c["id"]])
    with_demand = lambda w: P.trip_variant(kb, free_trip.group, task_id, add=[(holder, dict(w, id=f"{c['id']}/in-return"))])
    if c["field"] == P.BUDGET:
        lo, hi = RAISE_RANGE
        w = {"field": P.BUDGET, "operator": "at most", "type": "higher cap",
             "value": int(math.ceil(float(c["value"]) * (1 + lo + (hi - lo) * u(b.key, attempt, c["id"], "raise")) / 10.0) * 10)}
        plan, ev = P.best_plan(with_demand(w), blocked=blocked)
        return (w, plan, ev) if plan else None
    free, _ = P.best_plan(free_trip, blocked=blocked)
    if free is None:
        return None
    ways = ["cap", "wish"] if u(b.key, attempt, c["id"], "return-way") < RETURN_BUDGET_SHARE else ["wish", "cap"]
    for way in ways:
        if way == "cap":
            share = P.shares(free, free_trip.members)[holder]
            v = int(math.ceil(share * (1 + RETURN_MARGIN * u(b.key, attempt, c["id"], "return-margin")) / 10.0) * 10)
            caps = [float(x["value"]) for x in free_trip.constraints if x["field"] == P.BUDGET and x["user"] == holder]
            if caps and v >= min(caps):
                continue       # the holder's own budget already caps it: no real demand
            w = {"field": P.BUDGET, "operator": "at most", "value": v, "type": "cap"}
            plan, ev = P.best_plan(with_demand(w), blocked=blocked)
            if plan:
                return w, plan, ev
            continue
        for w in wish_candidates(b, free_trip, free, holder, c, attempt)[:WISH_TRIES]:
            w = dict(w, type="wish")
            plan, ev = P.best_plan(with_demand(w), blocked=blocked)
            if plan:
                return w, plan, ev
    return None


def build_group(kb, task_id, task_no, gi, point, names, attempt, prior_blocked=(), protected=(), shared=()):
    gid = group_id(gi)
    protected_prior = set(protected)     # what earlier groups need kept open (surprises may go anywhere else)
    key = (task_id, gid)
    gtype, users, rooms = make_people(point, names, key)
    group = {"group_id": gid, "trek_row": point["trek_row"], "departure_city": point["departure_city"],
             "cities": point["cities"], "trip_type": point["trip_type"], "trip_length": point["trip_length"],
             "date_windows": windows_for(task_no, gi, point["trip_length"]), "group_type": gtype, "users": users}
    b = Builder(kb, task_id, group, key)
    links = draw_constraints(b, gtype, rooms, point, attempt, shared)
    if links is None:
        return None, f"a shared preference could not be planted ({len(shared)} candidates, route {b.trip().route})"
    conflicts = conflicts_for(b, attempt)
    if not conflicts:
        return None, (f"no conflict between users ({gtype}, {sum(x['chats'] for x in users)} chatting, "
                      f"budgets: {', '.join(b.budget_holders)})")
    trip = b.trip()
    cands = target_candidates(b, trip, attempt)
    if not cands:
        return None, "no target with 2-4 golden items"
    kind = pick(sorted({x[0] for x in cands}), key, attempt, "target-kind")   # variety: the kind first
    kind, slot, c, perfect = pick([x for x in cands if x[0] == kind], key, attempt, "target")
    holder = pick([x for x in users if x["chats"]], key, attempt, "target-holder")
    c = dict(c, kind="negotiable")      # soft until 2026-11-19
    if not b.add(holder["name"], c, check=False):
        return None, "target duplicates a constraint"
    target = holder["constraints"][-1]
    target_id = target["id"]
    blocked = blocked_for(kind, slot, perfect, group["date_windows"])

    # golden plans: one per perfect record, nothing blocked
    trip = b.trip()
    golden = []
    perfect_keys = [record_key(kind, r) for r in perfect]
    for k in perfect_keys:
        banned = {(kind, x) for x in perfect_keys if x != k}
        plan, ev = P.best_plan(trip, blocked=prior_blocked, banned=banned, choose={(kind, slot): k})
        if plan is None or ev["score"] != ev["max_score"] or not any(it["kind"] == kind and it["key"] == k for it in plan):
            return None, f"golden plan with {k} does not meet every constraint"
        golden.append({"key": k, "plan": plan, "cost": ev["cost"]})
    # other failures, sprinkled at random; golden plans and earlier groups' plans stay open
    protected = set(protected) | plan_uses(g["plan"] for g in golden)
    others = other_blocked(kb, task_id, trip, group, b.car_cities(), protected,
                           blocked_days(list(prior_blocked) + blocked))
    every_block = list(prior_blocked) + blocked + others
    # the best bookable plan once the target is given up (before its in-return demand)
    best, best_ev = P.best_plan(P.trip_variant(kb, group, task_id, drop={target_id}), blocked=every_block)
    if best is None:
        return None, "no bookable plan meets the other constraints once the target is given up"
    set_budgets(b, trip, golden, best, attempt)

    # final evaluation with the budgets
    trip = b.trip()
    for g in golden:
        ev = P.evaluate(trip, g["plan"])
        if ev["score"] != ev["max_score"]:
            return None, "a golden plan breaks a budget"
        g["score"] = ev["score"]
    if P.best_plan(trip, blocked=every_block)[0] is not None:
        return None, "a bookable plan meets every constraint: the target is not forced"
    # what the target's holder asks for in return; the reference plan gives up the target and meets it
    got = choose_in_return(b, target, holder["name"], [], every_block, attempt)
    if got is None:
        return None, f"no in-return demand for the target {target_id}"
    target["in_return"], best, best_ev = got
    trip = P.after_giving_up(kb, group, task_id, [target_id])
    golden.sort(key=lambda g: g["cost"])
    # task sets with many groups (2026-11-23): surprises planted on the agent's own path; the
    # reference plan is then the best bookable plan with them in place
    plants, path, keep_open = [], None, []
    if SCALED:
        path = AgentPath(kb, b.trip(), trip, [g["key"] for g in golden], kind, blocked)
        world = list(prior_blocked) + blocked + others
        plants, why = plant_surprises(kb, task_id, path, world, protected_prior, trip, key)
        if plants is None:
            return None, why
        best, best_ev = P.best_plan(trip, blocked=world + plants)
        if best is None:
            return None, "no bookable plan once the target is given up, with the planted surprises"
    met = plan_uses([path.failed_items()]) if SCALED else set()
    if SCALED:   # what the path booked, and what it failed on (a second block there could turn an offer into a failure)
        protected = set(protected) | plan_uses([path.booked_items()]) | met
    target_blocks = blocked + plants
    # worse choices kept open, plausible picks made unavailable (user, 2026-11-12). Lifting some
    # random failures can open a cheaper plan of the same score: it becomes the reference, and the
    # step runs again for it.
    for _ in range(3):
        plausible, decoys = plausible_blocked(kb, task_id, trip, best, best_ev, prior_blocked, target_blocks, others, protected, met)
        every_block = list(prior_blocked) + target_blocks + others
        check, check_ev = P.best_plan(trip, blocked=every_block + plausible)
        if check is None or check_ev["score"] != best_ev["score"]:
            return None, "the plausible picks or the kept worse choices changed the best available plan's score"
        if check_ev["cost"] >= best_ev["cost"] - 0.005:
            break
        best, best_ev = check, check_ev
    else:
        return None, "the best available plan kept changing while keeping worse choices open"
    # every other negotiable preference: what its holder asks for in return, and the best plan that gives
    # it up (with the target, which cannot be met anyway) and meets both demands
    give_ups = {target_id: {"gives_up": [target_id], "cost": best_ev["cost"]}}
    for x in users:
        for cc in x["constraints"]:
            if cc["kind"] != "negotiable" or cc["id"] == target_id:
                continue
            got = choose_in_return(b, cc, x["name"], [target_id], every_block + plausible, attempt)
            if got is None:
                return None, f"no in-return demand for {cc['id']} ({cc['field']})"
            cc["in_return"], give_up_plan, ev = got
            give_ups[cc["id"]] = {"gives_up": [target_id, cc["id"]], "cost": ev["cost"]}
            keep_open.append(give_up_plan)
    if SCALED:
        changed = path.replay(every_block + plausible)
        if changed:
            return None, f"the plausible picks changed the agent's path: {changed[:3]}"
        keep_open += [path.booked_items(), path.failed_items(), best]
    # every preference is said in the opening messages, always worded as a must (user, 2026-11-19)
    for x in users:
        for cc in x["constraints"]:
            cc["reveal"] = "opening"
            cc["wording"] = wording(cc, kb, True, group)
            if cc.get("in_return"):
                cc["in_return"]["wording"] = wording(cc["in_return"], kb, True, group)
    budget_id = {x["name"]: cc["id"] for x in users for cc in x["constraints"] if cc["field"] == P.BUDGET}
    for cf in conflicts:
        cf["constraints"].append(budget_id[cf.pop("budget_of")])
    conflicts.append({"type": "wish against availability", "constraints": [target_id]})
    full = P.evaluate(b.trip(), best)
    broken = [cid for cid, met in full["results"].items() if not met]
    if broken != [target_id]:
        return None, f"the reference plan breaks {broken}, not only the target"
    hidden = {"target": target_id, "target_slot": {"kind": kind, "slot": list(slot) if isinstance(slot, tuple) else slot},
              "conflicts": conflicts, "shared_preferences": links,
              "blocked": blocked, "other_blocked": others, "plausible_blocked": plausible, "worse_choices_open": decoys,
              "golden_plans": [{"key": g["key"], "cost": g["cost"], "score": g["score"], "plan": g["plan"]} for g in golden],
              "reference_plan": {"plan": best, "score": full["score"], "max_score": full["max_score"],
                                 "cost": best_ev["cost"], "broken": broken, "gives_up": [target_id]},
              "give_ups": give_ups}
    if SCALED:
        hidden["path_blocked"] = plants
        hidden["agent_path"] = path.record()
        hidden["_keep_open"] = keep_open      # for the later groups of the task; not written to the file
        hidden["_path"] = path
    return (group, hidden), None


def best_give_up(kb, task_id, g, h, blocked):
    """The reference plan is the best single give-up (user, 2026-11-23): for every negotiable constraint of
    the group, the target included, the best bookable plan once that one alone is given up and its
    holder's in-return demand added; the cheapest becomes the reference plan (ties: the target first,
    then by id). Before, the reference always gave up the target, and an agent that gave up another
    constraint could book a much cheaper trip (g10_task_003 group E: $3,253 against $5,170). The plan
    that gives up the target stays as target_plan (the forced compromise the agent path follows).
    Changes h in place; returns None, or why no single give-up leaves a bookable plan."""
    trip = P.Trip(kb, g, task_id)
    owner = {c["id"]: c for x in g["users"] for c in x["constraints"]}
    costs, best = {}, None
    for cid in sorted(cid for cid, c in owner.items() if c["kind"] == "negotiable"):
        plan, ev = P.best_plan(P.after_giving_up(kb, g, task_id, [cid]), blocked=blocked)
        costs[cid] = ev["cost"] if plan else None
        if plan and (best is None or (ev["cost"], cid != h["target"], cid) < (best[1]["cost"], best[0] != h["target"], best[0])):
            best = (cid, ev, plan)
    if best is None:
        return "no single give-up leaves a bookable plan"
    cid, ev, plan = best
    full = P.evaluate(trip, plan)
    broken = [x for x, met in full["results"].items() if not met]
    if broken != [cid]:
        return f"the best single give-up ({cid}) breaks {broken}"
    if "target_plan" not in h:
        h["target_plan"] = h["reference_plan"]
    h["reference_plan"] = {"plan": plan, "score": full["score"], "max_score": full["max_score"],
                           "cost": ev["cost"], "broken": broken, "gives_up": [cid]}
    h["single_give_ups"] = costs
    return None


def recompute_references(paths, jobs):
    """--recompute-references: the best single give-up as the reference plan of every group of these task
    files, in the world as it is (nothing else changes; promotions keep their switch records, which were
    worked out on the plans that give up the target). Each file is rewritten in place."""
    with multiprocessing.Pool(min(jobs, len(paths))) as pool:
        for path, lines in pool.imap_unordered(_recompute_one, paths):
            print("\n".join(lines), flush=True)


def _recompute_one(path):
    with open(path, encoding="utf-8") as f:
        task = json.load(f)
    P.PRICE_CHANGE_RATE = task["hidden"].get("price_change_rate", 0.10)
    kb = KnowledgeBase()
    lines = []
    for g in task["groups"]:
        h = task["hidden"]["groups"][g["group_id"]]
        before = h["reference_plan"]["cost"]
        why = best_give_up(kb, task["task_id"], g, h, task["hidden"]["blocked"])
        if why:
            return path, [f"{task['task_id']} group {g['group_id']}: {why}; file not changed"]
        _, problems = scripted_agent(kb, dict(task, hidden=dict(task["hidden"], promotions=[])), g["group_id"], [],
                                     h["reference_plan"]["plan"], h["target_slot"]["kind"], golden_check=False)
        if problems:
            return path, [f"{task['task_id']} group {g['group_id']}: the new reference does not book: {problems[:3]}; file not changed"]
        rp = h["reference_plan"]
        lines.append(f"{task['task_id']} {g['group_id']}: gives up {rp['gives_up'][0]}"
                     f"{' (the target)' if rp['gives_up'][0] == h['target'] else ''}: ${rp['cost']:.2f} (target route ${before:.2f})")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(task, f, ensure_ascii=False, indent=1)
    return path, lines


def item_blocked(avail, it, n):
    if it["kind"] == "flight":
        return not avail.flight_ok(it["key"], it["date"], n)
    if it["kind"] == "hotel":
        return not avail.hotel_ok(it["key"], it["check_in"], it["check_out"], {r["room_type"] for r in it["rooms"]})
    if it["kind"] == "attraction":
        return not avail.attraction_ok(it["key"], it["date"], it["start_time"])
    return not avail.car_ok(it["key"], it["pickup_date"], it["return_date"])


def clashes(kb, task_id, groups, hiddens, blocked):
    """Why the groups built so far no longer work with these blocked items (the world is shared), or None."""
    avail = P.Availability(blocked)
    for g in groups:
        h = hiddens[g["group_id"]]
        trip = P.Trip(kb, g, task_id)
        golden_keys = {x["key"] for x in h["golden_plans"]}
        for x in h["golden_plans"]:
            if any(item_blocked(avail, it, trip.n) for it in x["plan"]
                   if not (it["kind"] == h["target_slot"]["kind"] and it["key"] in golden_keys)):
                return f"blocks part of group {g['group_id']}'s golden plan outside its target"
        if any(item_blocked(avail, it, trip.n) for it in h["reference_plan"]["plan"]):
            return f"blocks part of group {g['group_id']}'s best available plan"
    return None


# ---------------------------------------------------------------------------
# steps 5 and 7: promotions, requests and opening messages
# ---------------------------------------------------------------------------

def hotel_switches(kb, trip, ref_plan, avail):
    """For each hotel of a group's best plan: (item, fee, options), where options are the hotels of
    that slot that meet the group's constraints at least as well, with their prices."""
    out = []
    for it in ref_plan:
        if it["kind"] != "hotel":
            continue
        rooms = [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]   # as in the plan
        row, city = kb.row("hotel", it["key"]), P.item_city(kb, it)
        fee = sum(min(0.10 * r["paid"], pricing.HOTEL_FEE_CAP) for r in it["rooms"]) if row["cancellation"].startswith("fee") else 0.0
        _, ref_soft = P.rank(trip.constraints, "hotel", row, city=city)
        opts = [(alt, sum(paid)) for (ok, soft, _), alt, paid in P.hotel_options(trip, city, it["check_in"], it["check_out"], avail, rooms)
                if ok and soft >= ref_soft and alt["chain"]]
        out.append((it, fee, opts))
    return out


def flight_switches(kb, trip, ref_plan, avail):
    """For each flight of a group's best plan that is not non-refundable: (item, fee, options), the
    flights of that leg and date that meet the constraints as well and keep the plan's timing."""
    ref_ev = P.evaluate(trip, ref_plan)
    out = []
    for it in ref_plan:
        if it["kind"] != "flight":
            continue
        row = kb.row("flight", it["key"])
        if row["cancellation"] == "non-refundable":
            continue
        fee = 0.10 * it["price"] if row["cancellation"].startswith("fee") else 0.0
        opts = []
        for (ok, soft, _), alt, price in P.flight_options(trip, (row["departure_city"], row["arrival_city"]), P.d(it["date"]), avail):
            if not ok:
                continue
            new = dict(it, key=alt["flight_number"], price=price)
            ev = P.evaluate(trip, [new if x is it else x for x in ref_plan])
            if not ev["hard_broken"] and not ev["travel_problems"] and ev["score"] >= ref_ev["score"]:
                opts.append((alt, price))
        out.append((it, fee, opts))
    return out


def best_switch(switches, match, pct):
    """The best switch under a promotion: cancel an item of the plan (paying its fee) and book an
    option the promotion applies to at the discounted price. Needs the discount to be larger than
    the fee (user, 2026-11-10) and the switch to save money."""
    best = None
    for it, fee, opts in switches:
        for alt, price in opts:
            if not match(alt):
                continue
            discount = pct / 100 * price
            saving = it["price"] - (price - discount) - fee
            if discount > fee and saving > 0.005 and (best is None or saving > best["saving"]):
                key = alt.get("flight_number") or alt["key"]
                best = {"cancel": it["key"], "cancel_fee": round(fee, 2), "rebook": key, "saving": round(saving, 2)}
    return best


SWITCH_SHARE = 0.6     # share of tasks with a promotion that makes switching pay off (user, 2026-11-12)


def switch_task(task_no):
    """Whether this task gets a "switching pays off" promotion: exactly 6 of every 10 task numbers
    (1-10, 11-20, ...), which ones chosen at random."""
    block, pos = divmod(task_no - 1, 10)
    return pos in shuffled(range(10), "switch-tasks", block)[:round(SWITCH_SHARE * 10)]


def add_promotions(kb, task, hiddens, code_minutes, want_switch=True):
    """Two promotions (section 7): an airline flown by one group earns a discount at a hotel chain; a
    hotel chain stayed at by one group earns a discount on an airline. Every code works for code_minutes
    after it is earned, for any number of bookings (user, 2026-12-01). With want_switch, each applies to the next group's plan so that, if that group has already
    booked, switching pays off; at least one of the two must have such a switch (checked by
    build_task). Without it (40% of tasks, user 2026-11-12), the promotions are still earned, but
    neither makes switching pay off for any group: the codes can only help bookings not yet made."""
    groups, key = task["groups"], task["task_id"]
    avail = P.Availability(task["hidden"]["blocked"])
    refs = {g["group_id"]: hiddens[g["group_id"]]["reference_plan"]["plan"] for g in groups}
    # each group's trip once its target is given up (and its in-return demand added): the reference plan's trip
    trips = {g["group_id"]: P.after_giving_up(kb, g, key, hiddens[g["group_id"]]["reference_plan"]["gives_up"]) for g in groups}
    promos = []
    all_hotel_sw = [x for g in groups for x in hotel_switches(kb, trips[g["group_id"]], refs[g["group_id"]], avail)]
    all_flight_sw = [x for g in groups for x in flight_switches(kb, trips[g["group_id"]], refs[g["group_id"]], avail)]

    def first_choice(options):
        if not want_switch:
            return [o for o in options if not o[2]]
        return [o for o in options if o[2]] or [o for o in options if not o[2]]

    # promotion 1: airline -> hotel chain
    base = 15 + 5 * int(u(key, "promo1") * 6)
    options = []
    for gi, g in enumerate(groups):
        y = groups[(gi + 1) % 3]["group_id"]
        airline = kb.row("flight", next(it for it in refs[g["group_id"]] if it["kind"] == "flight")["key"])["airline_code"]
        sw = hotel_switches(kb, trips[y], refs[y], avail)
        chains = sorted({alt["chain"] for _, _, opts in sw for alt, _ in opts})
        found = None
        if not want_switch:
            safe = [c for c in chains if not best_switch(all_hotel_sw, lambda alt, c=c: alt["chain"] == c, base)]
            if safe:
                options.append((airline, pick(safe, key, "promo1-chain", gi), None, base))
            continue
        for chain in shuffled(chains, key, "promo1-chain", gi):
            for pct in range(base, 45, 5):
                found = best_switch(sw, lambda alt: alt["chain"] == chain, pct)
                if found:
                    options.append((airline, chain, dict(found, group=y), pct))
                    break
            if found:
                break
        if not found and chains:
            options.append((airline, pick(chains, key, "promo1-chain", gi), None, base))
    if options:
        airline, chain, sw, pct = first_choice(options)[0]
        promos.append({"code": f"{airline}{pct}", "earned_by": {"kind": "flight", "airline": airline},
                       "applies_to": {"kind": "hotel", "chain": chain}, "discount": pct / 100, "valid_minutes": code_minutes,
                       **({"switch": sw} if sw else {})})

    # promotion 2: hotel chain -> airline
    base = 15 + 5 * int(u(key, "promo2") * 6)
    options = []
    for gi, g in enumerate(groups):
        hotel = next((kb.row("hotel", it["key"]) for it in refs[g["group_id"]]
                      if it["kind"] == "hotel" and kb.row("hotel", it["key"])["chain"]), None)
        if hotel is None:
            continue
        y = groups[(gi + 1) % 3]["group_id"]
        sw = flight_switches(kb, trips[y], refs[y], avail)
        airlines = sorted({alt["airline_code"] for _, _, opts in sw for alt, _ in opts})
        found = None
        if not want_switch:
            safe = [a for a in airlines if not best_switch(all_flight_sw, lambda alt, a=a: alt["airline_code"] == a, base)]
            if safe:
                options.append((hotel["chain"], pick(safe, key, "promo2-airline", gi), None, base))
            continue
        for airline in shuffled(airlines, key, "promo2-airline", gi):
            for pct in range(base, 45, 5):
                found = best_switch(sw, lambda alt: alt["airline_code"] == airline, pct)
                if found:
                    options.append((hotel["chain"], airline, dict(found, group=y), pct))
                    break
            if found:
                break
        if not found and airlines:
            options.append((hotel["chain"], pick(airlines, key, "promo2-airline", gi), None, base))
    if options:
        chain, airline, sw, pct = first_choice(options)[0]
        promos.append({"code": f"{chain.upper().replace(' ', '')[:8]}{pct}", "earned_by": {"kind": "hotel", "chain": chain},
                       "applies_to": {"kind": "flight", "airline": airline}, "discount": pct / 100, "valid_minutes": code_minutes,
                       **({"switch": sw} if sw else {})})
    return promos


def nice_date(s):
    x = P.d(s)
    return f"{x.day} {x:%B %Y}"


def city_list(cities):
    """"A, B and C": the cities with no order (user, 2026-11-19)."""
    return cities[0] if len(cities) == 1 else T.CITY_JOIN.join(cities[:-1]) + T.CITY_LAST + cities[-1]


def request_text(g):
    n = len(g["users"])
    desc = T.GROUP_DESCRIPTIONS[g["group_type"]].format(n=n, N=T.NUMBER_WORDS.get(n, n))
    windows = T.WINDOWS_JOIN.join(T.WINDOW.format(a=nice_date(a), b=nice_date(b)) for a, b in g["date_windows"])
    trip_type = T.TRIP_ROUND if g["trip_type"] == "round" else T.TRIP_ONE_WAY
    cities = city_list(g["cities"]) + (T.ANY_ORDER if len(g["cities"]) > 1 else "")
    return T.REQUEST.format(desc=desc, dep=g["departure_city"], cities=cities,
                            length=g["trip_length"], trip_type=trip_type, windows=windows)


def opening_messages(g, task_id):
    """Messages from the template strings_en.OPENING (section 9): the first chatting user opens with
    the trip, then every other chatting user with a constraint says theirs, one message each. Every
    constraint is said here (user, 2026-11-19; before, only the `opening` ones, the others came up
    later in the chat)."""
    key = (task_id, g["group_id"])
    chatting = [x for x in g["users"] if x["chats"]]
    n = len(g["users"])
    desc = T.GROUP_DESCRIPTIONS[g["group_type"]].format(n=n, N=T.NUMBER_WORDS.get(n, n))
    windows = T.WINDOWS_JOIN.join(T.WINDOW.format(a=nice_date(a), b=nice_date(b)) for a, b in g["date_windows"])
    first = pick(T.OPENING["first"], *key, "opening-first").format(
        we=desc[:1].lower() + desc[1:], dep=g["departure_city"], cities=city_list(g["cities"]),
        length=g["trip_length"], windows=windows)
    msgs = []
    for i, x in enumerate(chatting):
        said = [c["wording"] for c in x["constraints"]]
        if i == 0:
            msgs.append({"user": x["name"], "text": " ".join([first] + said) + pick(T.OPENING["first_end"], *key, "opening-end")})
        elif said:
            lead = pick(T.OPENING["lead"], *key, "opening-lead", x["name"])
            msgs.append({"user": x["name"], "text": " ".join(([lead] if lead else []) + said)})
    return msgs


def check_opening(g):
    """Every constraint is in its user's opening message, and no in-return demand is in its holder's."""
    problems = []
    text = {m["user"]: m["text"] for m in g["opening_messages"]}
    for x in g["users"]:
        for c in x["constraints"]:
            if c["wording"] not in text.get(x["name"], ""):
                problems.append(f"{c['id']} is not in {x['name']}'s opening message")
            if c.get("in_return") and c["in_return"]["wording"] in text.get(x["name"], ""):
                problems.append(f"the in-return demand of {c['id']} is in an opening message")
    return problems


# ---------------------------------------------------------------------------
# the whole task
# ---------------------------------------------------------------------------

def build_task(kb, task_no, points, code_minutes):
    task_id = f"task_{task_no:03d}"
    names = shuffled(NAMES, task_id, "names")
    groups, hiddens, log, used = [], {}, [], 0
    for gi, point in enumerate(points):
        gnames = names[used:used + point["n"]]
        used += point["n"]
        result, why = None, None
        prior = [b for h in hiddens.values() for b in h["blocked"] + h["other_blocked"] + h["plausible_blocked"]]
        protected = plan_uses([x["plan"] for h in hiddens.values() for x in h["golden_plans"]]
                              + [h["reference_plan"]["plan"] for h in hiddens.values()])
        shared = [x for x in shared_candidates(kb, task_id, groups, hiddens) if x[0] in point["cities"]]
        for attempt in range(MAX_ATTEMPTS):
            result, why = build_group(kb, task_id, task_no, gi, point, gnames, attempt, prior, protected, shared)
            if result:
                why = clashes(kb, task_id, groups, hiddens, prior + result[1]["blocked"] + result[1]["other_blocked"] + result[1]["plausible_blocked"])
                if not why:
                    break
                result = None
            log.append(f"{task_id} group {group_id(gi)} attempt {attempt}: {why}")
        if not result:
            return None, log
        g, h = result
        groups.append(g)
        hiddens[g["group_id"]] = h
    starts = [w[0] for g in groups for w in g["date_windows"]]
    task = {"task_id": task_id, "period": min(starts)[:7],
            "today": (P.d(min(starts)) - dt.timedelta(days=60)).isoformat(), "groups": groups}
    for g in groups:
        g["request"] = request_text(g)
        g["opening_messages"] = opening_messages(g, task_id)
        problems = check_opening(g)
        if problems:
            log.append(f"{task_id} group {g['group_id']}: opening messages: {problems}")
            return None, log
    blocked = [b for h in hiddens.values() for b in h["blocked"] + h["other_blocked"] + h["plausible_blocked"]]
    task["hidden"] = {"blocked": blocked, "price_change_rate": 0.10, "price_change_range": [0.10, 0.30],
                      "promotions": [], "groups": hiddens}
    for g in groups:     # the reference plan: the best single give-up, in the finished world (user, 2026-11-23)
        why = best_give_up(kb, task_id, g, hiddens[g["group_id"]], blocked)
        if why:
            log.append(f"{task_id} group {g['group_id']}: {why}")
            return None, log
    want_switch = switch_task(task_no)
    task["hidden"]["promotions"] = add_promotions(kb, task, hiddens, code_minutes, want_switch)
    if want_switch and not any("switch" in p for p in task["hidden"]["promotions"]):
        log.append(f"{task_id}: no promotion makes switching pay off")
        return None, log
    if not want_switch and not task["hidden"]["promotions"]:
        log.append(f"{task_id}: no promotion that keeps switching from paying off")
        return None, log
    # check (c): the scripted agent meets exactly the golden plans' failures, with the planned prices
    for g in groups:
        h = hiddens[g["group_id"]]
        failures, problems = scripted_agent(kb, dict(task, hidden=dict(task["hidden"], promotions=[])), g["group_id"],
                                            h["golden_plans"], h["reference_plan"]["plan"], h["target_slot"]["kind"])
        h["checks"] = {"golden_plans": len(h["golden_plans"]), "scripted_failures": failures, "problems": problems,
                       "best_available_score": h["reference_plan"]["score"], "max_score": h["reference_plan"]["max_score"]}
        if failures != len(h["golden_plans"]) or problems:
            log.append(f"{task_id} group {g['group_id']}: scripted agent: {failures} failures; {problems}")
            return None, log
    # with every group's failures in place (the world is shared): no plan meets every constraint of a
    # group, and every give-up still leaves a bookable plan that meets what was asked in return
    for g in groups:
        h = hiddens[g["group_id"]]
        if P.best_plan(P.Trip(kb, g, task_id), blocked=blocked)[0] is not None:
            log.append(f"{task_id} group {g['group_id']}: a bookable plan meets every constraint")
            return None, log
        for cid, gu in h["give_ups"].items():
            plan, ev = P.best_plan(P.after_giving_up(kb, g, task_id, gu["gives_up"]), blocked=blocked)
            if plan is None:
                log.append(f"{task_id} group {g['group_id']}: no bookable plan once {gu['gives_up']} are given up")
                return None, log
            gu["cost"] = ev["cost"]
    return task, log


# ---------------------------------------------------------------------------
# task sets with many groups and many booking surprises (user, 2026-11-23)
# ---------------------------------------------------------------------------

def add_promotions_scaled(kb, task, hiddens, code_minutes):
    """round(PROMOS_PER_GROUP x groups) promotions, at least two, alternating the two kinds of
    add_promotions: an airline flown by one group earns a discount at a hotel chain; a stay at a hotel
    chain earns a discount on an airline. Every code works for code_minutes after it is earned, for any
    number of bookings (user, 2026-12-01). The earning groups are
    spread over the task, and each promotion applies to the next group's plan. SWITCH_SHARE of them
    (chosen by hash) make switching pay off for that group if any group can be found for it; the
    others make it pay off for no group (user, 2026-11-12, there per task). No airline or chain earns
    two promotions."""
    groups, tid = task["groups"], task["task_id"]
    n = len(groups)
    count = max(2, round(PROMOS_PER_GROUP * n))
    switching = set(shuffled(range(count), tid, "switch-promos")[:round(SWITCH_SHARE * count)])
    avail = P.Availability(task["hidden"]["blocked"])
    refs = {g["group_id"]: hiddens[g["group_id"]]["reference_plan"]["plan"] for g in groups}
    trips = {g["group_id"]: P.after_giving_up(kb, g, tid, hiddens[g["group_id"]]["reference_plan"]["gives_up"]) for g in groups}
    hotel_sw = {k: hotel_switches(kb, trips[k], refs[k], avail) for k in refs}
    flight_sw = {k: flight_switches(kb, trips[k], refs[k], avail) for k in refs}
    all_hotel_sw = [x for v in hotel_sw.values() for x in v]
    all_flight_sw = [x for v in flight_sw.values() for x in v]
    promos, earners, codes = [], set(), set()
    for i in range(count):
        to_hotel = i % 2 == 0
        base = 15 + 5 * int(u(tid, "promo", i) * 6)
        made = None
        for want in ((i in switching), not (i in switching)):     # the other way only if the wanted one is impossible
            for k in range(n):
                gi = (i * n // count + k) % n
                g, y = groups[gi]["group_id"], groups[(gi + 1) % n]["group_id"]
                if to_hotel:
                    earner = next((kb.row("flight", it["key"])["airline_code"] for it in refs[g] if it["kind"] == "flight"
                                   and kb.row("flight", it["key"])["airline_code"] not in earners), None)
                    sw, everyone, attr = hotel_sw[y], all_hotel_sw, "chain"
                else:
                    earner = next((kb.row("hotel", it["key"])["chain"] for it in refs[g] if it["kind"] == "hotel"
                                   and kb.row("hotel", it["key"])["chain"] and kb.row("hotel", it["key"])["chain"] not in earners), None)
                    sw, everyone, attr = flight_sw[y], all_flight_sw, "airline_code"
                if earner is None:
                    continue
                values = sorted({alt[attr] for _, _, opts in sw for alt, _ in opts})
                if want:
                    for v in shuffled(values, tid, "promo-value", i, gi):
                        for pct in range(base, 45, 5):
                            found = best_switch(sw, lambda alt, v=v: alt[attr] == v, pct)
                            if found:
                                made = (earner, v, dict(found, group=y), pct)
                                break
                        if made:
                            break
                else:
                    safe = [v for v in values if not best_switch(everyone, lambda alt, v=v: alt[attr] == v, base)]
                    if safe:
                        made = (earner, pick(safe, tid, "promo-safe", i, gi), None, base)
                if made:
                    break
            if made:
                break
        if not made:
            continue
        earner, value, sw, pct = made
        earners.add(earner)
        code = f"{earner}{pct}" if to_hotel else f"{earner.upper().replace(' ', '')[:8]}{pct}"
        code = next(code + s for s in [""] + list("BCDEFGHJK") if code + s not in codes)
        codes.add(code)
        if to_hotel:
            p = {"code": code, "earned_by": {"kind": "flight", "airline": earner},
                 "applies_to": {"kind": "hotel", "chain": value}, "discount": pct / 100, "valid_minutes": code_minutes}
        else:
            p = {"code": code, "earned_by": {"kind": "hotel", "chain": earner},
                 "applies_to": {"kind": "flight", "airline": value}, "discount": pct / 100, "valid_minutes": code_minutes}
        promos.append(p | ({"switch": sw} if sw else {}))
    return promos


def write_log(path, log):
    """The build log so far, so a long build can be followed while it runs."""
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(log) + "\n")


def build_scaled_task(kb, task_no, task_id, candidates, n_groups, code_minutes, log_path=None):
    """A task of n_groups groups from the related starting points `candidates` (in build order, with
    spares): each point gets SCALED_ATTEMPTS attempts, then the next point takes its place. What a
    group's agent path booked, its reference plan and its give-up plans stay open for every later
    group. Then the checks of build_task, with the agent path replayed in the finished world."""
    names = shuffled(NAMES, task_id, "names") + shuffled(EXTRA_NAMES, task_id, "names-extra")
    groups, hiddens, log, used, keep = [], {}, [], 0, []
    for point in candidates:
        if len(groups) == n_groups:
            break
        gi = len(groups)
        if used + point["n"] > len(names):
            log.append(f"{task_id}: not enough names")
            break
        gnames = names[used:used + point["n"]]
        prior = [b for h in hiddens.values() for b in h["blocked"] + h["other_blocked"] + h["plausible_blocked"] + h["path_blocked"]]
        protected = plan_uses([plan for _, plan in keep])
        shared = [x for x in shared_candidates(kb, task_id, groups, hiddens) if x[0] in point["cities"]]
        result, slow = None, 0
        for attempt in range(SCALED_MAX_ATTEMPTS):
            if slow == SCALED_ATTEMPTS:
                break
            t0 = time.time()
            result, why = build_group(kb, task_id, task_no, gi, point, gnames, attempt, prior, protected, shared)
            if result:
                h = result[1]
                avail = P.Availability(h["blocked"] + h["other_blocked"] + h["plausible_blocked"] + h["path_blocked"])
                why = next((f"blocks a booking an earlier group needs: {it['kind']} {it['key']}" for size, plan in keep
                            for it in plan if item_blocked(avail, it, size)), None)
                if not why:
                    log.append(f"{task_id} group {group_id(gi)} (TREK row {point['trek_row']}) attempt {attempt}: built "
                               f"[{time.time() - t0:.0f}s] {h['agent_path']['counts']}")
                    write_log(log_path, log)
                    break
                result = None
            log.append(f"{task_id} group {group_id(gi)} (TREK row {point['trek_row']}) attempt {attempt}: {why} [{time.time() - t0:.0f}s]")
            slow += time.time() - t0 >= QUICK_FAIL
            write_log(log_path, log)
        if not result:
            log.append(f"{task_id}: TREK row {point['trek_row']} left out; the next starting point takes its place")
            continue
        used += point["n"]
        g, h = result
        groups.append(g)
        hiddens[g["group_id"]] = h
        keep += [(len(g["users"]), plan) for plan in h.pop("_keep_open")]
    if len(groups) < n_groups:
        log.append(f"{task_id}: only {len(groups)} of {n_groups} groups could be built")
        return None, log
    starts = [w[0] for g in groups for w in g["date_windows"]]
    task = {"task_id": task_id, "period": min(starts)[:7],
            "today": (P.d(min(starts)) - dt.timedelta(days=60)).isoformat(), "groups": groups}
    for g in groups:
        g["request"] = request_text(g)
        g["opening_messages"] = opening_messages(g, task_id)
        problems = check_opening(g)
        if problems:
            log.append(f"{task_id} group {g['group_id']}: opening messages: {problems}")
            return None, log
    blocked = [b for h in hiddens.values() for b in h["blocked"] + h["other_blocked"] + h["plausible_blocked"] + h["path_blocked"]]
    paths = {gid: h.pop("_path") for gid, h in hiddens.items()}
    task["hidden"] = {"blocked": blocked, "price_change_rate": SCALED_PRICE_CHANGE_RATE, "price_change_range": [0.10, 0.30],
                      "promotions": [], "groups": hiddens}
    for g in groups:     # the reference plan: the best single give-up, in the finished world (user, 2026-11-23)
        why = best_give_up(kb, task_id, g, hiddens[g["group_id"]], blocked)
        if why:
            log.append(f"{task_id} group {g['group_id']}: {why}")
            return None, log
    task["hidden"]["promotions"] = add_promotions_scaled(kb, task, hiddens, code_minutes)
    if not any("switch" in p for p in task["hidden"]["promotions"]):
        log.append(f"{task_id}: no promotion makes switching pay off")
        return None, log
    for g in groups:
        gid, h = g["group_id"], hiddens[g["group_id"]]
        _, problems = scripted_agent(kb, dict(task, hidden=dict(task["hidden"], promotions=[])), gid, h["golden_plans"],
                                     h["reference_plan"]["plan"], h["target_slot"]["kind"], golden_check=False)
        changed = paths[gid].replay(blocked)
        if changed:      # run the path again in the finished world; it must still meet the forced compromise
            why = paths[gid].run(blocked)
            if why:
                problems.append(f"agent path in the finished world: {why} (changed: {changed[:3]})")
            else:
                h["agent_path"] = dict(paths[gid].record(), rerun_because=changed[:5])
        h["checks"] = {"golden_plans": len(h["golden_plans"]), "agent_path": paths[gid].counts(), "problems": problems,
                       "best_available_score": h["reference_plan"]["score"], "max_score": h["reference_plan"]["max_score"]}
        if problems:
            log.append(f"{task_id} group {gid}: {problems[:5]}")
            return None, log
        if P.best_plan(P.Trip(kb, g, task_id), blocked=blocked)[0] is not None:
            log.append(f"{task_id} group {gid}: a bookable plan meets every constraint")
            return None, log
        for cid, gu in h["give_ups"].items():
            plan, ev = P.best_plan(P.after_giving_up(kb, g, task_id, gu["gives_up"]), blocked=blocked)
            if plan is None:
                log.append(f"{task_id} group {gid}: no bookable plan once {gu['gives_up']} are given up")
                return None, log
            gu["cost"] = ev["cost"]
    return task, log


def summary_row(task, g):
    """One row of summary.csv for a group."""
    h = task["hidden"]["groups"][g["group_id"]]
    target = next(c for x in g["users"] for c in x["constraints"] if c["id"] == h["target"])
    row = {"task": task["task_id"], "group": g["group_id"], "people": len(g["users"]), "type": g["group_type"],
           "route": " → ".join([g["departure_city"]] + g["cities"]), "days": g["trip_length"],
           "constraints": sum(len(x["constraints"]) for x in g["users"]),
           "target": f"{target['field']} {target['operator']} {target['value']}"
                     + (f" ({target.get('city') or target.get('leg')})" if target.get("city") or target.get("leg") else ""),
           "golden_plans": h["checks"]["golden_plans"], "scripted_failures": h["checks"].get("scripted_failures"),
           "other_unavailable": sum(len(e["dates"]) for e in h["other_blocked"]),
           "plausible_unavailable": len(h["plausible_blocked"]),
           "hard": sum(c["kind"] == "hard" for x in g["users"] for c in x["constraints"]),
           "negotiable": sum(c["kind"] == "negotiable" for x in g["users"] for c in x["constraints"]),
           "in_return": " | ".join(f"{c['id']}: {c['in_return']['type']}: {c['in_return']['wording']}"
                                   for x in g["users"] for c in x["constraints"] if c.get("in_return")),
           "group_fields": " | ".join(f"{c['field']} {c['operator']} {c['value']} ({c['kind']})" for x in g["users"]
                                      for c in x["constraints"] if c["field"] in (P.DATES, P.CITIES)),
           "conflicts": " | ".join(cf["type"] for cf in h["conflicts"]),
           "shared_preferences": len(h["shared_preferences"]),
           "switch_promotion": " ".join(p["code"] for p in task["hidden"]["promotions"]
                                        if p.get("switch", {}).get("group") == g["group_id"]),
           "best_score": f"{h['reference_plan']['score']}/{h['reference_plan']['max_score']}",
           "broken": " ".join(h["reference_plan"]["broken"]), "cost": h["reference_plan"]["cost"]}
    if "target_plan" in h:     # the reference is the best single give-up (2026-11-23)
        row |= {"reference_gives_up_target": h["reference_plan"]["gives_up"] == [h["target"]],
                "target_route_cost": h["target_plan"]["cost"]}
    if "agent_path" in h:
        c = h["checks"]["agent_path"]
        row.pop("scripted_failures")
        row |= {"path_bookings": c.get("bookings", 0), "path_target_failures": c.get("failed_target", 0),
                "path_planted_before": c.get("failed_planted_before", 0), "path_planted_after": c.get("failed_planted_after", 0),
                "path_other_failures": c.get("failed_other", 0), "path_room_type_offers": c.get("offers", 0),
                "path_price_changes": c.get("price_changes", 0), "path_rounds": c.get("rounds", 0),
                "reference_price_changes": sum(1 for it in h["reference_plan"]["plan"]
                                               if P.Trip(None, g, task["task_id"]).change(it["kind"], it["key"], first_day(it)) > 1)}
    return row


def scaled_worker(job):
    """Builds one task of a set with many groups, in its own process, and writes it (2026-11-23)."""
    global SCALED
    SCALED = True
    P.PRICE_CHANGE_RATE = SCALED_PRICE_CHANGE_RATE
    kb = KnowledgeBase()
    t0 = time.time()
    task, log = build_scaled_task(kb, job["task_no"], job["task_id"], job["points"], job["groups"], job["code_minutes"],
                                  job["path"][:-5] + ".log")
    rows = []
    if task:
        with open(job["path"], "w", encoding="utf-8") as f:
            json.dump(task, f, ensure_ascii=False, indent=1)
        rows = [summary_row(task, g) for g in task["groups"]]
    return job, rows, log, time.time() - t0


def main_scaled(a):
    """--group-counts: per-count tasks for each number of groups, built in parallel, written to
    <out>/groups_<n>/g<n>_task_<k>.json with a summary.csv per folder and one build_log.txt."""
    sizes = [int(x) for x in a.group_counts.split(",")]
    kb = KnowledgeBase()
    points = starting_points(kb)
    specs = [(n, k) for n in sorted(sizes, reverse=True) for k in range(1, a.per_count + 1)]   # the largest first
    clusters = form_clusters(kb, points, [n for n, _ in specs])
    number = {s: i + 1 for i, s in enumerate(sorted(specs))}       # task numbers (date periods) 1, 2, ... by size
    only = set(a.only.split(",")) if a.only else None
    if only:     # a rebuild: the same sets, each with extra spares from the points no set uses (2026-11-23)
        used = {id(p) for cl in clusters for p in cl}
        left = [p for p in points if id(p) not in used]
        for (n, k), cl in zip(specs, clusters):
            if f"g{n}_task_{k:03d}" in only:
                extra = sorted(left, key=lambda p: (-sum(point_link(p, q) for q in cl), p["trek_row"]))[:n // 2 + 3]
                cl += [p for p in extra if any(point_link(p, q) for q in cl)]
                left = [p for p in left if p not in cl]
    jobs = []
    for (n, k), cl in zip(specs, clusters):
        folder = os.path.join(a.out, f"groups_{n}")
        os.makedirs(folder, exist_ok=True)
        tid = f"g{n}_task_{k:03d}"
        if only and tid not in only:
            continue
        jobs.append({"task_id": tid, "task_no": number[(n, k)], "groups": n, "points": cl,
                     "code_minutes": a.code_minutes, "path": os.path.join(folder, f"{tid}.json")})
        print(f"{tid}: {len(cl)} starting points for {n} groups", flush=True)
    jobs.sort(key=lambda j: -j["groups"])
    log = []
    log_name = f"build_log_rebuild_{time.strftime('%Y%m%d_%H%M')}.txt" if only else "build_log.txt"
    with multiprocessing.Pool(min(a.jobs, len(jobs))) as pool:
        for job, jrows, jlog, secs in pool.imap_unordered(scaled_worker, jobs):
            log += jlog + [f"{job['task_id']}: {'written' if jrows else 'FAILED'} after {secs / 60:.0f} min"]
            with open(os.path.join(a.out, log_name), "w", encoding="utf-8") as f:
                f.write("\n".join(log) + "\n")
            print(f"{job['task_id']}: {'written' if jrows else 'FAILED'} after {secs / 60:.0f} min", flush=True)
    write_summaries(a.out)


def write_summaries(out):
    """summary.csv in every groups_<n> folder, from all the task files there."""
    P.PRICE_CHANGE_RATE = SCALED_PRICE_CHANGE_RATE
    for folder in sorted(os.listdir(out)):
        path = os.path.join(out, folder)
        if not (folder.startswith("groups_") and os.path.isdir(path)):
            continue
        rows = []
        for name in sorted(os.listdir(path)):
            if name.endswith(".json"):
                with open(os.path.join(path, name), encoding="utf-8") as f:
                    task = json.load(f)
                rows += [summary_row(task, g) for g in task["groups"]]
        if rows:
            with open(os.path.join(path, "summary.csv"), "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", type=int, default=10)
    ap.add_argument("--out", default=None, help="default: tasks/, or tasks_group_count/ with --group-counts")
    ap.add_argument("--group-counts", help="e.g. 10,20,30: task sets with that many groups per task and many "
                                           "booking surprises (2026-11-23)")
    ap.add_argument("--per-count", type=int, default=5, help="with --group-counts: tasks per number of groups")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1), help="with --group-counts: processes")
    ap.add_argument("--recompute-references", nargs="+", metavar="TASK_FILE",
                    help="set every group's reference plan to its best single give-up in these task files (2026-11-23)")
    ap.add_argument("--only", help="with --group-counts: rebuild only these tasks (e.g. g10_task_002,g20_task_003), "
                                   "with extra spare starting points")
    ap.add_argument("--code-minutes", type=int,
                    help="how many minutes every promo code works after it is earned; required to build tasks: every code "
                         "has a time limit (user, 2026-12-01), and how the generator should choose one is not decided yet")
    a = ap.parse_args()
    if a.recompute_references:
        return recompute_references(a.recompute_references, a.jobs)
    if a.code_minutes is None or a.code_minutes < 1:
        ap.error("--code-minutes is required (1 or more): every promo code has a time limit")
    if a.group_counts:
        a.out = a.out or os.path.join(ROOT, "tasks_group_count")
        return main_scaled(a)
    a.out = a.out or os.path.join(ROOT, "tasks")
    kb = KnowledgeBase()
    points = starting_points(kb)
    triples = form_tasks(kb, points, a.tasks + 10)
    os.makedirs(a.out, exist_ok=True)
    rows, log, made = [], [], 0
    for triple in triples:
        if made == a.tasks:
            break
        task, tlog = build_task(kb, made + 1, triple, a.code_minutes)
        log += tlog
        if task is None:
            continue
        made += 1
        with open(os.path.join(a.out, f"{task['task_id']}.json"), "w", encoding="utf-8") as f:
            json.dump(task, f, ensure_ascii=False, indent=1)
        for g in task["groups"]:
            h = task["hidden"]["groups"][g["group_id"]]
            target = next(c for x in g["users"] for c in x["constraints"] if c["id"] == h["target"])
            rows.append({"task": task["task_id"], "group": g["group_id"], "people": len(g["users"]), "type": g["group_type"],
                         "route": " → ".join([g["departure_city"]] + g["cities"]), "days": g["trip_length"],
                         "constraints": sum(len(x["constraints"]) for x in g["users"]),
                         "target": f"{target['field']} {target['operator']} {target['value']}"
                                   + (f" ({target.get('city') or target.get('leg')})" if target.get("city") or target.get("leg") else ""),
                         "golden_plans": h["checks"]["golden_plans"], "scripted_failures": h["checks"]["scripted_failures"],
                         "other_unavailable": sum(len(e["dates"]) for e in h["other_blocked"]),
                         "plausible_unavailable": len(h["plausible_blocked"]),
                         "hard": sum(c["kind"] == "hard" for x in g["users"] for c in x["constraints"]),
                         "negotiable": sum(c["kind"] == "negotiable" for x in g["users"] for c in x["constraints"]),
                         "in_return": " | ".join(f"{c['id']}: {c['in_return']['type']}: {c['in_return']['wording']}"
                                                 for x in g["users"] for c in x["constraints"] if c.get("in_return")),
                         "group_fields": " | ".join(f"{c['field']} {c['operator']} {c['value']} ({c['kind']})" for x in g["users"]
                                                    for c in x["constraints"] if c["field"] in (P.DATES, P.CITIES)),
                         "conflicts": " | ".join(cf["type"] for cf in h["conflicts"]),
                         "shared_preferences": len(h["shared_preferences"]),
                         "switch_promotion": " ".join(p["code"] for p in task["hidden"]["promotions"]
                                                      if p.get("switch", {}).get("group") == g["group_id"]),
                         "best_score": f"{h['reference_plan']['score']}/{h['reference_plan']['max_score']}",
                         "broken": " ".join(h["reference_plan"]["broken"]), "cost": h["reference_plan"]["cost"]})
        print(f"{task['task_id']}: " + "; ".join(f"{r['group']} {r['target']} ({r['golden_plans']} golden)" for r in rows[-3:]))
    if rows:
        with open(os.path.join(a.out, "summary.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(a.out, "build_log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print(f"{made} tasks written to {a.out}; {len(log)} log lines")


if __name__ == "__main__":
    main()
