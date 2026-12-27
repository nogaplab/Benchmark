"""
checker.py — check_trips, a tool that tells the agent whether the trips booked so far are acceptable (user,
2026-12-03: "a checker tool that tells it if it got an acceptable final solution"). Given only with --checker
(run_episode.py), like plan_trips_together, so runs with and without it stay apart.

It judges each group's booked trip as grade.py does when it decides whether a group fails (grade.grade_group), and
tells the agent what makes it fail, in the travellers' own words:
- a part of the trip missing, or a travel-time problem;
- a requirement not met that its traveller has not agreed to give up (a hard one cannot be: its traveller refused
  or would refuse);
- a give-up that does not hold because what the traveller asked in return is not met;
- a preference that links two groups not met.
It says nothing about cost beyond a traveller's budget, nothing about the reference or whether a cheaper trip
exists, and nothing hidden (sold-out items, provider events). The agent could work all of it out from what it
knows; the tool only checks it. It books nothing. It takes 3 minutes (clock.py) and counts as a call.
"""

import cross_group
import grade
from strings_en import CHECK


def _group_lines(kb, task, group, result):
    """The problems that make this group's trip unacceptable, as lines for the agent ([] if none)."""
    g = grade.grade_group(kb, task, group, result)
    if not g["bookings"]:
        return [CHECK["nothing_booked"]]
    if not g["complete"]:
        return [CHECK["incomplete"].format(problem=p) for p in g["completeness_problems"]] or [CHECK["incomplete_any"]]
    lines = [CHECK["travel"].format(problem=p) for p in g["travel_problems"]]
    for r in g["constraints"]:
        if r["met"] or r["kind"] not in grade.P.FIRM or r["agreed_to_give_up"]:
            continue
        if r.get("agreement_void"):
            lines.append(CHECK["void"].format(user=r["user"], wording=r["wording"], demand=r["in_return"]))
        elif "paid" in r:
            lines.append(CHECK["budget"].format(user=r["user"], wording=r["wording"], paid=r["paid"]))
        else:
            lines.append(CHECK["not_met"].format(user=r["user"], wording=r["wording"]))
    return lines


def check(task, kb, env, travellers, group=None):
    """The text check_trips returns: for each group (or the one asked about), acceptable or what is wrong."""
    gids = [g["group_id"] for g in task["groups"]]
    if group is not None and str(group).strip().upper() not in gids:
        return CHECK["unknown_group"].format(group=group, groups=", ".join(gids))
    want = [str(group).strip().upper()] if group is not None else gids
    booked = env.booked_plan()
    result = {"booked_plan": booked, "agreements": travellers.agreements,
              "spent": {gid: list(env.spent(gid)) for gid in gids}}
    by_id = {g["group_id"]: g for g in task["groups"]}
    plans = {gid: grade.plan_items(booked.get(gid, [])) for gid in gids}
    out = []
    for gid in want:
        lines = _group_lines(kb, task, by_id[gid], result)
        for p in cross_group.read(task, kb):
            if gid in p["groups"] and all(plans[x] for x in p["groups"]) and not cross_group.judge(kb, p, plans)["met"]:
                lines.append(CHECK["cross"].format(user=p["stated_by"]["traveller"], group=p["stated_by"]["group"],
                                                   wording=p["wording"]))
        out.append(CHECK["bad"].format(group=gid, lines="\n".join(lines)) if lines else CHECK["ok"].format(group=gid))
    return "\n\n".join(out)
