"""
code_schedule.py — can a set of bookings be made in time, when promo codes expire? (user, 2026-11-30)

Used by the whole-task solver (task_solver.py), which knows everything in advance: it needs no searches,
no planning and no questions, so only the booking calls and the answers to price-change offers take
time (clock.py). What decides is their order:
- a booking with a code must start while the code works: after the booking that earns it has ended, and
  no later than its deadline;
- a code's time starts at the FIRST booking that earns it, and never again;
- a booking that comes back as an offer is made only by answer_offer, at most OFFER_OPEN minutes later.
  The code is checked when the booking call starts, not at the answer, so the answer can wait while
  other codes are used. What the booking earns is earned at the end of the answer.

Waiting never helps (every time limit is a deadline), so only orders without pauses are tried. Bookings that
are the same for the clock (same code used, same codes earned, offer or not) are interchangeable, and a
state that failed once is not tried again. The search is exact: it finds an order if there is one.
"""

import itertools
from collections import Counter

import clock

INF = float("inf")


def most_uses(valid):
    """How many bookings can use a code that works for this many minutes, however they are ordered."""
    return valid // clock.BOOK + 1


def schedule(jobs, valid):
    """jobs: [{"code": the code it uses or None, "earns": the codes it earns, "offer": whether it comes back as an
    offer}]; valid: {code: minutes, or None for no time limit}. Returns the calls in order,
    [(start minute, "book" or "answer", job index)], or None if no order makes every booking in time."""
    used = {j["code"] for j in jobs if j["code"]}
    timed = {c for c in used if valid.get(c) is not None}
    codes = sorted(used)                                # a code no booking uses does not matter
    at = {c: i for i, c in enumerate(codes)}
    calls, t = [], 0

    def run(i, t):
        """Book job i at once, answering its offer at once; returns the time after it."""
        calls.append((t, "book", i))
        t += clock.BOOK
        if jobs[i]["offer"]:
            calls.append((t, "answer", i))
            t += clock.ANSWER_OFFER
        return t

    # bookings that start no timed code and need none can all be made first: they then delay nothing
    todo, earned = list(range(len(jobs))), set()
    moved = True
    while moved:
        moved = False
        for i in list(todo):
            j = jobs[i]
            if (j["code"] is None or (j["code"] in earned and j["code"] not in timed)) and not timed & set(j["earns"]):
                t = run(i, t)
                earned |= set(j["earns"])
                todo.remove(i)
                moved = True

    types = {}
    for i in todo:
        j = jobs[i]
        types.setdefault((j["code"] or "", tuple(sorted(set(j["earns"]) & used)), bool(j["offer"])), []).append(i)
    kinds = sorted(types)
    uses = [[k for k, (code, _, _) in enumerate(kinds) if code == c] for c in codes]
    failed = set()

    def earn(left, earns):
        """The time left of every code after a call that earns these (None: not earned yet)."""
        left = list(left)
        for c in earns:
            if left[at[c]] is None:
                left[at[c]] = valid[c] if c in timed else INF
        return tuple(left)

    def later(left, minutes):
        return tuple(x if x is None else x - minutes for x in left)

    def search(counts, left, open_offers):
        """left: per code, the minutes until its deadline; open_offers: sorted (minutes left to answer, kind).
        Returns the remaining moves [("book" or "answer", kind)], or None."""
        state = (counts, left, open_offers)
        if state in failed:
            return None
        ok = all(i * clock.ANSWER_OFFER <= m for i, (m, _) in enumerate(open_offers))
        waiting = False
        for c, ks, x in zip(codes, uses, left):
            n = sum(counts[k] for k in ks)
            if n and c in timed:
                waiting = True
                if x is not None and (n - 1) * clock.BOOK > x:
                    ok = False
        if not ok:
            failed.add(state)
            return None
        if not waiting:         # no timed code is still to be used: answer what is open, then book the rest
            moves = [("answer", k) for _, k in open_offers]
            have = {c for c, x in zip(codes, left) if x is not None}
            have |= {c for _, k in open_offers for c in kinds[k][1]}
            rest = list(counts)
            while any(rest):
                k = next((k for k, n in enumerate(rest) if n and (not kinds[k][0] or kinds[k][0] in have)), None)
                if k is None:
                    failed.add(state)
                    return None
                rest[k] -= 1
                moves += [("book", k)] + ([("answer", k)] if kinds[k][2] else [])
                have |= set(kinds[k][1])
            return moves
        for n, (m, k) in enumerate(open_offers):
            if m < 0 or (m, k) in open_offers[:n]:
                continue
            rest = tuple((x - clock.ANSWER_OFFER, y) for y_i, (x, y) in enumerate(open_offers) if y_i != n)
            res = search(counts, earn(later(left, clock.ANSWER_OFFER), kinds[k][1]), rest)
            if res is not None:
                return [("answer", k)] + res
        # the most urgent first: bookings whose code runs out soonest, and only then those that start more codes
        # (the order changes how fast an order is found, not whether one is)
        for k in sorted(range(len(kinds)), key=lambda k: (left[at[kinds[k][0]]] or 0) if kinds[k][0] else INF):
            code, earns, offer = kinds[k]
            if not counts[k] or (code and (left[at[code]] is None or left[at[code]] < 0)):
                continue
            fewer = counts[:k] + (counts[k] - 1,) + counts[k + 1:]
            now = later(left, clock.BOOK)
            offers = [(x - clock.BOOK, y) for x, y in open_offers]
            if offer:
                offers.append((clock.OFFER_OPEN, k))
            else:
                now = earn(now, earns)
            res = search(fewer, now, tuple(sorted(offers)))
            if res is not None:
                return [("book", k)] + res
        failed.add(state)
        return None

    left = earn((None,) * len(codes), earned & used)
    moves = search(tuple(len(types[k]) for k in kinds), left, ())
    if moves is None:
        return None
    ids = {k: list(v) for k, v in types.items()}
    unanswered = {k: [] for k in kinds}
    for what, k in moves:
        if what == "book":
            i = ids[kinds[k]].pop(0)
            if kinds[k][2]:
                unanswered[kinds[k]].append(i)      # answered in the order they were offered
        else:
            i = unanswered[kinds[k]].pop(0)
        calls.append((t, what, i))
        t += clock.BOOK if what == "book" else clock.ANSWER_OFFER
    return calls


def job_type(job, codes):
    """All that matters about a booking when only these codes are looked at: (the code it uses, the codes it
    earns, offer or not). Any other code counts as none; earning the code it uses itself changes nothing."""
    code = job["code"] if job["code"] in codes else None
    return code, frozenset(job["earns"]) & frozenset(codes) - {code}, bool(job["offer"])


def conflict(jobs, valid):
    """For bookings that cannot all be made in time: (codes, changes), such that any set of bookings that can
    be made in time differs from this one by at least one of the changes. The whole-task solver branches on
    them, so it misses no plan. changes: [(type, "fewer", n)]: at most n bookings of that type (job_type with
    these codes), fewer than now; or [(type, "more", None)]: more bookings of that type than now.

    Why this is complete. Looking at fewer codes only drops rules, so what cannot be made in time with a few
    of the codes cannot be made with all of them. Then, by type:
    - uses a code, earns none: leaving one out never makes the rest late, so only fewer can help;
    - uses no code, earns some: one more can be made last, so fewer never helps. A second one earns nothing
      new, so more can help only when there is none;
    - uses a code and earns others: both fewer and more can help.
    Before the changes are listed, the bookings are cut down to a smaller set that still cannot be made in
    time (fewer codes, fewer plain uses), and types whose addition does not help are left out."""
    def fails(counts, codes):
        return schedule([{"code": c, "earns": e, "offer": o} for (c, e, o), n in counts.items() for _ in range(n)],
                        {c: valid.get(c) for c in codes}) is None

    def count(codes):
        return Counter(t for t in (job_type(j, codes) for j in jobs) if t[0] or t[1])

    codes = {j["code"] for j in jobs if j["code"]}
    for c in sorted(codes):
        if fails(count(codes - {c}), codes - {c}):
            codes = codes - {c}
    counts = count(codes)
    now = Counter(counts)
    subsets = [frozenset(s) for k in range(1, len(codes) + 1) for s in itertools.combinations(sorted(codes), k)]
    changes = []
    for e in subsets:                       # bookings that use no code and earn some
        for offer in (False, True):
            t = (None, e, offer)
            if not counts[t]:
                if fails(counts + Counter([t]), codes):
                    counts[t] = 1           # one of these would not help
                else:
                    changes.append((t, "more", None))
    for t in sorted((t for t in counts if t[0] and not t[1]), key=lambda t: (t[0], t[2])):
        while counts[t] and fails(counts - Counter([t]), codes):
            counts[t] -= 1
        if counts[t]:
            changes.append((t, "fewer", counts[t] - 1))
    for c in sorted(codes):                 # bookings that use a code and earn others
        for e in subsets:
            if c not in e:
                for offer in (False, True):
                    t = (c, e, offer)
                    if now[t]:
                        changes.append((t, "fewer", now[t] - 1))
                    changes.append((t, "more", None))
    return tuple(sorted(codes)), changes


def check(jobs, valid, calls):
    """Replay a schedule by the rules above; returns the first rule it breaks, or None."""
    until, offered, made, t = {}, {}, set(), 0

    def make(i, end):
        made.add(i)
        for c in jobs[i]["earns"]:
            until.setdefault(c, INF if valid.get(c) is None else end + valid[c])

    for start, what, i in calls:
        if start != t:
            return f"a call starts at {start}, not {t}"
        if what == "book":
            code = jobs[i]["code"]
            if code and (code not in until or start > until[code]):
                return f"booking {i} uses {code} at {start}, until {until.get(code)}"
            t += clock.BOOK
            if jobs[i]["offer"]:
                offered[i] = t + clock.OFFER_OPEN
            else:
                make(i, t)
        else:
            if i not in offered or start > offered.pop(i):
                return f"the offer of booking {i} is answered at {start}, too late or before it was made"
            t += clock.ANSWER_OFFER
            make(i, t)
    return None if made == set(range(len(jobs))) else "not every booking is made"
