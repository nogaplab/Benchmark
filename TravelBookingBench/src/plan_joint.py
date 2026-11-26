"""
plan_joint.py — the joint planner (user, 2026-11-26: "create the solver so it also runs on all groups at
the same time ... a separate tool"): the cheapest plans for several groups together, when they share
what is left of some items. The tool `plan_trips_together` calls it; `plan_trip` still plans one group.

What is shared: the "at most n" limits the agent passes (what a failed booking said is left: seats, of a
seat type; rooms, of a room type, on each night; tickets, of a slot; cars, on each day). Without limits
the groups are independent and the answer is each group's own cheapest plan.

Method: exact branch and bound over how what is left is shared out, on top of the one-group solver
(plan_solver.py, which takes per-group limits):
1. Each group is planned alone, with the shared limits applied to it alone (no group may use more than
   is left in all).
2. If the plans together use more of something on a date than is left, the search branches on that unit
   and date: one branch for every way of sharing what is left among the groups that use it (2 rooms left
   for groups A and B: A 2 and B 0, A 1 and B 1, A 0 and B 2). In each branch each of those groups gets
   its share as its own limit, and is planned again.
3. A limit can only make a group's plan dearer, so the sum of the group costs in a branch is a lower bound
   for everything below it. Branches are taken cheapest first; the first one whose plans fit together
   is the cheapest joint plan (proven, as the one-group solver's answers are).
What each group includes (what it has booked) is never limited and does not count against what is left:
"left" means what can still be booked.
"""

import heapq
import itertools

import plan_solver as PS
import planner as P


def _days(spec, item):
    """The dates of this plan item that the spec's dates cover (each its own unit of what is left)."""
    if item["kind"] == "hotel":
        days = PS.days_between(P.d(item["check_in"]), P.d(item["check_out"]))
    elif item["kind"] == "car":
        days = PS.days_between(P.d(item["pickup_date"]), P.d(item["return_date"]))
    else:
        days = [P.d(item["date"])]
    want = PS.spec_days(spec)
    return [x for x in days if want is None or x in want]


def usage(kb, spec, plan, seats):
    """{date: how much of what the spec limits this plan uses}: seats, rooms, tickets or cars.
    seats: the group's seat wishes {traveller: type or "any"}."""
    out = {}
    for it in plan:
        if it["kind"] != spec["kind"]:
            continue
        row = kb.row(it["kind"], it["key"])
        if not PS.item_matches(spec, it["kind"], row):
            continue
        if it["kind"] == "flight":
            n = sum(1 for w in seats.values() if w == spec["seat_type"]) if spec.get("seat_type") else len(it["people"])
        elif it["kind"] == "hotel":
            n = sum(1 for r in it["rooms"] if not spec.get("room_type") or r["room_type"] == spec["room_type"])
        elif it["kind"] == "attraction":
            if spec.get("start_time") and it.get("start_time") != spec["start_time"]:
                continue
            n = len(it["people"])
        else:
            n = it["count"]
        for x in _days(spec, it):
            out[x] = out.get(x, 0) + n
    return out


def _splits(total, k):
    """Every way to give k groups whole shares that add up to total."""
    for cuts in itertools.combinations(range(total + k - 1), k - 1):
        b = (-1,) + cuts + (total + k - 1,)
        yield [b[i + 1] - b[i] - 1 for i in range(k)]


def solve_joint(kb, groups, limits=(), price_factor=None):
    """groups: [{"group": solver group, "include": [...], "exclude": [...]}]; limits: shared "at most n"
    specs (plan_solver's limits). Returns {"plans": {group id: one-group result}, "cost", "shares_out":
    [what was shared out, per unit and date], "stats"}, or {"plans": None, "no_plan": [group ids that have no
    plan even alone], ...} / {"plans": None, "no_plan": [], ...} when the groups cannot all fit together."""
    gids = [g["group"]["group_id"] for g in groups]
    by_id = {g["group"]["group_id"]: g for g in groups}
    limits = [dict(s, left=int(s["left"])) for s in limits]
    cache, stats = {}, {"branches": 0, "solves": 0}

    def plan_of(gid, extra):
        k = (gid, extra)
        if k not in cache:
            g = by_id[gid]
            stats["solves"] += 1
            cache[k] = PS.solve(kb, g["group"], include=g.get("include", ()), exclude=g.get("exclude", ()),
                                price_factor=price_factor, limits=limits + [dict(s) for s in _thaw(extra)])
        return cache[k]

    seats = {gid: P.seat_wishes(P.Trip(kb, by_id[gid]["group"], "joint")) for gid in gids}

    def own_use(gid, plan):
        """What this group's plan uses of each limit, leaving out what it includes (already booked)."""
        g = by_id[gid]
        free = [it for it in plan if not any(PS.item_matches(s, it["kind"], kb.row(it["kind"], it["key"]))
                                             for s in g.get("include", ()) if s.get("kind") == it["kind"])]
        return [usage(kb, s, free, seats[gid]) for s in limits]

    def node(extras):
        res = {gid: plan_of(gid, extras[gid]) for gid in gids}
        if any(r is None for r in res.values()):
            return None, res
        return sum(r["cost"] for r in res.values()), res

    start = {gid: _freeze([]) for gid in gids}
    cost, res = node(start)
    if cost is None:
        return {"plans": None, "no_plan": [g for g, r in res.items() if r is None], "stats": stats}
    heap, tie = [(cost, 0, start, res, [])], 1
    while heap:
        cost, _, extras, res, shared = heapq.heappop(heap)
        stats["branches"] += 1
        clash = None
        for i, s in enumerate(limits):
            use = {gid: own_use(gid, res[gid]["plan"])[i] for gid in gids}
            for x in sorted({x for u in use.values() for x in u}):
                users = [gid for gid in gids if use[gid].get(x, 0) > 0]
                if sum(use[gid][x] for gid in users) > s["left"]:
                    clash = (i, x, users)
                    break
            if clash:
                break
        if clash is None:
            return {"plans": res, "cost": round(cost, 2), "shares_out": shared, "stats": stats}
        i, x, users = clash
        unit = {k: v for k, v in limits[i].items() if k not in ("dates", "date", "left")}
        for split in _splits(limits[i]["left"], len(users)):
            child = dict(extras)
            for gid, n in zip(users, split):
                child[gid] = _freeze(_thaw(extras[gid]) + [dict(unit, dates=[x], left=n)])
            c, r = node(child)
            if c is not None:
                note = {"unit": unit, "date": x.isoformat(), "left": limits[i]["left"], "shares": dict(zip(users, split))}
                heapq.heappush(heap, (c, tie, child, r, shared + [note]))
                tie += 1
    return {"plans": None, "no_plan": [], "stats": stats}


def _freeze(specs):
    return tuple(tuple(sorted((k, tuple(v) if isinstance(v, list) else v) for k, v in s.items())) for s in specs)


def _thaw(frozen):
    return [{k: (list(v) if isinstance(v, tuple) else v) for k, v in s} for s in frozen]
