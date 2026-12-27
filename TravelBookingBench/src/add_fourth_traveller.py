"""
add_fourth_traveller.py — every group of tasks 008-013 has 4 travellers (user, 2026-12-10: "all groups should have 4
participants. please fix all tasks"). The builder made a "plain" group (no take-back, no shared hotel or flight) of 3
travellers one time in five; this adds a fourth traveller to each such group of a task's new version, in place, and
keeps everything the task was designed around.

The fourth traveller:
- the frame: the first traveller's dates, the city, the pace, their own room (every group of 3 has a room each, so what
  each person pays does not change), and a budget $5 above the group's highest (the builder's rule: the first
  traveller's budget plus $5 per traveller);
- 4 preferences, all hard, each a copy of a preference of another traveller of the group that no working chain (W1,
  W2) gives up: preferences the group already keeps in every working plan first, then the dead end's. A copy of a
  preference every working plan keeps changes no plan: the chains still work, the dead end is still dead, and no new
  set of give-ups works. No seat wish (a second window or aisle seat on a flight could change the plans).

Then the group's plans in the hidden part (searchable, before and after the cancellations) are solved again for 4
people, the opening messages are written again (the same templates and seed: only "three" becomes "four" in the first
message), and the limits of the items the group's plans use are raised by the units the fourth traveller adds (not the
designed clashes and take-back items, which are set by design; check_light_task.py checks them). The reference is then
built again with light_reference.py, since every changed group now pays for 4.

  python src/add_fourth_traveller.py manual_tasks/task_009_new/task_009_new.json [...]
"""

import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import build_light_tasks as BL
import generate_tasks as GT
import light_forge as LF
import planner as P

DATE = "2026-12-10"


def units(it):
    if it["kind"] == "hotel":
        return len(it["rooms"])
    return len(it.get("people") or []) if it["kind"] in ("flight", "attraction") else it.get("count", 1)


def plans_of(hg):
    out = [hg.get("searchable")]
    for key in ("before_cancellations", "after_cancellations"):
        out += list((hg.get(key) or {}).values())
    if hg.get("reference_plan"):
        out.append(hg["reference_plan"])
    return [p for p in out if p]


def add(path):
    task = json.load(open(path, encoding="utf-8"))
    h = task["hidden"]
    seed_tid = task.get("seed_id") or task["task_id"]
    used_names = {u["name"] for g in task["groups"] for u in g["users"]}
    designed = {(c["kind"], c["key"]) for c in h.get("clash_candidates") or []} | {("hotel", t["R"]) for t in h.get("take_backs") or []}
    closes_all = [c for e in h.get("provider_events") or [] for c in e["closes"]]
    record = {}
    for g in task["groups"]:
        if len(g["users"]) != 3:
            continue
        gid = g["group_id"]
        hg = h["groups"][gid]
        rng = random.Random(f"fourth-{seed_tid}-{gid}")
        in_chains = set(hg["chains"]["W1"]) | set(hg["chains"]["W2"])
        dead_end = set(hg["chains"].get("DE") or [])
        name = rng.choice([n for n in BL.NAMES if n not in used_names])
        used_names.add(name)
        role = {"friends": "friend", "colleagues": "colleague"}[g["group_type"]]
        first = g["users"][0]
        frame = {c["field"]: c for c in first["constraints"] if c["field"] in LF.FRAME}
        budgets = [c["value"] for u in g["users"] for c in u["constraints"] if c["field"] == P.BUDGET]
        assert all(c["operator"] == "own room" for u in g["users"] for c in u["constraints"] if c["field"] == P.ROOM), gid

        # the preferences to copy: kept by every working plan, never a seat wish, one per (field, operator, value)
        cands, seen = [], set()
        for u in g["users"]:
            for c in u["constraints"]:
                if c["field"] in LF.FRAME or c["field"] == "seat" or c["id"] in in_chains:
                    continue
                sig = (c["field"], c["operator"], json.dumps(c.get("value")), c.get("leg"), c.get("city"))
                if sig in seen:
                    continue
                seen.add(sig)
                cands.append((c["id"] in dead_end, c))
        rng.shuffle(cands)
        cands.sort(key=lambda x: x[0])          # the hard ones every plan keeps first, then the dead end's
        picked, fields = [], set()
        for _, c in cands:                      # different fields first
            if c["field"] not in fields and len(picked) < 4:
                picked.append(c)
                fields.add(c["field"])
        for _, c in cands:
            if c not in picked and len(picked) < 4:
                picked.append(c)
        assert len(picked) == 4, (gid, len(picked))

        cons, k = [], 0

        def put(c, **over):
            nonlocal k
            k += 1
            x = {kk: v for kk, v in c.items() if kk not in ("in_return", "id", "tag")}
            x.update(kind="hard", id=f"{gid}-{name}-{k}", reveal="opening", **over)
            x["wording"] = BL.say(x)
            cons.append(x)
        for f in (P.DATES, P.CITIES, P.PACE):
            put(frame[f])
        put(frame[P.BUDGET], value=max(budgets) + 5)
        put(frame[P.ROOM], value=[])
        for c in picked:
            put(c)
        user = {"name": name, "role": role, "age": rng.randint(25, 60), "types": [rng.choice(BL.TYPES)], "chats": True,
                "constraints": cons}
        assert set(user) == set(first), (set(user) ^ set(first))
        old_msgs = g["opening_messages"]
        g["users"].append(user)
        g["request"] = GT.request_text(g)
        g["opening_messages"] = GT.opening_messages(g, seed_tid)
        for o, n in zip(old_msgs[1:], g["opening_messages"][1:]):
            assert o == n, (gid, o, n)          # the others' messages unchanged

        # the hidden plans again, for 4
        old_plans = plans_of(hg)
        world = h["blocked"]
        hg["searchable"] = BL.solve_job((g, [], [], [], []))
        hg["before_cancellations"] = {w: BL.solve_job((g, hg["chains"][w], world, [], [])) for w in ("W1", "W2")}
        if "after_cancellations" in hg:
            hg["after_cancellations"] = {w: (BL.solve_job((g, hg["chains"][w], world, [], closes_all))
                                             if any(BL.hit_by(it, closes_all) for it in hg["before_cancellations"][w]["plan"])
                                             else hg["before_cancellations"][w]) for w in ("W1", "W2")}
        new_plans = plans_of(hg)
        for p in new_plans:
            assert p and p.get("plan"), (gid, "no plan for 4")

        # limits: the units the fourth traveller adds on every item the group's plans use (not designed items)
        need_old, need_new = {}, {}
        for plans, need in ((old_plans, need_old), (new_plans, need_new)):
            for p in plans:
                for it in p["plan"]:
                    key = (it["kind"], it["key"])
                    need[key] = max(need.get(key, 0), units(it))
        raised = []
        for c in h["capacity"]:
            key = (c["kind"], c["key"])
            if key in designed or key not in need_new:
                continue
            more = need_new[key] - need_old.get(key, need_new[key] - 1)
            if more > 0:
                c["left"] += more
                raised.append(f"{c['kind']} {c['key']}{' ' + c['room_type'] if c.get('room_type') else ''} +{more}")
        # a designed hotel clash the group is in: its need and its loss for 4, and the design still holds (enough
        # rooms for either group and not both; one group loses at least $40 more than the other without it)
        clash_notes = []
        for cl in h.get("clash_candidates") or []:
            if gid not in cl["groups"] or cl["kind"] != "hotel":
                continue
            w = min(("W1", "W2"), key=lambda w_: hg["before_cancellations"][w_]["cost"])
            base = hg["before_cancellations"][w]
            without = BL.solve_job((g, hg["chains"][w], world, [], [{"kind": "hotel", "key": cl["key"], "dates": BL.DAYS}]))
            stay = next((it for it in base["plan"] if it["kind"] == "hotel" and it["key"] == cl["key"]), None)
            assert stay and without, (gid, cl["key"], "the clash hotel is not the group's best any more")
            old = (cl["needs"][gid], cl["loss"][gid])
            cl["needs"][gid] = len(stay["rooms"])
            cl["loss"][gid] = round(without["cost"] - base["cost"], 2)
            a, b = cl["groups"]
            cl["needs_it_more"] = a if cl["loss"][a] > cl["loss"][b] else b
            needs = list(cl["needs"].values())
            ok = max(needs) <= cl["left"] < sum(needs) and max(cl["loss"].values()) >= 50 and abs(cl["loss"][a] - cl["loss"][b]) >= 40
            assert ok, (gid, cl)
            clash_notes.append(f"clash {cl['key']} with {[x for x in cl['groups'] if x != gid][0]}: needs {old[0]} -> "
                               f"{cl['needs'][gid]} rooms, loss ${old[1]} -> ${cl['loss'][gid]}; {cl['left']} left (enough "
                               f"for either, not both); {cl['needs_it_more']} needs it more")
        record[gid] = {"clashes": clash_notes, "name": name, "copies": [c["id"] for c in picked], "budget": max(budgets) + 5,
                       "limits_raised": raised,
                       "designed_items_used": sorted(f"{a} {b}" for a, b in need_new if (a, b) in designed)}
        print(f"{task['task_id']} group {gid}: + {name} (copies {record[gid]['copies']}); "
              f"searchable ${hg['searchable']['cost']:,.2f}; W1 ${hg['before_cancellations']['W1']['cost']:,.2f}, "
              f"W2 ${hg['before_cancellations']['W2']['cost']:,.2f}; {len(raised)} limit(s) raised; designed items used: "
              f"{record[gid]['designed_items_used']}", flush=True)
    if record:
        h["fourth_traveller"] = {"date": DATE, "by": "src/add_fourth_traveller.py",
                                 "asked": "user, 2026-12-10: 'all groups should have 4 participants. please fix all tasks'",
                                 "groups": record}
        json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return record


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    os.chdir(ROOT)
    for path in sys.argv[1:]:
        r = add(path)
        print(f"{path}: {len(r)} group(s) changed")


if __name__ == "__main__":
    main()
