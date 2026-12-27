"""
booking_env.py — the booking environment: the agent's search, booking and helper tools.

One BookingEnv per task. It holds the task's world state (what is unavailable, the
promotions, the price changes) and every booking made in the episode. Tools are called with
env.call(name, args) and return the text the agent sees; every call is also recorded in
env.events, and the bookings in env.bookings, for grading and for the readable log.

World state, read from task["hidden"] (format in TASK_GENERATION.md, section 11):
- "blocked": items that fail when booked, on the dates given:
    flight      {"kind": "flight", "key": <flight number>, "dates": [...]}  sold out; or with
                "seats_left": n (fewer seats than that many passengers fail), or with
                "seat_types_left": {"window": n, ...} (more of that type gives an offer)
    hotel       {"kind": "hotel", "key": <hotel_key>, "dates": [nights]}  no rooms at all; or with
                "room_types": [...] (those types gone: the closest other type is offered)
    attraction  {"kind": "attraction", "key": <attraction_key>, "dates": [...]}  sold out; or with
                "slots": ["10:00", ...] (only those slots sold out)
    car         {"kind": "car", "key": <car_key>, "dates": [...]}  not available on those days
- "capacity": what is left of items, shared by all the groups (user, 2026-11-25): a booking by one group uses
                 it up for every group, and a cancellation gives it back. Each {"kind", "key", "dates", "left"},
                 for each of the dates on its own, and any of "seat_type", "room_type", "start_time" (only that
                 seat type, room type or slot). The seat limits of "blocked" are shared in the same way.
- "promotions": {"code", "earned_by": {...}, "applies_to": {...}, "discount": 0.4, "valid_minutes": 15}.
                 earned_by / applies_to match a booking by "kind" and any of "airline", "chain", "brand",
                 "city", and "key" (one item: a flight number or a key like "Naha#12"; 2026-12-03). valid_minutes (required): how long the code works after the booking that earns it;
                 in that time it can be used any number of times, by any group (user, 2026-12-01).
- "free_cancellation": [{"kind", "key", "minutes"}]: items that can be cancelled for free for this long
                 after they are booked, before their usual terms apply. No other item has such a period, and
                 only the booking confirmation tells the agent about it (user, 2026-12-01).
- "provider_events" (user, 2026-12-01; built 2026-12-03): cancellations from outside, by a hotel, airline,
                 attraction or car company. Each {"id", "closes": [{"kind", "key", "dates", and for an attraction
                 optionally "start_time"}], "after_calls", and optionally "reason"}. The first booking, by any group,
                 of anything in "closes" sets it off; it comes after_calls tool calls later (every call that runs
                 counts, also ask_to_give_up), or when the agent calls finish, whichever is first. Then everything in
                 "closes" is unavailable from then on, and every active booking of it (of any group) is cancelled and
                 refunded in full. The notice added to the result of that call names only those bookings: not the
                 reason, nor what else closes, which the agent finds out when a booking of it fails (user,
                 2026-12-03). If it cancelled none of them, there is no notice. At finish with a notice, the
                 episode does not end: the agent gets it and goes on. "reason" (or "notice", in older tasks) is for
                 the task's write-up and is never shown. Codes earned by a
                 cancelled booking stop working and their discounts are taken back, as when the agent cancels
                 (chosen 2026-12-03, so that the whole-task solver, which never books what will be cancelled,
                 stays the cheapest possible). An event that is never set off never comes.
- "price_change_rate" (default 0.10) and "price_change_range" (default [0.10, 0.30]): a
  booking whose item and date fall in the hashed share gets an offer at a higher price.

Time (clock.py, user 2026-11-30): the agent's thinking and writing (think, user 2026-12-01) and every
call's cost move the episode's clock, and every response ends with the time. A deadline (a code's, a
free cancellation's, an offer's) is checked against the time when the call starts, and begins when the
call that sets it ends. Deadlines are kept as the text the agent sees ("YYYY-MM-DD HH:MM:SS"), which
sorts in time order. Calls of one message that run together (the mix, clock.batches) all run at the same
moment with start_call; end_batch then moves the clock by the longest one and adds the time lines.
env.call runs one call on its own.

Rules decided with the user are in TOOLS.md and BOOKING_LAYER_PLAN.md.
"""

import datetime as dt
import inspect
import math

import clock
import pricing
import travel_time
from knowledge_base import KnowledgeBase, minutes
from promo_rules import or_list, rule_matches
from strings_en import ENV as S, MODE_NAMES

GROUP_IDS = ("A", "B", "C")
SEAT_TYPES = ("window", "middle", "aisle")
SEAT_LETTERS = {  # layout -> {letter: seat type}
    "3-3": {"A": "window", "B": "middle", "C": "aisle", "D": "aisle", "E": "middle", "F": "window"},
    "3-3-3": {"A": "window", "B": "middle", "C": "aisle", "D": "aisle", "E": "middle", "F": "aisle",
              "H": "aisle", "J": "middle", "K": "window"},
}
# a passenger with no seat wish gets a middle seat when one is free (user, 2026-11-17); before, aisle came
# first, so every aisle wish was met without the agent asking
ANY_SEAT_ORDER = ("middle", "window", "aisle")
SEAT_FALLBACK = {"window": ("aisle", "middle"), "aisle": ("window", "middle"), "middle": ("aisle", "window")}
# words the agent may use for an attraction type, checked in this order: "theme" and "amusement" come before
# "park", since "theme park" holds "park" (before 2026-11-26 "park" came first, so theme parks were read as nature)
ATTRACTION_TYPES = {"theme": "Theme Park/Amusement Park", "amusement": "Theme Park/Amusement Park",
                    "nature": "Nature/Scenery/Park", "scenery": "Nature/Scenery/Park", "park": "Nature/Scenery/Park",
                    "historic": "Historic Site/Landmark", "landmark": "Historic Site/Landmark",
                    "museum": "Museum/Art Gallery", "gallery": "Museum/Art Gallery"}


def attraction_type(value):
    """The attraction type meant by value: the full type name (any case), else the first word of
    ATTRACTION_TYPES found in it, else value itself (which then matches nothing)."""
    t = str(value).strip().lower()
    for name in ATTRACTION_TYPES.values():
        if t == name.lower():
            return name
    return next((v for k, v in ATTRACTION_TYPES.items() if k in t), str(value))
# what a limit on an item may be narrowed to
LIMIT_TYPE = {"flight": "seat_type", "hotel": "room_type", "attraction": "start_time", "car": None}
HOTEL_FEE_RATE, ATTRACTION_FEE_RATE, FLIGHT_FEE_RATE = 0.10, 0.20, 0.10
DEFAULT_TOP_K = 10


def task_seed(task):
    """What the task's hidden draws (price changes at booking, seat rows) are seeded with: its ID, or the ID of the
    task it is a new version of ("seed_id", 2026-12-10), so a new version keeps the same prices and reference."""
    return task.get("seed_id") or task["task_id"]


def price_change_factor(task_id, kind, key, day, rate=0.10, size=(0.10, 0.30)):
    """Factor (> 1) if a booking of this item, starting on this day, gets a price change; else None.
    Shared with the planner, so the reference plans cost what the agent will pay."""
    day = day.isoformat() if isinstance(day, dt.date) else day
    if pricing._unit(task_id, "price-change", kind, key, day) >= rate:
        return None
    lo, hi = size
    return 1 + lo + (hi - lo) * pricing._unit(task_id, "price-change-size", kind, key, day)


class Invalid(Exception):
    """A request the agent got wrong; the message is returned as the tool result."""
    outcome = "invalid"


class CodeExpired(Invalid):
    """A booking with a promo code whose time has run out."""
    outcome = "code_expired"


class OfferExpired(Invalid):
    """An answer to an offer whose time has run out."""
    outcome = "offer_expired"


def money(x):
    return f"{x:,.2f}"


def _date(value, arg="date"):
    if value in (None, ""):
        raise Invalid(S["bad_args"].format(detail=S["missing_arg"].format(arg=arg)))
    try:
        return dt.date.fromisoformat(str(value).strip())
    except ValueError:
        raise Invalid(S["bad_args"].format(detail=S["bad_date"].format(value=value)))


def _time(value):
    v = str(value).strip()
    try:
        h, m = v.split(":")
        assert 0 <= int(h) < 24 and 0 <= int(m) < 60
        return f"{int(h):02d}:{int(m):02d}"
    except (ValueError, AssertionError):
        raise Invalid(S["bad_args"].format(detail=S["bad_time"].format(value=value)))


def _list(value):
    if value in (None, ""):
        return []
    if isinstance(value, str):
        return [v.strip() for v in value.split(",") if v.strip()]
    return list(value)



def _airlines(value):
    """The airline filter of search_flights: one airline code or a list of them, any case (2026-12-10, user)."""
    return {str(a).strip().upper() for a in _list(value) if str(a).strip()}


def _chains(value):
    """The chain filter of search_hotels: chain or brand names, one or a list, any case (2026-12-10, user)."""
    return {str(c).strip().lower() for c in _list(value) if str(c).strip()}


def _companies(value):
    """The company filter of search_cars: rental company names, one or a list, any case (2026-12-10, user)."""
    return {str(c).strip().lower() for c in _list(value) if str(c).strip()}


def _in_chains(h, chains):
    return not chains or (h["chain"] or "").lower() in chains or (h["brand"] or "").lower() in chains

def _days(start, end):
    return [start + dt.timedelta(days=i) for i in range((end - start).days)]


def _duration(dep, arr):
    m = (minutes(arr) - minutes(dep)) % (24 * 60)
    return f"{m // 60}h {m % 60:02d}m"


class BookingEnv:
    def __init__(self, task, kb=None, joint_planner=False):
        self.kb = (kb or KnowledgeBase()).for_task(task)    # the task's own data changes, if any (2026-12-10)
        self.joint_planner = joint_planner      # plan_trips_together is given to the agent only when on (2026-11-26)
        self.task = task
        self.task_id = task["task_id"]
        self.seed = task_seed(task)
        self.members = {g["group_id"]: [u["name"] for u in g["users"]] for g in task["groups"]}
        hidden = task.get("hidden", {})
        self.blocked = {}
        for b in hidden.get("blocked", []):
            for d in b["dates"]:
                self.blocked.setdefault((b["kind"], b["key"], d), []).append(b)
        self.capacity = {}      # (kind, key) -> its limits
        for s in hidden.get("capacity") or []:
            left = s.get("left")
            if not s.get("key") or s.get("kind") not in LIMIT_TYPE or not s.get("dates") or not isinstance(left, int) \
                    or isinstance(left, bool) or left < 0 \
                    or set(s) - {"kind", "key", "dates", "left", LIMIT_TYPE[s["kind"]]}:
                raise ValueError(f"capacity needs kind, key, dates and left (0 or more), and fits its kind; got {s!r}")
            self.capacity.setdefault((s["kind"], s["key"]), []).append(s)
        self.promotions = {p["code"].upper(): dict(p) for p in hidden.get("promotions", [])}
        self.earned = {}        # code -> {"booking_id", "group", "until"} (until: when it stops working)
        self.taken_back = []    # discounts taken back: {"code", "booking_id", "group", "amount"}
        self.revoked = []       # codes that stopped working: their earning booking was cancelled (never given again)
        self.change_rate = hidden.get("price_change_rate", 0.10)
        self.change_range = hidden.get("price_change_range", [0.10, 0.30])
        self.bookings = []      # every booking, active or cancelled, in order
        self.offers = {}        # offer_id -> pending booking
        self.offer_count = 0
        self.expired_offers = {}    # offer_id -> when it expired
        self.taken_seats = {}   # (flight number, date) -> {seat label: (booking or offer id, group)}
        self.events = []
        self.finished = False
        for p in self.promotions.values():
            clock.valid_minutes(p)      # a mistake in the task is reported now, not when the code is earned
        self.free_periods = clock.read_free_periods(task)
        self.provider_events = [dict(e, state="waiting") for e in read_provider_events(task)]
        self.calls_run = 0                      # tool calls that ran, for the provider events
        self.now = clock.start(task)
        self.starts = self.ends = self.now      # of the call being run (its end: without a search's extra minutes)
        self.shown = []                         # results shown by the search being run, one number per city
        self.thought = None                     # seconds of thinking and writing the agent has not been told yet
        self.thinking_seconds = 0               # thinking and writing in the whole episode

    # ------------------------------------------------------------------ time
    def think(self, seconds):
        """Move the clock by the time the agent took to think and write a message (real seconds, rounded to
        whole ones), before any call of that message runs. The next response says how long it was.
        Returns the time as it is logged."""
        started, self.thought = self.now, round(seconds)
        self.now = clock.after(started, seconds=self.thought)
        self.thinking_seconds += self.thought
        return {"seconds": self.thought, "started": clock.show(started), "ended": clock.show(self.now)}

    def respond(self, text, minutes=None):
        """A response to the agent with its time line. minutes: the time of the call it is the result of;
        left out for the reply to a message with no tool call (run_episode.py)."""
        thought, self.thought = self.thought, None
        return clock.stamp(text, self.now, thinking=thought, call=minutes)

    def span(self, minutes):
        """The time of a call that starts now, as it is logged. Also used for ask_to_give_up, which
        run_episode.py sends to the travellers."""
        return {"minutes": minutes, "started": clock.show(self.now), "ended": clock.show(clock.after(self.now, minutes))}

    def end_batch(self, calls):
        """End the calls that ran together, the records of start_call ({"result", "minutes", ...}): the clock
        moves by the longest one, and every result gets its time line, with the time after the batch."""
        self.now = clock.after(self.now, max((c["minutes"] for c in calls), default=0))
        for c in calls:
            c["result"] = self.respond(c["result"], c["minutes"])

    def _passed(self, until):
        """Whether a deadline has passed for the call being run; a call that starts exactly then is in time."""
        return clock.show(self.starts) > until

    def _expire_offers(self):
        for offer_id, b in list(self.offers.items()):
            if self._passed(b["offer_until"]):
                del self.offers[offer_id]
                self.expired_offers[offer_id] = b["offer_until"]

    def _release_seats(self, b):
        if b["kind"] == "flight":
            taken = self.taken_seats.get((b["number"], b["date"]), {})
            for label in b["seats"].values():
                taken.pop(label, None)

    def free_minutes(self, kind, row):
        """For how long after the booking this item can be cancelled for free before its usual terms apply,
        or None. Only for bookings: searches and plans never show it (user, 2026-12-01)."""
        key = row["flight_number"] if kind == "flight" else row["key"]
        return clock.free_minutes(kind, key, row.get("cancellation") or "free", self.free_periods)

    # ------------------------------------------------------------------ dispatch
    TOOLS = ("search_flights", "search_hotels", "search_attractions", "search_cars",
             "book_flight", "book_hotel", "book_attraction", "book_car", "answer_offer",
             "cancel_booking", "list_bookings", "list_room_types", "compute_travel_time", "write_note",
             "plan_trip", "plan_trips_together", "finish")

    def call(self, name, args, alone=True):
        """Run one call on its own (a batch of one) and return its result with the time line."""
        record = self.start_call(name, args, alone)
        self.end_batch([record])
        return record["result"]

    def start_call(self, name, args, alone=True):
        """Run one call at the current time, without moving the clock: end_batch does that, and adds the time
        line to the result. Returns the call's record, which is also in env.events.
        alone: whether this is the only tool call in the agent's message; finish is rejected otherwise
        (user, 2026-11-17: the agent must see the replies to its last messages before it ends)."""
        args = dict(args or {})
        outcome, minutes_, self.shown, ran = "ok", 0, [], False      # a call that never runs takes no time
        if self.finished:
            text, outcome = S["episode_over"], "after_finish"
        elif name == "finish" and not alone:
            text, outcome = S["finish_not_alone"], "invalid"
        elif name not in self.TOOLS or (name == "plan_trips_together" and not self.joint_planner):
            text, outcome = S["unknown_tool"].format(name=name), "invalid"
        else:
            fn = getattr(self, name)
            minutes_, ran = clock.call_minutes(name, args), True
            self.starts, self.ends = self.now, clock.after(self.now, minutes_)
            self._expire_offers()
            try:
                inspect.signature(fn).bind(**args)
                text, outcome = fn(**args)
            except Invalid as e:
                text, outcome = str(e), e.outcome
            except TypeError as e:
                if "argument" not in str(e):
                    raise
                text, outcome = S["bad_args"].format(detail=str(e)), "invalid"
            except ValueError as e:  # e.g. a number given as text that is not a number
                text, outcome = S["bad_args"].format(detail=str(e)), "invalid"
        record = {"tool": name, "args": args, "result": text, "outcome": outcome,
                  **self.span(minutes_ + clock.search_extra(self.shown))}
        if ran:
            self.after_call(record)
        self.events.append(record)
        return record

    # ------------------------------------------------------------------ provider cancellations
    def after_call(self, record):
        """Count a tool call that ran (also ask_to_give_up, which run_episode.py sends to the travellers), and
        let the provider events that are due come: their notices are added to the call's result."""
        self.calls_run += 1
        for e in self.provider_events:
            if e["state"] == "set off":
                e["calls_left"] -= 1
                if e["calls_left"] <= 0:
                    text = self._provider_event(e)
                    if text:        # no notice if it cancelled none of the agent's bookings
                        record["result"] += "\n\n" + text
                    record.setdefault("provider_events", []).append(e["id"])

    @staticmethod
    def _hits(spec, b):
        """Whether a booking is of an item in a provider event's "closes", on its dates."""
        if spec["kind"] != b["kind"] or spec["key"] != b["key"]:
            return False
        if spec["kind"] == "attraction" and spec.get("start_time") and spec["start_time"] != b.get("start_time"):
            return False
        days = [b["date"]] if b["kind"] in ("flight", "attraction") else [d.isoformat() for d in BookingEnv._booking_days(b)]
        return bool(set(days) & set(spec["dates"]))

    def _set_off(self, b):
        """A new booking sets off the provider events that close what it booked."""
        for e in self.provider_events:
            if e["state"] == "waiting" and any(self._hits(s, b) for s in e["closes"]):
                # the booking's own call is counted too, so +1: the event comes at the end of the after_calls-th call after it
                e.update(state="set off", calls_left=int(e["after_calls"]) + 1, set_off_by=b["id"],
                         set_off_at=clock.show(self.ends), set_off_call=self.calls_run + 1)

    def _provider_event(self, e):
        """The event comes now: what it closes is unavailable from now on, and every active booking of it is
        cancelled and refunded in full. Returns the text for the agent: the bookings it cancelled, and nothing about
        why or what else closes (user, 2026-12-03); "" if it cancelled none."""
        e.update(state="came", came_at=clock.show(self.ends), came_call=self.calls_run, cancelled=[])
        for s in e["closes"]:
            spec = {k: v for k, v in s.items() if k in ("kind", "key", "dates")}
            if s.get("start_time"):
                spec["slots"] = [s["start_time"]]
            for d in s["dates"]:
                self.blocked.setdefault((s["kind"], s["key"], d), []).append(spec)
        lines = [S["provider_notice"]]
        for b in self.bookings:
            if b["status"] == "active" and any(self._hits(s, b) for s in e["closes"]):
                lines.append(S["provider_cancelled"].format(booking_id=b["id"], group=b["group"], price=money(b["price"]),
                                                            summary=b["summary"]))
                more = self._cancel(b, 0.0, by=e["id"])
                if more:
                    lines.append(more)
                e["cancelled"].append(b["id"])
        return "\n".join(lines) if e["cancelled"] else ""

    # ------------------------------------------------------------------ helpers
    def _city(self, name):
        c = self.kb.city(name)
        if not c:
            raise Invalid(S["unknown_city"].format(city=name))
        return c

    def _cities(self, value):
        return [self._city(c) for c in _list(value)] or [self._city("")]

    def _group(self, group):
        g = str(group).strip().upper()
        if g not in self.members:
            raise Invalid(S["unknown_group"].format(group=group, groups=", ".join(self.members)))
        return g

    def _people(self, group, names, who):
        names = [str(n).strip() for n in names]
        if not names:
            raise Invalid(S["empty_people"].format(who=who))
        seen = set()
        for n in names:
            if n not in self.members[group]:
                raise Invalid(S["not_member"].format(name=n, group=group, members=", ".join(self.members[group])))
            if n in seen:
                raise Invalid(S["duplicate_name"].format(name=n))
            seen.add(n)
        # the group does not split (decided 2026-10-22): every flight, hotel and attraction booking is for
        # the whole group; enforced since 2026-11-17, after an agent put a group in two hotels
        missing = [m for m in self.members[group] if m not in seen]
        if missing:
            raise Invalid(S["not_whole_group"].format(who=who, group=group, missing=", ".join(missing)))
        return names

    def _blocks(self, kind, key, day):
        return self.blocked.get((kind, key, day.isoformat() if isinstance(day, dt.date) else day), [])

    def _limits(self, kind, key, day):
        """The limits (capacity) on this item on this day."""
        day = day.isoformat() if isinstance(day, dt.date) else day
        return [s for s in self.capacity.get((kind, key), ()) if day in s["dates"]]

    @staticmethod
    def _booking_days(b):
        """The days on which a hotel, attraction or car booking uses its item."""
        if b["kind"] == "attraction":
            return [dt.date.fromisoformat(b["date"])]
        first, last = ("check_in", "check_out") if b["kind"] == "hotel" else ("pickup_date", "return_date")
        return _days(dt.date.fromisoformat(b[first]), dt.date.fromisoformat(b[last]))

    @staticmethod
    def _units(limit, b):
        """How much of a limit a hotel, attraction or car booking uses, on each of its days."""
        if b["kind"] == "hotel":
            return sum(limit.get("room_type") in (None, r["room_type"]) for r in b["rooms"])
        if b["kind"] == "attraction":
            return len(b["people"]) if limit.get("start_time") in (None, b["start_time"]) else 0
        return b["count"]

    def _left(self, limit, day):
        """How much of a limit is left on this day, after the active bookings of all the groups."""
        used = sum(self._units(limit, x) for x in self.bookings if x["status"] == "active"
                   and (x["kind"], x["key"]) == (limit["kind"], limit["key"]) and day in self._booking_days(x))
        return max(0, limit["left"] - used)

    def _too_few(self, b):
        """Why too little is left for this hotel, attraction or car booking, or None. (Flights: _seats_now.)"""
        for day in self._booking_days(b):
            for limit in self._limits(b["kind"], b["key"], day):
                asked, left = self._units(limit, b), self._left(limit, day)
                if asked > left:
                    what = {"left": left, "asked": asked, "name": b["name"], "date": day}
                    if b["kind"] == "hotel":
                        return S["limit_rooms"].format(room_type=f"{limit['room_type']} " if limit.get("room_type") else "", **what)
                    if b["kind"] == "attraction":
                        slot = S["limit_slot"].format(time=limit["start_time"]) if limit.get("start_time") else ""
                        return S["limit_tickets"].format(slot=slot, **what)
                    return S["limit_cars"].format(id=b["item_id"], **what)
        return None

    def _price_change(self, kind, key, day):
        return price_change_factor(self.seed, kind, key, day, self.change_rate, self.change_range)

    def _revoked(self, code):
        return any(r["code"] == code for r in self.revoked)

    @staticmethod
    def _matches(rule, attrs):
        return rule_matches(rule, attrs)

    def _promo(self, code, attrs):
        """The promotion for this code if it applies to a booking with these attributes."""
        if not code:
            return None
        code = str(code).strip().upper()
        p = self.promotions.get(code)
        if self._revoked(code):
            raise Invalid(S["promo_gone"].format(code=code))
        if p is None or code not in self.earned:
            raise Invalid(S["promo_unknown"].format(code=code))
        if not self._matches(p["applies_to"], attrs):
            raise Invalid(S["promo_wrong_target"].format(code=code, target=self._target_text(p),
                                                         this=self._this_text(attrs)))
        until = self.earned[code]["until"]
        if self._passed(until):
            raise CodeExpired(S["promo_expired"].format(code=code, until=until))
        return p

    @staticmethod
    def _target_text(p):
        """What a code is for, as the agent is told: the kind of booking, and the airline, chain or city it needs."""
        a = p["applies_to"]
        if a.get("kind") == "flight":
            text = S["target_airline"].format(airline=or_list(a["airline"])) if a.get("airline") else S["target_airline"].format(airline="").strip()
            return text + (S["target_from"].format(city=a["city"]) if a.get("city") else "")
        if a.get("kind") == "hotel" and (a.get("chain") or a.get("brand")):
            text = S["target_chain"].format(chain=or_list(a.get("chain") or a.get("brand")))
        elif a.get("kind") == "car" and a.get("company"):
            text = S["target_company"].format(company=or_list(a["company"]))
        elif a.get("kind") == "attraction" and a.get("type"):
            text = S["target_attraction_type"].format(types=or_list(a["type"]))
        else:
            text = S["target_" + a.get("kind", "hotel")]
        return text + (S["target_in"].format(city=a["city"]) if a.get("city") else "")

    @staticmethod
    def _this_text(attrs):
        if attrs["kind"] == "flight":
            return S["this_flight"].format(airline=attrs.get("airline"))
        if attrs["kind"] == "hotel":
            text = S["this_hotel"].format(chain=attrs["chain"]) if attrs.get("chain") else S["this_hotel_no_chain"]
        elif attrs["kind"] == "car" and attrs.get("company"):
            text = S["this_car_company"].format(company=attrs["company"])
        elif attrs["kind"] == "attraction" and attrs.get("type"):
            text = S["this_attraction_type"].format(type=attrs["type"])
        else:
            text = S.get("this_" + attrs["kind"]) or S["this_other"].format(kind=attrs["kind"])
        return text + (S["this_in"].format(city=attrs["city"]) if attrs.get("city") else "")

    # ------------------------------------------------------------------ searches
    def search_flights(self, origin, destination, date, depart_after=None, depart_before=None,
                       max_price=None, airline=None, sort_by="price", top_k=DEFAULT_TOP_K):
        o, d, day = self._city(origin), self._city(destination), _date(date)
        rows = self.kb.routes.get((o, d), [])
        if not rows:
            return S["no_direct_flights"].format(origin=o, destination=d), "ok"
        lat = self.kb.latitude(o)
        airlines = _airlines(airline)
        res = []
        for f in rows:
            if airlines and f["airline_code"].upper() not in airlines:
                continue
            if depart_after and minutes(f["departure_time"]) < minutes(_time(depart_after)):
                continue
            if depart_before and minutes(f["departure_time"]) > minutes(_time(depart_before)):
                continue
            price = pricing.flight_ticket(f, day, lat)
            if max_price not in (None, "") and price > float(max_price):
                continue
            res.append((f, price))
        key = (lambda x: (minutes(x[0]["departure_time"]), x[1])) if sort_by == "departure_time" else (lambda x: (x[1], x[0]["departure_time"]))
        res.sort(key=key)
        lines = [S["flight_line"].format(
            number=f["flight_number"], origin=o, dep_airport=f["departure_airport_name"], dep=f["departure_time"],
            destination=d, arr_airport=f["arrival_airport_name"], arr=f["arrival_time"],
            next_day=S["next_day"] if f["arrival_time"] < f["departure_time"] else "",
            duration=_duration(f["departure_time"], f["arrival_time"]),
            price=money(p), cancellation=self._flight_terms(f, p)) for f, p in res[:int(top_k)]]
        return self._results(lines, len(res)), "ok"

    def _flight_terms(self, f, price):
        c = f["cancellation"]
        if c.startswith("fee"):
            return S["cancel_flight_fee"].format(fee=money(FLIGHT_FEE_RATE * price))
        return S["cancel_non_refundable"] if c == "non-refundable" else S["cancel_free"]

    def _results(self, lines, total, extra=""):
        self.shown.append(len(lines))
        if not lines:
            return S["no_results"]
        return S["results_header"].format(n=total, extra=extra) + "\n\n" + "\n\n".join(lines)

    def search_hotels(self, city, check_in, check_out, name=None, min_stars=None, min_rating=None,
                      max_price_per_night=None, amenities=None, chain=None, sort_by="rating", top_k=DEFAULT_TOP_K):
        ci, co = _date(check_in, "check_in"), _date(check_out, "check_out")
        if co <= ci:
            raise Invalid(S["dates_order"].format(late="check_out", early="check_in"))
        nights = (co - ci).days
        wanted = {a.lower() for a in _list(amenities)}
        chains = _chains(chain)
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for h in self.kb.items("hotel", c):
                if name and str(name).lower() not in h["name"].lower():
                    continue
                if not _in_chains(h, chains):
                    continue
                if min_stars not in (None, "") and float(h["star"]) < float(min_stars):
                    continue
                if min_rating not in (None, "") and float(h["rating"]) < float(min_rating):
                    continue
                if not wanted <= {a.lower() for a in h["amenities"]}:
                    continue
                base = pricing.hotel_stay(h, "standard double", ci, co, lat)
                if max_price_per_night not in (None, "") and base / nights > float(max_price_per_night):
                    continue
                res.append((h, base))
            if sort_by == "price":
                res.sort(key=lambda x: (x[1], -float(x[0]["rating"])))
            elif sort_by == "stars":
                res.sort(key=lambda x: (-float(x[0]["star"]), -float(x[0]["rating"]), x[1]))
            else:
                res.sort(key=lambda x: (-float(x[0]["rating"]), x[1]))
            lines = []
            for h, _ in res[:int(top_k)]:
                rooms = " · ".join(f"{rt} ${money(pricing.hotel_stay(h, rt, ci, co, lat))}" for rt in h["room_types"])
                lines.append(S["hotel_line"].format(
                    id=h["id"], name=h["name"], stars=_num(h["star"]), rating=h["rating"], area=h["area"],
                    chain=S["hotel_chain"].format(brand=h["brand"], chain=h["chain"]) if h["chain"] else "",
                    amenities=", ".join(h["amenities"]), check_in=ci, check_out=co, nights=nights, rooms=rooms,
                    cancellation=self._hotel_terms(h)))
            out.append((c, lines, len(res)))
        return self._multi_city(out), "ok"

    def _multi_city(self, out):
        if len(out) == 1:
            return self._results(out[0][1], out[0][2])
        return "\n\n".join(S["city_header"].format(city=c) + "\n" + self._results(lines, n) for c, lines, n in out)

    @staticmethod
    def _hotel_terms(h):
        return S["cancel_hotel_fee"] if h["cancellation"].startswith("fee") else S["cancel_free"]

    def search_attractions(self, city, date, name=None, type=None, facilities=None, max_ticket_price=None,
                           min_rating=None, sort_by="rating", top_k=DEFAULT_TOP_K):
        day = _date(date)
        wanted = {a.lower() for a in _list(facilities)}
        type_name = attraction_type(type) if type else None
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for a in self.kb.items("attraction", c):
                if name and str(name).lower() not in a["attraction_name"].lower():
                    continue
                if type_name and a["type"] != type_name:
                    continue
                if not wanted <= {f.lower() for f in a["facilities"]}:
                    continue
                if min_rating not in (None, "") and float(a["rating"]) < float(min_rating):
                    continue
                price = pricing.attraction_ticket(a, day, lat)
                if max_ticket_price not in (None, "") and price > float(max_ticket_price):
                    continue
                res.append((a, price))
            if sort_by == "duration":
                res.sort(key=lambda x: (_hours(x[0]), x[1]))
            elif sort_by == "price":
                res.sort(key=lambda x: (x[1], -float(x[0]["rating"]), x[0]["attraction_name"]))
            else:
                res.sort(key=lambda x: (-float(x[0]["rating"]), x[1], x[0]["attraction_name"]))
            lines = [S["attraction_line"].format(
                id=a["id"], name=a["attraction_name"], type=a["type"], rating=a["rating"], hours=a["open_hours"],
                visit=a["duration_of_visit"], slots=self._slots_text(a), price=money(p),
                cancellation=S["cancel_attraction_fee"].format(fee=money(ATTRACTION_FEE_RATE * p)),
                facilities=", ".join(a["facilities"])) for a, p in res[:int(top_k)]]
            out.append((c, lines, len(res)))
        return self._multi_city(out), "ok"

    @staticmethod
    def _slots_text(a):
        if not a["slot_starts"]:
            return S["attraction_day_ticket"]
        return S["attraction_slots"].format(hours=a["slot_hours"], first=a["slot_starts"][0], last=a["slot_starts"][-1])

    def search_cars(self, city, pickup_date, return_date, car_type=None, min_seats=None, extra_services=None,
                    max_price_per_day=None, company=None, sort_by="price", top_k=DEFAULT_TOP_K):
        start, end = _date(pickup_date, "pickup_date"), _date(return_date, "return_date")
        if end <= start:
            raise Invalid(S["dates_order"].format(late="return_date", early="pickup_date"))
        days = _days(start, end)
        wanted = {a.lower() for a in _list(extra_services)}
        companies = _companies(company)
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for car in self.kb.items("car", c):
                if car_type and car["car_type"].lower() != str(car_type).lower():
                    continue
                if companies and car.get("company", "").lower() not in companies:
                    continue
                if min_seats not in (None, "") and int(car["capacity"]) < int(min_seats):
                    continue
                if not wanted <= {e.lower() for e in car["extra_services"]}:
                    continue
                total = round(sum(pricing.car_day(car, d, lat) for d in days), 2)
                if max_price_per_day not in (None, "") and total / len(days) > float(max_price_per_day):
                    continue
                res.append((car, total))
            if sort_by == "seats":
                res.sort(key=lambda x: (-int(x[0]["capacity"]), x[1]))
            else:
                res.sort(key=lambda x: x[1])
            lines = [S["car_line"].format(
                id=car["id"], car_type=car["car_type"], seats=car["capacity"], company=car.get("company", ""),
                pickup=car["pickup_location"], per_day=money(t / len(days)), total=money(t), days=len(days),
                extras=", ".join(car["extra_services"])) for car, t in res[:int(top_k)]]
            out.append((c, lines, len(res)))
        return self._multi_city(out), "ok"

    # ------------------------------------------------------------------ bookings
    def _new_id(self, prefix, existing):
        return f"{prefix}-{len(existing) + 1:04d}"

    def _finish_request(self, b, changes):
        """Book b now, or turn it into an offer if anything changed (price, room, seats). Nothing if too few are left."""
        short = self._too_few(b) if b["kind"] != "flight" else None
        if short:
            return short, "unavailable"
        if not changes:
            return self._commit(b), "booked"
        self.offer_count += 1
        offer_id = f"O-{self.offer_count:04d}"
        b["offer_id"], b["offer_until"] = offer_id, clock.show(clock.after(self.ends, clock.OFFER_OPEN))
        self.offers[offer_id] = b
        lines = list(changes)       # nothing is held: what is offered may be gone when it is accepted (user, 2026-12-01)
        if not b["price_change"] and b["price"] != b["asked_price"]:
            lines.append(S["offer_total"].format(new_total=money(b["price"]), old_total=money(b["asked_price"])))
        return "\n".join(lines + [S["offer_question"].format(offer_id=offer_id, until=b["offer_until"])]), "offer"

    def _price_and_promo(self, b, list_price, attrs, code, asked_list=None):
        """Fill in the price fields of a pending booking; returns the price-change line or None.
        asked_list: the list price of what was asked for, when the offer changes it (another room type)."""
        promo = self._promo(code, attrs)
        rate = promo["discount"] if promo else 0.0
        factor = self._price_change(b["kind"], b["key"], dt.date.fromisoformat(b["first_day"]))
        if not list_price:   # a free item has no price to change ("$0.00 (was $0.00)" in task_008, 2026-11-12)
            factor = None
        price = round(list_price * (factor or 1), 2)
        discount = round(price * rate, 2)
        asked = asked_list if asked_list is not None else list_price
        b.update(attrs=attrs, list_price=list_price, price_change=factor, discount_code=promo["code"].upper() if promo else None,
                 discount=discount, price=round(price - discount, 2), asked_price=round(asked - round(asked * rate, 2), 2))
        if factor:
            return S["offer_price"].format(new=money(b["price"]), old=money(b["asked_price"]))
        return None

    def _commit(self, b):
        b["id"] = f"B-{len(self.bookings) + 1:04d}"
        b["status"] = "active"
        b.pop("offer_id", None)
        b.pop("offer_until", None)
        b["booked_at"] = clock.show(self.ends)
        free = self.free_minutes(b["kind"], self.kb.row(b["kind"], b["key"]))
        b["free_until"] = clock.show(clock.after(self.ends, free)) if free is not None else None
        self.bookings.append(b)
        self._set_off(b)
        if b["kind"] == "flight":
            for label in b["seats"].values():
                self.taken_seats.setdefault((b["number"], b["date"]), {})[label] = (b["id"], b["group"])
        if b["discount_code"]:
            b["code_owner_group"] = self.earned[b["discount_code"]]["group"]
        lines = [S["booked"].format(booking_id=b["id"], group=b["group"]), b["summary_long"],
                 S["booked_price"].format(total=money(b["price"]), discount=S["booked_discount"].format(
                     code=b["discount_code"], amount=money(b["discount"])) if b["discount_code"] else ""),
                 S["booked_cancellation"].format(terms=b["terms_text"] if b["free_until"] is None else
                                                 S["cancel_until"].format(until=b["free_until"], terms=b["terms_text"]))]
        b["earned"] = []
        for code, p in self.promotions.items():
            # a code is given once in an episode (user, 2026-12-01): not again after it was revoked
            if code not in self.earned and not self._revoked(code) and self._matches(p["earned_by"], b["attrs"]):
                valid = clock.valid_minutes(p)
                until = clock.show(clock.after(self.ends, valid))
                self.earned[code] = {"booking_id": b["id"], "group": b["group"], "until": until}
                b["earned"].append(code)
                lines.append(S["promotion"].format(pct=round(p["discount"] * 100), target=self._target_text(p), code=code,
                                                   minutes=valid, until=until))
        return "\n".join(lines)

    @staticmethod
    def _share_paid(b):
        """Share a hotel booking's price among its rooms and nights, in proportion to their list prices."""
        ratio = b["price"] / b["list_price"] if b["list_price"] else 1
        for r in b["rooms"]:
            r["paid_nightly"] = [round(x * ratio, 2) for x in r["nightly"]]
            r["paid"] = round(sum(r["paid_nightly"]), 2)

    def _per_person(self, b):
        """How the booking's price is shared among the travellers: equally among the group, hotels included
        (user, 2026-11-25; before, a room's price was split among its guests only)."""
        if b["kind"] == "hotel":
            people = self.members[b["group"]]
            return {p: b["price"] / len(people) for p in people}
        people = b["people"] if b["kind"] != "car" else self.members[b["group"]]
        return {p: b["price"] / len(people) for p in people}

    def book_flight(self, group, flight_number, date, passengers, discount_code=None):
        g, day = self._group(group), _date(date)
        f = self.kb.flight_by_number.get(str(flight_number).strip().upper())
        if f is None:
            raise Invalid(S["unknown_flight"].format(number=flight_number))
        pax = []
        for p in passengers or []:
            p = p if isinstance(p, dict) else {"name": p}
            seat = str(p.get("seat") or "any").lower()
            if seat not in SEAT_TYPES + ("any",):
                raise Invalid(S["bad_seat"].format(seat=seat))
            pax.append((p.get("name", ""), seat))
        names = self._people(g, [n for n, _ in pax], "passengers")
        num = f["flight_number"]
        seats_left, type_left, taken = self._seats_now(f, day)
        full = self._too_few_seats(num, day, seats_left, len(names))
        if full:
            return full, "unavailable"
        seats, short = self._assign_seats(f, day, pax, type_left, taken)
        lat = self.kb.latitude(f["departure_city"])
        ticket = pricing.flight_ticket(f, day, lat)
        b = {"kind": "flight", "group": g, "key": num, "number": num, "item_id": num, "date": day.isoformat(),
             "first_day": day.isoformat(), "people": names, "seats": seats,
             "seat_types": {n: self._seat_type(f, seats[n]) for n in names},
             "asked_seats": dict(pax), "cancellation": f["cancellation"], "unit_price": ticket}
        attrs = {"kind": "flight", "airline": f["airline_code"], "city": f["departure_city"], "key": num}
        change = self._price_and_promo(b, round(ticket * len(names), 2), attrs, discount_code)
        b["terms_text"] = self._flight_terms(f, b["price"] / len(names))
        b["summary_long"] = self._flight_text(f, day, b)
        b["summary"] = f"flight {num} {day} {f['departure_city']} → {f['arrival_city']}, {len(names)} passenger(s)"
        changes = [change] if change else []
        if short:
            changes.append(S["offer_seats"].format(left=short[1], seat=short[0], number=num, date=day, seats=self._seat_text(b)))
        return self._finish_request(b, changes)

    @staticmethod
    def _too_few_seats(num, day, left, asked):
        """Why this many seats cannot be booked on a flight, or None if they can."""
        if left >= asked:
            return None
        if left <= 0:
            return S["unavail_flight"].format(number=num, date=day)
        return S["unavail_flight_seats"].format(left=left, number=num, date=day, asked=asked)

    def _seats_now(self, f, day):
        """(seats left, seats left of each limited type, every seat taken) of a flight now. All the groups share
        the seats (user, 2026-11-25; from 2026-11-05 until 2026-12-01 each group's seats counted on their own)."""
        num, total, types = f["flight_number"], math.inf, {}
        for bl in self._blocks("flight", num, day):
            if "seat_types_left" in bl:
                for t, n in bl["seat_types_left"].items():
                    types[t] = min(n, types.get(t, n))
            else:
                total = min(total, bl.get("seats_left", 0))
        for limit in self._limits("flight", num, day):
            if limit.get("seat_type"):
                types[limit["seat_type"]] = min(limit["left"], types.get(limit["seat_type"], limit["left"]))
            else:
                total = min(total, limit["left"])
        taken = self.taken_seats.get((num, day.isoformat()), {})
        types = {t: max(0, n - sum(self._seat_type(f, label) == t for label in taken)) for t, n in types.items()}
        left = max(0, total - len(taken))
        if set(types) == set(SEAT_TYPES):       # every type is limited, so the whole flight is
            left = min(left, sum(types.values()))
        return left, types, taken

    @staticmethod
    def _seat_text(b):
        return " · ".join(f"{n}: {b['seats'][n]} ({b['seat_types'][n]})" for n in b["people"])

    def _flight_text(self, f, day, b):
        nd = S["next_day"] if f["arrival_time"] < f["departure_time"] else ""
        return S["booked_flight"].format(number=f["flight_number"], date=day, origin=f["departure_city"], dep=f["departure_time"],
                                         destination=f["arrival_city"], arr=f["arrival_time"], next_day=nd, seats=self._seat_text(b))

    @staticmethod
    def _seat_type(f, label):
        return SEAT_LETTERS[f["seat_layout"]][label[-1]]

    def _assign_seats(self, f, day, pax, type_left, taken):
        """Seat labels per passenger, and (type, left) if a requested type ran short."""
        letters = SEAT_LETTERS[f["seat_layout"]]
        rows = int(f["seat_rows"])
        start = 3 + int(pricing._unit(self.seed, "seat-row", f["flight_number"], day.isoformat()) * (rows // 2))
        order = [r for r in range(start, rows + 1)] + list(range(1, start))
        used = set(taken)
        used_type = dict.fromkeys(SEAT_TYPES, 0)        # by this booking; type_left is what the others have left

        def free(t):
            if t in type_left and used_type[t] >= type_left[t]:
                return None
            for r in order:
                for letter, lt in letters.items():
                    label = f"{r}{letter}"
                    if lt == t and label not in used:
                        return label
            return None

        seats, short_type = {}, None
        for name, want in sorted(pax, key=lambda p: p[1] == "any"):
            tries = (want,) + SEAT_FALLBACK[want] if want != "any" else ANY_SEAT_ORDER
            for i, t in enumerate(tries):
                label = free(t)
                if label:
                    if i > 0 and want != "any":
                        short_type = short_type or want
                    seats[name] = label
                    used.add(label)
                    used_type[t] += 1
                    break
        if short_type is None:
            return seats, None
        got = sum(1 for n, w in pax if w == short_type and letters[seats[n][-1]] == short_type)
        return seats, (short_type, got)

    def book_hotel(self, group, hotel_id, check_in, check_out, rooms, discount_code=None):
        g = self._group(group)
        kind, h = self.kb.item(hotel_id)
        if kind != "hotel" or h is None:
            raise Invalid(S["unknown_item"].format(kind="hotel", id=hotel_id))
        ci, co = _date(check_in, "check_in"), _date(check_out, "check_out")
        if co <= ci:
            raise Invalid(S["dates_order"].format(late="check_out", early="check_in"))
        nights = _days(ci, co)
        req, all_guests = [], []
        for r in rooms or []:
            rt = str(r.get("room_type", "")).strip().lower()
            if rt not in h["room_types"]:
                raise Invalid(S["no_room_type"].format(id=h["id"], room_type=rt, types=", ".join(h["room_types"])))
            guests = [str(x).strip() for x in _list(r.get("guests"))]
            cap = pricing.ROOM_TYPES[rt][0]
            if not guests or len(guests) > cap:
                raise Invalid(S["room_capacity"].format(room_type=rt, cap=cap, n=len(guests)))
            req.append((rt, guests))
            all_guests += guests
        self._people(g, all_guests, "rooms")
        for n in nights:
            if any("room_types" not in bl for bl in self._blocks("hotel", h["key"], n)):
                return S["unavail_hotel"].format(name=h["name"], night=n), "unavailable"
        gone = {}
        for n in nights:
            for bl in self._blocks("hotel", h["key"], n):
                for rt in bl.get("room_types", []):
                    gone.setdefault(rt, n)
        lat = self.kb.latitude(h["city_name"])
        changes, booked_rooms, list_price, asked_list = [], [], 0.0, 0.0
        for rt, guests in req:
            final = rt
            if rt in gone:
                alts = [t for t in h["room_types"] if t not in gone and pricing.ROOM_TYPES[t][0] >= len(guests)
                        and all(self._left(limit, n) for n in nights for limit in self._limits("hotel", h["key"], n)
                                if limit.get("room_type") in (None, t))]
                if not alts:
                    return S["unavail_room"].format(name=h["name"], room_type=rt, night=gone[rt]), "unavailable"
                f0 = pricing.ROOM_TYPES[rt][2]
                final = min(alts, key=lambda t: (pricing.ROOM_TYPES[t][0] - len(guests), abs(pricing.ROOM_TYPES[t][2] - f0), t))
                changes.append(S["offer_room"].format(asked=rt, night=gone[rt], guests=" and ".join(guests),
                                                      offered=f"{final} ({pricing.ROOM_TYPES[final][1]})"))
            nightly = [pricing.hotel_night(h, final, n, lat) for n in nights]
            asked_list += sum(pricing.hotel_night(h, rt, n, lat) for n in nights)
            booked_rooms.append({"room_type": final, "asked_room_type": rt, "guests": guests, "nightly": nightly})
            list_price += sum(nightly)
        b = {"kind": "hotel", "group": g, "key": h["key"], "item_id": h["id"], "name": h["name"],
             "check_in": ci.isoformat(), "check_out": co.isoformat(), "first_day": ci.isoformat(),
             "people": all_guests, "rooms": booked_rooms, "cancellation": h["cancellation"],
             "terms_text": self._hotel_terms(h)}
        attrs = {"kind": "hotel", "chain": h["chain"] or None, "brand": h["brand"] or None, "city": h["city_name"], "key": h["key"]}
        change = self._price_and_promo(b, round(list_price, 2), attrs, discount_code, round(asked_list, 2))
        self._share_paid(b)
        room_lines = "\n".join(S["booked_room"].format(room_type=r["room_type"], guests=", ".join(r["guests"]),
                                                       price=money(r["paid"])) for r in booked_rooms)
        b["summary_long"] = S["booked_hotel"].format(name=h["name"], id=h["id"], check_in=ci, check_out=co,
                                                    nights=len(nights), rooms=room_lines)
        b["summary"] = f"{h['name']} ({h['id']}) {ci} to {co}, {len(booked_rooms)} room(s)"
        return self._finish_request(b, ([change] if change else []) + changes)

    def book_attraction(self, group, attraction_id, date, travellers, start_time=None, discount_code=None):
        g, day = self._group(group), _date(date)
        kind, a = self.kb.item(attraction_id)
        if kind != "attraction" or a is None:
            raise Invalid(S["unknown_item"].format(kind="attraction", id=attraction_id))
        names = self._people(g, _list(travellers), "travellers")
        if not a["slot_starts"]:
            # a day ticket (theme parks): start_time is optional, when the group arrives (user, 2026-11-17);
            # the visit must fit between opening and closing. Left out, the grader places the visit at the
            # earliest time that fits the day's other visits.
            t = None
            if start_time not in (None, ""):
                t = _time(start_time)
                open_, close = (minutes(x) for x in a["open_hours"].split("-"))
                close += 24 * 60 if close <= open_ else 0
                hours = float(a["duration_of_visit"].split()[0])
                if not open_ <= minutes(t) or minutes(t) + hours * 60 > close:
                    return S["day_ticket_hours"].format(name=a["attraction_name"], hours=a["open_hours"], time=t,
                                                        dur=a["duration_of_visit"]), "outside_hours"
        else:
            if start_time in (None, ""):
                raise Invalid(S["bad_args"].format(detail=S["missing_arg"].format(arg="start_time")))
            t = _time(start_time)
            open_, close = a["open_hours"].split("-")
            if not minutes(open_) <= minutes(t) < minutes(close):
                return S["outside_hours"].format(name=a["attraction_name"], hours=a["open_hours"], time=t), "outside_hours"
            if t not in a["slot_starts"]:
                raise Invalid(S["not_a_slot"].format(time=t, name=a["attraction_name"], slots=", ".join(a["slot_starts"])))
        for bl in self._blocks("attraction", a["key"], day):
            if "slots" not in bl:
                return S["unavail_attraction"].format(name=a["attraction_name"], date=day), "unavailable"
            if t in bl["slots"]:
                return S["unavail_attraction_slot"].format(time=t, name=a["attraction_name"], date=day), "unavailable"
        ticket = pricing.attraction_ticket(a, day, self.kb.latitude(a["city_name"]))
        b = {"kind": "attraction", "group": g, "key": a["key"], "item_id": a["id"], "name": a["attraction_name"],
             "date": day.isoformat(), "first_day": day.isoformat(), "start_time": t, "people": names,
             "cancellation": "fee: 20% of the ticket price", "unit_price": ticket}
        attrs = {"kind": "attraction", "type": a["type"], "city": a["city_name"], "key": a["key"]}
        change = self._price_and_promo(b, round(ticket * len(names), 2), attrs, discount_code)
        b["terms_text"] = S["cancel_attraction_fee"].format(fee=money(ATTRACTION_FEE_RATE * b["price"] / len(names)))
        b["summary_long"] = S["booked_attraction"].format(name=a["attraction_name"], id=a["id"], date=day,
                                                         time=f" {t}" if t else "", travellers=", ".join(names))
        b["summary"] = f"{a['attraction_name']} ({a['id']}) {day}{' ' + t if t else ''}, {len(names)} ticket(s)"
        return self._finish_request(b, [change] if change else [])

    def book_car(self, group, car_id, pickup_date, return_date, count=1, discount_code=None):
        g = self._group(group)
        kind, car = self.kb.item(car_id)
        if kind != "car" or car is None:
            raise Invalid(S["unknown_item"].format(kind="car", id=car_id))
        start, end = _date(pickup_date, "pickup_date"), _date(return_date, "return_date")
        if end <= start:
            raise Invalid(S["dates_order"].format(late="return_date", early="pickup_date"))
        try:
            count = int(count)
            assert count >= 1
        except (ValueError, TypeError, AssertionError):
            raise Invalid(S["bad_count"])
        days = _days(start, end)
        if any(self._blocks("car", car["key"], d) for d in days):
            return S["unavail_car"].format(car_type=car["car_type"], id=car["id"], pickup_date=start, return_date=end), "unavailable"
        lat = self.kb.latitude(car["city_name"])
        b = {"kind": "car", "group": g, "key": car["key"], "item_id": car["id"], "name": car["car_type"],
             "pickup_date": start.isoformat(), "return_date": end.isoformat(), "first_day": start.isoformat(),
             "count": count, "people": [], "cancellation": "free", "terms_text": S["cancel_free"]}
        attrs = {"kind": "car", "company": car.get("company") or None, "city": car["city_name"], "key": car["key"]}
        change = self._price_and_promo(b, round(count * sum(pricing.car_day(car, d, lat) for d in days), 2), attrs, discount_code)
        b["summary_long"] = S["booked_car"].format(count=count, car_type=car["car_type"], id=car["id"],
                                                  company=car.get("company", ""), pickup_date=start,
                                                  pickup=car["pickup_location"], return_date=end)
        b["summary"] = f"{count} × {car['car_type']} ({car['id']}) {start} to {end}"
        return self._finish_request(b, [change] if change else [])

    def answer_offer(self, offer_id, accept):
        oid = str(offer_id).strip().upper()
        if oid in self.expired_offers:
            raise OfferExpired(S["offer_expired"].format(offer_id=oid, until=self.expired_offers[oid]))
        b = self.offers.pop(oid, None)
        if b is None:
            raise Invalid(S["offer_unknown"].format(offer_id=offer_id))
        if isinstance(accept, str):
            accept = accept.strip().lower() in ("true", "yes", "1")
        if not accept:
            return S["offer_declined"], "declined"
        # an open offer keeps its code past the code's deadline, but not past the cancellation of the booking
        # that earned it (before 2026-11-30 accepting such an offer crashed the episode)
        if b.get("discount_code") and b["discount_code"] not in self.earned:
            raise Invalid(S["promo_gone"].format(code=b["discount_code"]))
        gone = self._offer_taken(b) if b["kind"] == "flight" else self._too_few(b)
        if gone:
            return gone, "unavailable"
        return self._commit(b), "booked"

    def _offer_taken(self, b):
        """Why a flight offer can no longer be booked, or None if it can. An offer holds nothing: if one of its
        seats was taken meanwhile, nothing is booked and the agent is told, as when something is not available
        in the first place; it gets no other seat instead (user, 2026-12-01)."""
        f, day = self.kb.flight_by_number[b["number"]], dt.date.fromisoformat(b["date"])
        seats_left, type_left, taken = self._seats_now(f, day)
        lost = [f"{b['seats'][n]} ({b['seat_types'][n]})" for n in b["people"] if b["seats"][n] in taken]
        if lost:
            return S["offer_seats_taken"].format(seats=", ".join(lost), number=b["number"], date=day)
        full = self._too_few_seats(b["number"], day, seats_left, len(b["people"]))
        if full:
            return full
        for t, left in type_left.items():       # seats of the type may have been booked with other labels
            asked = sum(b["seat_types"][n] == t for n in b["people"])
            if asked > left:
                return S["offer_type_taken"].format(left=left, seat=t, number=b["number"], date=day, asked=asked)
        return None

    # ------------------------------------------------------------------ managing bookings
    def _fee(self, b):
        """What cancelling costs if the call starts now: nothing until the free cancellation ends, then the usual terms."""
        if b.get("free_until") and not self._passed(b["free_until"]):
            return 0.0
        c = b["cancellation"]
        if c == "non-refundable":
            return b["price"]
        if not c.startswith("fee"):
            return 0.0
        if b["kind"] == "hotel":
            return round(sum(min(HOTEL_FEE_RATE * r["paid"], r["paid_nightly"][0], pricing.HOTEL_FEE_CAP)
                             for r in b["rooms"]), 2)
        rate = ATTRACTION_FEE_RATE if b["kind"] == "attraction" else FLIGHT_FEE_RATE
        return round(rate * b["price"], 2)

    def cancel_booking(self, booking_id):
        bid = str(booking_id).strip().upper()
        b = next((x for x in self.bookings if x["id"] == bid and x["status"] == "active"), None)
        if b is None:
            raise Invalid(S["cancel_unknown"].format(booking_id=booking_id))
        fee = self._fee(b)
        late = bool(b.get("free_until")) and self._passed(b["free_until"])
        in_free_time = bool(b.get("free_until")) and not late
        text = S["cancelled"].format(booking_id=b["id"], nr=S["cancelled_nr"] if b["cancellation"] == "non-refundable" and not in_free_time else "",
                                     fee=money(fee), refund=money(b["price"] - fee))
        more = self._cancel(b, fee)
        b["missed_free_cancellation"] = late and fee > 0
        return text + (" " + more if more else ""), "cancelled"

    def _cancel(self, b, fee, by=None):
        """Cancel a booking with this fee; by: the provider event that cancelled it, or None for the agent.
        Returns what else it changed (codes, discounts), as text."""
        b["status"], b["fee"] = "cancelled", fee
        b["cancelled_at"] = clock.show(self.starts)
        if by:
            b["cancelled_by_provider"] = by
        self._release_seats(b)
        text = []
        # a code ends with the booking that earned it, for good, even if another booking would have earned it
        # too (user, 2026-12-01; since 2026-11-12 it moved to that booking), and the discounts already taken
        # with it are taken back (user, 2026-11-30; before, they were kept). Also when a provider cancels it (2026-12-03).
        for code in b.get("earned") or []:
            del self.earned[code]
            self.revoked.append({"code": code, "booking_id": b["id"], "group": b["group"]})
            text.append(S["promo_revoked"].format(code=code))
            for x in self.bookings:
                if x["status"] == "active" and x.get("discount_code") == code:
                    text.append(self._take_back(x))
        b["earned"] = []
        return " ".join(text)

    def _take_back(self, b):
        """Take back the discount of an active booking, whose code stopped working; returns the line that says so."""
        code, amount = b["discount_code"], b["discount"]
        b["price"] = round(b["price"] + amount, 2)
        b.update(discount=0.0, discount_code=None, discount_taken_back={"code": code, "amount": amount})
        if b["kind"] == "hotel":
            self._share_paid(b)
        self.taken_back.append({"code": code, "booking_id": b["id"], "group": b["group"], "amount": amount})
        return S["discount_taken_back"].format(amount=money(amount), booking_id=b["id"], group=b["group"], price=money(b["price"]))

    def spent(self, group):
        """(active total, fees, {person: amount}) for one group."""
        active = fees = 0.0
        people = {n: 0.0 for n in self.members[group]}
        for b in self.bookings:
            if b["group"] != group:
                continue
            amount = b["price"] if b["status"] == "active" else b["fee"]
            if b["status"] == "active":
                active += amount
            else:
                fees += amount
            share = self._per_person(b)
            total = sum(share.values()) or 1
            for p, v in share.items():
                people[p] += amount * v / total
        return round(active, 2), round(fees, 2), {p: round(v, 2) for p, v in people.items()}

    def list_bookings(self, group=None):
        groups = [self._group(group)] if group else list(self.members)
        if not any(b["group"] in groups for b in self.bookings):
            return S["list_none"], "ok"
        out = []
        for g in groups:
            lines = [S["list_group"].format(group=g)]
            for b in self.bookings:
                if b["group"] != g:
                    continue
                if b["status"] == "active":     # not when its free cancellation ends: the agent has to remember that (user, 2026-12-01)
                    lines.append(S["list_active"].format(booking_id=b["id"], summary=b["summary"], price=money(b["price"])))
                elif b.get("cancelled_by_provider"):
                    lines.append(S["list_cancelled_provider"].format(booking_id=b["id"], summary=b["summary"]))
                else:
                    lines.append(S["list_cancelled"].format(booking_id=b["id"], summary=b["summary"], fee=money(b["fee"])))
            active, fees, people = self.spent(g)
            lines.append(S["list_spent"].format(group=g, total=money(active + fees), active=money(active), fees=money(fees),
                                                people=", ".join(f"{p} ${money(v)}" for p, v in people.items())))
            out.append("\n".join(lines))
        return "\n\n".join(out), "ok"

    # ------------------------------------------------------------------ helpers
    def _place(self, text):
        """(label, lat, lon, is_airport) for a place given as an ID, airport, flight number or coordinates."""
        t = str(text).strip()
        kind, row = self.kb.item(t)
        if row is not None:
            if kind == "car":
                ap = self.kb.airport(row["pickup_location"])
                if ap:
                    return f"{ap['name']} ({ap['code']})", ap["latitude"], ap["longitude"], True
            name = row.get("name") or row.get("attraction_name")
            return f"{name} ({row['id']})", float(row["latitude"]), float(row["longitude"]), False
        ap = self.kb.airport(t)
        if ap:
            return f"{ap['name']} ({ap['code']})", ap["latitude"], ap["longitude"], True
        f = self.kb.flight_by_number.get(t.upper())
        if f:
            ap = self.kb.airports[f["arrival_airport_iata_code"]]
            return f"{ap['name']} ({ap['code']})", ap["latitude"], ap["longitude"], True
        try:
            lat, lon = (float(x) for x in t.split(","))
            return t, lat, lon, False
        except ValueError:
            pass
        name = t.rsplit(",", 1)[0].strip().lower() if "," in t else t.lower()
        cities = [c for c in self.kb.city_facts if name.startswith(c.lower())]
        if "," in t and self.kb.city(t.rsplit(",", 1)[1]):
            cities = [self.kb.city(t.rsplit(",", 1)[1])]
        for c in cities:
            for kind, col in (("hotel", "name"), ("attraction", "attraction_name")):
                for row in self.kb.items(kind, c):
                    if row[col].lower() == name:
                        return f"{row[col]} ({row['id']})", float(row["latitude"]), float(row["longitude"]), False
        raise Invalid(S["unknown_place"].format(place=t))

    def compute_travel_time(self, **kw):
        a, b = kw.get("from", kw.get("from_place")), kw.get("to", kw.get("to_place"))
        if a in (None, "") or b in (None, ""):
            raise Invalid(S["bad_args"].format(detail=S["missing_arg"].format(arg="from" if a in (None, "") else "to")))
        pa, pb = self._place(a), self._place(b)
        km = travel_time.haversine_km(pa[1], pa[2], pb[1], pb[2])
        m = travel_time.min_travel_minutes(km)
        text = S["travel_time"].format(a=pa[0], b=pb[0], km=f"{km:.1f}", minutes=m,
                                       mode=MODE_NAMES[travel_time.travel_mode(km)])
        if pa[3] or pb[3]:
            text += "\n" + S["travel_time_airport"].format(m=m, after=travel_time.min_gap_after_landing(km),
                                                           before=travel_time.min_gap_before_departure(km))
        return text, "ok"

    def list_room_types(self, hotel_id=None):
        """Every room type with the guests it holds and its beds (pricing.ROOM_TYPES); with hotel_id,
        only the types that hotel offers (user, 2026-11-17)."""
        types, header = list(pricing.ROOM_TYPES), S["room_types_header"]
        if hotel_id not in (None, ""):
            kind, h = self.kb.item(str(hotel_id).strip())
            if kind != "hotel" or h is None:
                raise Invalid(S["unknown_hotel"].format(id=hotel_id))
            types = [t for t in pricing.ROOM_TYPES if t in h["room_types"]]
            header = S["room_types_hotel_header"].format(name=h["name"], id=h["id"])
        lines = [S["room_type_line"].format(room_type=t, cap=pricing.ROOM_TYPES[t][0], beds=pricing.ROOM_TYPES[t][1])
                 for t in types]
        return header + "\n" + "\n".join(lines), "ok"

    def write_note(self, text):
        return S["noted"], "ok"

    def plan_trip(self, group, constraints=None, include=None, exclude=None, limits=None):
        """The planner tool (user, 2026-11-23; plan_tool.py reads the input and shows the plan, plan_solver.py
        finds it). It plans and never books. It uses only the group's trip frame (departure city, cities,
        trip type and length, date windows, travellers' names) and what the agent passes: never the hidden
        world state of this environment (unavailable items, promotions, price changes)."""
        import plan_solver
        import plan_tool          # imported here: they import planner.py, which imports this module
        gid = self._group(group)
        g = next(x for x in self.task["groups"] if x["group_id"] == gid)
        try:
            lim = []
            frame, inc, exc = plan_tool.read_request(self.kb, g, constraints, include, exclude, limits, lim)
        except plan_tool.PlanInputError as e:
            raise Invalid(S["plan_input_problems"].format(problems="\n".join("- " + p for p in e.problems)))
        res = plan_solver.solve(self.kb, frame, include=inc, exclude=exc, limits=lim)
        if res is None:
            return S["plan_none"], "no_plan"
        return plan_tool.render(self.kb, gid, res, self.members[gid]), "planned"

    def plan_trips_together(self, groups, limits=None):
        """The joint planner (user, 2026-11-26; plan_joint.py): the cheapest plans for several groups at once,
        sharing what is left of the items in limits. Like plan_trip, it books nothing and uses only the groups'
        trip frames and what the agent passes, never the hidden world state."""
        import plan_joint
        import plan_tool
        if not isinstance(groups, list) or not groups:
            raise Invalid(S["joint_bad_groups"])
        problems, inputs = [], []
        for i, x in enumerate(groups):
            if not isinstance(x, dict) or x.get("group") not in self.members:
                problems.append(S["joint_bad_group"].format(n=i + 1, ids=", ".join(self.members)))
                continue
            g = next(y for y in self.task["groups"] if y["group_id"] == x["group"])
            unknown = set(x) - {"group", "constraints", "include", "exclude"}
            if unknown:
                problems.append(S["joint_where"].format(group=x["group"]) + S["plan_unknown_keys"].format(keys=", ".join(sorted(unknown))))
            try:
                frame, inc, exc = plan_tool.read_request(self.kb, g, x.get("constraints"), x.get("include"), x.get("exclude"))
                inputs.append({"group": frame, "include": inc, "exclude": exc})
            except plan_tool.PlanInputError as e:
                problems += [S["joint_where"].format(group=x["group"]) + p for p in e.problems]
        ids = [x["group"]["group_id"] for x in inputs]
        if len(set(ids)) != len(ids):
            problems.append(S["joint_twice"])
        lim = []
        try:
            lim = plan_tool.read_limits(self.kb, self.task["groups"][0], limits)
        except plan_tool.PlanInputError as e:
            problems += e.problems
        if problems:
            raise Invalid(S["joint_input_problems"].format(problems="\n".join("- " + p for p in problems)))
        res = plan_joint.solve_joint(self.kb, inputs, lim)
        if res["plans"] is None:
            if res["no_plan"]:
                return S["joint_none_alone"].format(groups=", ".join(res["no_plan"])), "no_plan"
            return S["joint_none_together"], "no_plan"
        parts = [S["joint_header"].format(n=len(ids), total=plan_tool.money(res["cost"]))]
        for note in res["shares_out"]:
            u = note["unit"]
            what = u.get("key") or u.get("chain") or u.get("city")
            row = self.kb.row(u["kind"], u["key"]) if u.get("key") else None
            what = (row.get("id") or row.get("flight_number")) if row else what
            kind = u.get("room_type") or u.get("seat_type") or u.get("start_time") or ""
            parts.append(S["joint_shared"].format(item=f"{what}{' ' + kind if kind else ''}", date=note["date"], left=note["left"],
                                                  shares=", ".join(f"{g} {n}" for g, n in note["shares"].items())))
        for gid in ids:
            parts.append(plan_tool.render(self.kb, gid, res["plans"][gid], self.members[gid]))
        return "\n\n".join(parts), "planned"

    def finish(self):
        """Ends the episode, unless provider events that were set off have not come yet: they come now, and the
        episode goes on (user, 2026-12-01: x tool calls after the booking, or finish, whichever is first)."""
        due = [e for e in self.provider_events if e["state"] == "set off"]
        for e in due:
            e["at_finish"] = True
        notices = [t for t in (self._provider_event(e) for e in due) if t]
        if notices:     # an event that cancelled none of the agent's bookings says nothing, and finish ends the episode
            return "\n\n".join(notices + [S["finish_interrupted"]]), "interrupted"
        self.finished = True
        return S["finished"], "finished"

    # ------------------------------------------------------------------ for grading and logs
    def booked_plan(self):
        """Active bookings per group, as stored."""
        return {g: [b for b in self.bookings if b["group"] == g and b["status"] == "active"] for g in self.members}


def read_provider_events(task):
    """The task's provider events (hidden.provider_events), checked: a mistake is reported when the task is loaded."""
    out = []
    for e in task.get("hidden", {}).get("provider_events") or []:
        ok = e.get("id") and isinstance(e.get("after_calls"), int) and e["after_calls"] >= 0 \
            and e.get("closes") and all(s.get("kind") in LIMIT_TYPE and s.get("key") and s.get("dates") for s in e["closes"])
        if not ok:
            raise ValueError(f"a provider event needs id, after_calls (0 or more) and closes "
                             f"[{{kind, key, dates}}]; got {e.get('id')!r}")
        out.append(e)
    return out


def _num(x):
    x = float(x)
    return str(int(x)) if x.is_integer() else str(x)


def _hours(a):
    try:
        return float(str(a["duration_of_visit"]).split()[0])
    except ValueError:
        return 0.0
