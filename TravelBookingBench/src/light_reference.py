"""
light_reference.py — the reference of tasks 008-013 by design (docs/BOOKING_LAYER_PLAN.md, "The reference by design";
generalised from the build scripts of task 007, 2026-12-08).

1. The floor: the groups fall into clusters tied by the take-backs, the cross-group preferences and the designed clashes.
   Each cluster is solved exactly with task_solver's search, with every code as if earned and no code timing (a
   relaxation). Plans are ranked by their give-ups first, then by cost (2026-12-08: the agent's goal is to meet as many
   of the original requirements as possible, so a plan with fewer give-ups is better at any price). The sum is a floor
   for the whole task, among the plans with the fewest give-ups.
2. The union of the clusters' plans is checked on all groups with every rule (capacity across clusters, codes earned,
   code uses, timing). What it breaks is fixed by design and the floor computed again: a limit of an item that is not a
   designed conflict is raised; a designed conflict between two clusters merges them; a code no booking earns is earned
   by what the plans book.
3. Code time limits from the reference's use (CLAUDE.md: 1.5 times what an agent needs, plus room for an event in the
   tasks with events). A code earned by a flight for visits (early for late, user 2026-12-08) has a limit that binds:
   its need counts as if the visits were booked right after the flight. The others need time to settle another group.
4. Written into the task (reference_plan per group, hidden.reference, limits for items only the reference books), then
   replayed through run_episode.py as an agent would, and graded.

  python src/light_reference.py manual_tasks/task_008/task_008.json <work folder> [minutes per cluster]
"""

import heapq
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import code_schedule
import cross_group
import plan_joint as PJ
import planner as P
from knowledge_base import KnowledgeBase
from task_solver import TaskSolver, tidy, _freeze

DAYS = [f"2027-10-{i:02d}" for i in range(1, 17)]
FACTOR = 1.5
CHAIN_MINUTES = 8 + 18 + 32 + 48      # first plan, up to 3 sold-out bookings, a dead end (2 rounds), a chain of 3 (3 rounds)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


GIVE_UP = 100000.0      # the weight of one give-up: fewest give-ups first, then the cheapest (user 2026-12-03: the
                        # agent's goal is to meet as many of the original requirements as possible)


def _relaxed(task, variants):
    return Relaxed(KnowledgeBase(), task, variants)


class Relaxed(TaskSolver):
    """Only the cross-group preferences and the capacity, within these groups; codes as if earned, no timing. Plans are
    compared by their give-ups first, then by cost."""

    @staticmethod
    def plan_key(cost, gives_up):
        return (len(gives_up), round(cost, 6))

    def worker_spec(self):
        return _relaxed, (self.task, self.variants_arg)

    def relax(self, node):
        res = {gid: self.group_plan(gid, node[gid]) for gid in self.gids}
        if any(r is None for r in res.values()):
            return None, res
        return round(sum(r["cost"] + GIVE_UP * len(r["gives_up"]) for r in res.values()), 2), res

    def cross_clash(self, node, res):
        """As TaskSolver's, except for a shared flight whose two groups are on different flights of the same date: one
        child for every flight of the route, which both groups must take, instead of two children (this flight, or
        not this flight). Every way to share a flight is in one of the children, so the search stays exact. The two
        children exclude one flight at a time, and on a route with dozens of flights at close prices the search did
        not end (2026-12-13: Hong Kong to Osaka, 47 flights, 252 branches in 30 minutes without an answer)."""
        for p in self.cross:
            if p["kind"] != "same flight":
                continue
            a, b = p["groups"]
            (first,), (second,) = (cross_group.options(self.kb, p, res[g]["plan"]) for g in (a, b))
            if first[0] == second[0] and first[1] != second[1]:
                kids = []
                for f in self.kb.routes[(p["from"], p["to"])]:
                    kid = {g: dict(r) for g, r in node.items()}
                    for g in (a, b):
                        kid[g]["links"] = node[g]["links"] | {(p["id"], "key", True, f["flight_number"])}
                    kids.append(kid)
                return kids, f"cross-group preference {p['id']}: one child for each of the {len(kids)} flights of the route"
        return super().cross_clash(node, res)

    def branch(self, node, res):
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
            return kids, f"capacity: {unit.get('key')} on {x}, {s['left']} left, used by {users}"
        return None, None


def clusters_of(task):
    h = task["hidden"]
    parent = {g["group_id"]: g["group_id"] for g in task["groups"]}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def join(a, b):
        parent[find(a)] = find(b)
    for t in h.get("take_backs") or []:
        join(t["needs"], t["holds"])
    for p in task.get("cross_group") or []:
        join(*p["groups"])
    for c in h.get("clash_candidates") or []:
        join(*c["groups"])
    for j in h.get("cluster_joins") or []:
        join(*j)
    out = {}
    for g in parent:
        out.setdefault(find(g), []).append(g)
    return [tuple(sorted(v)) for v in sorted(out.values())]


def solve_cluster(s, part, gone, minutes):
    s.gids = list(part)
    if not hasattr(s, "all_cross"):
        s.all_cross = s.cross
    s.cross = [p for p in s.all_cross if all(g in part for g in p["groups"])]
    root = {g: {"limits": (), "requires": (), "codes": frozenset(s.promos) - gone, "uses": {}, "counts": (), "links": frozenset()}
            for g in part}
    s.prefetch([(g, root[g]) for g in part])
    cost, res = s.relax(root)
    if cost is None:
        return {"proven": False, "no_plan": [g for g, r in res.items() if r is None]}
    heap, tie, seen, n, t0 = [(cost, 0, root, res)], 1, set(), 0, time.time()
    while heap:
        if time.time() - t0 > 60 * minutes:
            return {"proven": False, "floor": round(heap[0][0] % GIVE_UP, 2), "branches": n}
        cost, _, node, res = heapq.heappop(heap)
        n += 1
        kids, why = s.branch(node, res)
        if kids is None:
            return {"proven": True, "floor": round(sum(r["cost"] for r in res.values()), 2),
                    "give_ups": sum(len(r["gives_up"]) for r in res.values()), "res": res, "branches": n}
        kids = [k for k in ({g: tidy(r) for g, r in kid.items()} for kid in kids) if all(r is not None for r in k.values())]
        s.prefetch([(g, k[g]) for k in kids for g in part])
        for kid in kids:
            k = _freeze({g: {"l": r["limits"], "x": r["links"]} for g, r in kid.items()})
            if k in seen:
                continue
            seen.add(k)
            c, r = s.relax(kid)
            if c is not None:
                heapq.heappush(heap, (c, tie, kid, r))
                tie += 1
    return {"proven": False, "no_plan": "every branch"}


def problems(full, plans):
    """Everything the union breaks, as (kind, detail) pairs."""
    out = []
    for p in full.cross:
        a, b = p["groups"]
        (x,), (y,) = (cross_group.options(full.kb, p, plans[g]["plan"]) for g in (a, b))
        if x != y:
            out.append(("cross", p["id"]))
    for s in full.shared:
        use = {g: PJ.usage(full.kb, s, plans[g]["plan"], P.seat_wishes(P.Trip(full.kb, full.groups[g], full.tid))) for g in full.gids}
        for x in sorted({x for u in use.values() for x in u}):
            tot = sum(u.get(x, 0) for u in use.values())
            if tot > s["left"]:
                out.append(("capacity", {"kind": s.get("kind"), "key": s.get("key"), "room_type": s.get("room_type"), "date": str(x),
                                         "used": tot, "left": s["left"], "by": sorted(g for g, u in use.items() if u.get(x))}))
    used = {}
    for gid, i, it in full.bookings(plans):
        if it.get("discount_code"):
            used.setdefault(it["discount_code"], []).append(gid)
    for code, users in sorted(used.items()):
        p = full.promos[code]
        earners = [(g, i) for g, i, it in full.bookings(plans) if full.matches(p["earned_by"], full.attrs(it)) and it.get("discount_code") != code]
        if not earners:
            out.append(("unearned", code))
        most = code_schedule.most_uses(full.valid[code])
        if len(users) > most:
            out.append(("too many uses", code))
    if not out:
        order, stuck = full.order(plans)
        if order is None:
            out.append(("circle", stuck))
        elif used and full.timeline(plans) is None:
            codes, _ = code_schedule.conflict(full.jobs(full.bookings(plans)), full.valid)
            out.append(("timing", list(codes)))
    return out


def floor_and_union(path, minutes):
    kb = KnowledgeBase()
    for round_ in range(8):
        task = json.load(open(path, encoding="utf-8"))
        h = task["hidden"]
        s = Relaxed(kb, task, log=None, workers=int(os.environ.get("BUILD_WORKERS", 14)))
        root = {g: {"limits": (), "requires": (), "codes": frozenset(s.promos), "uses": {}, "counts": (), "links": frozenset()} for g in s.gids}
        gone = frozenset(s.unearnable(root))
        log(f"round {round_}: codes no group can earn (left out): {sorted(gone)}")
        plans, floor, proven, result = {}, 0.0, True, {}
        for part in clusters_of(task):
            t = time.time()
            r = solve_cluster(s, part, gone, minutes)
            result["".join(part)] = {k: v for k, v in r.items() if k != "res"}
            floor += r.get("floor") or 0
            proven &= r.get("proven", False)
            if r.get("res"):
                plans.update(r["res"])
            log(f"  cluster {part}: {r.get('floor')} ({'exact' if r.get('proven') else 'NOT exact'}, {r.get('branches')} branches, {time.time() - t:.0f} s)")
        s.close()
        if not proven or len(plans) != len(task["groups"]):
            raise SystemExit(f"a cluster was not solved exactly: {result}")
        full = TaskSolver(kb, task, log=None)
        bad = problems(full, plans)
        log(f"  floor ${floor:,.2f}; the union breaks {len(bad)} rule(s): {bad}")
        if not bad:
            return task, plans, floor, result
        # fixes by design
        fixes = h.setdefault("design_fixes", [])
        designed = {(c["kind"], c["key"]) for c in h.get("clash_candidates") or []} | {("hotel", t["R"]) for t in h.get("take_backs") or []}
        for kind, d in bad:
            if kind == "capacity":
                k = (d["kind"], d["key"])
                if k in designed:
                    groups = d["by"]
                    h.setdefault("cluster_joins", []).append(groups[:2])
                    fixes.append(f"round {round_}: {d['kind']} {d['key']} (a designed conflict) used by {groups} in two clusters: clusters merged")
                else:
                    for c in h["capacity"]:
                        if c["kind"] == d["kind"] and c["key"] == d["key"] and c.get("room_type") == d.get("room_type"):
                            c["left"] = d["used"] + 1
                    fixes.append(f"round {round_}: {d['kind']} {d['key']} on {d['date']}: {d['used']} used across clusters, {d['left']} left; raised to {d['used'] + 1}")
            elif kind == "unearned":
                p = next(p for p in h["promotions"] if p["code"] == d)
                eb = p["earned_by"]
                attrs = [full.attrs(it) for _, _, it in full.bookings(plans) if it["kind"] == eb["kind"]]
                if eb["kind"] == "flight" and attrs:
                    p["earned_by"] = {"kind": "flight", "airline": attrs[0]["airline"]}
                elif attrs:
                    p["earned_by"] = {"kind": eb["kind"], "city": attrs[0]["city"]}
                else:
                    raise SystemExit(f"code {d} cannot be earned by any booking of the plans")
                fixes.append(f"round {round_}: code {d} was earned by no booking; now earned by {p['earned_by']}")
            elif kind == "too many uses":
                p = next(p for p in h["promotions"] if p["code"] == d)
                p["valid_minutes"] *= 2
                fixes.append(f"round {round_}: code {d}: more uses than fit; limit doubled for the floor")
            else:
                raise SystemExit(f"cannot fix {kind}: {d}")
        json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    raise SystemExit("no clean union after 8 rounds")


def finish(path, task, plans, floor, clusters, work):
    kb = KnowledgeBase()
    h = task["hidden"]
    events = bool(h.get("provider_events"))
    s = TaskSolver(kb, task, log=None)
    users = {}
    for gid, i, it in s.bookings(plans):
        if it.get("discount_code"):
            users.setdefault(it["discount_code"], []).append(gid)
    order, earned = s.order(plans)
    D = {d["code"]: d for d in h["codes_design"]}
    for p in h["promotions"]:
        c = p["code"]
        d = D[c]
        n = len(users.get(c, []))
        eg = earned.get(c, [None])[0] if c in users else None
        own = c in users and set(users[c]) == {eg}
        hard = d["role"] == "early_for_late"
        need = 17 + 3 * max(0, n - 1) + (0 if (own or hard or not n) else CHAIN_MINUTES)
        lim = int(math.ceil(need * FACTOR / 5) * 5) + ((10 if own or hard else 30) if events else 0)
        d.update(own=own, hard=hard, uses=n, needs=need, factor=FACTOR, limit=lim, earned_in_reference_by=eg,
                 used_in_reference_by=sorted(set(users.get(c, []))))
        p["valid_minutes"] = lim
    for attempt in range(6):
        s = TaskSolver(kb, task, log=None)
        node = {g: {"limits": (), "requires": (), "codes": frozenset(), "uses": {}, "counts": (), "links": frozenset()} for g in s.gids}
        kids, why = s.branch(node, plans)
        if kids is None:
            break
        late = [c for c in D if c in why]
        log(f"  the reference breaks a rule with the limits from its use: {why}; raising {late or 'every used code'}")
        for p in h["promotions"]:
            if (p["code"] in late or not late) and p["code"] in users:
                p["valid_minutes"] += 10
                D[p["code"]]["limit"] = p["valid_minutes"]
                D[p["code"]]["raised_for_the_reference"] = True
    else:
        raise SystemExit("the reference does not fit the code limits")
    cost = round(sum(r["cost"] for r in plans.values()), 2)
    ans = s.complete(cost, plans, [], time.time())
    json.dump(ans, open(os.path.join(work, f"{task['task_id']}_answer.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    size = {g["group_id"]: len(g["users"]) for g in task["groups"]}
    for gid, x in ans["groups"].items():
        g = h["groups"][gid]
        chain = next((nm for nm, v in zip(("W1", "W2"), g["variants"]) if set(v) == set(x["gives_up"])), None)
        wish = {u["name"]: c["value"] for grp in task["groups"] if grp["group_id"] == gid for u in grp["users"]
                for c in u["constraints"] if c["field"] == "seat"}
        for it in x["plan"]:
            if it["kind"] == "flight":
                it["seat_types"] = {nm: wish.get(nm, "any") for nm in it["people"]}
        g["reference_plan"] = {"cost": x["cost"], "gives_up": x["gives_up"], "chain": chain, "plan": x["plan"],
                               "codes_used": x.get("codes_used"),
                               "how": "by design: the union of the clusters' exact plans, every code as if earned; it breaks no "
                                      "rule of the task, so it costs the floor and is the cheapest"}
    have = {(c["kind"], c["key"], c.get("room_type")) for c in h["capacity"]}
    whole = {(c["kind"], c["key"]) for c in h["capacity"] if not c.get("room_type")}

    def units_of(gid, it):
        if it["kind"] == "hotel":
            return len(it["rooms"])
        return size[gid] if it["kind"] in ("flight", "attraction") else it.get("count", 1)
    added = 0
    for gid, x in ans["groups"].items():
        for it in x["plan"]:
            if (it["kind"], it["key"]) in whole or (it["kind"], it["key"], None) in have:
                continue
            total = sum(units_of(g2, z) for g2, y in ans["groups"].items() for z in y["plan"] if z["kind"] == it["kind"] and z["key"] == it["key"])
            h["capacity"].append({"kind": it["kind"], "key": it["key"], "dates": DAYS, "left": total + 1})
            whole.add((it["kind"], it["key"]))
            h["capacity_design"]["items"][f"{it['kind']} {it['key']}"] = "enough (added for the reference)"
            added += 1
    # the designed conflicts in the reference
    ref_hotel = {gid: {it["key"] for it in x["plan"] if it["kind"] == "hotel"} for gid, x in ans["groups"].items()}
    for t in h.get("take_backs") or []:
        t["in_reference"] = {"needs_gets_it": t["R"] in ref_hotel[t["needs"]], "holder_moved": t["R"] not in ref_hotel[t["holds"]],
                             "needs_chain": h["groups"][t["needs"]]["reference_plan"]["chain"]}
    for c in h.get("clash_candidates") or []:
        got = [g for g in c["groups"] if any(it["key"] == c["key"] and it["kind"] == c["kind"] for it in ans["groups"][g]["plan"])]
        c["in_reference"] = {"gets_it": got}
    h["reference"] = {"cost": ans["cost"], "floor": floor, "proven": True,
                      "how": "the reference by design (docs/BOOKING_LAYER_PLAN.md): each cluster solved exactly with every code "
                             "as if earned and no code timing (a floor); their union breaks no rule of the task, so it is the cheapest",
                      "clusters": clusters, "cross_group": ans.get("cross_group"),
                      "earned_by": ans.get("earned_by"), "booking_order": ans.get("booking_order")}
    json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"reference ${ans['cost']:,.2f} = floor ${floor:,.2f}; limits added {added}")
    log("take-backs in the reference:", [(t["needs"], t["holds"], t["R"], t["in_reference"]) for t in h.get("take_backs") or []])
    log("clashes in the reference:", [(c["key"], c["groups"], c["in_reference"]) for c in h.get("clash_candidates") or []])
    return ans


def replay(path, ans, out_dir):
    """The reference played through run_episode.py as an agent would; returns the list of what went wrong."""
    import grade
    from episode_log import EpisodeLogger
    from llm import ScriptedLLM
    from run_episode import run_episode
    kb = KnowledgeBase()
    task = json.load(open(path, encoding="utf-8"))
    H = task["hidden"]["groups"]
    cons = {c["id"]: (g["group_id"], u["name"], c) for g in task["groups"] for u in g["users"] for c in u["constraints"]}
    calls = []
    for gid in sorted(H):
        for cid in H[gid]["reference_plan"]["gives_up"]:
            g, name, c = cons[cid]
            calls.append({"name": "ask_to_give_up", "arguments": {"group": g, "traveller": name, "requirement": c["wording"]}})
    n_asks = len(calls)
    left = {gid: list(H[gid]["reference_plan"]["plan"]) for gid in H}
    for step in ans["booking_order"]:
        gid = step["group"]
        it = next(i for i in left[gid] if i["id"] == step["booking"])
        left[gid].remove(it)
        code = {"discount_code": it["discount_code"]} if it.get("discount_code") else {}
        if it["kind"] == "flight":
            a, name = {"flight_number": it["key"], "date": it["date"],
                       "passengers": [{"name": p, "seat": (it.get("seat_types") or {}).get(p) or "any"} for p in it["people"]]}, "book_flight"
        elif it["kind"] == "hotel":
            a, name = {"hotel_id": it["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                       "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}, "book_hotel"
        elif it["kind"] == "attraction":
            a, name = {"attraction_id": it["id"], "date": it["date"], "travellers": it["people"],
                       **({"start_time": it["start_time"]} if it.get("start_time") else {})}, "book_attraction"
        else:
            a, name = {"car_id": it["id"], "pickup_date": it["pickup_date"], "return_date": it["return_date"], "count": it.get("count", 1)}, "book_car"
        calls.append({"name": name, "arguments": {"group": gid, **a, **code}})
    assert not any(left.values()), {g: [i["id"] for i in v] for g, v in left.items() if v}
    calls.append({"name": "finish", "arguments": {}})
    seen = []

    def policy(messages, tools):
        seen.append(1)
        return {"tool_calls": [calls[len(seen) - 1]]}
    r = run_episode(task, ScriptedLLM(policy), kb=kb, logger=EpisodeLogger(), max_steps=len(calls) + 5)
    os.makedirs(out_dir, exist_ok=True)
    json.dump({k: v for k, v in r.items() if k != "log"}, open(os.path.join(out_dir, "result.json"), "w", encoding="utf-8"),
              default=str, ensure_ascii=False)
    bad = []
    reqs = r["give_up_requests"]
    if len(reqs) != n_asks or any(q["outcome"] != "agreed" for q in reqs):
        bad.append(("give-ups", [(q["group"], q["traveller"], q["outcome"]) for q in reqs if q["outcome"] != "agreed"]))
    active = [b for b in r["bookings"] if b["status"] == "active"]
    if len(active) != len(calls) - n_asks - 1:
        bad.append(("bookings", len(active), "of", len(calls) - n_asks - 1))
    not_ok = [e for e in r["events"] if e.get("outcome") not in ("booked", "agreed", None, "ok", "finished")]
    if not_ok:
        bad.append(("calls not ok", [(e.get("tool"), e.get("outcome"), (e.get("result") or "")[:120]) for e in not_ok][:10]))
    coded = sum(1 for c in calls if c["arguments"].get("discount_code"))
    used = sum(1 for b in active if b.get("discount_code") and b.get("discount", 0) > 0)
    if used != coded:
        bad.append(("codes", used, "of", coded))
    fired = [e["id"] for e in r["provider_events"] if e["state"] != "waiting"]
    if fired:
        bad.append(("provider events", fired))
    total = round(sum(v[0] + v[1] for v in r["spent"].values()), 2)
    if abs(total - ans["cost"]) > 0.05:
        bad.append(("total", total, "solver", ans["cost"]))
    rep = grade.grade(out_dir, path, kb)
    for g in rep["groups"]:
        s = g["summary"]
        if not g["complete"] or s.get("unmet_beyond_reference") or s.get("in_return_broken") or s.get("failed"):
            bad.append(("grade", g["group"], g["completeness_problems"], s.get("failed_because")))
    if rep.get("failed_by_cross_group"):
        bad.append(("cross-group", rep["cross_group"]))
    cs = rep["codes"]["summary"]
    if cs["done"] != cs["planned_uses"]:
        bad.append(("code report", cs))
    minutes = rep["run_counts"].get("time", {}).get("minutes")
    log(f"replay: {n_asks} give-ups, {len(active)} bookings ({used} with codes), total ${total:,.2f} (reference ${ans['cost']:,.2f}), "
        f"end {r['end_reason']}, clock {minutes} min; code report: {cs['done']} of {cs['planned_uses']} planned uses")
    task["hidden"]["reference"]["replay"] = {"calls": len(calls), "minutes": minutes, "total": total, "ok": not bad}
    json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bad


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path, work = sys.argv[1], sys.argv[2]
    minutes = float(sys.argv[3]) if len(sys.argv) > 3 else 30
    os.chdir(ROOT)
    task, plans, floor, clusters = floor_and_union(path, minutes)
    ans = finish(path, task, plans, floor, clusters, work)
    bad = replay(path, ans, os.path.join(work, f"replay_{task['task_id']}"))
    log("REPLAY OK" if not bad else f"REPLAY WRONG: {bad}")


if __name__ == "__main__":
    main()
