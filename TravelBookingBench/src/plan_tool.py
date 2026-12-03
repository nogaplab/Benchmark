"""
plan_tool.py — the agent's planner tool, plan_trip (user, 2026-11-23): reading and checking what the
agent writes, and showing the plan. The search itself is plan_solver.py; the tool is called through
booking_env.BookingEnv.plan_trip. Decisions: BOOKING_LAYER_PLAN.md, "Planner tool for the agent".

The input (decided 2026-11-19): the agent names the group, and the trip frame comes from the group's
request (departure city, cities, trip type and length, date windows, travellers). Nothing else is
taken from the task: every requirement comes from the agent's rows, and the tool sees no hidden data
(availability, promotions, price changes). What the agent writes:

- constraints: one row per requirement on the booking, in the field catalogue of TASK_GENERATION.md
  6.1 (the first version of the constraint language; a broader one is in TODO.md):
    {"field": ..., "operator": ..., "value": ..., "city": ..., "leg": ...}
  "city" limits a hotel, attraction or car row to one city; "leg" ("Sharjah→Karachi") limits a
  flight-time row to one leg. No row names a traveller (user, 2026-11-25): a row is about the order,
  not about a person. A budget is per person, the total split equally among the travellers; a seat row
  asks for a number of tickets of a seat type on every flight; a room row asks for one room of a kind
  with a number of guests. Seat rows add up, and so do room rows. Inside, the tool gives the seats and
  rooms to the members in order (the solver's form); the plan shows only counts, and the agent puts
  the names in when booking. A flight-time value is "HH:MM" (on whatever date the flight is) or
  "YYYY-MM-DD HH:MM" (a moment, so a row can name the date as well; user, 2026-11-25).
- exclude: "must not include" specs, e.g. what failed when booked; include: "must include" specs, e.g.
  what is booked, with the price paid. Each has "kind" and any of "id", "chain", "city", "dates" or
  "date", "room_type", "seat_type", "start_time"; an include also "check_in", "check_out",
  "pickup_date", "return_date", "rooms", "count", "price".

Every problem in the input is reported at once (PlanInputError); the agent's text is never guessed at.
"""

import datetime as dt
import functools

import planner as P
import pricing
from strings_en import ENV as S

# field -> (operators, what the value is). The catalogue of TASK_GENERATION.md 6.1, as planner.py checks it.
FIELDS = {
    P.BUDGET: ({"at most"}, "amount"),
    P.DATES: ({"starts on or after", "back by", "only window"}, "date or window"),
    P.CITIES: ({"must include", "skip"}, "group city"),
    P.PACE: ({"relaxed", "moderate", "busy"}, None),
    P.FLIGHT_TIME: ({"not before", "not after"}, "time, or date and time"),
    P.SEAT: ({"window", "aisle", "middle"}, "number of tickets"),
    P.HOTEL_STARS: ({"at least"}, "stars"),
    P.HOTEL_RATING: ({"at least"}, "hotel rating"),
    P.HOTEL_AMENITY: ({"must have"}, "amenity"),
    P.HOTEL_CHAIN: ({"stays with", "avoids"}, "chain"),
    P.ROOM: ({"own room", "double", "twin", "family room"}, "number of guests"),
    P.ATT_TYPE: ({"at least one of", "none of"}, "attraction type"),
    P.ATT_SPECIFIC: ({"must visit", "won't visit"}, "attraction id"),
    P.ATT_FACILITY: ({"must have"}, "facility"),
    P.ATT_RATING: ({"at least"}, "attraction rating"),
    P.CAR: ({"needs a car in", "type is", "at least seats"}, "car"),
    P.CAR_SERVICE: ({"must have"}, "car service"),
}
# a room row's operator -> (the solver's operator, the numbers of guests allowed, the default)
ROOM_ROWS = {"own room": ("own room", (1,), 1), "double": ("double with", (2,), 2), "twin": ("twin with", (2,), 2),
             "family room": ("family room with", (2, 3, 4), None)}
CITY_SCOPED = {P.HOTEL_STARS, P.HOTEL_RATING, P.HOTEL_AMENITY, P.HOTEL_CHAIN, P.ATT_TYPE, P.ATT_FACILITY, P.ATT_RATING,
               P.ATT_SPECIFIC, P.CAR, P.CAR_SERVICE}      # rows planner.record_check limits to a city
OPERATOR_ALIASES = {"will not visit": "won't visit", "wont visit": "won't visit"}
KINDS = ("flight", "hotel", "attraction", "car")
SPEC_KEYS = {"kind", "id", "key", "chain", "city", "dates", "date", "room_type", "seat_type", "start_time"}
INCLUDE_KEYS = SPEC_KEYS | {"check_in", "check_out", "pickup_date", "return_date", "rooms", "count", "price"}
LIMIT_KEYS = SPEC_KEYS | {"left"}     # "at most n" (user, 2026-11-26): what a failed booking said is left


class PlanInputError(Exception):
    def __init__(self, problems):
        super().__init__("\n".join(problems))
        self.problems = problems


@functools.lru_cache(maxsize=None)
def vocabulary(kb):
    """Every amenity, facility, car service, car type and attraction type in the data, so a misspelt name
    is caught (checked against the whole data, so the check says nothing about any one city)."""
    return {"amenity": {a for r in kb.all_items("hotel") for a in r["amenities"]},
            "facility": {a for r in kb.all_items("attraction") for a in r["facilities"]},
            "car service": {a for r in kb.all_items("car") for a in r["extra_services"]},
            "car type": {r["car_type"] for r in kb.all_items("car")},
            "attraction type": {r["type"] for r in kb.all_items("attraction")},
            "chain": {x for r in kb.all_items("hotel") for x in (r["chain"], r["brand"]) if x}}


def _day(v):
    try:
        return dt.date.fromisoformat(str(v).strip()).isoformat()
    except ValueError:
        return None


def _hhmm(v):
    try:
        t = dt.datetime.strptime(str(v).strip(), "%H:%M")
        return t.strftime("%H:%M")
    except ValueError:
        return None


def _flight_limit(v):
    """A flight-times value: "HH:MM", or "YYYY-MM-DD HH:MM" (also with a "T"); normalised, or None."""
    text = str(v).strip().replace("T", " ")
    if " " in text:
        day, t = text.split(None, 1)
        return f"{_day(day)} {_hhmm(t)}" if _day(day) and _hhmm(t) else None
    return _hhmm(text)


def _count(v, default=None):
    """A whole number of at least 1 (the default when left out), or None."""
    if v is None:
        return default
    n = _number(v)
    return int(n) if n is not None and n == int(n) and n >= 1 else None


def _number(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


class Reader:
    """Turns the agent's rows and specs into the solver's group, include and exclude."""

    def __init__(self, kb, group):
        self.kb, self.group = kb, group
        self.members = [u["name"] for u in group["users"]]
        self.cities = list(group["cities"])
        self.problems = []

    def bad(self, where, key, **kw):
        self.problems.append(f"{where}: " + S[key].format(**kw))

    def city(self, where, v, group_only=True):
        c = self.kb.city(v) if isinstance(v, str) else None
        if c is None or (group_only and c not in self.cities):
            self.bad(where, "plan_bad_city", value=v, cities=", ".join(self.cities))
            return None
        return c

    def named(self, where, kind, v):
        """A name from the data's vocabulary, matched without regard to case."""
        voc = vocabulary(self.kb)[kind]
        hit = next((x for x in voc if isinstance(v, str) and x.lower() == v.strip().lower()), None)
        if hit is None:
            self.bad(where, "plan_bad_name", kind=kind, value=v)
        return hit

    # -- constraint rows ------------------------------------------------------------
    def row(self, i, r):
        where = S["plan_where_row"].format(n=i + 1)
        if not isinstance(r, dict):
            self.bad(where, "plan_not_object")
            return None
        field = str(r.get("field", "")).strip().lower()
        if field not in FIELDS:
            self.bad(where, "plan_bad_field", value=r.get("field"), fields=", ".join(f'"{f}"' for f in FIELDS))
            return None
        ops, _ = FIELDS[field]
        op = str(r.get("operator", "")).strip().lower()
        op = OPERATOR_ALIASES.get(op, op)
        if field in (P.PACE, P.SEAT) and not op and isinstance(r.get("value"), str):
            op = str(r["value"]).strip().lower()          # the operator may be given as the value
            r = dict(r, value=None)
        if op not in ops:
            self.bad(where, "plan_bad_operator", field=field, value=r.get("operator"), ops=", ".join(f'"{o}"' for o in sorted(ops)))
            return None
        if "traveller" in r:
            self.bad(where, "plan_no_traveller")
        unknown = set(r) - {"field", "operator", "value", "city", "leg", "traveller"}
        if unknown:
            self.bad(where, "plan_unknown_keys", keys=", ".join(sorted(unknown)))
        c = {"field": field, "operator": op, "id": f"row{i + 1}"}
        if r.get("city") is not None:
            if field not in CITY_SCOPED:
                self.bad(where, "plan_no_city_here", field=field)
            else:
                c["city"] = self.city(where, r["city"])
        if r.get("leg") is not None:
            if field != P.FLIGHT_TIME:
                self.bad(where, "plan_no_leg_here", field=field)
            else:
                c["leg"] = self.leg(where, r["leg"])
        v = r.get("value")
        if field == P.BUDGET:
            c["value"] = _number(v)
            if c["value"] is None or c["value"] < 0:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_amount"])
        elif field == P.DATES:
            if op == "only window":
                n = len(self.group["date_windows"])
                if str(v).strip() not in [str(k) for k in range(1, n + 1)]:
                    self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_window"].format(n=n))
                c["value"] = int(v) if str(v).strip().isdigit() else v
            else:
                c["value"] = _day(v)
                if c["value"] is None:
                    self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_date"])
        elif field == P.CITIES:
            c["value"] = self.city(where, v)
        elif field == P.PACE:
            c["value"] = op
        elif field == P.SEAT:
            c["value"], c["count"] = op, _count(v, default=1)
            if c["count"] is None:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_tickets"])
        elif field == P.FLIGHT_TIME:
            c["value"] = _flight_limit(v)
            if c["value"] is None:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_time"])
        elif field in (P.HOTEL_STARS, P.HOTEL_RATING, P.ATT_RATING):
            lo, hi = {P.HOTEL_STARS: (1, 5), P.HOTEL_RATING: (0, 10), P.ATT_RATING: (1, 5)}[field]
            c["value"] = _number(v)
            if c["value"] is None or not lo <= c["value"] <= hi:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_range"].format(lo=lo, hi=hi))
        elif field == P.HOTEL_AMENITY:
            c["value"] = self.named(where, "amenity", v)
        elif field == P.HOTEL_CHAIN:
            c["value"] = self.named(where, "chain", v)
        elif field == P.ATT_FACILITY:
            c["value"] = self.named(where, "facility", v)
        elif field == P.CAR_SERVICE:
            c["value"] = self.named(where, "car service", v)
        elif field == P.ATT_TYPE:
            c["value"] = self.named(where, "attraction type", v)
        elif field == P.ROOM:
            _, allowed, default = ROOM_ROWS[op]
            c["guests"] = _count(v, default)
            if c["guests"] not in allowed:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_guests"].format(
                    room=op, allowed=" or ".join(str(k) for k in allowed)))
        elif field == P.ATT_SPECIFIC:
            kind, row = self.kb.item(str(v).strip()) if v else (None, None)
            if kind != "attraction" or row is None or row["city_name"] not in self.cities:
                self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_attraction"])
            elif c.get("city") and c["city"] != row["city_name"]:
                self.bad(where, "plan_attraction_city", value=v, city=row["city_name"])
            else:
                c.update(value=row["attraction_name"], name=row["attraction_name"], key=row["key"], city=row["city_name"])
        elif field == P.CAR:
            if op == "needs a car in":
                c["value"] = self.city(where, v)
            elif op == "type is":
                c["value"] = self.named(where, "car type", v)
            else:
                n = _number(v)
                c["value"] = int(n) if n is not None and n == int(n) and n > 0 else None
                if c["value"] is None:
                    self.bad(where, "plan_bad_value", field=field, value=v, want=S["plan_want_seats"])
        return c

    def assign(self, rows):
        """The solver's form of the rows: seat and room rows become one constraint per member, given to the
        members in order (the plan shows only counts, so who gets which does not matter); every other row
        goes to the first member, since no row is about one person. {member: [constraints]}."""
        users = {m: [] for m in self.members}
        seats = [c for c in rows if c["field"] == P.SEAT]
        rooms = [c for c in rows if c["field"] == P.ROOM]
        n = len(self.members)
        if sum(c["count"] or 0 for c in seats) > n:
            self.problems.append(S["plan_too_many_seats"].format(k=sum(c["count"] or 0 for c in seats), n=n))
        if sum(c["guests"] or 0 for c in rooms) > n:
            self.problems.append(S["plan_too_many_guests"].format(k=sum(c["guests"] or 0 for c in rooms), n=n))
        if self.problems:
            return users
        i = 0
        for c in seats:
            for _ in range(c["count"]):
                users[self.members[i]].append({"field": P.SEAT, "operator": c["value"], "value": c["value"], "id": c["id"]})
                i += 1
        i = 0
        for c in rooms:
            guests = self.members[i:i + c["guests"]]
            i += c["guests"]
            users[guests[0]].append({"field": P.ROOM, "operator": ROOM_ROWS[c["operator"]][0],
                                     "value": None if c["operator"] == "own room" else guests[1:], "id": c["id"]})
        for c in rows:
            if c["field"] not in (P.SEAT, P.ROOM):
                users[self.members[0]].append(c)
        return users

    def leg(self, where, v):
        text = str(v)
        for sep in ("→", "->", " to ", "-"):
            if sep in text:
                a, b = (x.strip() for x in text.split(sep, 1))
                ca, cb = self.kb.city(a), self.kb.city(b)
                stops = [self.group["departure_city"]] + self.cities
                if ca in stops and cb in stops and ca != cb:
                    return f"{ca}→{cb}"
                break
        self.bad(where, "plan_bad_leg", value=v)
        return None

    # -- include / exclude specs ---------------------------------------------------
    def spec(self, which, i, s):
        where = S["plan_where_spec"].format(which=which, n=i + 1)
        if not isinstance(s, dict):
            self.bad(where, "plan_not_object")
            return None
        allowed = INCLUDE_KEYS if which == "include" else LIMIT_KEYS if which == "limits" else SPEC_KEYS
        unknown = set(s) - allowed
        if unknown:
            self.bad(where, "plan_unknown_keys", keys=", ".join(sorted(unknown)))
        kind = str(s.get("kind", "")).strip().lower()
        if kind not in KINDS:
            self.bad(where, "plan_bad_kind", value=s.get("kind"))
            return None
        out = {"kind": kind}
        ident = s.get("id", s.get("key"))
        if ident is not None:
            ident = str(ident).strip()
            if kind == "flight":
                row = self.kb.flight_by_number.get(ident.upper())
                if row is None:
                    self.bad(where, "plan_bad_id", kind=kind, value=ident)
                else:
                    out["key"] = row["flight_number"]
            else:
                k, row = self.kb.item(ident)
                if k != kind or row is None:
                    self.bad(where, "plan_bad_id", kind=kind, value=ident)
                else:
                    out["key"] = row["key"]
        elif which == "include":
            self.bad(where, "plan_include_needs_id")
        elif which == "limits":
            self.bad(where, "plan_limit_needs_id")
        if s.get("chain") is not None:
            if kind != "hotel":
                self.bad(where, "plan_chain_hotels_only")
            else:
                out["chain"] = self.named(where, "chain", s["chain"])
        if s.get("city") is not None:
            out["city"] = self.city(where, s["city"])
        if which == "exclude" and ident is None and s.get("chain") is None and s.get("city") is None:
            self.bad(where, "plan_exclude_needs_item")
        days = s.get("dates", s.get("date"))
        if days is not None:
            days = [days] if isinstance(days, str) else days
            good = [_day(x) for x in days] if isinstance(days, list) else [None]
            if None in good or not good:
                self.bad(where, "plan_bad_dates", value=s.get("dates", s.get("date")))
            else:
                out["dates"] = good
                if s.get("date") is not None:
                    out["date"] = good[0]
        for k in ("check_in", "check_out", "pickup_date", "return_date"):
            if s.get(k) is not None:
                out[k] = _day(s[k])
                if out[k] is None:
                    self.bad(where, "plan_bad_dates", value=s[k])
        if s.get("start_time") is not None:
            out["start_time"] = _hhmm(s["start_time"])
            if out["start_time"] is None:
                self.bad(where, "plan_bad_time", value=s["start_time"])
        if s.get("room_type") is not None:
            if kind != "hotel" or s["room_type"] not in pricing.ROOM_TYPES:
                self.bad(where, "plan_bad_room_type", value=s["room_type"], types=", ".join(pricing.ROOM_TYPES))
            else:
                out["room_type"] = s["room_type"]
        if s.get("seat_type") is not None:
            if kind != "flight" or s["seat_type"] not in ("window", "middle", "aisle"):
                self.bad(where, "plan_bad_seat_type", value=s["seat_type"])
            else:
                out["seat_type"] = s["seat_type"]
        if s.get("rooms") is not None:
            # each room's guests: how many, or their names (user, 2026-11-25: names are not needed)
            rooms = s["rooms"]
            ok = kind == "hotel" and isinstance(rooms, list) and all(
                isinstance(r, dict) and r.get("room_type") in pricing.ROOM_TYPES
                and ((isinstance(r.get("guests"), list) and all(g in self.members for g in r["guests"]))
                     or (not isinstance(r.get("guests"), list) and _count(r.get("guests")) is not None))
                for r in rooms)
            named = [g for r in rooms if isinstance(r.get("guests"), list) for g in r["guests"]] if ok else []
            counted = sum(_count(r["guests"]) for r in rooms if not isinstance(r.get("guests"), list)) if ok else 0
            if not ok or len(set(named)) != len(named) or len(named) + counted != len(self.members):
                self.bad(where, "plan_bad_rooms", n=len(self.members))
            else:
                left = [m for m in self.members if m not in named]
                out["rooms"] = []
                for r in rooms:
                    if isinstance(r["guests"], list):
                        guests = list(r["guests"])
                    else:
                        guests, left = left[:_count(r["guests"])], left[_count(r["guests"]):]
                    out["rooms"].append({"room_type": r["room_type"], "guests": guests})
        if s.get("count") is not None:
            n = _number(s["count"])
            if kind != "car" or n is None or n < 1 or n != int(n):
                self.bad(where, "plan_bad_count", value=s["count"])
            else:
                out["count"] = int(n)
        if which == "limits":
            n = _number(s.get("left"))
            if n is None or n < 0 or n != int(n):
                self.bad(where, "plan_bad_left", value=s.get("left"))
            else:
                out["left"] = int(n)
        if s.get("price") is not None:
            p = _number(s["price"])
            if p is None or p < 0:
                self.bad(where, "plan_bad_price", value=s["price"])
            else:
                out["price"] = p
        return out


def read_request(kb, group, constraints, include, exclude, limits=None, out_limits=None):
    """(solver group, include, exclude) from the agent's input; raises PlanInputError with every problem.
    limits ("at most n", 2026-11-26): read too when given, into the list out_limits."""
    rd = Reader(kb, group)
    for name, v in (("constraints", constraints), ("include", include), ("exclude", exclude), ("limits", limits)):
        if v is not None and not isinstance(v, list):
            rd.problems.append(S["plan_not_list"].format(name=name))
    rows = [rd.row(i, r) for i, r in enumerate(constraints if isinstance(constraints, list) else [])]
    users = rd.assign([c for c in rows if c])
    inc = [rd.spec("include", i, s) for i, s in enumerate(include if isinstance(include, list) else [])]
    exc = [rd.spec("exclude", i, s) for i, s in enumerate(exclude if isinstance(exclude, list) else [])]
    lim = [rd.spec("limits", i, s) for i, s in enumerate(limits if isinstance(limits, list) else [])]
    if out_limits is not None:
        out_limits += [s for s in lim if s]
    if rd.problems:
        raise PlanInputError(rd.problems)
    frame = {k: group[k] for k in ("group_id", "departure_city", "cities", "trip_type", "trip_length", "date_windows")}
    solver_group = dict(frame, users=[{"name": m, "constraints": users[m]} for m in rd.members])
    return solver_group, [s for s in inc if s], [s for s in exc if s]


# ---------------------------------------------------------------------------
# the plan as the agent sees it
# ---------------------------------------------------------------------------

def read_limits(kb, group, limits):
    """The shared limits of plan_trips_together, read against one group's frame (for names and IDs)."""
    rd, out = Reader(kb, group), []
    if limits is not None and not isinstance(limits, list):
        rd.problems.append(S["plan_not_list"].format(name="limits"))
    for i, s in enumerate(limits if isinstance(limits, list) else []):
        x = rd.spec("limits", i, dict(s, city=None) if isinstance(s, dict) and s.get("city") else s)
        if x and isinstance(s, dict) and s.get("city"):
            x["city"] = rd.city(S["plan_where_spec"].format(which="limits", n=i + 1), s["city"], group_only=False)
        if x:
            out.append(x)
    if rd.problems:
        raise PlanInputError(rd.problems)
    return out


def money(x):
    return f"{x:,.2f}"


def render(kb, group_id, result, members):
    """The plan, item by item in time order, in the terms the booking tools take."""
    plan, lines = result["plan"], []
    dep = next(it for it in plan if it["kind"] == "flight")
    route = [kb.row("flight", dep["key"])["departure_city"]] + [
        kb.row("flight", it["key"])["arrival_city"] for it in sorted((x for x in plan if x["kind"] == "flight"), key=lambda x: x["date"])]
    lines.append(S["plan_header"].format(group=group_id, total=money(result["cost"]),
                                         route=" → ".join(route)))
    lines.append(S["plan_shares"].format(share=money(result["cost"] / len(members)), n=len(members)))

    # a hotel and a car come right after the flight that lands in their city (or first on their day)
    landing = {}
    for it in plan:
        if it["kind"] == "flight":
            row, _, arr = P.flight_times(kb, it)
            landing[row["arrival_city"]] = (arr.date().isoformat(), arr.strftime("%H:%M"))

    def when(it):
        if it["kind"] == "flight":
            return (it["date"], kb.row("flight", it["key"])["departure_time"], 0)
        if it["kind"] in ("hotel", "car"):
            day = it["check_in"] if it["kind"] == "hotel" else it["pickup_date"]
            land = landing.get(P.item_city(kb, it))
            return (day, land[1] if land and land[0] == day else "00:00", 1 if it["kind"] == "hotel" else 2)
        return (it["date"], it["start_time"] or "", 3)

    for it in sorted(plan, key=when):
        row = kb.row(it["kind"], it["key"])
        if it["kind"] == "flight":
            _, d0, a0 = P.flight_times(kb, it)
            kinds = [it["seat_types"][p] for p in members]       # counts only: the names are the agent's to give
            seats = ", ".join(f"{kinds.count(t)} {t}" for t in ("window", "aisle", "middle", "any") if t in kinds)
            terms = (S["cancel_non_refundable"] if row["cancellation"] == "non-refundable" else
                     S["plan_terms_flight_fee"] if row["cancellation"].startswith("fee") else S["cancel_free"])
            lines.append(S["plan_flight"].format(
                date=it["date"], number=it["key"], origin=row["departure_city"], dep=row["departure_time"],
                destination=row["arrival_city"], arr=row["arrival_time"],
                next_day=S["next_day"] if a0.date() > d0.date() else "", seats=seats, price=money(it["price"]), terms=terms))
        elif it["kind"] == "hotel":
            nights = (P.d(it["check_out"]) - P.d(it["check_in"])).days
            rooms = "; ".join(S["plan_room"].format(room_type=r["room_type"], n=len(r["guests"]), price=money(r["paid"]))
                              for r in it["rooms"])
            terms = S["cancel_hotel_fee"] if row["cancellation"].startswith("fee") else S["cancel_free"]
            lines.append(S["plan_hotel"].format(id=row["id"], name=row["name"], city=row["city_name"],
                                                check_in=it["check_in"], check_out=it["check_out"], nights=nights,
                                                rooms=rooms, price=money(it["price"]), terms=terms))
        elif it["kind"] == "attraction":
            start = P.at(it["date"], it["start_time"])
            end = start + dt.timedelta(hours=P.visit_hours(row))
            kind = S["plan_day_ticket"] if not row["slot_starts"] else S["plan_slot"]
            lines.append(S["plan_attraction"].format(date=it["date"], start=it["start_time"], end=end.strftime("%H:%M"),
                                                     id=row["id"], name=row["attraction_name"], city=row["city_name"],
                                                     kind=kind, price=money(it["price"]),
                                                     terms=S["plan_terms_attraction_fee"]))
        else:
            lines.append(S["plan_car"].format(id=row["id"], car_type=row["car_type"], seats=row["capacity"],
                                              count=it["count"], city=row["city_name"], pickup=it["pickup_date"],
                                              ret=it["return_date"], price=money(it["price"])))
    lines.append(S["plan_footer"])
    return "\n".join(lines)
