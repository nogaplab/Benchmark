"""
light_task_md.py — the write-up of a task built by build_light_tasks.py (tasks 008-013), from the task file alone, in
numbered sections (`## N. Title`) so that task_viewer.py shows them.

  python src/light_task_md.py manual_tasks/task_008/task_008.json
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import light_forge as LF
import run_reports

ASKED = ("We have been asked by the user (2026-12-08): \"create some with the same requirements as before, but this time, we "
         "dont need to have as many constraints- 4-5 for each person is more than enough. and, each trip is 4-5 days. I want "
         "you to build a 15 group trip like that ...\"")


def usd(x):
    return "—" if x is None else f"${x:,.2f}"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1]
    task = json.load(open(path, encoding="utf-8"))
    h = task["hidden"]
    no = task["task_id"].replace("manual_task_", "")          # 008, or 008_new for a new version (2026-12-10)
    groups = {g["group_id"]: g for g in task["groups"]}
    cons = {c["id"]: (g["group_id"], u["name"], c) for g in task["groups"] for u in g["users"] for c in u["constraints"]}
    events = h.get("provider_events") or []
    ref = h.get("reference") or {}
    kn = h.get("knobs")
    KN = [("cancellations", "provider cancellations"), ("take_back", "take-back chains"),
          ("rebook", "cancelling a booking to book it again with a promo code"), ("share", "a resource two groups both want (a clash)"),
          ("together", "something done together with another group")]
    out = [f"# Hand-built task {no}: fifteen groups, lighter requirements, {'with' if events else 'no'} provider cancellations", "",
           f"Built on {h['built_by']['date']} by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "
           f"\"Tasks 008–013\"). This file is written from the task file by `src/light_task_md.py`.", "",
           f"- **Task file:** `task_{no}.json`.",
           f"- **Checks:** `python src/check_light_task.py manual_tasks/task_{no}/task_{no}.json` (`--quick` leaves out the "
           f"check of every set of give-ups).",] if not kn else [
           f"# Task {no}: fifteen groups of four, " + ", ".join(f"{'with' if kn[k] else 'no'} {t}" for k, t in KN[:1]), "",
           f"Built on {h['built_by']['date']} by `src/build_knob_tasks.py` (user, 2026-12-12; `docs/BOOKING_LAYER_PLAN.md`, "
           f"\"Train and test tasks: five knobs\"), in the way of tasks 008–013. This file is written from the task file by `src/light_task_md.py`.", "",
           "- **The five knobs:** " + "; ".join(f"{t}: **{'yes' if kn[k] else 'no'}**" for k, t in KN) + ".",
           f"- **Task file:** `{no}.json`.",
           f"- **Checks:** `python src/check_light_task.py <this folder>/{no}.json` (`--quick` leaves out the check of every set of give-ups).",]
    out += [
           f"- **Reference:** {usd(ref.get('cost'))}" + (f", proven the cheapest by design (floor {usd(ref.get('floor'))})" if ref.get("proven") else ", not built yet")
           + (f"; replayed through `run_episode.py`: {'went through' if ref['replay']['ok'] else '**did not go through**'}, "
              f"{ref['replay']['calls']} calls, {ref['replay']['minutes']} minutes on the clock" if ref.get("replay") else "") + ".",
           f"- **Provider cancellations:** {len(events) if events else 'none'}.", ""]
    rs = h.get("rescoped")
    if rs:
        two = rs.get("types_left_out")
        out[-1:-1] = [
            f"- **Codes rescoped** ({rs['date']}, `{rs['by']}`), from {rs['from']}: the same groups, chains, links, clashes and events"
            + ("" if two else " and reference") + "; the promo codes are for chains, airlines and attraction types instead of a whole "
            f"kind of booking in a city ({rs['asked']}). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).",
            (f"- **Attraction codes for 2 of the 4 types** ({rs['attraction_types_asked']}): left out, the type the first reference "
             f"used each code on least: " + "; ".join(f"{c} {t}" for c, t in two.items()) + ". The reference was built again "
             "with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.")
            if two else "- **Attraction codes:** each covers the types the first reference used it on (3 of the 4 types: easier "
                        "to use than 2; user, 2026-12-10).",
            *([f"- **A fourth traveller** ({h['fourth_traveller']['asked']}; `{h['fourth_traveller']['by']}`): "
               + "; ".join(f"group {g}: {v['name']}, the frame (own room, budget ${v['budget']}) and hard copies of "
                           f"{', '.join(v['copies'])}, which every working plan keeps"
                           + (f"; {'; '.join(v['clashes'])}" if v.get("clashes") else "")
                           for g, v in h["fourth_traveller"]["groups"].items())
               + ". The group's plans were solved again for 4, the limits of its items raised by what the fourth "
                 "traveller adds, and the reference built again."] if h.get("fourth_traveller") else []),
            "- **Renamed codes:** " + (", ".join(f"{a} → {b}" for a, b in rs["renamed"].items() if a != b) or "none") + ".",
            "- **Data changed for this task only** (`data_changes`; the shared data stays as it is): "
            + ("; ".join(c["why"] for c in task.get("data_changes") or []) or "none") + "."]

    # 1
    out += ["## 1. Decisions", "",
            "Everything decided for tasks 008–013 is in `docs/BOOKING_LAYER_PLAN.md`, \"Tasks 008–013\". In short:",
            f"- 15 groups, 5 in each of {', '.join(sorted({c for g in task['groups'] for c in g['cities']}))}, one city per trip, 4 or 5 days in October 2027, with a day to spare (a trip can move by a day).",
            "- Every traveller states the frame (dates, the city, a budget, the room, the pace) and 4–5 preferences.",
            "- Every group's hotels (or cars) that meet all its requirements are sold out. Three travellers each hold one requirement on them. "
            "Giving up the first or the second starts a working chain of 3 give-ups (W1, W2); the third starts a dead end refused after 2.",
            "- In each city one group (X) has a **take-back chain**: after W1, X needs a hotel R it did not want at first, and R is the cheapest "
            "hotel of another group (Y), with room for one of the two. Y has an easy alternative; X has none."
            + ("" if not kn or kn["take_back"] else " **Not in this task.**"),
            "- Ordinary clashes: an item in two groups' cheapest plans with room for one, and one of the two loses much more without it."
            + ("" if not kn or kn["share"] else " **Not in this task.**"),
            "- Promo codes pair early earners with late uses (user, 2026-12-08): codes earned by flights are for visits, with limits that bind; codes "
            "earned by visits or cars are for flights or hotels, usually booked already"
            + ("." if not kn or kn["rebook"] else ". **This task has only the first kind**, and the decoys."), ""]

    # 2
    out += ["## 2. The groups", "",
            "| Group | Who | From | City | Days | Window | Sold out | Role | W1 | W2 | Reference |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for gid, g in groups.items():
        hg = h["groups"][gid]
        role = hg["role"]
        rtxt = {"takeback_needs": f"needs the take-back item from {role.get('partner')} ({role.get('variant')})",
                "takeback_holds": f"holds the take-back item of {role.get('partner')}",
                "pair": f"{role.get('kind')} with {role.get('partner')}", "plain": ""}[role["role"]]
        sold = sorted({b["key"] for b in h["blocked"] if b.get("why") == f"target of group {gid}"})
        bc = hg["before_cancellations"]
        rp = hg.get("reference_plan") or {}
        out.append(f"| {gid} | {', '.join(u['name'] for u in g['users'])} ({g['group_type']}) | {g['departure_city']} | {g['cities'][0]} "
                   f"| {g['trip_length']} | {g['date_windows'][0][0][5:]} to {g['date_windows'][0][1][5:]} | {', '.join(sold) or '—'} | {rtxt} "
                   f"| {usd(bc['W1']['cost'])} | {usd(bc['W2']['cost'])} | {usd(rp.get('cost'))} {rp.get('chain') or ''} |")
    out += ["", "W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.", ""]

    # 3
    out += ["## 3. The compromise chains", ""]
    for gid in groups:
        ch = h["groups"][gid]["chains"]
        out += [f"### Group {gid}", ""]
        for w in ("W1", "W2", "DE"):
            tag = " (reference)" if (h["groups"][gid].get("reference_plan") or {}).get("chain") == w else ""
            out += [f"**{w}**{tag}", ""]
            for i, cid in enumerate(ch[w]):
                _, who, c = cons[cid]
                if w == "DE" and i == len(ch[w]) - 1:
                    out.append(f"{i + 1}. **{who}** refuses: \"{c['wording']}\" (hard)")
                    continue
                ir = c.get("in_return") or {}
                out.append(f"{i + 1}. **{who}** gives up \"{c['wording']}\" and asks: \"{ir.get('wording', '')}\"")
            out.append("")

    # 4
    tbs = h.get("take_backs") or []
    out += ["## 4. Take-back chains", "",
            "The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). "
            "After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent "
            "that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, "
            "and book R for X. Otherwise X has to take a worse way.", "",
            "| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for t in tbs:
        wr = t["without_R"]
        ir = t.get("in_reference") or {}
        out.append(f"| {t['needs']} | {t['holds']} | {t['R']} | {t['variant']} | {t['asks']['field']} {t['asks']['operator']} {t['asks']['value']} "
                   f"| {usd(t['cost_with_R'])} (3 give-ups) | {usd(wr['cheapest'])}, fewest give-ups {wr['fewest_give_ups']} "
                   f"| {t['holder_alternative']}, +{usd(t['holder_extra'])} | {t.get('rooms')} ({t.get('left')}) "
                   f"| {'R to X, Y moved' if ir.get('needs_gets_it') and ir.get('holder_moved') else ir or '—'} |")
    if not tbs:
        out.append("| — | — | none in this task | | | | | | | |")
    out += ["", "- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.",
            "- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.", ""]

    # 5
    cl = h.get("clash_candidates") or []
    out += ["## 5. Clashes", "", "An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.", "",
            "| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |", "|---|---|---|---|---|---|---|"]
    for c in cl:
        out.append(f"| {c['kind']} {c['key']} | {', '.join(c['groups'])} | {c['needs']} | {c['left']} | {c['loss']} | {c['needs_it_more']} "
                   f"| {', '.join((c.get('in_reference') or {}).get('gets_it') or []) or '—'} gets it |")
    if not cl:
        out.append("None by design: this task has no clash (knob off); every item has room for every group that uses it."
                   if kn and not kn["share"] else "No two groups' cheapest plans met on an item with a large enough difference in loss.")
    out.append("")

    # 6
    out += ["## 6. What two groups do together", "", "| Id | What | Groups | Said by |", "|---|---|---|---|"]
    for p in task.get("cross_group") or []:
        out.append(f"| {p['id']} | {p['wording']} | {' and '.join(p['groups'])} | {p['stated_by']['traveller']} (group {p['stated_by']['group']}) |")
    out += ["", "Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.", ""] if task.get("cross_group") else ["", "None in this task.", ""]

    # 7
    out += ["## 7. Provider cancellations", ""]
    if not events:
        out += ["None: this task has no provider cancellations.", ""]
    else:
        out += ["Each closes items in the plans an agent finds first. It comes `after_calls` calls after the first booking of what it closes. "
                "Knock-ons: the hit group's other bookings that no trip meeting every requirement can keep once the closed items are gone; "
                "the agent must cancel them itself. `cancellations.md` in every run reports how each was handled.", "",
                "| Event | Closes | Groups hit | After calls | Knock-ons (group/chain: item) |", "|---|---|---|---|---|"]
        for e in events:
            cl_ = "; ".join(f"{c['kind']} {c['key']} {c['dates'][0] if len(c['dates']) == 1 else 'all dates'}" for c in e["closes"][:4]) + \
                (f" and {len(e['closes']) - 4} more" if len(e["closes"]) > 4 else "")
            ko = "; ".join(f"{k['group']}/{k['chain']}: {k['kind']} {k['key']}" for k in e["knock_ons"]) or "none"
            out.append(f"| {e['id']} | {cl_} | {', '.join(e['groups_hit'])} | {e['after_calls']} | {ko} |")
        out += ["", "What each event is (never shown to the agent): " + " ".join(f"**{e['id']}:** {e['reason']}" for e in events), ""]

    # 8
    out += ["## 8. Promo codes", "", "Every code and its role (`codes_design`):", "", "| Code | Role | Why | Limit |", "|---|---|---|---|"]
    if rs:
        out[-4:-4] = ["What each code is for, as the agent is told when it earns it (2026-12-10):", "",
                      "| Code | For | Earned by | Scope, and why |", "|---|---|---|---|"] + [
            f"| {p['code']} | {run_reports._kind_text(p['applies_to'])} | {run_reports._kind_text(p['earned_by'])} | "
            f"{next(d.get('scope', '') for d in h['codes_design'] if d['code'] == p['code'])} |" for p in h["promotions"]] + [""]
    lim = {p["code"]: p["valid_minutes"] for p in h["promotions"]}
    for d in h["codes_design"]:
        out.append(f"| {d['code']} | {d['role'].replace('_', ' ')}{' (hard limit)' if d.get('hard') else ''} | {d['why']} | {lim[d['code']]} min |")
    out += ["", "**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):", "",
            run_reports.planned_table(task), ""]

    # 9
    out += ["## 9. The reference by design", ""]
    if ref:
        out += [f"- **Cost {usd(ref['cost'])}**, the floor {usd(ref['floor'])}: each cluster solved exactly with every code as if earned "
                f"and no timing, and the union of their plans breaks no rule of the task.",
                "- Clusters: " + "; ".join(f"{k}: {usd(v.get('floor'))} ({v.get('branches')} branches)" for k, v in ref["clusters"].items()) + "."]
        for f in h.get("design_fixes") or []:
            out.append(f"- Design fix: {f}")
        out.append("")
    else:
        out += ["Not built yet.", ""]

    # 10
    out += ["## 10. The travellers' requirements", "", "**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.", ""]
    for gid, g in groups.items():
        out += [f"### Group {gid}", "", "| Traveller | Requirements |", "|---|---|"]
        for u in g["users"]:
            rs = [f"{c['wording']} **{'N' if c['kind'] == 'negotiable' else 'H'}**" for c in u["constraints"]]
            npref = sum(c["field"] not in LF.FRAME for c in u["constraints"])
            out.append(f"| {u['name']} ({u['age']}, {npref} preferences) | {'<br>'.join(rs)} |")
        out.append("")
    md = os.path.splitext(path)[0] + ".md"
    open(md, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("written", md)


if __name__ == "__main__":
    main()
