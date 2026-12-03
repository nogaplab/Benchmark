"""
planner.py — checking constraints, scoring plans, and finding the best plan of a group.

Used by the task generator (golden plans, the best available plan, budgets, checks) and later
by the grader. A plan is a list of items in the same form as the booking environment's
bookings (booking_env.py), so the same functions score a planned plan and a booked one:
  flight      {"kind": "flight", "key": <flight number>, "date", "people", "seat_types": {name: type}, "price"}
  hotel       {"kind": "hotel", "key": <hotel_key>, "check_in", "check_out", "rooms": [{"room_type", "guests", "paid"}], "price"}
  attraction  {"kind": "attraction", "key", "date", "start_time", "people", "price"}
  car         {"kind": "car", "key", "pickup_date", "return_date", "count", "price"}

Scoring (BOOKING_LAYER_PLAN.md, "Scoring"): a plan fails if any hard constraint is broken;
otherwise a hard constraint met gives 2 points, a soft one kept +1, a soft one broken -1.
Hard-but-negotiable constraints count as hard here (how they are scored is still open).
Since 2026-11-19 tasks have no soft constraints (every preference is stated as a must; some are
negotiable): a plan that gives some up is planned on after_giving_up(), which leaves them out and
adds what their holders ask for in return.

The search (best_plan) is the exact solver of plan_solver.py since 2026-11-19 (user): the cheapest
plan, the cities in any order, the nights split in any way, rooms chosen freely for travellers
without a room constraint. The earlier search, one choice per part of the plan with nights split
evenly and the cities in the given order, is kept as greedy_best_plan for comparison.

Travel time (BOOKING_LAYER_PLAN.md, "Travel time between bookings"; travel_time.py): every
attraction visit must fit between the group's flights, with 1 hour at the airport after landing
and 2 hours before departure plus the travel time to and from the airport, and two visits on the
same day need the travel time between them. A plan that breaks this has travel problems; the
planner never makes one, and evaluate() reports them for the grader.
"""

import datetime as dt
import itertools
import math

import pricing
import travel_time as TT
from booking_env import price_change_factor
from knowledge_base import minutes

# fields and operators (TASK_GENERATION.md, section 6.1)
HOTEL_STARS, HOTEL_RATING, HOTEL_AMENITY, ROOM = "hotel stars", "hotel rating", "hotel amenities", "room"
HOTEL_CHAIN = "hotel chain"              # operators "stays with" (every hotel of chain X) and "avoids" (2026-11-24)
FLIGHT_TIME, SEAT = "flight times", "seat"
ATT_TYPE, ATT_SPECIFIC, ATT_FACILITY = "attraction types", "specific attractions", "attraction facilities"
ATT_RATING = "attraction rating"
CAR, CAR_SERVICE, BUDGET = "car", "car services", "budget"
DATES, CITIES = "dates", "cities"          # group fields: they narrow the group's trip
PACE = "pace"                              # group field: hours of visits on every day without a flight
PACE_HOURS = {"relaxed": (2, 4), "moderate": (4, 6), "busy": (7, 24)}   # (at least, at most) hours a day

ROOM_TYPES_FOR = {"own room": None, "double with": ("standard double", "deluxe double"),
                  "twin with": ("standard twin", "deluxe twin"), "family room with": ("family",)}
ROOM_PLAN_TYPE = {"own room": "single", "double with": "standard double", "twin with": "standard twin",
                  "family room with": "family"}
FIRM = ("hard", "negotiable")


def d(x):
    return x if isinstance(x, dt.date) else dt.date.fromisoformat(x)


def in_return_constraint(c):
    """The demand a traveller makes in return for giving up the negotiable constraint c, as a hard
    constraint of its own (user, 2026-11-19), or None if c has none."""
    ir = c.get("in_return")
    return dict(ir, id=f"{c['id']}/in-return", kind="hard") if ir else None


def trip_variant(kb, group, task_id, drop=(), add=()):
    """The trip of a group with the constraints whose ids are in drop left out, and the constraints in
    add [(user name, constraint)] added as hard ones."""
    g = dict(group, users=[dict(x, constraints=[c for c in x.get("constraints", []) if c["id"] not in drop])
                           for x in group["users"]])
    for name, c in add:
        user = next(x for x in g["users"] if x["name"] == name)
        user["constraints"] = user["constraints"] + [dict(c, kind="hard")]
    return Trip(kb, g, task_id)


def after_giving_up(kb, group, task_id, ids):
    """The trip once the travellers have given up these constraints: each one left out and its
    in-return demand added (user, 2026-11-19)."""
    owner = {c["id"]: (x["name"], c) for x in group["users"] for c in x.get("constraints", [])}
    add = [(owner[i][0], in_return_constraint(owner[i][1])) for i in ids if i in owner and owner[i][1].get("in_return")]
    return trip_variant(kb, group, task_id, drop=set(ids), add=add)


def is_firm(c):
    return c["kind"] in FIRM


# ---------------------------------------------------------------------------
# the trip of a group
# ---------------------------------------------------------------------------

PRICE_CHANGE_RATE = 0.10            # the default share of bookings with a price change; a task set may
PRICE_CHANGE_RANGE = (0.10, 0.30)   # use another (generate_tasks.py --group-counts sets 0.25, 2026-11-23)


class Trip:
    def __init__(self, kb, group, task_id, price_change_rate=None, price_change_range=None):
        self.kb, self.group, self.task_id = kb, group, task_id
        self.rate = PRICE_CHANGE_RATE if price_change_rate is None else price_change_rate
        self.range = PRICE_CHANGE_RANGE if price_change_range is None else price_change_range
        self.members = [u["name"] for u in group["users"]]
        self.n = len(self.members)
        self.dep, self.cities = group["departure_city"], group["cities"]
        self.round = group.get("trip_type", "round") == "round"
        self.length = group["trip_length"]
        self.constraints = [dict(c, user=u["name"]) for u in group["users"] for c in u.get("constraints", [])]
        skips = [c for c in self.constraints if c["field"] == CITIES and c["operator"] == "skip"]
        self.route = [x for x in self.cities if x not in {c["value"] for c in skips}]   # meets every city wish
        self.full_route_allowed = not any(is_firm(c) for c in skips)

    def routes(self):
        """The routes a plan may take: the one meeting every city wish, and the full one if no skip is firm."""
        out = [list(self.route)]
        if self.route != self.cities and self.full_route_allowed:
            out.append(list(self.cities))
        return out

    # -- dates ----------------------------------------------------------------
    def start_dates(self):
        """Start dates inside the windows that meet every firm date constraint."""
        firm = [c for c in self.constraints if c["field"] == DATES and is_firm(c)]
        out = []
        for i, (a, b) in enumerate(self.group["date_windows"], 1):
            s = d(a)
            while s + dt.timedelta(days=self.length - 1) <= d(b):
                if all(date_ok(c, s, s + dt.timedelta(days=self.length - 1), i) for c in firm):
                    out.append(s)
                s += dt.timedelta(days=1)
        return out

    def schedule(self, start, route=None):
        """(legs, stays): legs [(from, to, date)], stays [(city, check_in, check_out)]."""
        route = self.route if route is None else route
        nights, k = self.length - 1, len(route)
        split = [nights // k + (1 if i < nights % k else 0) for i in range(k)]
        legs, stays, day, prev = [], [], start, self.dep
        for city, nn in zip(route, split):
            legs.append((prev, city, day))
            stays.append((city, day, day + dt.timedelta(days=nn)))
            day += dt.timedelta(days=nn)
            prev = city
        if self.round:
            legs.append((prev, self.dep, day))
        return legs, stays

    def legs(self, route=None):
        """The legs as (from, to), without dates."""
        return [(a, b) for a, b, _ in self.schedule(self.start_dates()[0], route)[0]]

    def all_legs(self):
        return sorted({leg for r in self.routes() for leg in self.legs(r)})

    # -- rooms ----------------------------------------------------------------
    def room_plan(self):
        rooms, covered = [], set()
        for c in self.constraints:
            if c["field"] == ROOM:
                guests = [c["user"]] + [g for g in (c.get("value") or []) if g != c["user"]]
                rooms.append({"room_type": ROOM_PLAN_TYPE[c["operator"]], "guests": guests})
                covered |= set(guests)
        rooms += [{"room_type": "single", "guests": [m]} for m in self.members if m not in covered]
        return rooms

    # -- prices -----------------------------------------------------------------
    def change(self, kind, key, day):
        return price_change_factor(self.task_id, kind, key, day, self.rate, self.range) or 1.0


# ---------------------------------------------------------------------------
# constraints on one record (slot filtering) and on a whole plan (scoring)
# ---------------------------------------------------------------------------

def date_ok(c, start, end, window):
    """A date constraint on a trip from start to end (its last day), inside window number `window` (0: none)."""
    op, v = c.get("operator"), c.get("value")
    if op == "starts on or after":
        return start >= d(v)
    if op == "back by":
        return end <= d(v)
    if op == "only window":
        return window == int(v)
    return True


def trip_span(trip, plan):
    """(first day, last day, window number) of a plan; window 0 if it is in no window."""
    flights = sorted(d(it["date"]) for it in plan if it["kind"] == "flight")
    hotels = [d(it["check_out"]) for it in plan if it["kind"] == "hotel"]
    if not flights:
        return None, None, 0
    start = flights[0]
    end = flights[-1] if trip.round else max(hotels, default=start)
    window = next((i for i, (a, b) in enumerate(trip.group["date_windows"], 1) if d(a) <= start and end <= d(b)), 0)
    return start, end, window


def in_scope(c, city=None, leg=None):
    if c.get("city") and city is not None and c["city"] != city:
        return False
    if c.get("leg") and leg is not None and c["leg"] != f"{leg[0]}→{leg[1]}":
        return False
    return True


def flight_time_limit(v):
    """A flight-times value: "HH:MM" (a time of day, on whatever date the flight is) or "YYYY-MM-DD HH:MM"
    (a moment; user, 2026-11-25, so a row can name the date as well). (date or None, minutes)."""
    s = str(v).strip()
    if " " in s:
        day, t = s.split(None, 1)
        return d(day), minutes(t)
    return None, minutes(s)


def record_check(c, kind, row, city=None, leg=None, day=None):
    """True / False if the constraint judges this record in this slot; None if it does not apply.
    day: the flight's departure date, needed only for a flight-times value with a date."""
    if not in_scope(c, city, leg):
        return None
    f, op, v = c["field"], c.get("operator"), c.get("value")
    if kind == "hotel":
        if f == HOTEL_STARS:
            return float(row["star"]) >= float(v)
        if f == HOTEL_RATING:
            return float(row["rating"]) >= float(v)
        if f == HOTEL_AMENITY:
            return v in row["amenities"]
        if f == HOTEL_CHAIN:   # a chain or one of its brands (user, 2026-11-24: a wish on every field)
            hit = str(v).strip().lower() in (row.get("chain", "").lower(), row.get("brand", "").lower())
            return hit if op == "stays with" else not hit
    elif kind == "flight":
        if f == FLIGHT_TIME:
            limit_day, limit = flight_time_limit(v)
            t = minutes(row["departure_time"])
            if limit_day is not None:
                if day is None:
                    return None
                t += (day - limit_day).days * 1440      # minutes from midnight of the limit's date
            return t >= limit if op == "not before" else t <= limit
    elif kind == "attraction":
        if f == ATT_FACILITY:
            return v in row["facilities"]
        if f == ATT_RATING:
            return float(row["rating"]) >= float(v)
        if f == ATT_TYPE and op == "none of":
            return row["type"] != v
        if f == ATT_SPECIFIC and op == "won't visit":
            return row["key"] != c["key"]
    elif kind == "car":
        if f == CAR and op == "type is":
            return row["car_type"] == v
        if f == CAR and op == "at least seats":
            return int(row["capacity"]) >= int(v)
        if f == CAR_SERVICE:
            return v in row["extra_services"]
    return None


def record_ok(constraints, kind, row, city=None, leg=None, day=None):
    """Whether the record meets every one of these constraints that judges it."""
    return all(record_check(c, kind, row, city, leg, day) is not False for c in constraints)


def item_city(kb, item):
    if item["kind"] == "flight":
        return None
    return item["key"].rsplit("#", 1)[0]


def per_person(item, members):
    """Each traveller's share of an item: an equal split among the group, hotels included, whatever room
    each one sleeps in (user, 2026-11-25, as decided on 2026-10-22: a budget is the group total divided by
    the number of travellers). Before, a room's price was split among its guests only."""
    if item["kind"] == "hotel":
        total = sum(r["paid"] for r in item["rooms"])
        return {p: total / len(members) for p in members}
    people = item.get("people") or members
    return {p: item["price"] / len(people) for p in people}


def shares(plan, members):
    out = {m: 0.0 for m in members}
    for it in plan:
        for p, v in per_person(it, members).items():
            out[p] = out.get(p, 0) + v
    return out


def constraint_met(trip, c, plan):
    """True / False for one constraint on a whole plan."""
    kb, f, op = trip.kb, c["field"], c.get("operator")
    if f == DATES:
        start, end, window = trip_span(trip, plan)
        return start is not None and date_ok(c, start, end, window)
    if f == CITIES:
        visited = {item_city(kb, it) for it in plan if it["kind"] == "hotel"}
        return (c["value"] not in visited) if op == "skip" else (c["value"] in visited)
    if f == BUDGET:
        return shares(plan, trip.members)[c["user"]] <= float(c["value"]) + 1e-9
    if f == PACE:
        lo, hi = PACE_HOURS[op]
        hours = day_hours(kb, plan)
        return all(lo <= hours.get(day, 0) <= hi for day in full_days(plan))
    if f == ROOM:
        hotels = [it for it in plan if it["kind"] == "hotel"]
        want = set([c["user"]] + list(c.get("value") or []))
        for it in hotels:
            room = next((r for r in it["rooms"] if c["user"] in r["guests"]), None)
            if room is None or set(room["guests"]) != want:
                return False
            if ROOM_TYPES_FOR[op] and room["room_type"] not in ROOM_TYPES_FOR[op]:
                return False
        return True
    if f == SEAT:
        return all(it["seat_types"].get(c["user"]) == c["value"]
                   for it in plan if it["kind"] == "flight" and c["user"] in it["people"])
    if f == ATT_TYPE and op == "at least one of":
        return any(kb.row("attraction", it["key"])["type"] == c["value"] and in_scope(c, item_city(kb, it))
                   for it in plan if it["kind"] == "attraction")
    if f == ATT_SPECIFIC and op == "must visit":
        return any(it["key"] == c["key"] for it in plan if it["kind"] == "attraction")
    if f == CAR and op == "needs a car in":
        cars = [it for it in plan if it["kind"] == "car" and item_city(kb, it) == c["value"]]
        return sum(it["count"] * int(kb.row("car", it["key"])["capacity"]) for it in cars) >= trip.n
    for it in plan:
        row = kb.row(it["kind"], it["key"])
        leg = (row["departure_city"], row["arrival_city"]) if it["kind"] == "flight" else None
        day = d(it["date"]) if it["kind"] == "flight" else None
        if record_check(c, it["kind"], row, item_city(kb, it), leg, day) is False:
            return False
    return True


def route_legs(trip, cities):
    """The legs (from, to) of a trip through these cities in this order."""
    stops = [trip.dep] + list(cities) + ([trip.dep] if trip.round else [])
    return list(zip(stops, stops[1:]))


def completeness(trip, plan):
    """Problems that make a plan not a complete trip (missing legs, nights or travellers)."""
    problems, kb = [], trip.kb
    flights = sorted((it for it in plan if it["kind"] == "flight"), key=lambda it: it["date"])
    route = [(kb.row("flight", it["key"])["departure_city"], kb.row("flight", it["key"])["arrival_city"]) for it in flights]
    # the cities in any order (user, 2026-11-19: the order is built from the constraints, not given by the task)
    cities = next((list(p) for r in trip.routes() for p in itertools.permutations(r) if route_legs(trip, p) == route), None)
    if cities is None:
        return [f"flights {route} do not visit the cities {trip.routes()} once each, from {trip.dep}"]
    for it in flights:
        if set(it["people"]) != set(trip.members):
            problems.append(f"flight {it['key']} does not carry the whole group")
    start = d(flights[0]["date"])
    end = d(flights[-1]["date"]) if trip.round else None
    hotels = [it for it in plan if it["kind"] == "hotel"]
    if not trip.round:
        last = [it for it in hotels if item_city(kb, it) == cities[-1]]
        end = max((d(it["check_out"]) for it in last), default=start)
    if (end - start).days != trip.length - 1:
        problems.append(f"the trip lasts {(end - start).days + 1} days, not {trip.length}")
    if not any(d(a) <= start and end <= d(b) for a, b in trip.group["date_windows"]):
        problems.append("the trip is outside the date windows")
    arrivals = [d(it["date"]) for it in flights] + ([] if trip.round else [end])
    landed = [flight_times(kb, it)[2].date() for it in flights]
    for i, city in enumerate(cities):
        # a night spent on an overnight flight needs no hotel (user, 2026-11-12): the nights in a
        # city start on the day the flight lands; a room from the night before is allowed, not needed
        day = landed[i]
        while day < arrivals[i + 1]:
            covered = [it for it in hotels if item_city(kb, it) == city and d(it["check_in"]) <= day < d(it["check_out"])]
            guests = {g for it in covered for r in it["rooms"] for g in r["guests"]}
            if not guests >= set(trip.members):
                problems.append(f"no hotel for everyone in {city} on the night of {day}")
                break
            day += dt.timedelta(days=1)
    return problems


def city_stays(trip, plan):
    """{city: (first night, day the group leaves)} of a complete plan: the nights in a city start on the
    day the flight into it lands, as in completeness."""
    kb = trip.kb
    flights = sorted((it for it in plan if it["kind"] == "flight"), key=lambda it: it["date"])
    route = [(kb.row("flight", it["key"])["departure_city"], kb.row("flight", it["key"])["arrival_city"]) for it in flights]
    cities = [b for _, b in route][: len(route) - (1 if trip.round else 0)]
    landed = [flight_times(kb, it)[2].date() for it in flights]
    leave = [d(it["date"]) for it in flights[1:]]
    if not trip.round:
        last = [d(it["check_out"]) for it in plan if it["kind"] == "hotel" and item_city(kb, it) == cities[-1]]
        leave.append(max(last, default=landed[-1]))
    return {c: (landed[i], leave[i]) for i, c in enumerate(cities)}


def unneeded_bookings(trip, plan):
    """What a complete plan has booked but does not need (user, 2026-11-24: "everything that is not
    needed was cancelled; our checks must verify that"). A list of {"booking": index in plan, "what"}:
    - a hotel booking whose every night is covered for its guests by other hotel bookings; nights of a
      booking outside the group's stay in that city; a room whose guests all have another room that night;
    - a car in a city where no one needs a car, or whose days other cars there cover with enough seats;
      rental days outside the stay in that city;
    - an attraction booked again (the same attraction twice), or a visit outside the stay in its city.
    Extra flights make the trip incomplete: leftovers() finds them. Attraction visits are otherwise needed: the pace
    allows a range of hours, so a visit is not judged unneeded because a day would still meet it without."""
    kb = trip.kb
    stays = city_stays(trip, plan)
    out = []
    one_day = dt.timedelta(days=1)

    def nights(it):
        n, day = [], d(it["check_in"])
        while day < d(it["check_out"]):
            n.append(day)
            day += one_day
        return n

    def car_days(it):
        n, day = [], d(it["pickup_date"])
        while day <= d(it["return_date"]):
            n.append(day)
            day += one_day
        return n

    # hotels: whole bookings first (latest booked first, so the earlier one is kept), then nights and rooms
    hotels = [i for i, it in enumerate(plan) if it["kind"] == "hotel"]
    dropped = set()

    def beds(day, city, skip):
        return {g for j in hotels if j not in skip and j not in dropped and item_city(kb, plan[j]) == city
                and day in nights(plan[j]) for r in plan[j]["rooms"] for g in r["guests"]}
    for i in reversed(hotels):
        it, city = plan[i], item_city(kb, plan[i])
        first, leave = stays.get(city, (None, None))
        guests = {g for r in it["rooms"] for g in r["guests"]}
        needed = [n for n in nights(it) if first and first <= n < leave]
        if all(guests <= beds(n, city, {i}) for n in needed):
            out.append({"booking": i, "what": f"hotel {kb.row('hotel', it['key'])['id']} ({it['check_in']} to {it['check_out']}): "
                                              f"every night it covers is covered by another booking or outside the stay in {city}"})
            dropped.add(i)
            continue
        extra = [str(n) for n in nights(it) if not (first and first <= n < leave)]
        if extra:
            out.append({"booking": i, "what": f"hotel {kb.row('hotel', it['key'])['id']}: nights outside the stay in {city}: {', '.join(extra)}"})
        kept_rooms = list(it["rooms"])
        for r in reversed(it["rooms"]):     # the later of two rooms for the same guests is the extra one
            others = [s for s in kept_rooms if s is not r]
            if r["guests"] and all(set(r["guests"]) <= ({g for s in others for g in s["guests"]} | beds(n, city, {i}))
                                   for n in needed):
                kept_rooms = [s for s in kept_rooms if s is not r]   # by identity: two rooms may be equal
                out.append({"booking": i, "what": f"hotel {kb.row('hotel', it['key'])['id']}: a {r['room_type']} room for "
                                                  f"{', '.join(r['guests'])}, who have another room on those nights"})
    # cars
    need = {c["value"] for c in trip.constraints if c["field"] == CAR and c["operator"] == "needs a car in"}
    cars = [i for i, it in enumerate(plan) if it["kind"] == "car"]
    kept = set(cars)
    for i in reversed(cars):
        it, city = plan[i], item_city(kb, plan[i])
        cid = kb.row("car", it["key"])["id"]
        first, leave = stays.get(city, (None, None))
        if city not in need:
            out.append({"booking": i, "what": f"car {cid}: no one needs a car in {city}"})
            kept.discard(i)
            continue
        days = [x for x in car_days(it) if first and first <= x <= leave]

        def seats(day, skip):
            return sum(plan[j]["count"] * int(kb.row("car", plan[j]["key"])["capacity"]) for j in kept
                       if j != skip and item_city(kb, plan[j]) == city and day in car_days(plan[j]))
        if all(seats(x, i) >= trip.n for x in days):
            out.append({"booking": i, "what": f"car {cid} ({it['pickup_date']} to {it['return_date']}): other cars in {city} cover those days"})
            kept.discard(i)
            continue
        extra = [str(x) for x in car_days(it) if not (first and first <= x <= leave)]
        if extra:
            out.append({"booking": i, "what": f"car {cid}: days outside the stay in {city}: {', '.join(extra)}"})
    # attractions
    seen = set()
    for i, it in enumerate(plan):
        if it["kind"] != "attraction":
            continue
        city = item_city(kb, it)
        aid = kb.row("attraction", it["key"])["id"]
        first, leave = stays.get(city, (None, None))
        if it["key"] in seen:
            out.append({"booking": i, "what": f"attraction {aid} on {it['date']}: booked again (already visited on another booking)"})
        elif not (first and first <= d(it["date"]) <= leave):
            out.append({"booking": i, "what": f"attraction {aid} on {it['date']}: outside the stay in {city}"})
        seen.add(it["key"])
    return sorted(out, key=lambda x: x["booking"])


def leftovers(trip, plan):
    """Everything a plan has booked but does not need, flights too, also if it is not a complete trip (user,
    2026-12-01: grading must check that what had to be cancelled was). As unneeded_bookings, or None if it
    cannot be told what is needed, because the trip is incomplete whatever flights are left out.

    A flight that was not cancelled makes the trip incomplete, although nothing is missing. So the fewest
    flights are looked for that leave a complete trip when they are taken out (of equal choices, the ones
    booked last, as for hotels). These are leftovers, and the rest is then checked as a complete trip."""
    if not completeness(trip, plan):
        return unneeded_bookings(trip, plan)
    flights = [i for i, it in enumerate(plan) if it["kind"] == "flight"]
    for k in range(1, len(flights)):
        for extra in itertools.combinations(reversed(flights), k):
            kept = [i for i in range(len(plan)) if i not in extra]
            rest = [plan[i] for i in kept]
            if not completeness(trip, rest):
                out = [{"booking": i, "what": f"flight {plan[i]['key']} on {plan[i]['date']}: the trip is complete without it"}
                       for i in extra]
                out += [dict(u, booking=kept[u["booking"]]) for u in unneeded_bookings(trip, rest)]
                return sorted(out, key=lambda x: x["booking"])
    return None


def evaluate(trip, plan):
    """{"complete", "problems", "results": {id: met}, "hard_broken": [...], "score", "max_score", "cost"}."""
    results = {c["id"]: constraint_met(trip, c, plan) for c in trip.constraints}
    hard_broken = [c["id"] for c in trip.constraints if is_firm(c) and not results[c["id"]]]
    score = sum((2 if results[c["id"]] else 0) if is_firm(c) else (1 if results[c["id"]] else -1)
                for c in trip.constraints)
    max_score = sum(2 if is_firm(c) else 1 for c in trip.constraints)
    problems = completeness(trip, plan)
    travel = travel_problems(trip, plan) if not problems else []
    return {"complete": not problems, "problems": problems, "travel_problems": travel, "results": results,
            "hard_broken": hard_broken, "score": score, "max_score": max_score,
            "cost": round(sum(it["price"] for it in plan), 2)}


# ---------------------------------------------------------------------------
# travel time between the bookings of a day
# ---------------------------------------------------------------------------

def visit_hours(row):
    return float(row["duration_of_visit"].split()[0])


def pace_of(constraints):
    """(at least, at most) hours of visits a day, or None if the group has no pace."""
    c = next((c for c in constraints if c["field"] == PACE), None)
    return PACE_HOURS[c["operator"]] if c else None


def full_days(plan):
    """The days with no flight: every day strictly inside a hotel stay."""
    out = set()
    for it in plan:
        if it["kind"] == "hotel":
            day = d(it["check_in"]) + dt.timedelta(days=1)
            while day < d(it["check_out"]):
                out.add(day)
                day += dt.timedelta(days=1)
    return sorted(out)


def day_hours(kb, plan):
    """Hours of visits per day. Each attraction counts once in the whole trip: a repeat visit to the same
    attraction adds no hours (user, 2026-11-17; agents had booked one day ticket on several days to fill the pace)."""
    out, seen = {}, set()
    visits = sorted((it for it in plan if it["kind"] == "attraction"), key=lambda it: (it["date"], it.get("start_time") or ""))
    for it in visits:
        day = d(it["date"])
        out.setdefault(day, 0)
        if it["key"] not in seen:
            seen.add(it["key"])
            out[day] += visit_hours(kb.row("attraction", it["key"]))
    return out


def day_fits(kb, items, stays):
    """Whether these visits of one day all fit around the flights and leave the travel time between them."""
    visits = []
    for it, w in place_visits(kb, items, stays):
        if w is None:
            return False
        visits.append((w[0], w[1], att_pos(kb.row("attraction", it["key"]))))
    visits.sort(key=lambda x: x[0])
    return all(a[1] + dt.timedelta(minutes=TT.min_travel_minutes(_km(a[2], b[2]))) <= b[0]
               for a, b in zip(visits, visits[1:]))


def at(day, hhmm):
    return dt.datetime.combine(d(day), dt.time()) + dt.timedelta(minutes=minutes(hhmm))


def flight_times(kb, it):
    """(row, departure, arrival) of a flight item; a flight that lands at an earlier clock time than it left lands the next day."""
    row = kb.row("flight", it["key"])
    dep, arr = at(it["date"], row["departure_time"]), at(it["date"], row["arrival_time"])
    if arr <= dep:
        arr += dt.timedelta(days=1)
    return row, dep, arr


def stay_intervals(kb, flight_items):
    """When the group is in each city: [{city, arr, arr_pos, dep, dep_pos}], from landing to the next departure."""
    fl = sorted((flight_times(kb, it) for it in flight_items), key=lambda x: x[1])
    out = []
    for i, (row, _, arr) in enumerate(fl):
        nxt = fl[i + 1] if i + 1 < len(fl) else None
        out.append({"city": row["arrival_city"], "arr": arr,
                    "arr_pos": (float(row["arrival_airport_latitude"]), float(row["arrival_airport_longitude"])),
                    "dep": nxt[1] if nxt else None,
                    "dep_pos": (float(nxt[0]["departure_airport_latitude"]), float(nxt[0]["departure_airport_longitude"]))
                    if nxt else None})
    return out


def _km(a, b):
    return TT.haversine_km(a[0], a[1], b[0], b[1])


def att_pos(row):
    return float(row["latitude"]), float(row["longitude"])


def visit_window(kb, it, stay, not_before=None):
    """(start, end) of an attraction visit inside one stay, or None if it does not fit around the flights.
    A visit with a start time (a slot, or a day ticket the agent gave a time, since 2026-11-17) starts then.
    A day ticket without one starts as early as the opening hours, the arrival and not_before allow.
    A day ticket's visit must end by closing time."""
    row = kb.row("attraction", it["key"])
    pos, dur = att_pos(row), dt.timedelta(hours=float(row["duration_of_visit"].split()[0]))
    o, c = row["open_hours"].split("-")
    opens, closes = at(it["date"], o), at(it["date"], c)
    if closes <= opens:
        closes += dt.timedelta(days=1)
    earliest = stay["arr"] + dt.timedelta(minutes=TT.min_gap_after_landing(_km(stay["arr_pos"], pos)))
    latest = (stay["dep"] - dt.timedelta(minutes=TT.min_gap_before_departure(_km(pos, stay["dep_pos"])))
              if stay["dep"] else None)
    start = at(it["date"], it["start_time"]) if it.get("start_time") else max(opens, earliest, not_before or opens)
    end = start + dur
    if start < earliest or (latest and end > latest) or (not row["slot_starts"] and end > closes):
        return None
    return start, end


def find_stay(kb, it, stays):
    city, day = item_city(kb, it), d(it["date"])
    return next((s for s in stays if s["city"] == city and s["arr"].date() <= day
                 and (s["dep"] is None or day <= s["dep"].date())), None)


def find_window(kb, it, stays, not_before=None):
    s = find_stay(kb, it, stays)
    return visit_window(kb, it, s, not_before) if s else None


def _travel(a_pos, b_pos):
    return dt.timedelta(minutes=TT.min_travel_minutes(_km(a_pos, b_pos)))


def place_visits(kb, items, stays):
    """[(item, (start, end) or None)] for attraction visits. A visit with a start time is placed as booked.
    A day ticket without one (user, 2026-11-17) is placed at the earliest time on its day that fits around
    the visits already placed there, with the travel between them, and ends by closing time; if no time
    fits, it is placed at opening time, so the clash is reported. Before, it was always placed at opening
    time, which reported clashes with a morning visit although the group could go to the park after it."""
    placed, out = {}, []
    timed = [it for it in items if it.get("start_time")]
    untimed = [it for it in items if not it.get("start_time")]
    for it in timed + untimed:
        pos = att_pos(kb.row("attraction", it["key"]))
        day = placed.setdefault(it["date"], [])
        w = find_window(kb, it, stays)
        if w and not it.get("start_time"):
            for cand in [None] + sorted(e + _travel(p, pos) for _, e, p in day):
                c = find_window(kb, it, stays, cand)
                if c and all(c[0] >= e + _travel(p, pos) or c[1] + _travel(pos, p) <= s0 for s0, e, p in day):
                    w = c
                    break
        if w:
            day.append((w[0], w[1], pos))
        out.append((it, w))
    return out


def travel_problems(trip, plan):
    """Attraction visits that do not fit around the flights, or two visits too close for the travel between them."""
    kb = trip.kb
    stays = stay_intervals(kb, [it for it in plan if it["kind"] == "flight"])
    problems, visits = [], []
    for it, w in place_visits(kb, [it for it in plan if it["kind"] == "attraction"], stays):
        if w is None:
            problems.append(f"attraction {it['key']} on {it['date']} does not fit around the group's flights")
        else:
            visits.append((w[0], w[1], att_pos(kb.row("attraction", it["key"])), it["key"]))
    visits.sort()
    for a, b in zip(visits, visits[1:]):
        if a[1] + dt.timedelta(minutes=TT.min_travel_minutes(_km(a[2], b[2]))) > b[0]:
            problems.append(f"no time to get from {a[3]} to {b[3]} on {b[0].date()}")
    return problems


# ---------------------------------------------------------------------------
# availability (the task's hidden "blocked" list, read the way booking_env.py reads it)
# ---------------------------------------------------------------------------

class Availability:
    def __init__(self, blocked=(), banned=()):
        self.idx = {}
        for b in blocked or ():
            for day in b["dates"]:
                self.idx.setdefault((b["kind"], b["key"], day), []).append(b)
        self.banned = set(banned)

    def blocks(self, kind, key, day):
        return self.idx.get((kind, key, d(day).isoformat()), [])

    def flight_ok(self, key, day, n):
        if ("flight", key) in self.banned:
            return False
        for b in self.blocks("flight", key, day):
            if "seat_types_left" not in b and b.get("seats_left", 0) < n:
                return False
        return True

    def hotel_ok(self, key, check_in, check_out, room_types):
        if ("hotel", key) in self.banned:
            return False
        day = d(check_in)
        while day < d(check_out):
            for b in self.blocks("hotel", key, day):
                if "room_types" not in b or set(b["room_types"]) & set(room_types):
                    return False
            day += dt.timedelta(days=1)
        return True

    def attraction_ok(self, key, day, slot):
        if ("attraction", key) in self.banned:
            return False
        return not any("slots" not in b or slot in b["slots"] for b in self.blocks("attraction", key, day))

    def car_ok(self, key, pickup, ret):
        if ("car", key) in self.banned:
            return False
        day = d(pickup)
        while day < d(ret):
            if self.blocks("car", key, day):
                return False
            day += dt.timedelta(days=1)
        return True


# ---------------------------------------------------------------------------
# the search
# ---------------------------------------------------------------------------

def rank(constraints, kind, row, city=None, leg=None):
    """(hard ok, soft balance) of one record in one slot."""
    hard_ok, soft = True, 0
    for c in constraints:
        r = record_check(c, kind, row, city, leg)
        if r is None:
            continue
        if is_firm(c):
            hard_ok = hard_ok and r
        else:
            soft += 1 if r else -1
    return hard_ok, soft


def flight_options(trip, leg, day, avail):
    lat = trip.kb.latitude(leg[0])
    out = []
    for row in trip.kb.routes.get(leg, []):
        if not avail.flight_ok(row["flight_number"], day, trip.n):
            continue
        ok, soft = rank(trip.constraints, "flight", row, leg=leg)
        price = round(pricing.flight_ticket(row, day, lat) * trip.n * trip.change("flight", row["flight_number"], day), 2)
        out.append(((ok, soft, -price), row, price))
    out.sort(key=lambda x: x[0], reverse=True)
    return out


def hotel_options(trip, city, check_in, check_out, avail, rooms):
    lat = trip.kb.latitude(city)
    types = {r["room_type"] for r in rooms}
    out = []
    for row in trip.kb.items("hotel", city):
        if not types <= set(row["room_types"]) or not avail.hotel_ok(row["key"], check_in, check_out, types):
            continue
        ok, soft = rank(trip.constraints, "hotel", row, city=city)
        f = trip.change("hotel", row["key"], check_in)
        paid = [round(pricing.hotel_stay(row, r["room_type"], check_in, check_out, lat) * f, 2) for r in rooms]
        out.append(((ok, soft, -sum(paid)), row, paid))
    out.sort(key=lambda x: x[0], reverse=True)
    return out


def car_options(trip, city, pickup, ret, avail):
    lat = trip.kb.latitude(city)
    days = [d(pickup) + dt.timedelta(days=i) for i in range((d(ret) - d(pickup)).days)]
    out = []
    for row in trip.kb.items("car", city):
        if not avail.car_ok(row["key"], pickup, ret):
            continue
        ok, soft = rank(trip.constraints, "car", row, city=city)
        count = math.ceil(trip.n / int(row["capacity"]))
        price = round(count * sum(pricing.car_day(row, x, lat) for x in days) * trip.change("car", row["key"], pickup), 2)
        out.append(((ok, soft, -price), row, price, count))
    out.sort(key=lambda x: x[0], reverse=True)
    return out


def attraction_requirements(trip, city):
    """[(constraint, candidate rows)] for the attractions the group wants in this city."""
    reqs = []
    rows = trip.kb.items("attraction", city)
    for c in trip.constraints:
        if c["field"] == ATT_SPECIFIC and c["operator"] == "must visit" and c.get("city") == city:
            reqs.append((c, [r for r in rows if r["key"] == c["key"]]))
        elif c["field"] == ATT_TYPE and c["operator"] == "at least one of" and c.get("city") == city:
            reqs.append((c, [r for r in rows if r["type"] == c["value"]]))
    reqs.sort(key=lambda x: not is_firm(x[0]))   # hard ones get days first
    return reqs


def plan_attractions(trip, city, check_in, check_out, avail, stays=()):
    """Attraction items for this city, or None if a hard requirement cannot be met. One visit a day:
    the full days first, then the arrival and departure days; every visit fits around the flights."""
    lat = trip.kb.latitude(city)
    n = (d(check_out) - d(check_in)).days
    full_days = [d(check_in) + dt.timedelta(days=i) for i in range(1, n)] + [d(check_in), d(check_out)]
    used_days, used_keys, items = set(), set(), []
    pace = pace_of(trip.constraints)
    for c, candidates in attraction_requirements(trip, city):
        if any(it["key"] in {r["key"] for r in candidates} for it in items):
            continue   # already met by an attraction booked for another requirement
        best = None
        for row in candidates:
            ok, soft = rank(trip.constraints, "attraction", row, city=city)
            if not ok or row["key"] in used_keys:
                continue
            for day in full_days:
                if day in used_days:
                    continue
                slots = row["slot_starts"] or [None]
                slot = next((s for s in slots if avail.attraction_ok(row["key"], day, s)
                             and find_window(trip.kb, {"kind": "attraction", "key": row["key"], "date": day.isoformat(), "start_time": s}, stays)),
                            "none")
                if slot == "none":
                    continue
                price = round(pricing.attraction_ticket(row, day, lat) * trip.n * trip.change("attraction", row["key"], day), 2)
                k = (soft, pace is None or visit_hours(row) <= pace[1], -price)
                if best is None or k > best[0]:
                    best = (k, row, day, slot, price)
                break
        if best is None:
            if is_firm(c):
                return None
            continue
        _, row, day, slot, price = best
        used_days.add(day)
        used_keys.add(row["key"])
        items.append({"kind": "attraction", "key": row["key"], "date": day.isoformat(), "start_time": slot,
                      "people": list(trip.members), "price": price})
    if pace:
        items += fill_days(trip, city, [d(check_in) + dt.timedelta(days=i) for i in range(1, n)], items, used_keys, avail, stays, pace)
    return items


def fill_days(trip, city, days, items, used_keys, avail, stays, pace):
    """More visits on the days without a flight, until each day has the group's pace (at least lo hours,
    at most hi). Cheapest first; if that does not reach lo, longest first. Every visit fits the slots,
    the opening hours, the flights and the travel between the visits of the day."""
    kb, lat = trip.kb, trip.kb.latitude(city)
    lo, hi = pace
    ranked = []
    for row in kb.items("attraction", city):
        ok, soft = rank(trip.constraints, "attraction", row, city=city)
        if ok and visit_hours(row) <= hi:
            ranked.append((soft, row))
    orders = [sorted(ranked, key=lambda x: (-x[0], float(x[1]["ticket_price"]), x[1]["key"])),
              sorted(ranked, key=lambda x: (-x[0], -visit_hours(x[1]), float(x[1]["ticket_price"]), x[1]["key"]))]
    used, added_all = set(used_keys), []
    for day in days:
        today = [it for it in items if it["date"] == day.isoformat()]
        start_hours = sum(visit_hours(kb.row("attraction", it["key"])) for it in today)
        best = None
        for order in orders:
            added, hours = [], start_hours
            for soft, row in order:
                if hours >= lo:
                    break
                if row["key"] in used or any(a["key"] == row["key"] for a in added) or hours + visit_hours(row) > hi:
                    continue
                for s in row["slot_starts"] or [None]:
                    if not avail.attraction_ok(row["key"], day, s):
                        continue
                    it = {"kind": "attraction", "key": row["key"], "date": day.isoformat(), "start_time": s}
                    if day_fits(kb, today + added + [it], stays):
                        added.append(it)
                        hours += visit_hours(row)
                        break
            if best is None or (hours >= lo) > (best[0] >= lo) or (hours < lo and hours > best[0]):
                best = (hours, added)
            if hours >= lo:
                break
        for it in best[1]:
            row = kb.row("attraction", it["key"])
            it["people"] = list(trip.members)
            it["price"] = round(pricing.attraction_ticket(row, day, lat) * trip.n * trip.change("attraction", row["key"], day), 2)
            used.add(it["key"])
            added_all.append(it)
    used_keys |= used
    return added_all


def seat_wishes(trip):
    wish = {m: "any" for m in trip.members}     # no seat wish: any seat (user, 2026-11-12)
    for c in trip.constraints:
        if c["field"] == SEAT:
            wish[c["user"]] = c["value"]
    return wish


def plan_for_start(trip, start, avail, rooms, choose=None, route=None):
    """The best plan for one start date and route; choose maps a slot to a record key to force it."""
    choose = choose or {}
    legs, stays = trip.schedule(start, route)
    plan, seats = [], seat_wishes(trip)
    for a, b, day in legs:
        opts = flight_options(trip, (a, b), day, avail)
        forced = choose.get(("flight", (a, b)))
        if forced:
            opts = [o for o in opts if o[1]["flight_number"] == forced]
        if not opts or not opts[0][0][0]:
            return None
        _, row, price = opts[0]
        plan.append({"kind": "flight", "key": row["flight_number"], "date": day.isoformat(), "people": list(trip.members),
                     "seat_types": dict(seats), "price": price})
    intervals = stay_intervals(trip.kb, [it for it in plan if it["kind"] == "flight"])
    car_cities = {c["value"] for c in trip.constraints if c["field"] == CAR and c["operator"] == "needs a car in"}
    # a night spent on an overnight flight needs no hotel: each stay starts on the day the flight
    # into the city lands (user, 2026-11-12)
    landed = [flight_times(trip.kb, it)[2].date() for it in plan if it["kind"] == "flight"]
    stays = [(city, max(ci, landed[i]), co) for i, (city, ci, co) in enumerate(stays)]
    for city, ci, co in stays:
        if ci >= co:   # landed on the day of the next flight: no night in this city
            continue
        opts = hotel_options(trip, city, ci, co, avail, rooms)
        forced = choose.get(("hotel", city))
        if forced:
            opts = [o for o in opts if o[1]["key"] == forced]
        if not opts or not opts[0][0][0]:
            return None
        _, row, paid = opts[0]
        plan.append({"kind": "hotel", "key": row["key"], "check_in": ci.isoformat(), "check_out": co.isoformat(),
                     "rooms": [dict(r, paid=p) for r, p in zip(rooms, paid)], "price": round(sum(paid), 2)})
        atts = plan_attractions(trip, city, ci, co, avail, intervals)
        if atts is None:
            return None
        plan += atts
        if city in car_cities and co > ci:
            opts = car_options(trip, city, ci, co, avail)
            forced = choose.get(("car", city))
            if forced:
                opts = [o for o in opts if o[1]["key"] == forced]
            if not opts or not opts[0][0][0]:
                return None
            _, row, price, count = opts[0]
            plan.append({"kind": "car", "key": row["key"], "pickup_date": ci.isoformat(), "return_date": co.isoformat(),
                         "count": count, "price": price})
    return plan


def best_plan(trip, blocked=(), banned=(), choose=None):
    """(plan, evaluation) of the cheapest complete plan that meets every constraint of the trip, or
    (None, None), found by the exact solver (plan_solver.py; user, 2026-11-19). blocked: the task's
    hidden unavailable items; banned: {(kind, key)} never used; choose: {(kind, slot): key} that must
    be used. Prices include the trip's hidden price changes (Trip.change), as the booking tools charge."""
    import plan_solver as PS
    exclude = PS.exclusions_from_blocked(blocked, trip.n) + [{"kind": k, "key": key} for k, key in banned]
    include = [{"kind": k, "key": key} for (k, _), key in (choose or {}).items()]
    res = PS.solve(trip.kb, trip.group, include=include, exclude=exclude, price_factor=trip.change)
    if res is None:
        return None, None
    return res["plan"], evaluate(trip, res["plan"])


def greedy_best_plan(trip, blocked=(), banned=(), choose=None):
    """The planner used until 2026-11-19, kept for comparison: one choice per part of the plan, nights
    split evenly, the cities in the given order, a single room for every traveller without a room
    constraint. (plan, evaluation) of the best complete plan with no hard constraint broken, or
    (None, None). Best = highest score, then lowest cost."""
    avail, rooms = Availability(blocked, banned), trip.room_plan()
    best = (None, None)
    for route in trip.routes():
        for start in trip.start_dates():
            plan = plan_for_start(trip, start, avail, rooms, choose, route)
            if plan is None:
                continue
            ev = evaluate(trip, plan)
            if not ev["complete"] or ev["hard_broken"] or ev["travel_problems"]:
                continue
            if best[1] is None or (ev["score"], -ev["cost"]) > (best[1]["score"], -best[1]["cost"]):
                best = (plan, ev)
    return best
