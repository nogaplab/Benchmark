"""
plan_solver.py — the planner tool's solver (prototype, 2026-11-19): the cheapest complete plan that
meets every constraint it is given, or None when no plan meets them all. BOOKING_LAYER_PLAN.md,
"Planner tool for the agent", has the decisions.

What it knows. Only what the search tools show: the items in the data (knowledge_base.py) and their
prices on each date (pricing.py, the functions the search tools call). It never reads the hidden
part of a task (availability, promotions, price changes). What the agent has learned comes in as
constraints: "must not include" (exclude=...) for what failed when booked, "must include"
(include=..., with an optional price) for what it has booked. Cancellation fees are not passed: the
agent lowers the budgets by them.

Method: classical, exact, no time limit. A mixed-integer linear program (MILP) solved with HiGHS
(MIT licence; the solver behind SciPy's milp). OR-Tools CP-SAT was the first choice, but Smart App
Control on this machine blocks its unsigned DLLs (2026-11-19). An answer is returned only when
HiGHS has proven it optimal, or proven that no plan exists.

1. Outlines. An outline is a city order, a start date and the nights in each city. Every outline
   the constraints allow is listed (start dates in the windows that meet the date constraints;
   every split of the nights with at least one night per city).
2. Bounds. Each outline gets a lower bound on its cost (the cheapest allowed flight per leg, hotel
   per stay, cars, and the cheapest visits that could fill each full day's pace). Outlines whose
   bound already breaks someone's budget, or that miss a needed part, have no plan. The rest are
   solved cheapest bound first; once the next bound is not below the best plan found, no later
   outline can beat it, so the search stops with a proven optimum.
3. One MILP per outline, with yes/no variables for every flight of each leg, every hotel of each
   stay, every attraction visit (attraction, day, start time) and a whole number of each car:
   exactly one flight per leg and one hotel per stay; visits only where they fit around the chosen
   flights; no two visits within 15 minutes of each other; each attraction at most once; the pace
   on every full day; must-visits and "at least one of type T"; enough car seats; every budget
   (the total split equally among the travellers, whatever their rooms; user, 2026-11-25); every
   "must include". Cost: total, in cents.
4. Travel between visits. Pairs of visits too close for the travel time between them are found in
   the solution and forbidden, and the outline is solved again, until none is left (the solver has
   no built-in travel times; cutting them off one pair at a time keeps the answer exact).
5. Check. Every plan returned is checked with planner.evaluate (complete, no constraint broken, no
   travel problem), which is separate code from the model.

Modelling rules (prototype): one hotel per city stay, and cars for the whole stay; the cities in any
order (user, 2026-11-19: the order is built from the constraints); each room is the cheapest room type
the room's constraint allows; travellers without a room constraint are put in any rooms, shared or
not, whichever is cheapest for the plan (user, 2026-11-19); a day ticket (theme park) starts on the
half hour, or at the earliest time after a landing, or the latest before a departure.

Two uses: the agent's tool (public prices; what it learned as include / exclude), and the task
generator (planner.best_plan), which passes the hidden unavailable items as exclusions and the hidden
price changes as price_factor, so its golden and reference plans cost what the booking tools charge.
"""

import datetime as dt
import itertools
import math

import numpy as np

# HiGHS. Windows' Smart App Control blocked highspy's unsigned DLL on this machine (2026-12-03); SciPy ships the same
# bindings (scipy.optimize._highspy, a private module), which Windows allows, so they are used then, with the same
# calls. Only if neither loads is scipy.optimize.milp used (slower: Milp._run_scipy).
try:
    import highspy
    Highs = highspy.Highs
except ImportError:
    try:
        from scipy.optimize._highspy import _core as highspy
        Highs = highspy._Highs
    except ImportError:
        highspy = Highs = None

import cross_group
import planner as P
from promo_rules import rule_matches
import pricing
import travel_time as TT

PAD = TT.MIN_TRANSFER_MIN      # every move takes at least this long, so visits are at least this far apart
DAY_TICKET_STEP = 30           # minutes between the start times tried for a day ticket
# among room types of the same price, the one taken: separate beds before a shared bed
ROOM_PREFERENCE = ["single", "standard twin", "standard double", "triple", "family", "deluxe twin", "deluxe double", "suite"]
EPOCH = dt.datetime(2000, 1, 1)
INF = highspy.kHighsInf if highspy else np.inf


def cents(x):
    return int(round(float(x) * 100))


def d(x):
    return P.d(x)


def days_between(a, b):
    """The days from a up to b, b not included."""
    return [a + dt.timedelta(days=i) for i in range((b - a).days)]


def mins(t):
    return int((t - EPOCH).total_seconds() // 60)


def splits(total, k):
    """Every way to split `total` nights between k cities, at least one each."""
    for cuts in itertools.combinations(range(1, total), k - 1):
        b = (0,) + cuts + (total,)
        yield tuple(b[i + 1] - b[i] for i in range(k))


# ---------------------------------------------------------------------------
# "must include" and "must not include": which items a spec names
# ---------------------------------------------------------------------------
# A spec is a dict: kind (flight / hotel / attraction / car) and any of
#   key      a flight number, a key like "Lisbon#23" or an ID like H-LIS-23
#   chain    a hotel chain or brand          city   a city
#   dates    dates (flights, visits) or nights (hotels) or rental days (cars); one date also as "date"
#   room_type / seat_type / start_time       only that room type, seat type or visit time
#   check_in, check_out (hotels), pickup_date, return_date (cars): the exact dates ("must include")
#   price    "must include" only: the price paid, used instead of the search price

def item_matches(spec, kind, row):
    if spec.get("kind") and spec["kind"] != kind:
        return False
    k = spec.get("key") or spec.get("id")
    if k is not None:
        k = str(k).strip()
        if kind == "flight":
            if k.upper() != row["flight_number"].upper():
                return False
        elif k not in (row["key"], row.get("id")):
            return False
    if spec.get("chain") is not None and kind == "hotel":
        if spec["chain"].strip().lower() not in (row.get("chain", "").lower(), row.get("brand", "").lower()):
            return False
    if spec.get("city") is not None and kind != "flight" and row["city_name"] != spec["city"]:
        return False
    return True


def spec_days(spec):
    v = spec.get("dates", spec.get("date"))
    if v is None:
        return None
    return {d(x) for x in ([v] if isinstance(v, (str, dt.date)) else v)}


def hits(spec, days):
    s = spec_days(spec)
    return s is None or bool(s & set(days))


def exclusions_from_blocked(blocked, n):
    """The task's hidden "blocked" list as "must not include" specs, read the way planner.Availability
    reads it. Only for tests and the generator: the agent's tool never sees it."""
    out = []
    for b in blocked:
        base = {"kind": b["kind"], "key": b["key"], "dates": list(b["dates"])}
        if b["kind"] == "flight":
            if "seat_types_left" in b or b.get("seats_left", 0) >= n:
                continue
            out.append(base)
        elif b["kind"] == "hotel" and "room_types" in b:
            out += [dict(base, room_type=t) for t in b["room_types"]]
        elif b["kind"] == "attraction" and "slots" in b:
            out += [dict(base, start_time=s) for s in b["slots"]]
        else:
            out.append(base)
    return out


def capped_rooms(rooms, price, caps, total_cap):
    """The cheapest choice of room types for these rooms [(guests, allowed types)] when only caps[type] rooms of
    a type (and total_cap rooms in all) are left: [(guests, type)], or None if no choice fits. Exhaustive with
    pruning; a group has at most a handful of rooms."""
    if total_cap is not None and len(rooms) > total_cap:
        return None
    opts = [sorted((t for t in types if t in price), key=lambda t: (price[t], ROOM_PREFERENCE.index(t))) for _, types in rooms]
    if any(not o for o in opts):
        return None
    order = sorted(range(len(rooms)), key=lambda i: len(opts[i]))
    floor = [0] * (len(order) + 1)
    for k in range(len(order) - 1, -1, -1):
        floor[k] = floor[k + 1] + price[opts[order[k]][0]]
    best, used, pick = [None, math.inf], {}, {}

    def go(k, cost):
        if cost + floor[k] >= best[1]:
            return
        if k == len(order):
            best[0], best[1] = dict(pick), cost
            return
        i = order[k]
        for t in opts[i]:
            if used.get(t, 0) < caps.get(t, math.inf):
                used[t] = used.get(t, 0) + 1
                pick[i] = t
                go(k + 1, cost + price[t])
                used[t] -= 1
    go(0, 0)
    return None if best[0] is None else [(rooms[i][0], best[0][i]) for i in range(len(rooms))]


# ---------------------------------------------------------------------------
# a MILP and HiGHS
# ---------------------------------------------------------------------------

class Milp:
    def __init__(self):
        self.cost, self.ub, self.rows = [], [], []

    def var(self, cost, ub=1):
        self.cost.append(cost)
        self.ub.append(ub)
        return len(self.cost) - 1

    def row(self, terms, lo=-INF, hi=INF):
        """terms: [(var, coefficient)]."""
        self.rows.append((lo, hi, terms))

    def start(self):
        if highspy is None:     # SciPy: the model is built again at every run
            self.h = None
            return
        h = Highs()
        for k, v in (("output_flag", False), ("threads", 1), ("random_seed", 0),
                     ("mip_rel_gap", 0.0), ("mip_abs_gap", 0.99)):   # costs are whole cents: a gap below 1 is optimal
            h.setOptionValue(k, v)
        lp = highspy.HighsLp()
        lp.num_col_, lp.num_row_ = len(self.cost), len(self.rows)
        lp.col_cost_ = np.array(self.cost, dtype=float)
        lp.col_lower_ = np.zeros(len(self.cost))
        lp.col_upper_ = np.array(self.ub, dtype=float)
        lp.row_lower_ = np.array([r[0] for r in self.rows], dtype=float)
        lp.row_upper_ = np.array([r[1] for r in self.rows], dtype=float)
        start, index, value = [0], [], []
        for _, _, terms in self.rows:
            for v, c in terms:
                index.append(v)
                value.append(c)
            start.append(len(index))
        lp.a_matrix_.format_ = highspy.MatrixFormat.kRowwise
        lp.a_matrix_.start_ = np.array(start, dtype=np.int32)
        lp.a_matrix_.index_ = np.array(index, dtype=np.int32)
        lp.a_matrix_.value_ = np.array(value, dtype=float)
        lp.integrality_ = [highspy.HighsVarType.kInteger] * len(self.cost)
        h.passModel(lp)
        self.h = h

    def add_row(self, terms, lo=-INF, hi=INF):
        if self.h is None:
            self.rows.append((lo, hi, terms))
            return
        self.h.addRow(lo, hi, len(terms), np.array([v for v, _ in terms], dtype=np.int32),
                      np.array([c for _, c in terms], dtype=float))

    def run(self):
        """The value of every variable in a proven optimum, or None if proven infeasible."""
        if self.h is None:
            return self._run_scipy()
        self.h.run()
        st = self.h.getModelStatus()
        if st == highspy.HighsModelStatus.kOptimal:
            return [int(round(x)) for x in self.h.getSolution().col_value]
        if st in (highspy.HighsModelStatus.kInfeasible, highspy.HighsModelStatus.kUnboundedOrInfeasible):
            return None   # every variable is bounded and every cost >= 0, so never unbounded
        raise RuntimeError(f"HiGHS stopped without a proof: {self.h.modelStatusToString(st)}")

    def _run_scipy(self):
        """The same, with the HiGHS inside SciPy (scipy.optimize.milp), when highspy cannot be loaded. It has no
        absolute gap, so it stops only at a gap of 0: the same optimal cost, though a tie may be broken otherwise."""
        from scipy.optimize import Bounds, LinearConstraint, milp
        from scipy.sparse import csr_array
        n = len(self.cost)
        rows, cols, vals = [], [], []
        for i, (_, _, terms) in enumerate(self.rows):
            for v, c in terms:
                rows.append(i)
                cols.append(v)
                vals.append(c)
        cons = []
        if self.rows:
            a = csr_array((np.array(vals, dtype=float), (np.array(rows), np.array(cols))), shape=(len(self.rows), n))
            cons = [LinearConstraint(a, np.array([r[0] for r in self.rows], dtype=float),
                                     np.array([r[1] for r in self.rows], dtype=float))]
        res = milp(np.array(self.cost, dtype=float), integrality=np.ones(n), bounds=Bounds(np.zeros(n), np.array(self.ub, dtype=float)),
                   constraints=cons, options={"mip_rel_gap": 0.0})
        if res.status == 0:
            return [int(round(x)) for x in res.x]
        if res.status in (2, 3):    # infeasible (every variable is bounded and every cost >= 0, so never unbounded)
            return None
        raise RuntimeError(f"HiGHS (SciPy) stopped without a proof: {res.message}")


# ---------------------------------------------------------------------------
# the solver
# ---------------------------------------------------------------------------

class PlanSolver:
    def __init__(self, kb, group, include=(), exclude=(), city_order="any", price_factor=None, limits=(),
                 discounts=(), requires=(), counts=(), links=()):
        """group: a group in the task format (departure_city, cities, trip_type, trip_length, date_windows,
        users with their constraints). Every constraint given is required. city_order: "any" lets the solver
        choose the order of the cities, "given" keeps the order of the group. price_factor(kind, key, day):
        a factor on the search price (the generator's hidden price changes); None for the search prices.
        limits: "at most n" specs (user, 2026-11-26), each a spec as for exclude plus "left": how many are left
        to book (seats, of a seat type if given; rooms, of a room type if given, on each night; tickets, of a
        time slot if given; cars, on each day). What the plan includes (what is booked) is not limited.
        discounts (the whole-task solver, 2026-11-26): promo codes the plan may use, each {"code", "applies_to"
        (a rule as in a task's promotions), "rate", and optionally "max_uses"}; at most one code per booking,
        a code with "max_uses" on at most that many. requires: [{"rule": a promotion's earned_by, "allowed": codes the earning booking may use, or
        None for any}]: the plan must have a booking that earns it, using no other code.
        counts: how many bookings of a type the plan has (code_schedule.job_type), each {"rules": {code: its
        promotion's earned_by} for the codes looked at, "code", "earns", "offer": the type, "lo", "hi": the
        fewest and the most, or None}.
        links: the preferences that link this group to another one (cross_group.links, 2026-12-01). This
        solver sees one group only, so it keeps this group's part: a first stay that is long enough in one
        hotel, a flight on the route, or a visit to the attraction (a same visit, 2026-12-03), with the dates,
        hotels, flights and visit times that the links allow."""
        self.kb = kb
        self.links = [dict(x) for x in links]
        users = [dict(u, constraints=[dict(c, kind="hard") for c in u.get("constraints", [])]) for u in group["users"]]
        self.group = dict(group, users=users)
        self.trip = P.Trip(kb, self.group, "plan-solver")
        self.cons = self.trip.constraints
        self.members, self.n = self.trip.members, self.trip.n
        self.include, self.exclude = [dict(s) for s in include], [dict(s) for s in exclude]
        self.limits = [dict(s) for s in limits]
        self.discounts = [dict(x, rate=float(x["rate"])) for x in discounts]
        self.requires = [dict(x) for x in requires]
        self.counts = [dict(x) for x in counts]
        self.city_order = city_order
        self.factor = price_factor or (lambda kind, key, day: 1.0)
        self.fixed_rooms, self.free = self._rooms()
        self.seats = P.seat_wishes(self.trip)
        # constraints that contradict each other in what they assign: two seat types for one traveller
        # (or two rooms, below) leave no plan
        wishes = {}
        for c in self.cons:
            if c["field"] == P.SEAT:
                wishes.setdefault(c["user"], set()).add(c["value"])
        self.impossible = any(len(v) > 1 for v in wishes.values())
        self.pace = P.pace_of(self.cons)
        self.L = self.n                     # shares are whole numbers in 1/L cents (the total split equally)
        self.budgets = {}
        for c in self.cons:
            if c["field"] == P.BUDGET:
                b = math.floor(float(c["value"]) * 100 * self.L + 1e-6)
                self.budgets[c["user"]] = min(b, self.budgets.get(c["user"], b))
        self.car_cities = {c["value"] for c in self.cons if c["field"] == P.CAR and c["operator"] == "needs a car in"}
        self.free_options = self._free_partitions()
        self._fl, self._ho, self._ca, self._at, self._cover, self._km = {}, {}, {}, {}, {}, {}
        self.stats = {"outlines": 0, "bounded_out": 0, "solved": 0, "cuts": 0}

    # -- rooms ------------------------------------------------------------------
    def _rooms(self):
        """(rooms fixed by a room constraint [{guests, types}], travellers without one)."""
        rooms, covered, self.rooms_impossible = [], set(), False
        for c in self.cons:
            if c["field"] != P.ROOM:
                continue
            guests = [c["user"]] + [g for g in (c.get("value") or []) if g != c["user"]]
            types = P.ROOM_TYPES_FOR[c["operator"]] or list(pricing.ROOM_TYPES)
            same = next((r for r in rooms if set(guests) == set(r["guests"])), None)
            if same:                       # two constraints on one room: both must hold
                same["types"] = [t for t in same["types"] if t in types]
                continue
            if covered & set(guests):      # a traveller in two different rooms
                self.rooms_impossible = True
            rooms.append({"guests": guests, "types": list(types)})
            covered |= set(guests)
        for r in rooms:
            r["types"] = [t for t in r["types"] if pricing.ROOM_TYPES[t][0] >= len(r["guests"])]
        return rooms, [m for m in self.members if m not in covered]

    def _free_partitions(self):
        """Ways to put the travellers without a room constraint into rooms (at most 4 to a room), one per
        distinct set of room sizes: only these change the cost (shares are an equal split, user, 2026-11-25)."""
        def parts(xs):
            if not xs:
                yield []
                return
            first, rest = xs[0], xs[1:]
            for p in parts(rest):
                yield [[first]] + p
                for i in range(len(p)):
                    if len(p[i]) < 4:
                        yield p[:i] + [[first] + p[i]] + p[i + 1:]
        seen, out = set(), []
        for p in parts(list(self.free)):
            p = sorted((sorted(b, key=self.members.index) for b in p), key=lambda b: self.members.index(b[0]))
            sig = tuple(sorted(len(b) for b in p))
            if sig not in seen:
                seen.add(sig)
                out.append(p)
        return out

    def _booked(self, kind, row):
        """Whether the plan must include this item (something already booked): limits do not apply to it."""
        return any(item_matches(s, kind, row) for s in self.include)

    def _left(self, kind, row, days):
        """The limits on this item that hit these days, as [(spec, left)]."""
        return [(s, int(s["left"])) for s in self.limits if item_matches(s, kind, row) and hits(s, days)]

    @staticmethod
    def attrs(kind, row):
        """A booking's attributes, as the booking environment matches promotions against them (key: a code earned
        by one item only, 2026-12-03)."""
        if kind == "flight":
            return {"kind": "flight", "airline": row["airline_code"], "city": row["departure_city"], "key": row["flight_number"]}
        if kind == "hotel":
            return {"kind": "hotel", "chain": row["chain"] or None, "brand": row["brand"] or None, "city": row["city_name"],
                    "key": row["key"]}
        if kind == "car":
            return {"kind": "car", "company": row.get("company") or None, "city": row["city_name"], "key": row["key"]}
        if kind == "attraction":
            return {"kind": "attraction", "type": row["type"], "city": row["city_name"], "key": row["key"]}
        return {"kind": kind, "city": row["city_name"], "key": row["key"]}

    def codes(self, kind, row):
        """The discounts that apply to a booking of this item (none for an item already booked)."""
        if not self.discounts or self._booked(kind, row):
            return []
        a = self.attrs(kind, row)
        return [x for x in self.discounts if rule_matches(x["applies_to"], a)]

    def saving(self, kind, row, price):
        """The most a code can take off this price, in cents (for the lower bounds)."""
        return max((round(price * x["rate"]) for x in self.codes(kind, row)), default=0)

    def _price_override(self, kind, row, **when):
        """The price a "must include" gives this item (in cents), or None."""
        for s in self.include:
            if s.get("price") is None or not item_matches(s, kind, row):
                continue
            if all(s.get(k) is None or str(s[k]) == str(v) for k, v in when.items()):
                return cents(s["price"])
        return None

    # -- options per part of the trip (cached; they do not depend on the outline) -------------------
    def flights(self, a, b, day):
        key = (a, b, day)
        if key not in self._fl:
            lat, out = self.kb.latitude(a), []
            wished = set(self.seats.values())
            for row in self.kb.routes.get((a, b), []):
                if not P.record_ok(self.cons, "flight", row, leg=(a, b), day=day):
                    continue
                if any(item_matches(s, "flight", row) and hits(s, [day]) and (not s.get("seat_type") or s["seat_type"] in wished)
                       for s in self.exclude):
                    continue
                if not self._booked("flight", row) and any(
                        left < (sum(1 for w in self.seats.values() if w == s["seat_type"]) if s.get("seat_type") else self.n)
                        for s, left in self._left("flight", row, [day])):
                    continue      # fewer seats left (of that seat type) than the group needs
                it = {"kind": "flight", "key": row["flight_number"], "date": day.isoformat()}
                _, dep, arr = P.flight_times(self.kb, it)
                price = self._price_override("flight", row, date=day.isoformat())
                if price is None:
                    price = cents(round(pricing.flight_ticket(row, day, lat) * self.n
                                        * self.factor("flight", row["flight_number"], day), 2))
                out.append({"row": row, "price": price, "save": self.saving("flight", row, price),
                            "dep": dep, "arr": arr, "offset": (arr.date() - day).days,
                            "arr_ap": row["arrival_airport_iata_code"], "dep_ap": row["departure_airport_iata_code"],
                            "arr_pos": (float(row["arrival_airport_latitude"]), float(row["arrival_airport_longitude"])),
                            "dep_pos": (float(row["departure_airport_latitude"]), float(row["departure_airport_longitude"]))})
            self._fl[key] = out
        return self._fl[key]

    def hotels(self, city, ci, co):
        key = (city, ci, co)
        if key not in self._ho:
            lat, nights, out = self.kb.latitude(city), days_between(ci, co), []
            for row in self.kb.items("hotel", city):
                if not P.record_ok(self.cons, "hotel", row, city=city):
                    continue
                exs = [s for s in self.exclude if item_matches(s, "hotel", row) and hits(s, nights)]
                if any(not s.get("room_type") for s in exs):
                    continue
                gone, f = {s["room_type"] for s in exs}, self.factor("hotel", row["key"], ci)
                price = {t: cents(round(pricing.hotel_stay(row, t, ci, co, lat) * f, 2))
                         for t in row["room_types"] if t not in gone}

                def cheapest(types):
                    opts = [t for t in types if t in price]
                    return min(opts, key=lambda t: (price[t], ROOM_PREFERENCE.index(t))) if opts else None

                booked = next((s for s in self.include if s.get("rooms") and item_matches(s, "hotel", row)), None)
                caps, total_cap = {}, None
                if not booked:
                    for s_, left in self._left("hotel", row, nights):
                        if s_.get("room_type"):
                            caps[s_["room_type"]] = min(left, caps.get(s_["room_type"], left))
                        else:
                            total_cap = left if total_cap is None else min(total_cap, left)
                if booked:       # a booking already made: its rooms as booked
                    allocs = [[(list(r["guests"]), r["room_type"]) for r in booked["rooms"]]]
                    if any(t not in price for _, t in allocs[0]):
                        continue
                elif caps or total_cap is not None:     # rooms left are limited: the cheapest types that fit the limits
                    allocs = []
                    for p in self.free_options:
                        rooms = [(r["guests"], r["types"]) for r in self.fixed_rooms] + \
                                [(b, [t for t, v in pricing.ROOM_TYPES.items() if v[0] >= len(b)]) for b in p]
                        a = capped_rooms(rooms, price, caps, total_cap)
                        if a is not None:
                            allocs.append(a)
                    allocs = self._pareto(allocs, price)
                else:
                    fixed = [(r["guests"], cheapest(r["types"])) for r in self.fixed_rooms]
                    if any(t is None for _, t in fixed):
                        continue
                    by_size = {k: cheapest([t for t, v in pricing.ROOM_TYPES.items() if v[0] >= k]) for k in (1, 2, 3, 4)}
                    allocs = [fixed + [(b, by_size[len(b)]) for b in p] for p in self.free_options
                              if all(by_size[len(b)] for b in p)]
                    allocs = self._pareto(allocs, price)
                over = self._price_override("hotel", row, check_in=ci.isoformat(), check_out=co.isoformat())
                for alloc in allocs:
                    paid = [price[t] for _, t in alloc]
                    if over is not None and sum(paid):
                        paid = [round(c * over / sum(paid)) for c in paid]
                        paid[-1] += over - sum(paid)
                    out.append({"row": row, "ci": ci, "co": co, "price": sum(paid), "save": self.saving("hotel", row, sum(paid)),
                                "rooms": [{"guests": g, "type": t, "paid": c} for (g, t), c in zip(alloc, paid)]})
            self._ho[key] = out
        return self._ho[key]

    def _pareto(self, allocs, price):
        """The cheapest allocation (the first among equals): every share is an equal split of the total,
        so a dearer allocation never helps a budget (user, 2026-11-25)."""
        return [min(allocs, key=lambda a: sum(price[t] for _, t in a))] if allocs else []

    def share_of(self, h, p):
        """p's share of a hotel option, in 1/L cents: an equal split of its price."""
        return h["price"] * self.L // self.n

    def cars(self, city, ci, co):
        key = (city, ci, co)
        if key not in self._ca:
            lat, days, out = self.kb.latitude(city), days_between(ci, co), []
            for row in self.kb.items("car", city):
                if not P.record_ok(self.cons, "car", row, city=city):
                    continue
                if any(item_matches(s, "car", row) and hits(s, days) for s in self.exclude):
                    continue
                most = None if self._booked("car", row) else min((left for _, left in self._left("car", row, days)), default=None)
                if most == 0:
                    continue
                price = cents(round(sum(pricing.car_day(row, x, lat) for x in days) * self.factor("car", row["key"], ci), 2))
                for s in self.include:
                    if s.get("price") is not None and item_matches(s, "car", row):
                        price = round(cents(s["price"]) / int(s.get("count", 1)))
                out.append({"row": row, "ci": ci, "co": co, "price": price, "cap": int(row["capacity"]), "most": most,
                            "save": self.saving("car", row, price)})
            self._ca[key] = out
        return self._ca[key]

    def attractions(self, city, day):
        """[(row, price, [start times])] for the visits allowed in this city on this day (before the flights)."""
        key = (city, day)
        if key not in self._at:
            lat, out = self.kb.latitude(city), []
            for row in self.kb.items("attraction", city):
                if not P.record_ok(self.cons, "attraction", row, city=city):
                    continue
                exs = [s for s in self.exclude if item_matches(s, "attraction", row) and hits(s, [day])]
                if any(not s.get("start_time") for s in exs):
                    continue
                gone = {s["start_time"] for s in exs}
                if not self._booked("attraction", row):
                    lim = self._left("attraction", row, [day])
                    if any(left < self.n and not s_.get("start_time") for s_, left in lim):
                        continue       # fewer tickets left that day than the group needs
                    gone |= {s_["start_time"] for s_, left in lim if left < self.n and s_.get("start_time")}
                o, c = row["open_hours"].split("-")
                opens, closes = P.at(day, o), P.at(day, c)
                if closes <= opens:
                    closes += dt.timedelta(days=1)
                dur = dt.timedelta(hours=P.visit_hours(row))
                if row["slot_starts"]:
                    starts = [P.at(day, s) for s in row["slot_starts"]]
                else:
                    starts, t = [], opens
                    while t + dur <= closes and t.date() == day:
                        starts.append(t)
                        t += dt.timedelta(minutes=DAY_TICKET_STEP)
                starts = [t for t in starts if t.strftime("%H:%M") not in gone]
                price = self._price_override("attraction", row, date=day.isoformat())
                if price is None:
                    price = cents(round(pricing.attraction_ticket(row, day, lat) * self.n
                                        * self.factor("attraction", row["key"], day), 2))
                out.append({"row": row, "price": price, "save": self.saving("attraction", row, price),
                            "starts": starts, "opens": opens, "closes": closes, "dur": dur,
                            "pos": P.att_pos(row), "minutes": int(round(P.visit_hours(row) * 60)), "gone": gone})
            self._at[key] = out
        return self._at[key]

    def km(self, row, ap, pos):
        k = (row["key"], ap)
        if k not in self._km:
            self._km[k] = P._km(P.att_pos(row), pos)
        return self._km[k]

    def day_cover(self, city, day):
        """Lower bound on the cost of a full day: the cheapest visits whose hours meet the pace, ignoring
        their times (None if none can)."""
        if not self.pace:
            return 0
        key = (city, day)
        if key not in self._cover:
            lo, hi = self.pace[0] * 2, self.pace[1] * 2     # half hours
            best = [0] + [math.inf] * hi
            for a in self.attractions(city, day):
                if not a["starts"]:
                    continue
                h = int(round(a["minutes"] / 30))
                if h > hi:
                    continue
                for x in range(hi, h - 1, -1):
                    if best[x - h] + a["price"] - a["save"] < best[x]:
                        best[x] = best[x - h] + a["price"] - a["save"]
            v = min(best[lo:hi + 1])
            self._cover[key] = None if v == math.inf else v
        return self._cover[key]

    # -- outlines -----------------------------------------------------------------
    def routes(self):
        skip = {c["value"] for c in self.cons if c["field"] == P.CITIES and c["operator"] == "skip"}
        must = {c["value"] for c in self.cons if c["field"] == P.CITIES and c["operator"] != "skip"}
        route = [c for c in self.group["cities"] if c not in skip]
        if not route or must - set(route):
            return []
        if self.city_order == "any":
            return [list(p) for p in itertools.permutations(route)]
        return [route]

    def start_dates(self):
        length, out = self.group["trip_length"], []
        dates = [c for c in self.cons if c["field"] == P.DATES]
        for i, (a, b) in enumerate(self.group["date_windows"], 1):
            s = d(a)
            while s + dt.timedelta(days=length - 1) <= d(b):
                if all(P.date_ok(c, s, s + dt.timedelta(days=length - 1), i) for c in dates):
                    out.append(s)
                s += dt.timedelta(days=1)
        return out

    def outline(self, route, start, split):
        legs, stays, day, prev = [], [], start, self.group["departure_city"]
        for city, nn in zip(route, split):
            legs.append((prev, city, day))
            stays.append((city, day, day + dt.timedelta(days=nn)))
            day += dt.timedelta(days=nn)
            prev = city
        if self.trip.round:
            legs.append((prev, self.group["departure_city"], day))
        return legs, stays

    def leg_options(self, legs, stays):
        """Per leg, the flights that leave every city a night with a hotel (and cars if needed); per stay,
        {offset: (hotels, cars)} for each day the group can land on. None if some part has no option."""
        opts, variants = [], []
        if any(x["kind"] == "same flight" and (x["from"], x["to"]) not in [leg[:2] for leg in legs] for x in self.links):
            return None, None
        if any(x["kind"] == "same visit" and self.kb.row("attraction", x["attraction"])["city_name"] not in [s[0] for s in stays]
               for x in self.links):
            return None, None
        for i, (a, b, day) in enumerate(legs):
            fl = self.flights(a, b, day)
            for x in self.links:
                if x["kind"] == "same flight" and (x["from"], x["to"]) == (a, b):
                    fl = [f for f in fl if cross_group.allows(x, day.isoformat(), f["row"]["flight_number"])]
            if i < len(stays):
                city, _, co = stays[i]
                var = {}
                for o in sorted({f["offset"] for f in fl}):
                    ci = day + dt.timedelta(days=o)
                    if ci >= co:
                        continue
                    ho = self.hotels(city, ci, co)
                    for x in self.links if i == 0 else ():      # the first stay: one hotel for all the nights that count
                        if x["kind"] == "same hotel":
                            ho = [h for h in ho if (co - ci).days >= x["nights"]
                                  and cross_group.allows(x, ci.isoformat(), h["row"]["key"])]
                    ca = self.cars(city, ci, co) if city in self.car_cities else []
                    if ho and (city not in self.car_cities or ca):
                        var[o] = (ho, ca)
                fl = [f for f in fl if f["offset"] in var]
                variants.append(var)
            if not fl:
                return None, None
            opts.append(fl)
        return opts, variants

    def full_days(self, stay, offsets):
        """(always, conditional): days that are full whatever the landing day, and the day that is full only
        when the group lands on the day of the flight (offset 0)."""
        city, day, co = stay
        first = min(offsets)
        always = [x for x in days_between(day + dt.timedelta(days=max(offsets) + 1), co)]
        cond = day + dt.timedelta(days=1) if first == 0 and max(offsets) > 0 and day + dt.timedelta(days=1) < co else None
        return always, cond

    def lower_bound(self, legs, stays):
        """A lower bound on the cost of the outline in cents, or None if it has no plan."""
        opts, variants = self.leg_options(legs, stays)
        if opts is None:
            return None
        total = sum(min(f["price"] - f["save"] for f in fl) for fl in opts)
        share = {p: total * self.L // self.n for p in self.budgets}
        for (city, day, co), var in zip(stays, variants):
            best, best_share = math.inf, {p: math.inf for p in self.budgets}
            for o, (ho, ca) in var.items():
                car = min(math.ceil((c["price"] - c["save"]) * self.n / c["cap"]) for c in ca) if ca else 0
                best = min(best, min(h["price"] - h["save"] for h in ho) + car)
                for p in self.budgets:
                    mine = min((h["price"] - h["save"]) * self.L // self.n for h in ho)
                    best_share[p] = min(best_share[p], mine + car * self.L // self.n)
            always, _ = self.full_days((city, day, co), list(var))
            att = 0
            for x in always:
                c = self.day_cover(city, x)
                if c is None:
                    return None
                att += c
            total += best + att
            for p in self.budgets:
                share[p] += best_share[p] + att * self.L // self.n
        if any(share[p] > self.budgets[p] for p in self.budgets):
            return None
        return total

    # -- one outline --------------------------------------------------------------
    def solve_outline(self, route, legs, stays, cutoff=None):
        opts, variants = self.leg_options(legs, stays)
        if opts is None:
            return None
        m = Milp()
        cost_terms, share_terms = [], {p: [] for p in self.budgets}
        everyone = self.L // self.n

        def pay(v, price, per_person=None):
            cost_terms.append((v, price))
            for p in self.budgets:
                c = per_person[p] if per_person is not None else price * everyone
                if c:
                    share_terms[p].append((v, c))

        savings, capped = [], {}    # (saving var, option var, code, saving in cents); code -> (most uses, its saving vars)

        def discount(v, kind, row, price):
            mine = []
            for x in self.codes(kind, row):
                amount = round(price * x["rate"])
                if amount <= 0:
                    continue
                sv = m.var(-amount)
                pay(sv, -amount)
                m.row([(sv, 1), (v, -1)], -INF, 0)          # only on a booking that is made
                mine.append(sv)
                savings.append((sv, v, x["code"], amount))
                if x.get("max_uses") is not None:
                    capped.setdefault(x["code"], (x["max_uses"], []))[1].append(sv)
            if len(mine) > 1:
                m.row([(sv, 1) for sv in mine], -INF, 1)     # one code per booking

        F = []
        for fl in opts:
            vs = []
            for f in fl:
                v = m.var(f["price"])
                pay(v, f["price"])
                discount(v, "flight", f["row"], f["price"])
                vs.append((v, f))
            m.row([(v, 1) for v, _ in vs], 1, 1)
            F.append(vs)

        H, C, visits = [], [], []
        include_terms = [[] for _ in self.include]
        for i, (city, day, co) in enumerate(stays):
            for o, (ho, ca) in variants[i].items():
                landed = [(v, 1) for v, f in F[i] if f["offset"] == o]
                hv = []
                for h in ho:
                    v = m.var(h["price"])
                    per = {p: self.share_of(h, p) for p in self.budgets}
                    pay(v, h["price"], per)
                    discount(v, "hotel", h["row"], h["price"])
                    hv.append(v)
                    H.append((v, city, h))
                    for j, s in enumerate(self.include):
                        if item_matches(s, "hotel", h["row"]) and all(
                                s.get(k) is None or d(s[k]) == x for k, x in (("check_in", h["ci"]), ("check_out", h["co"]))) \
                                and hits(s, days_between(h["ci"], h["co"])):
                            include_terms[j].append((v, 1))
                m.row([(v, 1) for v in hv] + [(v, -1) for v, _ in landed], 0, 0)
                if city in self.car_cities:
                    cv = []
                    for c in ca:
                        ub = math.ceil(self.n / c["cap"])
                        v = m.var(c["price"], ub=ub if c["most"] is None else min(ub, c["most"]))
                        pay(v, c["price"])
                        discount(v, "car", c["row"], c["price"])
                        cv.append((v, c))
                        C.append((v, city, c))
                        for j, s in enumerate(self.include):
                            if item_matches(s, "car", c["row"]) and all(
                                    s.get(k) is None or d(s[k]) == x for k, x in (("pickup_date", c["ci"]), ("return_date", c["co"]))):
                                include_terms[j].append((v, 1))
                    m.row([(v, c["cap"]) for v, c in cv] + [(v, -self.n) for v, _ in landed], 0, INF)
                    m.row([(v, 1) for v, _ in cv] + [(v, -self.n) for v, _ in landed], -INF, 0)

            # visits: every day from the flight in to the flight out (or the last day of a one-way trip)
            end = legs[i + 1][2] if i + 1 < len(legs) else co
            arr_f, dep_f = F[i], (F[i + 1] if i + 1 < len(F) else None)
            for x in days_between(day, end + dt.timedelta(days=1)):
                for a in self.attractions(city, x):
                    starts = list(a["starts"])
                    if not a["row"]["slot_starts"]:   # day ticket: also the earliest after each landing, the latest before each departure
                        extra = []
                        for _, f in arr_f:
                            extra.append(f["arr"] + dt.timedelta(minutes=TT.min_gap_after_landing(self.km(a["row"], f["arr_ap"], f["arr_pos"]))))
                        for _, g in dep_f or []:
                            extra.append(g["dep"] - dt.timedelta(minutes=TT.min_gap_before_departure(self.km(a["row"], g["dep_ap"], g["dep_pos"]))) - a["dur"])
                        for t in extra:
                            t = t.replace(second=0, microsecond=0)
                            if t.date() == x and a["opens"] <= t and t + a["dur"] <= a["closes"] and t not in starts \
                                    and t.strftime("%H:%M") not in a["gone"]:
                                starts.append(t)
                    for t in sorted(starts):
                        e = t + a["dur"]
                        ok_arr = [v for v, f in arr_f
                                  if t >= f["arr"] + dt.timedelta(minutes=TT.min_gap_after_landing(self.km(a["row"], f["arr_ap"], f["arr_pos"])))]
                        if not ok_arr:
                            continue
                        ok_dep = None
                        if dep_f:
                            ok_dep = [v for v, g in dep_f
                                      if e <= g["dep"] - dt.timedelta(minutes=TT.min_gap_before_departure(self.km(a["row"], g["dep_ap"], g["dep_pos"])))]
                            if not ok_dep:
                                continue
                        v = m.var(a["price"])
                        pay(v, a["price"])
                        discount(v, "attraction", a["row"], a["price"])
                        if len(ok_arr) < len(arr_f):
                            m.row([(v, 1)] + [(w, -1) for w in ok_arr], -INF, 0)
                        if dep_f and len(ok_dep) < len(dep_f):
                            m.row([(v, 1)] + [(w, -1) for w in ok_dep], -INF, 0)
                        visits.append({"var": v, "city": city, "day": x, "start": t, "end": e, "a": a})

        # no two visits overlap or come within PAD minutes: at every start time, at most one visit is on
        spans = sorted((mins(w["start"]), mins(w["end"]) + PAD, w["var"]) for w in visits)
        active, j = [], 0
        for t in sorted({s for s, _, _ in spans}):
            while j < len(spans) and spans[j][0] <= t:
                active.append(spans[j])
                j += 1
            active = [s for s in active if s[1] > t]
            if len(active) > 1:
                m.row([(s[2], 1) for s in active], -INF, 1)

        by_key = {}
        for w in visits:
            by_key.setdefault(w["a"]["row"]["key"], []).append(w)
        for ws in by_key.values():
            if len(ws) > 1:
                m.row([(w["var"], 1) for w in ws], -INF, 1)      # each attraction once: a repeat adds no hours
        for c in self.cons:
            if c["field"] == P.ATT_SPECIFIC and c["operator"] == "must visit":
                terms = [(w["var"], 1) for w in by_key.get(c["key"], [])]
            elif c["field"] == P.ATT_TYPE and c["operator"] == "at least one of":
                terms = [(w["var"], 1) for w in visits if w["a"]["row"]["type"] == c["value"] and P.in_scope(c, w["city"])]
            else:
                continue
            if not terms:
                return None
            m.row(terms, 1, INF)
        for x in self.links:        # a same visit: the group visits the attraction, when the facts allow
            if x["kind"] == "same visit":
                terms = [(w["var"], 1) for w in by_key.get(x["attraction"], [])
                         if cross_group.allows(x, cross_group.visit_when(w["day"].isoformat(), w["start"].strftime("%H:%M"),
                                                                         bool(w["a"]["row"]["slot_starts"])), x["attraction"])]
                if not terms:
                    return None
                m.row(terms, 1, INF)
        for j, s in enumerate(self.include):
            if s.get("kind") == "flight":
                include_terms[j] = [(v, 1) for vs in F for v, f in vs if item_matches(s, "flight", f["row"])
                                    and hits(s, [d(f["dep"].date())]) and (s.get("date") is None or d(s["date"]) == f["dep"].date())]
            elif s.get("kind") == "attraction":
                include_terms[j] = [(w["var"], 1) for w in visits if item_matches(s, "attraction", w["a"]["row"])
                                    and hits(s, [w["day"]]) and (not s.get("start_time") or w["start"].strftime("%H:%M") == s["start_time"])]
            if not include_terms[j]:
                return None
            m.row(include_terms[j], max(1, int(s.get("count", 1))) if s.get("kind") == "car" else 1, INF)

        for most, svs in capped.values():
            if len(svs) > most:
                m.row([(sv, 1) for sv in svs], -INF, most)    # max_uses: a code on at most that many bookings
        if self.requires or self.counts:
            options = [(v, v, "flight", f["row"], f["price"], f["dep"].date()) for vs in F for v, f in vs] + \
                      [(v, v, "hotel", h["row"], h["price"], h["ci"]) for v, _, h in H] + \
                      [(w["var"], w["var"], "attraction", w["a"]["row"], w["a"]["price"], w["day"]) for w in visits]
            for v, _, c in C:               # a booking of several cars is one booking
                made = v
                if m.ub[v] > 1:
                    made = m.var(0)
                    m.row([(made, 1), (v, -1)], -INF, 0)
                    m.row([(v, 1), (made, -m.ub[v])], -INF, 0)
                options.append((v, made, "car", c["row"], c["price"], c["ci"]))
            codes_on = {}                   # option var -> [(saving var, code)]
            for sv, ov, code, _ in savings:
                codes_on.setdefault(ov, []).append((sv, code))
            for req in self.requires:
                terms = []
                for v, made, kind, row, _, _ in options:
                    a = self.attrs(kind, row)
                    if all(a.get(k) == x for k, x in req["rule"].items()):
                        terms.append((made, 1))
                        if req.get("allowed") is not None:
                            terms += [(sv, -1) for sv, code in codes_on.get(v, ()) if code not in req["allowed"]]
                if not terms:
                    return None
                m.row(terms, 1, INF)
            for spec in self.counts:
                want, terms = frozenset(spec["earns"]), []
                for v, made, kind, row, price, day in options:
                    a = self.attrs(kind, row)
                    earns = frozenset(c for c, rule in spec["rules"].items() if all(a.get(k) == x for k, x in rule.items()))
                    if earns - {spec["code"]} != want:
                        continue
                    key = row["flight_number"] if kind == "flight" else row["key"]
                    if (price > 0 and self.factor(kind, key, day) > 1) != spec["offer"]:
                        continue
                    if spec["code"] is None:
                        terms += [(made, 1)] + [(sv, -1) for sv, code in codes_on.get(v, ()) if code in spec["rules"]]
                    else:
                        terms += [(sv, 1) for sv, code in codes_on.get(v, ()) if code == spec["code"]]
                if terms:
                    m.row(terms, -INF if spec["lo"] is None else spec["lo"], INF if spec["hi"] is None else spec["hi"])
                elif spec["lo"]:
                    return None

        if self.pace:
            lo, hi = self.pace[0] * 60, self.pace[1] * 60
            big = 24 * 60
            for i, stay in enumerate(stays):
                always, cond = self.full_days(stay, list(variants[i]))
                for x in always:
                    m.row([(w["var"], w["a"]["minutes"]) for w in visits if w["day"] == x], lo, hi)
                if cond is not None:
                    f0 = [v for v, f in F[i] if f["offset"] == 0]
                    terms = [(w["var"], w["a"]["minutes"]) for w in visits if w["day"] == cond]
                    m.row(terms + [(v, -lo) for v in f0], 0, INF)
                    m.row(terms + [(v, big) for v in f0], -INF, hi + big)
        for p, terms in share_terms.items():
            m.row(terms, -INF, self.budgets[p])
        if cutoff is not None:
            m.row(cost_terms, -INF, cutoff - 1)      # only a strictly cheaper plan is of use

        m.start()
        self.stats["solved"] += 1
        while True:
            x = m.run()
            if x is None:
                return None
            chosen = sorted((w for w in visits if x[w["var"]]), key=lambda w: w["start"])
            cuts = []
            for a, b in zip(chosen, chosen[1:]):
                gap = TT.min_travel_minutes(P._km(a["a"]["pos"], b["a"]["pos"]))
                if a["end"] + dt.timedelta(minutes=gap) > b["start"]:
                    cuts.append([(a["var"], 1), (b["var"], 1)])
            if not cuts:
                break
            for c in cuts:
                m.add_row(c, -INF, 1)
            self.stats["cuts"] += len(cuts)
        used = {ov: (code, amount) for sv, ov, code, amount in savings if x[sv]}
        return self._plan(route, x, F, H, C, chosen, sum(x[v] * c for v, c in cost_terms), used)

    def _plan(self, route, x, F, H, C, chosen, cost, used=None):
        plan, used = [], used or {}
        for vs in F:
            for v, f in vs:
                if x[v]:
                    plan.append({"_var": v, "kind": "flight", "key": f["row"]["flight_number"], "id": f["row"]["flight_number"],
                                 "date": f["dep"].date().isoformat(), "people": list(self.members),
                                 "seat_types": dict(self.seats), "price": f["price"] / 100})
        for v, city, h in H:
            if x[v]:
                plan.append({"_var": v, "kind": "hotel", "key": h["row"]["key"], "id": h["row"]["id"], "name": h["row"]["name"],
                             "check_in": h["ci"].isoformat(), "check_out": h["co"].isoformat(),
                             "rooms": [{"room_type": r["type"], "guests": list(r["guests"]), "paid": r["paid"] / 100}
                                       for r in h["rooms"]],
                             "price": h["price"] / 100})
        for w in chosen:
            row = w["a"]["row"]
            plan.append({"_var": w["var"], "kind": "attraction", "key": row["key"], "id": row["id"], "name": row["attraction_name"],
                         "date": w["day"].isoformat(), "start_time": w["start"].strftime("%H:%M"),
                         "people": list(self.members), "price": w["a"]["price"] / 100})
        for v, city, c in C:
            if x[v]:
                plan.append({"_var": v, "kind": "car", "key": c["row"]["key"], "id": c["row"]["id"],
                             "pickup_date": c["ci"].isoformat(), "return_date": c["co"].isoformat(),
                             "count": x[v], "price": x[v] * c["price"] / 100})
        for it in plan:
            if it.get("_var") in used:
                code, amount = used[it["_var"]]
                full = round(it["price"] * 100)
                it.update(discount_code=code, list_price=it["price"], discount=amount / 100, price=(full - amount) / 100)
                if it["kind"] == "hotel":      # each room pays its part of the discount
                    paid = [round(r["paid"] * 100) for r in it["rooms"]]
                    cut = [round(c * amount / full) if full else 0 for c in paid]
                    cut[-1] += amount - sum(cut)
                    for r, c, k in zip(it["rooms"], paid, cut):
                        r["paid"] = (c - k) / 100
            it.pop("_var", None)
        return {"route": route, "plan": plan, "cost_cents": cost}

    # -- the whole search ------------------------------------------------------------
    def solve(self):
        """{"plan", "cost", "shares", "route", "stats"} for the cheapest plan, or None if there is none."""
        if self.impossible or self.rooms_impossible:
            return None
        routes, starts = self.routes(), self.start_dates()
        outlines = []
        for route in routes:
            for start in starts:
                for split in splits(self.group["trip_length"] - 1, len(route)):
                    legs, stays = self.outline(route, start, split)
                    self.stats["outlines"] += 1
                    lb = self.lower_bound(legs, stays)
                    if lb is None:
                        self.stats["bounded_out"] += 1
                        continue
                    outlines.append((lb, len(outlines), route, legs, stays))
        outlines.sort(key=lambda o: (o[0], o[1]))
        best = None
        for lb, _, route, legs, stays in outlines:
            if best is not None and lb >= best["cost_cents"]:
                break
            res = self.solve_outline(route, legs, stays, cutoff=best["cost_cents"] if best else None)
            if res is not None:
                best = res
        if best is None:
            return None
        ev = P.evaluate(self.trip, best["plan"])
        if not ev["complete"] or ev["hard_broken"] or ev["travel_problems"] or cents(ev["cost"]) != best["cost_cents"]:
            raise AssertionError(f"the solver's plan fails the check: {ev['problems']} {ev['hard_broken']} "
                                 f"{ev['travel_problems']} cost {ev['cost']} vs {best['cost_cents'] / 100}")
        return {"plan": best["plan"], "cost": best["cost_cents"] / 100, "route": best["route"],
                "shares": {p: round(v, 2) for p, v in P.shares(best["plan"], self.members).items()},
                "stats": dict(self.stats)}


def solve(kb, group, include=(), exclude=(), city_order="any", price_factor=None, limits=(), discounts=(), requires=(),
          counts=(), links=()):
    return PlanSolver(kb, group, include, exclude, city_order, price_factor, limits, discounts, requires, counts, links).solve()
