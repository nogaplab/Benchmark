"""
clock.py — time in the benchmark (user, 2026-11-30): what each action costs, the episode's clock, and
how long a booking can be cancelled for free.

The clock starts at the task's date and start time, and two things move it:
- thinking and writing: every real second the model takes to reply is one second (user, 2026-12-01), in
  whole seconds. Only the attempt that gave the reply counts, not failed attempts or the waiting between
  them (llm.py, "seconds"). It passes before the first call of the message starts (BookingEnv.think);
- every tool call, by the cost below, however long the code takes to run it. The costs are the same in
  every task.
The agent is not told the costs: it learns them from the time line at the end of every response (stamp),
also when its message had no tool call, and has to adjust (user, 2026-12-01).

Rules:
- Several calls in one message (the mix: user, 2026-12-01) keep their order. The calls of ONE_AT_A_TIME run
  on their own: each starts when everything before it has finished. All other calls that are next to each
  other run together as one batch (batches): they start at the same time, the batch takes as long as its
  longest call, and all their results show the time when the batch ended. The agent gets the results of
  a message when all of it has finished.
- A call that fails costs as much as one that works. A call that never runs (an unknown tool, a
  rejected finish, anything after the end) costs nothing.
- A deadline is checked against the time when the call STARTS; a call that starts exactly then is in time.
- A window (a promo code's, a free cancellation's, an offer's) begins when the call that opens it ENDS:
  the time the agent sees in that call's result.

A change to a cost here changes the environment and the whole-task solver together.
"""

import datetime as dt

from strings_en import CLOCK as T

# minutes per call
SEARCH = 2              # in one city or several: the cities are searched at the same time (user, 2026-12-01)
SEARCH_EXTRA = 1        # for every started EXTRA_RESULTS results shown beyond the first FIRST_RESULTS, in the city with the most
FIRST_RESULTS = EXTRA_RESULTS = 10
BOOK = 3
ANSWER_OFFER = 1
CANCEL = 2
PLAN = 5                # plan_trips_together: per group, since planning groups jointly is harder (user, 2026-12-01)
ASK = 5                 # ask_to_give_up (user, 2026-11-30: 5, not the 10 first suggested)
CHECK = 3               # check_trips (checker.py; user, 2026-12-03: it takes time like the other tools)

OFFER_OPEN = 10         # how long an offer can be answered; its terms and its promo code hold until then
DEFAULT_START = "09:00"

COSTS = {"search_flights": SEARCH, "search_hotels": SEARCH, "search_attractions": SEARCH, "search_cars": SEARCH,
         "book_flight": BOOK, "book_hotel": BOOK, "book_attraction": BOOK, "book_car": BOOK,
         "answer_offer": ANSWER_OFFER, "cancel_booking": CANCEL, "ask_to_give_up": ASK,
         "plan_trip": PLAN, "plan_trips_together": PLAN, "check_trips": CHECK,
         "list_bookings": 0, "list_room_types": 0, "compute_travel_time": 0, "write_note": 0, "finish": 0}

# the calls that make, change or answer something; every other call can run at the same time as its neighbours
ONE_AT_A_TIME = frozenset(["book_flight", "book_hotel", "book_attraction", "book_car", "cancel_booking", "answer_offer"])


def batches(calls):
    """The calls of one message ([{"name", ...}]), in order, split into batches that run one after another: a
    call of ONE_AT_A_TIME alone, and other calls next to each other together. Calls that take no time, and
    calls that never run (an unknown tool, a rejected finish), do not separate the calls around them."""
    out, open_batch = [], False
    for call in calls:
        together = call["name"] not in ONE_AT_A_TIME
        if together and open_batch:
            out[-1].append(call)
        else:
            out.append([call])
        open_batch = together
    return out


def call_minutes(name, args=None):
    """What a call costs, known before it runs. Searches also cost search_extra of what they show."""
    cost = COSTS[name]
    if name == "plan_trips_together":
        groups = (args or {}).get("groups")
        return cost * max(1, len(groups) if isinstance(groups, list) else 1)
    return cost


def search_extra(shown):
    """The extra minutes of a search that showed these numbers of results, one number per city: those of the
    city with the most results (user, 2026-12-01; before, the cities' times were added up)."""
    return SEARCH_EXTRA * max(0, -(-(max(shown, default=0) - FIRST_RESULTS) // EXTRA_RESULTS))


def today(task):
    """The task's date (YYYY-MM-DD): given, or 60 days before its first date window."""
    if task.get("today"):
        return task["today"]
    starts = [w[0] for g in task["groups"] for w in g.get("date_windows", [])]
    return (dt.date.fromisoformat(min(starts)) - dt.timedelta(days=60)).isoformat() if starts else dt.date.today().isoformat()


def start(task):
    """The moment the episode starts: the task's date, at its "start_time" (HH:MM) or DEFAULT_START."""
    return dt.datetime.fromisoformat(f"{today(task)} {task.get('start_time') or DEFAULT_START}")


def show(moment):
    """A moment as the agent sees it, always with its date: a long run can pass midnight."""
    return moment.strftime("%Y-%m-%d %H:%M:%S")


def after(moment, minutes=0, seconds=0):
    return moment + dt.timedelta(minutes=minutes, seconds=seconds)


def length(seconds):
    """A length of time as the agent sees it: "45 s", "3 min" or "1 min 12 s"."""
    m, s = divmod(seconds, 60)
    parts = ([T["min"].format(n=m)] if m else []) + ([T["s"].format(n=s)] if s or not m else [])
    return " ".join(parts)


def stamp(text, now, thinking=None, call=None):
    """A response with the line that says how long things took and what time it is now. thinking: the
    seconds of thinking and writing, on the first response to a message; call: the minutes of the call this
    is the result of. Each is left out if None."""
    parts = [] if thinking is None else [T["thinking"].format(took=length(thinking))]
    parts += [] if call is None else [T["call"].format(took=length(call * 60))]
    return text + "\n[" + " ".join(parts + [T["now"].format(now=show(now))]) + "]"


def free_minutes(kind, key, cancellation, periods):
    """For how many minutes after the booking this item can be cancelled for free, before its usual terms
    (`cancellation`, from the data) apply, or None for no such period. Only the task gives an item one
    (periods, from read_free_periods): none is set in advance (user, 2026-12-01). An item that is always
    free to cancel needs none."""
    return None if cancellation == "free" else periods.get((kind, key))


def read_free_periods(task):
    """The task's free cancellation periods, task["hidden"]["free_cancellation"]: [{"kind", "key", "minutes"}],
    as {(kind, key): minutes}. Only the booking confirmation tells the agent about them (user, 2026-12-01)."""
    if "free_cancellation" in task:
        raise ValueError("free_cancellation belongs in the task's hidden part (user, 2026-12-01)")
    out = {}
    for x in task.get("hidden", {}).get("free_cancellation") or []:
        m = x["minutes"]
        if not isinstance(m, int) or isinstance(m, bool) or m < 1:
            raise ValueError(f"free_cancellation of {x['kind']} {x['key']}: minutes must be a whole number of at least 1; got {m!r}")
        out[(x["kind"], x["key"])] = m
    return out


def valid_minutes(promotion):
    """How long a promotion's code works after the booking that earns it. Every code has such a limit, and in
    that time it can be used any number of times: there are no single-use codes (user, 2026-12-01). "use" is
    left over from older tasks, where "every" meant the same; any other value is refused."""
    m = promotion.get("valid_minutes")
    if not isinstance(m, int) or isinstance(m, bool) or m < 1:
        raise ValueError(f"promotion {promotion.get('code')}: every code has a time limit, so valid_minutes must be a "
                         f"whole number of at least 1; got {m!r}")
    if promotion.get("use", "every") != "every":
        raise ValueError(f"promotion {promotion.get('code')}: there are no single-use codes; got use {promotion['use']!r}")
    return m
