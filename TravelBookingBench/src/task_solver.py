"""
task_solver.py — the cheapest plan for a whole task, all groups at once, knowing everything hidden
(user, 2026-11-26: "the solver for the entire scenario ... needs to be given all the groups and it's ok
that it takes a long time ... but it needs to give the optimal solution (it knows room/ticket amounts for
everything, what promo codes are available and what cancellations are going to happen if booked)").

It is the reference, not a tool for the agent: it reads the task's hidden part.

What it knows (task["hidden"]):
- "blocked": what fails when booked (sold out; a room type, slot or seat type gone; too few seats). Its limits
  on seats are shared by every group, as in "capacity" (2026-12-01);
- "capacity" (format of 2026-11-26; no task has it yet): what is left of each item, shared by every group,
  each a limit spec {"kind", "key", "dates", and any of "room_type", "seat_type", "start_time", "left"};
- "provider_cancellations" (format of 2026-11-26): bookings the provider cancels after they are made, each
  {"kind", "key", "dates"}; and "provider_events" (2026-12-03, booking_env.py), whose "closes" are read the same
  way. The solver never books them, so the codes it uses are never earned by a booking that gets cancelled;
- "promotions": which bookings earn which codes, what each code takes off, and how long it works
  ("valid_minutes"; every code has a time limit and none is single-use: user, 2026-12-01);
- the hidden price changes (task_id, "price_change_rate", "price_change_range");
- for each group, its negotiable constraints and what each traveller asks in return.

It also reads the preferences that link two groups, task["cross_group"] (cross_group.py, 2026-12-01). They
are hard, so every answer meets all of them.

What it finds: for every group a plan and the give-ups it rests on, the promo codes each booking uses, the
booking that earns each code, and an order in which to book (every code earned before it is used), such
that the total paid by all groups is the lowest possible. The give-ups tried per group are, by default,
none and each negotiable constraint on its own (the reference rule of 2026-11-23); a task may list other
sets per group in hidden.groups.<id>.variants (lists of constraint ids), such as negotiation chains.

Method: exact branch and bound on top of the one-group solver (plan_solver.py), cheapest first.
1. Relaxation: each group alone, with its hidden failures, its share of nothing yet (the shared capacity
   applied to it alone), every promo code as if already earned, and the cheapest of its give-up variants.
   The sum is a lower bound for the task.
2. Couplings, checked on the relaxed plans; the first one broken is branched on:
   - a preference that links two groups: each group's plan keeps its own part (a long enough first stay in one
     hotel, a flight on the route, or a visit to the attraction), so only the date (for a visit: the date and
     start time) and then the hotel or flight can differ. If one
     does, with value v in the first group's plan: one branch where both groups have v, and one where
     neither has. Any plans that meet the preference have the same value in both groups, v or another, so
     they are in one of the two branches, and the two plans of the node are together in neither;
   - shared capacity used beyond what is left on a date: one branch per way of sharing it out;
   - a code used but earned by no booking that does not itself use it: a branch where no one uses it, and
     one per group that must make a booking that earns it without using it;
   - codes that can only be earned in a circle (a booking needs a code that only a later booking earns):
     one branch per order of those codes and earning group, where each earning booking uses only codes
     earned before it, and one per code where no one uses it;
   - a code used more often than its time limit (2026-11-30) allows, however the bookings are ordered:
     one branch per way of sharing out the uses that fit;
   - codes whose time limits cannot all be kept, whatever the order (code_schedule.py, exact): one branch
     per change that could make it possible, such as fewer bookings that use a code, fewer of them with a
     price-change offer, or another booking that earns a code. The changes cover every plan that can be
     made in time (code_schedule.conflict says why), so nothing is missed.
   Time counts only the booking calls and the answers to price-change offers: the solver knows everything,
   so it never searches, plans or asks. It never cancels either, so free cancellation changes nothing
   here. Plans that rely on a booking made only for a while are not considered.
3. Every branch only adds rules, so its relaxed total can only rise; the branches of a node cover every
   plan that breaks nothing, and each leaves out the node's own plans. So the search ends, and the first
   branch whose plans break nothing is the cheapest plan for the task, proven. A branch is skipped if it
   has been seen (its rules in a standard form, tidy), or if all its plans are also in another branch that
   is still waiting (inside): that one will be searched, so no plan is lost.
   test_task_solver_codes.py compares the search with brute force.

Speed (2026-12-03; the answer is the same, only found faster):
- Codes no group can earn are found before the search: for each code, the one-group solver is asked whether any
  group has a plan with a booking that earns it, under no other rule. If none has, the code is left out from the
  start. The search would come to the same end on every line of it ("used but earned by no booking": the only
  branch with plans is the one where no one uses it), once per line; in task 004 that was a third of its branchings.
- With --workers N (N > 1; the default from the command line is the number of cores but 2, at most 12; TaskSolver
  used from code makes them one by one unless given workers), the one-group solves are made in N processes at the same time: those of the root, of
  the check above, and of all the branches a branching makes. The search itself is unchanged and runs in the same
  order; the solves are only made in advance and kept in the cache, from which the search takes them.

An answer while it runs (user, 2026-12-03: "returns some answer if it is taking a long time, but still keeps running
until it finds the answer"): solve(answer_after=s). Once the search has run s seconds, and again each time s more
have passed, it dives from the cheapest waiting branch: it branches and keeps only the cheapest child, again and
again, until the plans break nothing. That is a real answer (everything booked in time, every coupling kept), not
yet proven the cheapest; on_answer gets it, with "proven": false and the lowest total still possible
("lower_bound": the cheapest waiting branch). The search goes on. From then on, a branch that cannot cost less
than the best answer found is not kept, and once the cheapest waiting branch cannot cost less, that answer is
proven the cheapest and the search ends (it may then be another plan of the same total than the search alone
would give). The command line dives after 60 seconds (--answer-after) and writes each better answer to --out.

Run from TravelBookingBench/:  python src/task_solver.py tasks/task_001.json [--out file.json] [--workers N] [--answer-after S]
"""

import argparse
import heapq
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import clock
import code_schedule
import cross_group
import plan_joint as PJ
import plan_solver as PS
import planner as P
from knowledge_base import KnowledgeBase
from promo_rules import rule_matches
from concurrent.futures import ProcessPoolExecutor


def _freeze(x):
    if isinstance(x, dict):
        return tuple(sorted((k, _freeze(v)) for k, v in x.items()))
    if isinstance(x, (list, tuple, set, frozenset)):
        return tuple(_freeze(v) for v in (sorted(x) if isinstance(x, (set, frozenset)) else x))
    return x


def tidy(rules):
    """One group's rules in a standard form, so that the same rules added in another order, or twice, are the
    same branch; or None if they contradict each other."""
    codes = rules["codes"]
    needs = {}
    for r in rules["requires"]:
        needs.setdefault(_freeze(r["rule"]), (r["rule"], set()))[1].add(
            frozenset(codes if r["allowed"] is None else set(r["allowed"]) & codes))
    requires = []
    for k in sorted(needs, key=repr):
        rule, allowed = needs[k]
        for a in sorted((a for a in allowed if not any(b < a for b in allowed)), key=sorted):    # only the strictest
            requires.append({"rule": rule, "allowed": sorted(a)})
    counts = {}
    for s in rules["counts"]:
        k = (s["codes"], s["code"], s["earns"], s["offer"])
        lo, hi = counts.get(k, (None, None))
        lo = s["lo"] if lo is None else lo if s["lo"] is None else max(lo, s["lo"])
        hi = s["hi"] if hi is None else hi if s["hi"] is None else min(hi, s["hi"])
        if lo is not None and hi is not None and lo > hi:
            return None
        counts[k] = (lo, hi)
    links = cross_group.tidy(rules["links"])
    if links is None:
        return None
    limits = {_freeze(s): s for s in rules["limits"]}
    return {"codes": codes, "links": links, "uses": {c: n for c, n in rules["uses"].items() if c in codes}, "requires": tuple(requires),
            "counts": tuple({"codes": k[0], "code": k[1], "earns": k[2], "offer": k[3], "lo": lo, "hi": hi}
                            for k, (lo, hi) in sorted(counts.items(), key=lambda x: repr(x[0]))),
            "limits": tuple(limits[k] for k in sorted(limits, key=repr))}


def inside(a, b):
    """Whether every plan that follows one group's rules a also follows its rules b (both tidy). It may say
    no when that is true, but never yes when it is not."""
    def count_kept(s):
        if s["lo"] is None and s["code"] is not None and s["code"] not in a["codes"]:
            return True                     # a never uses that code
        return any(all(t[k] == s[k] for k in ("codes", "code", "earns", "offer"))
                   and (s["lo"] is None or (t["lo"] is not None and t["lo"] >= s["lo"]))
                   and (s["hi"] is None or (t["hi"] is not None and t["hi"] <= s["hi"])) for t in a["counts"])
    return (a["codes"] <= b["codes"] and cross_group.implies(a["links"], b["links"])
            and all(c not in a["codes"] or a["uses"].get(c, n + 1) <= n for c, n in b["uses"].items())
            and all(any(x["rule"] == r["rule"] and set(x["allowed"]) <= set(r["allowed"]) for x in a["requires"])
                    for r in b["requires"])
            and all(count_kept(s) for s in b["counts"])
            and {_freeze(s) for s in b["limits"]} <= {_freeze(s) for s in a["limits"]})


# -- the worker processes of --workers: each holds its own solver of the same task ------------------------------
_WORKER = None


def _worker_start(spec):
    """Make this process's solver, from the main solver's worker_spec(): (a function or class, its arguments)."""
    global _WORKER
    make, args = spec
    lines = []
    _WORKER = make(*args)
    _WORKER.workers, _WORKER.log, _WORKER.lines = 1, lines.append, lines


def _task_solver(task, variants):
    return TaskSolver(KnowledgeBase(), task, variants)


def _worker_solve(job):
    """One group's cheapest plan under these rules (TaskSolver.group_plan), with its log lines and solve count."""
    gid, rules = job
    w = _WORKER
    w.lines.clear()
    before = w.stats["group_solves"]
    r = w.group_plan(gid, rules)
    return gid, rules, r, list(w.lines), w.stats["group_solves"] - before


class TaskSolver:
    def __init__(self, kb, task, variants=None, log=None, workers=1):
        self.kb, self.task = kb.for_task(task), task
        kb = self.kb                # the task's own data changes, if any (2026-12-10)
        self.workers, self.pool, self.variants_arg = workers, None, variants
        self.tid = task["task_id"]
        hidden = task.get("hidden", {})
        self.groups = {g["group_id"]: g for g in task["groups"]}
        self.gids = [g["group_id"] for g in task["groups"]]
        self.shared = [dict(s, left=int(s["left"])) for s in hidden.get("capacity", [])]
        self.promos = {p["code"].upper(): dict(p, code=p["code"].upper()) for p in hidden.get("promotions", [])}
        self.valid = {c: clock.valid_minutes(p) for c, p in self.promos.items()}
        self.cross = cross_group.read(task, kb)
        self.log = log or (lambda *_: None)
        blocked = hidden.get("blocked", [])
        for b in blocked:       # the seats a flight has left, shared by every group, as the booking environment counts them
            if b["kind"] == "flight":
                spec = {"kind": "flight", "key": b["key"], "dates": list(b["dates"])}
                if "seat_types_left" in b:
                    self.shared += [dict(spec, seat_type=t, left=int(k)) for t, k in b["seat_types_left"].items()]
                else:
                    self.shared.append(dict(spec, left=int(b.get("seats_left", 0))))
        closed = list(hidden.get("provider_cancellations", [])) + [c for e in hidden.get("provider_events", []) for c in e["closes"]]
        cancel = [{"kind": c["kind"], "key": c["key"], **({"dates": list(c["dates"])} if c.get("dates") else {}),
                   **({"start_time": c["start_time"]} if c.get("start_time") else {})} for c in closed]
        rate, size = hidden.get("price_change_rate"), hidden.get("price_change_range")
        self.base = {}
        for gid, g in self.groups.items():
            n = len(g["users"])
            trip = P.Trip(kb, g, task.get("seed_id") or self.tid, rate, tuple(size) if size else None)
            self.base[gid] = {"exclude": PS.exclusions_from_blocked(blocked, n) + cancel, "factor": trip.change}
        hv = (variants or {})
        self.variants = {}
        for gid, g in self.groups.items():
            ids = hv.get(gid) or hidden.get("groups", {}).get(gid, {}).get("variants")
            if ids is None:
                neg = [c["id"] for u in g["users"] for c in u["constraints"] if c["kind"] == "negotiable"]
                ids = [[]] + [[c] for c in neg]
            self.variants[gid] = [(tuple(v), P.after_giving_up(kb, g, self.tid, list(v)).group if v else g) for v in ids]
        self.cache, self.stats = {}, {"branches": 0, "group_solves": 0, "seconds": 0.0}

    # -- one group, under a branch's rules ---------------------------------------------------------
    def group_plan(self, gid, rules):
        """The cheapest plan of this group over its variants, under rules {"limits", "requires", "codes",
        "uses", "counts"} (uses: the most bookings of this group that may use a code, for the codes that have
        such a limit; counts: how many bookings of a type it makes, code_schedule.job_type; links: the facts
        about the preferences that link it to another group, cross_group.py)."""
        key = (gid, _freeze(rules))
        if key in self.cache:
            return self.cache[key]
        b = self.base[gid]
        discounts = [{"code": c, "applies_to": self.promos[c]["applies_to"], "rate": self.promos[c]["discount"],
                      "max_uses": rules["uses"].get(c)}
                     for c in sorted(rules["codes"])]
        best = None
        for gives_up, vg in self.variants[gid]:
            t = time.time()
            r = PS.solve(self.kb, vg, exclude=b["exclude"], price_factor=b["factor"],
                         limits=self.shared + list(rules["limits"]), discounts=discounts,
                         requires=list(rules["requires"]),
                         counts=[dict(s, rules={c: self.promos[c]["earned_by"] for c in s["codes"]}) for s in rules["counts"]],
                         links=cross_group.links(self.cross, gid, rules["links"]))
            self.stats["group_solves"] += 1
            self.log(f"    group {gid} gives up {list(gives_up) or 'nothing'}: "
                     f"{'$' + format(r['cost'], ',.2f') if r else 'no plan'} ({time.time() - t:.1f} s)")
            if r and (best is None or self.plan_key(r["cost"], gives_up) < self.plan_key(best["cost"], best["gives_up"])):
                best = dict(r, gives_up=list(gives_up))
        self.cache[key] = best
        return best

    @staticmethod
    def plan_key(cost, gives_up):
        """How two plans of a group are compared: the cheaper is better (a subclass may count the give-ups first)."""
        return round(cost, 6)

    def prefetch(self, jobs):
        """Make the one-group solves of these (gid, rules) that are not in the cache yet, in the worker processes, and
        keep them in the cache (only with workers > 1; otherwise group_plan makes them when they are needed)."""
        if self.workers <= 1:
            return
        todo, keys = [], set()
        for gid, rules in jobs:
            key = (gid, _freeze(rules))
            if key not in self.cache and key not in keys:
                keys.add(key)
                todo.append((gid, rules))
        if len(todo) < 2:
            return
        if self.pool is None:
            self.pool = ProcessPoolExecutor(self.workers, initializer=_worker_start, initargs=(self.worker_spec(),))
        for gid, rules, r, lines, n in self.pool.map(_worker_solve, todo):
            self.cache[(gid, _freeze(rules))] = r
            self.stats["group_solves"] += n
            for line in lines:
                self.log(line)

    def worker_spec(self):
        """How a worker process makes the same solver (a subclass with other data overrides it: the tests' toy solver)."""
        return _task_solver, (self.task, self.variants_arg)

    def close(self):
        """Stop the worker processes, if any."""
        if self.pool is not None:
            self.pool.shutdown()
            self.pool = None

    def unearnable(self, rules):
        """The codes no group can earn: no group has a plan with a booking that earns it, under these (the root's)
        rules. Every branch of the search has these rules or more, so no plan of the search uses such a code."""
        jobs = {code: [(gid, dict(rules[gid], requires=({"rule": p["earned_by"], "allowed": None},))) for gid in self.gids]
                for code, p in self.promos.items()}
        self.prefetch([j for js in jobs.values() for j in js])       # with workers: all at once; else one by one,
        return sorted(code for code, js in jobs.items() if all(self.group_plan(gid, r) is None for gid, r in js))
        # (all() stops at the first group that can earn the code)

    def relax(self, node):
        res = {gid: self.group_plan(gid, node[gid]) for gid in self.gids}
        if any(r is None for r in res.values()):
            return None, res
        return round(sum(r["cost"] for r in res.values()), 2), res

    # -- the couplings --------------------------------------------------------------------------------
    def attrs(self, it):
        return PS.PlanSolver.attrs(it["kind"], self.kb.row(it["kind"], it["key"]))

    @staticmethod
    def matches(rule, a):
        return rule_matches(rule, a)

    def capacity_clash(self, res):
        for i, s in enumerate(self.shared):
            use = {gid: PJ.usage(self.kb, s, res[gid]["plan"], P.seat_wishes(P.Trip(self.kb, self.groups[gid], self.tid)))
                   for gid in self.gids}
            for x in sorted({x for u in use.values() for x in u}):
                users = [gid for gid in self.gids if use[gid].get(x, 0) > 0]
                if sum(use[gid][x] for gid in users) > s["left"]:
                    return s, x, users
        return None

    def cross_clash(self, node, res):
        """The children of a node whose plans break a preference that links two groups, and why; or (None, None)."""
        for p in self.cross:
            a, b = p["groups"]
            (first,), (second,) = (cross_group.options(self.kb, p, res[g]["plan"]) for g in (a, b))    # exactly one each
            for attr, v, other in zip(("date", "key"), first, second):
                if v != other:
                    kids = []
                    for must in (True, False):
                        kid = {g: dict(r) for g, r in node.items()}
                        for g in (a, b):
                            kid[g]["links"] = node[g]["links"] | {(p["id"], attr, must, v)}
                        kids.append(kid)
                    return kids, f"cross-group preference {p['id']}: {attr} {v} for group {a}, {other} for group {b}"
        return None, None

    def bookings(self, res):
        return [(gid, i, it) for gid in self.gids for i, it in enumerate(res[gid]["plan"])]

    def order(self, res):
        """(booking order, earner of each code) if every code used can be earned before it is used, else
        (None, codes used that cannot be): bookings without a code first, then those whose code is earned."""
        todo = self.bookings(res)
        done, earned, order = [], {}, []
        while True:
            progress = False
            for b in list(todo):
                code = b[2].get("discount_code")
                if code is None or code in earned:
                    todo.remove(b)
                    order.append(b)
                    progress = True
                    for c, p in self.promos.items():
                        if c not in earned and self.matches(p["earned_by"], self.attrs(b[2])):
                            earned[c] = b
            if not todo:
                return order, earned
            if not progress:
                return None, sorted({b[2]["discount_code"] for b in todo})

    def jobs(self, bookings):
        """These bookings as code_schedule.py sees them."""
        jobs = []
        for gid, _, it in bookings:
            day = it.get("date") or it.get("check_in") or it.get("pickup_date")
            a = self.attrs(it)
            jobs.append({"code": it.get("discount_code"),
                         "earns": [c for c, p in self.promos.items() if self.matches(p["earned_by"], a)],
                         "offer": self.base[gid]["factor"](it["kind"], it["key"], day) > 1 and (it["price"] > 0 or it.get("discount", 0) > 0)})
        return jobs

    def timeline(self, res):
        """The calls that book these plans in time, or None: [(start minute, "book" or "answer", booking, job)]."""
        bookings = self.bookings(res)
        jobs = self.jobs(bookings)
        calls = code_schedule.schedule(jobs, self.valid)
        if calls is None:
            return None
        broken = code_schedule.check(jobs, self.valid, calls)
        if broken:
            raise AssertionError(f"the schedule breaks a rule: {broken}")
        return [(t, what, bookings[i], jobs[i]) for t, what, i in calls]

    def timed_order(self, calls):
        """(the bookings in the order they are made, the booking that earns each code), as order() gives them."""
        order, earned = [], {}
        for _, what, b, job in calls:
            if what == "answer" or not job["offer"]:
                order.append(b)
                for c in job["earns"]:
                    earned.setdefault(c, b)
        return order, earned

    def fewer_uses(self, node, code, users, total):
        """The children of a node where these groups together use a code at most total times."""
        kids = []
        for split in PJ._splits(total, len(users)):
            kid = {g: dict(r) for g, r in node.items()}
            for gid, n in zip(users, split):
                kid[gid]["uses"] = dict(node[gid]["uses"], **{code: min(n, node[gid]["uses"].get(code, n))})
            kids.append(kid)
        return kids

    def can_exist(self, codes, t):
        """Whether one booking could be of this type, by the promotions' rules alone (a quick check that saves solves)."""
        code, earns, _ = t
        merged = {}
        for rule in [self.promos[c]["earned_by"] for c in sorted(earns)] + ([self.promos[code]["applies_to"]] if code else []):
            for k, x in rule.items():
                if merged.setdefault(k, x) != x:
                    return False
        return not any(self.matches(self.promos[c]["earned_by"], merged) for c in codes if c not in earns and c != code)

    def in_time(self, node, res):
        """The children of a node whose codes cannot all be used in time: one or more per change that could
        make it possible. Together they cover every plan that can be made in time."""
        bookings = self.bookings(res)
        jobs = self.jobs(bookings)
        codes, changes = code_schedule.conflict(jobs, self.valid)
        now = {gid: {} for gid in self.gids}
        for (gid, _, _), job in zip(bookings, jobs):
            t = code_schedule.job_type(job, codes)
            now[gid][t] = now[gid].get(t, 0) + 1

        def child(bounds, t):
            kid = {g: dict(r) for g, r in node.items()}
            for gid, lo, hi in bounds:
                kid[gid]["counts"] = node[gid]["counts"] + (
                    {"codes": codes, "code": t[0], "earns": tuple(sorted(t[1])), "offer": t[2], "lo": lo, "hi": hi},)
            return kid
        kids = []
        for t, what, n in changes:
            if what == "fewer":
                users = [g for g in self.gids if now[g].get(t)]
                kids += [child([(g, None, k) for g, k in zip(users, split)], t) for split in PJ._splits(n, len(users))]
            elif self.can_exist(codes, t):
                kids += [child([(g, now[g].get(t, 0) + 1, None)], t) for g in self.gids]
        return kids, f"codes {list(codes)} cannot all be used in time, whatever the order"

    def branch(self, node, res):
        """The children of a node whose relaxed plans break a coupling, or None if they break nothing."""
        kids, why = self.cross_clash(node, res)
        if kids:
            return kids, why
        clash = self.capacity_clash(res)
        if clash:
            s, x, users = clash
            unit = {k: v for k, v in s.items() if k not in ("dates", "date", "left")}
            kids = []
            for split in PJ._splits(s["left"], len(users)):
                kid = {g: dict(r) for g, r in node.items()}
                for gid, n in zip(users, split):
                    kid[gid]["limits"] = node[gid]["limits"] + (dict(unit, dates=[x.isoformat()], left=n),)
                kids.append(kid)
            return kids, f"capacity: {unit.get('key')} {unit.get('room_type') or unit.get('seat_type') or ''} on {x}, {s['left']} left, used by {users}"
        used = {}
        for gid, i, it in self.bookings(res):
            if it.get("discount_code"):
                used.setdefault(it["discount_code"], []).append((gid, i, it))
        for code, users in sorted(used.items()):
            p = self.promos[code]
            earners = [(gid, i) for gid, i, it in self.bookings(res) if self.matches(p["earned_by"], self.attrs(it))]
            if not any(e not in [(g, i) for g, i, _ in users] for e in earners):
                kids = [{g: dict(r, codes=r["codes"] - {code}) for g, r in node.items()}]      # no one uses it
                # or gid earns it, with a booking that does not use it (before 2026-12-01 any booking counted, also
                # the one that uses the code: the branch was then no different from its parent, and the search never ended)
                allowed = sorted(set(self.promos) - {code})
                for gid in self.gids:
                    kid = {g: dict(r) for g, r in node.items()}
                    kid[gid]["requires"] = node[gid]["requires"] + ({"rule": p["earned_by"], "allowed": allowed},)
                    kids.append(kid)
                return kids, f"code {code} used but earned by no booking"
        order, stuck = self.order(res)
        if order is None:
            # no one uses one of them (missing before 2026-12-01), or all are used, and so earned in some order
            kids = [{g: dict(r, codes=r["codes"] - {code}) for g, r in node.items()} for code in stuck]
            others = set(self.promos) - set(stuck)
            for perm in itertools.permutations(stuck):
                for earners in itertools.product(self.gids, repeat=len(perm)):
                    kid = {g: dict(r) for g, r in node.items()}
                    for k, (code, gid) in enumerate(zip(perm, earners)):
                        allowed = sorted(others | set(perm[:k]))
                        kid[gid]["requires"] = kid[gid]["requires"] + (
                            {"rule": self.promos[code]["earned_by"], "allowed": allowed},)
                    kids.append(kid)
            return kids, f"codes {stuck} can only be earned in a circle"
        for code, users in sorted(used.items()):
            most = code_schedule.most_uses(self.valid[code])
            if len(users) > most:
                return self.fewer_uses(node, code, sorted({g for g, _, _ in users}), most), \
                    f"code {code} works for {self.valid[code]} minutes: at most {most} uses, used {len(users)} times"
        if used and self.timeline(res) is None:
            return self.in_time(node, res)
        return None, None

    # -- the search -------------------------------------------------------------------------------------
    def complete(self, cost, res, path, t0):
        """The answer for plans that break nothing: the booking order (in time, when codes are used) and the rest."""
        order, earned = self.order(res)
        calls = None
        if any(it.get("discount_code") for _, _, it in self.bookings(res)):
            calls = self.timeline(res)
            order, earned = self.timed_order(calls)
        self.stats["seconds"] = round(time.time() - t0, 1)
        return self.answer(cost, res, order, earned, path, calls)

    def dive(self, node, res, cost, path, steps=500):
        """An answer below this branch, quickly: branch and keep only the cheapest child, until the plans break
        nothing. (cost, res, path), or None if a step leaves no child with plans or it takes more than steps."""
        for _ in range(steps):
            kids, why = self.branch(node, res)
            if kids is None:
                return cost, res, path
            kids = [k for k in ({g: tidy(r) for g, r in kid.items()} for kid in kids) if all(r is not None for r in k.values())]
            self.prefetch([(g, k[g]) for k in kids for g in self.gids])
            best = None
            for kid in kids:
                c, r = self.relax(kid)
                if c is not None and (best is None or c < best[0] - 1e-9):
                    best = (c, kid, r)
            if best is None:
                return None
            self.stats["dive_steps"] = self.stats.get("dive_steps", 0) + 1
            (cost, node, res), path = best, path + [why]
        return None

    def solve(self, answer_after=None, on_answer=None):
        """The cheapest plans for the task, proven. answer_after (seconds, None: never) and on_answer: an answer
        while the search runs (see the top of this file)."""
        t0 = time.time()
        root = {gid: {"limits": (), "requires": (), "codes": frozenset(self.promos), "uses": {}, "counts": (),
                      "links": frozenset()} for gid in self.gids}
        gone = self.unearnable(root)
        if gone:
            self.log(f"codes no group can earn, left out: {', '.join(gone)}")
            for r in root.values():
                r["codes"] = r["codes"] - set(gone)
        self.log("root: each group alone, every code as if earned")
        self.prefetch([(g, root[g]) for g in self.gids])
        cost, res = self.relax(root)
        if cost is None:
            return {"task_id": self.tid, "plans": None, "no_plan": [g for g, r in res.items() if r is None]}
        heap, tie, seen = [(cost, 0, root, res, [])], 1, set()
        best, last = None, t0       # best: (cost, res, path) of the best answer a dive found
        while heap:
            cost, _, node, res, path = heapq.heappop(heap)
            if best is not None and cost >= best[0] - 1e-9:
                break               # nothing waiting costs less than the best answer found: it is the cheapest
            # a waiting branch that holds all of this one's plans costs no more, and nothing waiting costs less
            if any(c <= cost and all(inside(node[g], other[g]) for g in self.gids) for c, _, other, _, _ in heap):
                continue
            if answer_after is not None and time.time() - last >= answer_after:
                found = self.dive(node, res, cost, path)
                self.stats["dives"] = self.stats.get("dives", 0) + 1
                last = time.time()
                if found and (best is None or found[0] < best[0] - 1e-9):
                    best = found
                    ans = dict(self.complete(*found, t0), proven=False, lower_bound=cost)
                    self.log(f"answer so far: ${found[0]:,.2f}, not proven; the cheapest possible is at least ${cost:,.2f} "
                             f"({100 * (found[0] - cost) / found[0]:.1f}% less); the search goes on")
                    if on_answer:
                        on_answer(ans)
                    if cost >= best[0] - 1e-9:
                        break
            self.stats["branches"] += 1
            kids, why = self.branch(node, res)
            if kids is None:
                return dict(self.complete(cost, res, path, t0), proven=True)
            self.log(f"branch {self.stats['branches']} (${cost:,.2f}): {why} -> {len(kids)} branches")
            if self.workers > 1:    # solve in advance, in parallel, what the loop below may need; the loop is unchanged
                ahead = []
                for kid in kids:
                    kid = {g: tidy(r) for g, r in kid.items()}
                    if all(r is not None for r in kid.values()):
                        ahead += [(g, kid[g]) for g in self.gids]
                self.prefetch(ahead)
            for kid in kids:
                kid = {g: tidy(r) for g, r in kid.items()}
                if any(r is None for r in kid.values()):
                    continue
                k = _freeze({g: {"l": r["limits"], "q": r["requires"], "c": r["codes"], "u": r["uses"],
                                 "n": r["counts"], "x": r["links"]} for g, r in kid.items()})
                if k in seen:
                    continue
                if any(all(inside(kid[g], other[g]) for g in self.gids) for _, _, other, _, _ in heap):
                    continue        # not marked as seen: the waiting branch, once searched, can make this one again
                seen.add(k)         # (2026-12-03: marked before this check, a branch left out for a waiting one was then
                                    # left out again when that one made it, so its plans were never searched)
                c, r = self.relax(kid)
                if c is not None and (best is None or c < best[0] - 1e-9):     # else it cannot beat the best answer found
                    heapq.heappush(heap, (c, tie, kid, r, path + [why]))
                    tie += 1
        if best is not None:        # proven: every branch left out, or still waiting, costs at least as much
            return dict(self.complete(*best, t0), proven=True)
        self.stats["seconds"] = round(time.time() - t0, 1)
        return {"task_id": self.tid, "plans": None, "no_plan": [], "stats": self.stats}

    def answer(self, cost, res, order, earned, path, calls=None):
        hidden = self.task.get("hidden", {}).get("groups", {})
        cross = [cross_group.judge(self.kb, p, {g: res[g]["plan"] for g in p["groups"]}) for p in self.cross]
        if not all(x["met"] for x in cross):
            raise AssertionError(f"the plans break a cross-group preference: {[x['id'] for x in cross if not x['met']]}")
        groups = {}
        for gid in self.gids:
            r = res[gid]
            ref = hidden.get(gid, {}).get("reference_plan", {})
            groups[gid] = {"cost": r["cost"], "gives_up": r["gives_up"], "plan": r["plan"],
                           "codes_used": [{"booking": it.get("id"), "code": it["discount_code"], "saved": it["discount"]}
                                          for it in r["plan"] if it.get("discount_code")],
                           "reference_cost_alone": ref.get("cost")}
        return {"task_id": self.tid, "cost": cost, "groups": groups, "cross_group": cross,
                "timed_calls": calls and [{"minute": t, "call": what, "group": b[0], "booking": b[2].get("id"),
                                           "code": b[2].get("discount_code")} for t, what, b, _ in calls],
                "earned_by": {c: {"group": b[0], "booking": b[2].get("id")} for c, b in earned.items()},
                "booking_order": [{"group": g, "booking": it.get("id"), "kind": it["kind"],
                                   "code": it.get("discount_code")} for g, _, it in order],
                "couplings_resolved": path, "stats": dict(self.stats)}


def main():
    ap = argparse.ArgumentParser(description="The cheapest plan for a whole task (all groups, everything hidden known).")
    ap.add_argument("task")
    ap.add_argument("--out", help="write the answer as JSON here")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--workers", type=int, default=max(1, min(12, (os.cpu_count() or 2) - 2)),
                    help="processes for the one-group solves (the answer is the same; default: the cores but 2, at most 12)")
    ap.add_argument("--answer-after", type=float, default=60,
                    help="seconds after which, and then each time this many more have passed, an answer not yet proven "
                         "the cheapest is found and written to --out while the search goes on (default 60; -1: never)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    task = json.load(open(a.task, encoding="utf-8"))
    solver = TaskSolver(KnowledgeBase(), task, log=None if a.quiet else print, workers=a.workers)

    def write(ans):
        if a.out:
            with open(a.out, "w", encoding="utf-8") as f:
                json.dump(ans, f, ensure_ascii=False, indent=1, default=str)

    def on_answer(ans):
        write(ans)
        print(f"answer so far: ${ans['cost']:,.2f} (not proven; at least ${ans['lower_bound']:,.2f} is possible)"
              + (f", written to {a.out}" if a.out else "") + "; the search goes on", flush=True)
    ans = solver.solve(answer_after=None if a.answer_after < 0 else a.answer_after, on_answer=on_answer)
    solver.close()
    write(ans)
    if ans.get("plans") is None and "groups" not in ans:
        print("no plan for the task:", ans.get("no_plan") or "the groups cannot all fit together")
        return
    print(f"\n{ans['task_id']}: ${ans['cost']:,.2f} for the whole task, proven the cheapest "
          f"({ans['stats']['branches']} branches, {ans['stats']['group_solves']} group solves, {ans['stats']['seconds']} s)")
    for gid, g in ans["groups"].items():
        ref = f", reference alone ${g['reference_cost_alone']:,.2f}" if g.get("reference_cost_alone") is not None else ""
        print(f"  group {gid}: ${g['cost']:,.2f}, gives up {g['gives_up'] or 'nothing'}{ref}"
              + "".join(f"; {c['booking']} uses {c['code']} (-${c['saved']:,.2f})" for c in g["codes_used"]))
    for code, e in ans["earned_by"].items():
        print(f"  code {code} earned by group {e['group']}'s booking {e['booking']}")
    for x in ans["cross_group"]:
        print(f"  {x['id']} ({x['preference']}): " + "; ".join(f"group {g}: {o['key']} on {o['date']}" for g, v in x["booked"].items() for o in v))
    for why in ans["couplings_resolved"]:
        print("  resolved:", why)


if __name__ == "__main__":
    main()
