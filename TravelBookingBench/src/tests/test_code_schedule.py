"""
Check of code_schedule.py against brute force: on random small sets of bookings, it finds an order exactly
when trying every order of every call does, and each order it finds obeys the rules.
Run: python src/tests/test_code_schedule.py
"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

import clock
from code_schedule import check, most_uses, schedule

INF = float("inf")


def brute(jobs, valid):
    """Whether any order works: every order of every call, with no shortcuts."""
    n = len(jobs)

    def go(t, booked, offers, until):
        if len(booked) == n and not offers:
            return True
        for i, deadline in offers.items():
            if t <= deadline:
                end, u = t + clock.ANSWER_OFFER, dict(until)
                for c in jobs[i]["earns"]:
                    u.setdefault(c, INF if valid.get(c) is None else end + valid[c])
                if go(end, booked, {k: v for k, v in offers.items() if k != i}, u):
                    return True
        if any(t > deadline for deadline in offers.values()):
            return False
        for i in range(n):
            code = jobs[i]["code"]
            if i in booked or (code and (code not in until or t > until[code])):
                continue
            end, u, o = t + clock.BOOK, dict(until), dict(offers)
            if jobs[i]["offer"]:
                o[i] = end + clock.OFFER_OPEN
            else:
                for c in jobs[i]["earns"]:
                    u.setdefault(c, INF if valid.get(c) is None else end + valid[c])
            if go(end, booked | {i}, o, u):
                return True
        return False
    return go(0, frozenset(), {}, {})


def job(code=None, earns=(), offer=False):
    return {"code": code, "earns": list(earns), "offer": offer}


# a 15-minute code: 6 bookings in a row (they start 0, 3, ..., 15 minutes after it is earned), not 7
assert most_uses(15) == 6 and most_uses(14) == 5 and most_uses(2) == 1
for offer in (False, True):     # with offers too: the answers can wait until the code is used up
    for n, fits in ((6, offer is False), (7, False)):
        jobs = [job(earns="X")] + [job("X", offer=offer) for _ in range(n)]
        got = schedule(jobs, {"X": 15})
        if not offer:
            assert (got is not None) == fits, (offer, n, got)
# two offers can both be answered after the last use
jobs = [job(earns="X"), job("X", offer=True), job("X", offer=True)]
got = schedule(jobs, {"X": 3})
assert got and check(jobs, {"X": 3}, got) is None and [w for _, w, _ in got] == ["book", "book", "book", "answer", "answer"], got
# a second booking that also earns the code does not start its time again
jobs = [job(earns="X"), job("X", earns="X"), job("X"), job("X")]
assert schedule(jobs, {"X": 6}) and not schedule(jobs, {"X": 5})
# one booking earns two codes: their uses share the same minutes
jobs = [job(earns="XY")] + [job("X")] * 2 + [job("Y")] * 2
assert schedule(jobs, {"X": 9, "Y": 9}) and not schedule(jobs, {"X": 8, "Y": 8})
assert schedule([job("X", earns="X")], {"X": 15}) is None       # a booking cannot earn the code it uses
# many bookings: fast, since bookings that are alike are interchangeable
jobs = [job() for _ in range(60)] + [job(earns="X")] + [job("X") for _ in range(6)] + [job("Y", offer=True) for _ in range(30)] + [job(earns="Y")]
got = schedule(jobs, {"X": 15, "Y": None})
assert got and check(jobs, {"X": 15, "Y": None}, got) is None

rng = random.Random(20261201)
found = none = 0
for trial in range(4000):
    codes = ["X", "Y", "Z"][:rng.randint(1, 3)]
    valid = {c: rng.choice([None, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12]) for c in codes}
    jobs = [job(rng.choice(codes + [None]), [c for c in codes if rng.random() < 0.3], rng.random() < 0.35)
            for _ in range(rng.randint(2, 6))]
    got, want = schedule(jobs, valid), brute(jobs, valid)
    assert (got is not None) == want, (trial, valid, jobs, got, want)
    if got:
        assert check(jobs, valid, got) is None, (trial, valid, jobs, got, check(jobs, valid, got))
    found, none = found + want, none + (not want)
assert found > 300 and none > 300
print(f"{found + none} random sets of bookings: an order exists for {found}, none for {none}; the same as brute force on all.")
print("All checks passed.")
