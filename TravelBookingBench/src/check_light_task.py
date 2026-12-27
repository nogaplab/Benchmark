"""
check_light_task.py — the checks of a task built by build_light_tasks.py (tasks 008-013, user 2026-12-08). Each check
proves what the task's write-up claims:

 1. the task loads; 15 groups; trips of 4-5 days; every traveller has 4-5 preferences beyond the frame;
 2. every group, in the world before any event, with its budgets: no plan without give-ups, the dead end has no plan,
    the fewest give-ups that work is 3, the working sets of the least size are the designed chains, and every working
    set holds one (the full check of every set of give-ups);
 3. every take-back: X has a plan under W1 with R; without R, 'longer' needs more give-ups and costs more, 'dearer' keeps
    3 give-ups and costs at least the margin more; Y's alternative is at most $60 dearer; R has room for one of them;
    the reference gives R to X and moves Y;
 4. every clash: the limit is enough for either group and not for both;
 5. every provider event: each group it hits still has a plan under each chain afterwards, and each knock-on is real
    (no plan that meets every requirement keeps it once the event's items are closed);
 6. codes: none discounts the kind of booking that earns it; every code the reference uses has a limit from that use;
 7. the reference: each group's plan is complete, meets every requirement it does not give up, the conditions of its
    give-ups, and costs what is written; the replay through run_episode.py went through.

  python src/check_light_task.py manual_tasks/task_008/task_008.json [--quick]   (--quick: no full check 2)
"""

import concurrent.futures as cf
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import booking_env
import light_forge as LF
import planner as P
from build_light_tasks import DAYS, hit_by, keep, kb, prove, solve_job

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f": {detail}" if detail and not ok else ""), flush=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1]
    quick = "--quick" in sys.argv
    task = json.load(open(path, encoding="utf-8"))
    h = task["hidden"]
    K = kb().for_task(task)
    booking_env.BookingEnv(task, K)
    check("1. the task loads", True)
    groups = {g["group_id"]: g for g in task["groups"]}
    check("1. 15 groups", len(groups) == 15, len(groups))
    check("1. trips of 4-5 days", all(g["trip_length"] in (4, 5) for g in groups.values()))
    counts = {f"{g}/{u['name']}": sum(c["field"] not in LF.FRAME for c in u["constraints"]) for g, x in groups.items() for u in x["users"]}
    check("1. every traveller has 4-5 preferences", all(4 <= v <= 5 for v in counts.values()),
          {k: v for k, v in counts.items() if not 4 <= v <= 5})
    kn = h.get("knobs")
    if kn:      # 0. the five knobs (user, 2026-12-12): what is on is there and is part of the reference; what is off is absent
        ev, tb, cl = h.get("provider_events") or [], h.get("take_backs") or [], h.get("clash_candidates") or []
        late = [d for d in h["codes_design"] if d["role"] == "late_for_early"]
        cg = task.get("cross_group") or []
        check("0. every group has 4 travellers", all(len(g["users"]) == 4 for g in groups.values()))
        check(f"0. provider cancellations {'on: at least 3 events' if kn['cancellations'] else 'off: none'} ({len(ev)})",
              len(ev) >= 3 if kn["cancellations"] else not ev)
        check(f"0. take-back chains {'on: one per city' if kn['take_back'] else 'off: none'} ({len(tb)})", len(tb) == 3 if kn["take_back"] else not tb)
        check(f"0. cancel and rebook with a code {'on: 3 codes earned late for early bookings, at least 2 used by the reference' if kn['rebook'] else 'off: no such code'} "
              f"({[(d['code'], d.get('uses')) for d in late]})",
              (len(late) == 3 and sum(bool(d.get("uses")) for d in late) >= 2) if kn["rebook"] else not late)
        check(f"0. a resource to share {'on: at least one clash' if kn['share'] else 'off: no clash'} ({len(cl)})", len(cl) >= 1 if kn["share"] else not cl)
        check(f"0. something together with another group {'on: a shared hotel and a shared flight' if kn['together'] else 'off: none'} ({len(cg)})",
              sorted(p["kind"] for p in cg) == ["same flight", "same hotel"] if kn["together"] else not cg)
        early = [d for d in h["codes_design"] if d["role"] == "early_for_late"]
        check(f"0. codes earned early for late bookings: 3, at least 2 used by the reference ({[(d['code'], d.get('uses')) for d in early]})",
              len(early) == 3 and sum(bool(d.get("uses")) for d in early) >= 2)
        check("0. two decoy codes, not used by the reference",
              [bool(d.get("uses")) for d in h["codes_design"] if d["role"] == "decoy"] == [False, False])
    world = h["blocked"]
    closes = [c for e in h.get("provider_events") or [] for c in e["closes"]]
    ex = cf.ProcessPoolExecutor(int(os.environ.get("BUILD_WORKERS", 14)))
    # 2
    if not quick:
        jobs = {g: ex.submit(prove, groups[g], h["groups"][g]["chains"], world,
                             {w: len(h["groups"][g]["chains"][w]) for w in ("W1", "W2")}) for g in groups}
        for g, fu in jobs.items():
            pr = fu.result()
            check(f"2. group {g}: the chains are the only ways ({len(pr['sets'])} working sets, {pr['solves']} solves)", pr["ok"], pr["why_not"])
    # 3
    for t in h.get("take_backs") or []:
        X, Y, R = t["needs"], t["holds"], t["R"]
        noR = world + [{"kind": "hotel", "key": R, "dates": DAYS}]
        with_r = solve_job((groups[X], h["groups"][X]["chains"]["W1"], world, [], []))
        check(f"3. take-back {X}<-{Y}: {X} has a plan under W1 at {R}", with_r and any(it["key"] == R for it in with_r["plan"] if it["kind"] == "hotel"))
        p2 = LF.Prover(K, groups[X], noR)
        sets = p2.all_sets()
        least = min(len(k) for k in sets)
        best = min(v for k, v in sets.items() if len(k) == least)       # the cheapest way with the fewest give-ups
        if t["variant"] == "longer":
            check(f"3. take-back {X}<-{Y} (longer): without {R}, {least} give-ups at least and ${best:,.2f} with them (with it ${with_r['cost']:,.2f}, 3 give-ups)",
                  least >= 4 and best >= with_r["cost"] + 100 - 0.01)
        else:
            margin = max(150.0, 0.08 * with_r["cost"])
            check(f"3. take-back {X}<-{Y} (dearer): without {R}, still 3 give-ups but ${best - with_r['cost']:,.2f} dearer (margin ${margin:,.2f})",
                  least == 3 and best >= with_r["cost"] + margin - 0.01)
        ys = [solve_job((groups[Y], h["groups"][Y]["chains"][w], world, [], [])) for w in ("W1", "W2")]
        yn = [solve_job((groups[Y], h["groups"][Y]["chains"][w], noR, [], [])) for w in ("W1", "W2")]
        yb, ya = min(r["cost"] for r in ys if r), min(r["cost"] for r in yn if r)
        check(f"3. take-back {X}<-{Y}: {Y}'s way without {R} costs ${ya - yb:,.2f} more (at most $60)", ya - yb <= 60.01)
        cap = next(c for c in h["capacity"] if c["kind"] == "hotel" and c["key"] == R and not c.get("room_type"))
        rooms = t["rooms"]
        check(f"3. take-back {X}<-{Y}: {R} has room for one of them ({cap['left']} rooms; {rooms})",
              cap["left"] >= max(rooms.values()) and cap["left"] < sum(rooms.values()))
        ir = t.get("in_reference") or {}
        check(f"3. take-back {X}<-{Y}: the reference gives {R} to {X} and moves {Y}", ir.get("needs_gets_it") and ir.get("holder_moved"), ir)
    # 4
    for c in h.get("clash_candidates") or []:
        need = c["needs"]
        check(f"4. clash {c['key']} ({c['groups']}): enough for either, not both", c["left"] >= max(need.values()) and c["left"] < sum(need.values()))
        got = (c.get("in_reference") or {}).get("gets_it")
        check(f"4. clash {c['key']} ({c['groups']}): it binds in the reference (one of them gets it: {got})", got and len(got) == 1)
        check(f"4. clash {c['key']} ({c['groups']}): the reference gives it to the group that needs it more ({c['needs_it_more']})",
              got == [c["needs_it_more"]])
    # 5
    for e in h.get("provider_events") or []:
        for g in e["groups_hit"]:
            for w in ("W1", "W2"):
                r = solve_job((groups[g], h["groups"][g]["chains"][w], world, [], e["closes"]))
                check(f"5. event {e['id']}: {g} has a plan under {w} afterwards", r is not None)
        for k in e["knock_ons"]:
            row = {"kind": k["kind"], "key": k["key"]}
            plan = h["groups"][k["group"]]["before_cancellations"][k["chain"]]["plan"]
            it = next(i for i in plan if i["kind"] == k["kind"] and i["key"] == k["key"])
            r = solve_job((groups[k["group"]], h["groups"][k["group"]]["chains"][k["chain"]], world, [keep(it)], e["closes"]))
            check(f"5. event {e['id']}: knock-on {k['group']}/{k['chain']} {k['kind']} {k['key']} no longer fits", r is None)
    # 6
    for p in h["promotions"]:
        check(f"6. code {p['code']}: not for the kind that earns it", p["earned_by"]["kind"] != p["applies_to"]["kind"])
    D = {d["code"]: d for d in h["codes_design"]}
    for p in h["promotions"]:
        d = D[p["code"]]
        if d.get("uses"):
            check(f"6. code {p['code']}: limit {p['valid_minutes']} min from its use ({d['uses']} uses, need {d['needs']})",
                  p["valid_minutes"] >= d["limit"])
    # 7
    total = 0.0
    for g, x in groups.items():
        rp = h["groups"][g].get("reference_plan")
        if not rp:
            check(f"7. group {g}: a reference plan", False)
            continue
        after = P.after_giving_up(K, x, task.get("seed_id") or task["task_id"], rp["gives_up"]).group     # with what was asked in return
        ev = P.evaluate(P.Trip(K, after, task.get("seed_id") or task["task_id"]), rp["plan"])
        broken = [cid for cid, ok in ev["results"].items() if not ok]
        check(f"7. group {g}: the reference is complete and breaks only what it gives up ({rp['chain']})",
              ev["complete"] and not broken and not ev["travel_problems"], (ev["problems"], broken, ev["travel_problems"]))
        total += rp["cost"]
    check(f"7. the reference costs ${h['reference']['cost']:,.2f}", abs(total - h["reference"]["cost"]) < 0.05, round(total, 2))
    check("7. the replay through run_episode.py went through", (h["reference"].get("replay") or {}).get("ok"))
    ex.shutdown()
    bad = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(bad)} of {len(results)} checks passed" + (": FAILED " + ", ".join(r[0] for r in bad) if bad else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
