"""
Check of the whole-task search (task_solver.py: its branching on promo codes) against brute force, on many
small made-up tasks, where codes are earned and used in every way: with short and long time limits, earned by a booking that uses another code (or would use the same one), with price-change offers.
Only the one-group solver is replaced, by a list of every plan a group could make, which follows the same
rules (codes, uses, requires, counts). Brute force tries every combination of the groups' plans.
(test_task_solver.py checks the real one-group solver.)
Run: python src/tests/test_task_solver_codes.py [number of tasks] [first seed] [tasks also solved with 4 workers]
     [tasks also solved with an answer while the search runs]
"""

import itertools
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

import code_schedule
import task_solver
from task_solver import TaskSolver

MAX_BRANCHES = 5000       # the hardest of these tasks need several hundred; a search that does not end needs no limit this high to be seen


class ToySolver(TaskSolver):
    """TaskSolver with its data replaced: plans[gid] is every plan of the group, as a list of items."""

    def __init__(self, plans, promos, workers=1):
        self.workers, self.pool = workers, None
        self.task, self.tid, self.kb = {"groups": []}, "toy", None
        self.gids = sorted(plans)
        self.groups = {g: None for g in self.gids}
        self.shared, self.cross, self.cache = [], [], {}
        self.promos = {p["code"]: p for p in promos}
        self.valid = {p["code"]: p["valid_minutes"] for p in promos}
        self.base = {g: {"factor": lambda kind, key, day: 1.2 if key.endswith("offer") else 1.0} for g in self.gids}
        self.log = lambda *_: None
        self.stats = {"branches": 0, "group_solves": 0, "seconds": 0.0}
        self.plans = plans

    def worker_spec(self):
        return ToySolver, (self.plans, list(self.promos.values()))

    def attrs(self, it):
        return it["attrs"]

    def relax(self, node):
        if self.stats["branches"] > MAX_BRANCHES:
            raise RuntimeError("the search does not end")
        return super().relax(node)

    def group_plan(self, gid, rules):
        best = None
        for cost, plan in self.plans[gid]:
            used = Counter(it["discount_code"] for it in plan if it["discount_code"])
            if any(c not in rules["codes"] or n > rules["uses"].get(c, n) for c, n in used.items()):
                continue
            if not all(any(self.matches(r["rule"], it["attrs"]) and (r["allowed"] is None or it["discount_code"] is None
                                                                     or it["discount_code"] in r["allowed"]) for it in plan)
                       for r in rules["requires"]):
                continue
            if not all(self.count_ok(plan, s) for s in rules.get("counts", ())):
                continue
            if best is None or cost < best["cost"] - 1e-9:
                best = {"cost": cost, "plan": plan, "gives_up": []}
        return best

    def count_ok(self, plan, spec):
        want = (spec["code"], frozenset(spec["earns"]), spec["offer"])
        n = sum(code_schedule.job_type(
            {"code": it["discount_code"], "earns": [c for c in spec["codes"] if self.matches(self.promos[c]["earned_by"], it["attrs"])],
             "offer": it["key"].endswith("offer")}, spec["codes"]) == want for it in plan)
        return (spec["lo"] is None or n >= spec["lo"]) and (spec["hi"] is None or n <= spec["hi"])


def with_codes(items, promos):
    """[(cost, plan)] for every way to use codes on these items."""
    out = []
    choices = [[None] + [p for p in promos if TaskSolver.matches(p["applies_to"], it["attrs"])] for it in items]
    for chosen in itertools.product(*choices):
        plan = [dict(it, discount_code=p and p["code"], discount=it["price"] * p["discount"] if p else 0,
                     price=it["price"] * (1 - p["discount"]) if p else it["price"]) for it, p in zip(items, chosen)]
        out.append((round(sum(it["price"] for it in plan), 4), plan))
    return out


def make(rng):
    """A random task: {group: [(cost, plan)]} with every choice of codes in every plan, and its promotions."""
    kinds = ["flight", "hotel", "attraction"][:rng.randint(1, 3)]
    tags = ["p", "q", "r"][:rng.randint(1, 3)]

    def rule():
        return {"kind": rng.choice(kinds), **({"city": rng.choice(tags)} if rng.random() < 0.7 else {})}
    promos = [{"code": c, "earned_by": rule(), "applies_to": rule(), "discount": rng.choice([0.2, 0.4, 0.6]),
               "valid_minutes": rng.choice([1, 2, 3, 4, 5, 7, 10, 1000])}
              for c in ["X", "Y", "Z"][:rng.randint(1, 3)]]
    plans = {}
    for gid in "ABC"[:rng.randint(1, 3)]:
        plans[gid] = []
        for n in range(rng.randint(1, 4)):
            items = [{"kind": rng.choice(kinds), "key": f"{gid}{n}{i}" + ("offer" if rng.random() < 0.3 else ""),
                      "price": rng.randint(10, 60), "date": "2027-06-01"} for i in range(rng.randint(1, 3))]
            for it in items:
                it["id"], it["attrs"] = it["key"], {"kind": it["kind"], "city": rng.choice(tags)}
            plans[gid] += with_codes(items, promos)
    return plans, promos


def make_timed(rng):
    """A random task where time is short: every code expires, flights use the codes that hotels earn (one
    hotel may earn several), some flights earn a code too, and offers are common."""
    promos = [{"code": c, "earned_by": {"kind": "hotel", **({"city": rng.choice("pq")} if rng.random() < 0.5 else {})},
               "applies_to": {"kind": "flight", **({"city": rng.choice("pq")} if rng.random() < 0.5 else {})},
               "discount": rng.choice([0.2, 0.4, 0.6]),
               "valid_minutes": rng.randint(1, 8)} for c in ["X", "Y", "Z"][:rng.randint(2, 3)]]
    if rng.random() < 0.4:
        promos[-1]["earned_by"] = {"kind": "flight", "city": rng.choice("pq")}
    plans = {}
    for gid in "ABC"[:rng.randint(1, 3)]:
        plans[gid] = []
        for n in range(rng.randint(1, 3)):
            items = []
            for i, kind in enumerate(["hotel", "flight", "flight", "flight"][:rng.randint(2, 3)]):
                key = f"{gid}{n}{i}" + ("offer" if rng.random() < 0.4 else "")
                items.append({"kind": kind, "key": key, "id": key, "price": rng.randint(10, 60), "date": "2027-06-01",
                              "attrs": {"kind": kind, "city": rng.choice("pq")}})
            plans[gid] += with_codes(items, promos)
    return plans, promos


def brute(plans, promos):
    """The lowest cost of any combination of plans whose bookings can all be made, with their codes, in some order."""
    valid = {p["code"]: p["valid_minutes"] for p in promos}
    best = None
    for combo in sorted(itertools.product(*plans.values()), key=lambda c: sum(x[0] for x in c)):
        items = [it for _, plan in combo for it in plan]
        jobs = [{"code": it["discount_code"], "offer": it["key"].endswith("offer"),
                 "earns": [p["code"] for p in promos if TaskSolver.matches(p["earned_by"], it["attrs"])]} for it in items]
        if code_schedule.schedule(jobs, valid) is not None:
            best = round(sum(x[0] for x in combo), 2)
            break       # sorted by cost: the first that works is the cheapest
    return best


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    wrong, endless, why, most, makers = [], [], Counter(), 0, (make, make_timed)
    for seed, maker in itertools.product(range(first, first + trials), makers):
        plans, promos = maker(random.Random(seed))
        seed = (maker.__name__, seed)
        want = brute(plans, promos)
        solver = ToySolver(plans, promos)
        try:
            ans = solver.solve()
        except RuntimeError:
            endless.append(seed)
            continue
        got, most = ans.get("cost"), max(most, solver.stats["branches"])
        for w in ans.get("couplings_resolved") or []:
            why[" ".join(w.split()[:1] + w.split()[2:5]) if w.startswith("code ") else w.split("]")[-1].strip()] += 1
        if (got is None) != (want is None) or (got is not None and abs(got - want) > 0.011):
            wrong.append((seed, got, want))
    print(f"{trials} tasks of each of {len(makers)} kinds: {len(wrong)} not the cheapest, {len(endless)} where the search "
          f"does not end; at most {most} branches")
    assert why["cannot all be used in time, whatever the order"] > trials / 20, "too few tasks test this branching"
    print("  branched on:", dict(why))
    for x in wrong[:5]:
        print("  seed, solver, brute force:", x)
    if endless:
        print("  does not end, seeds:", endless[:10])
    # the same search with its one-group solves made in 4 worker processes (task_solver --workers, 2026-12-03): the same
    # answers, on the first tasks of each kind (a process pool for each task is slow, so not on all of them)
    differ, n_par = [], int(sys.argv[3]) if len(sys.argv) > 3 else 25
    for seed, maker in itertools.product(range(first, first + n_par), makers):
        plans, promos = maker(random.Random(seed))
        one, par = ToySolver(plans, promos), ToySolver(plans, promos, workers=4)
        try:
            a, b = one.solve(), par.solve()
        except RuntimeError:
            continue
        finally:
            par.close()
        if a.get("cost") != b.get("cost") or a["stats"]["branches"] != b["stats"]["branches"]:
            differ.append(((maker.__name__, seed), a.get("cost"), b.get("cost")))
    print(f"with 4 worker processes, the first {n_par} tasks of each kind: {len(differ)} with another answer or search")
    # an answer while the search runs (solve(answer_after=...), user 2026-12-03): with a dive before every branching,
    # each answer found on the way can be booked in time, costs no less than the cheapest, and its lower bound is no
    # more than the cheapest; the last answer is the cheapest, proven
    bad_any, n_any, early = [], int(sys.argv[4]) if len(sys.argv) > 4 else 100, 0
    for seed, maker in itertools.product(range(first, first + n_any), makers):
        plans, promos = maker(random.Random(seed))
        want = brute(plans, promos)
        got = []
        try:
            ans = ToySolver(plans, promos).solve(answer_after=0, on_answer=got.append)
        except RuntimeError:
            continue
        early += bool(got)
        ok = (ans.get("cost") is None) == (want is None) and (want is None or (
            abs(ans["cost"] - want) < 0.011 and ans["proven"] is True
            and all(not a["proven"] and a["cost"] >= want - 0.011 and a["lower_bound"] <= want + 0.011
                    and (a["timed_calls"] is not None or not any(c["codes_used"] for c in a["groups"].values())) for a in got)))
        if not ok:
            bad_any.append(((maker.__name__, seed), want, ans.get("cost"), [(a["cost"], a["lower_bound"]) for a in got]))
    print(f"with an answer while the search runs, the first {n_any} tasks of each kind: {len(bad_any)} wrong "
          f"({early} found an answer before the end)")
    for x in bad_any[:5]:
        print("  seed, brute force, solver, answers on the way:", x)
    assert not wrong and not endless and not differ and not bad_any, (differ[:5], bad_any[:5])
    print("All checks passed.")
