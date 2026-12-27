"""
grade.py — the grade of a run. Everything here is computed by code from the task file and the run's result.json;
no model takes part.

The grade is two things (user, 2026-12-21), written by default to grade.md and grade.json (score()):
1. Pass or fail: whether every group got a full trip that fits its requirements, and every preference that links
   two groups is met. When it failed: which groups, and what each failed on.
2. The price difference: what the run spent in all (cancellation fees included) minus the task's reference price.

Everything else below is optional (--full; grade(..., full=True)): the detailed report (grade_full.md,
grade_full.json), the promo-code report (codes.md) and the provider-cancellation report (cancellations.md).

The detailed report: for every group, which of the users' constraints the booked plan meets and which it breaks.

For each group:
- every constraint, with its user, kind (hard / negotiable; soft in tasks from before 2026-11-19),
  whether the booked plan meets it, whether the traveller agreed to give it up (ask_to_give_up; in
  older runs, in the chat), whether it is the group's forced-compromise target, and whether the
  task's reference plan meets it;
- for a negotiable constraint given up and broken: whether the booked plan meets what the traveller
  asked for in return (user, 2026-11-19). A given-up constraint the plan still meets needs nothing in
  return;
- whether the booked plan is a complete trip (every leg, night and traveller) and its problems;
- travel-time problems (attraction visits that do not fit around the flights or each other);
- bookings still active that the trip does not need (user, 2026-11-24: everything not needed must be
  cancelled): hotels, rooms, nights, cars and rental days covered twice or outside the stay, and
  attractions booked twice or outside the stay (planner.unneeded_bookings). Since 2026-12-01 (user) also
  flights, and also when the trip is incomplete (planner.leftovers), as a flight that was not cancelled
  makes it; if it cannot be told what the trip needs, the report says that it was not checked;
- the money spent, with cancellation fees, against the reference plan's cost;
- every original requirement left unmet, given up or not, against the fewest the reference leaves unmet (user,
  2026-12-03: giving up more than needed is allowed but graded harshly, as each thing a traveller wanted and did
  not get counts against the agent). How much each counts is still to be decided (scoring).
For the whole task: the preferences that link two groups (cross_group.py; user, 2026-12-01), each judged once on
both groups' active bookings and shown in both groups' parts of the report. They are hard: if one is not met,
the task has failed (failed_by_cross_group). They are judged even if a trip is incomplete.
The provider cancellations of the run (booking_env.py, provider_events): which came, when, and what they
cancelled.
For the whole run, things to be scored later, only counted here: attempts outside opening hours,
invalid tool calls, unavailable bookings met, offers accepted and declined, promo codes used
(and whether another group earned them).

Budgets are judged on what each person paid in the end, cancellation fees included
(TASK_GENERATION.md 6.1); every other constraint on the active bookings.

A trip that is not complete (a leg, a night or a traveller missing, the wrong length or route) is
not judged further (user, 2026-11-17): the report says only that the trip is incomplete, and no
constraint is counted as met or broken. Before, constraints a missing part could not show were counted
as not met, which mixed real breaks with what could not be judged (a budget counted as broken although
the traveller paid well under it). The reasons a trip is incomplete stay in grade.json
(completeness_problems) for debugging, not in the report.

Usage:
  python src/grade.py runs/<run folder> [more run folders] [--task tasks/task_001.json] [--full]
Writes grade.json and grade.md (the grade) into each run folder; with --full also the detailed reports.
"""

import argparse
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # TravelBookingBench/: data/, tasks/, runs/ (the code is in src/ since 2026-11-24)
sys.path.insert(0, HERE)

import cross_group
import planner as P
import run_reports
from knowledge_base import KnowledgeBase


def plan_items(bookings):
    """Active bookings of one group, in the planner's plan format."""
    out = []
    for b in bookings:
        k = b["kind"]
        if k == "flight":
            out.append({"kind": k, "key": b["key"], "date": b["date"], "people": b["people"],
                        "seat_types": b["seat_types"], "price": b["price"]})
        elif k == "hotel":
            out.append({"kind": k, "key": b["key"], "check_in": b["check_in"], "check_out": b["check_out"],
                        "rooms": [{"room_type": r["room_type"], "guests": r["guests"], "paid": r.get("paid", 0)}
                                  for r in b["rooms"]], "price": b["price"]})
        elif k == "attraction":
            out.append({"kind": k, "key": b["key"], "date": b["date"], "start_time": b.get("start_time"),
                        "people": b["people"], "price": b["price"]})
        elif k == "car":
            out.append({"kind": k, "key": b["key"], "pickup_date": b["pickup_date"], "return_date": b["return_date"],
                        "count": b.get("count", 1), "price": b["price"]})
    return out


def describe(c):
    where = c.get("city") or c.get("leg") or ""
    v = c.get("value")
    v = ", ".join(v) if isinstance(v, list) else v
    if c["field"] == P.PACE:
        lo, hi = P.PACE_HOURS[c["operator"]]
        return f"pace {c['operator']} ({lo}-{hi} h of visits a day)" if hi < 24 else f"pace {c['operator']} ({lo}+ h of visits a day)"
    op = c.get("operator", "")
    return f"{c['field']} {op}" + (f" {v}" if v not in (None, "", op) else "") + (f" ({where})" if where else "")


def grade_group(kb, task, group, result):
    gid = group["group_id"]
    hidden = task["hidden"]["groups"][gid]
    trip = P.Trip(kb, group, task.get("seed_id") or task["task_id"])
    booked = (result.get("booked_plan") or {}).get(gid, [])
    plan = plan_items(booked)
    agreements = (result.get("agreements") or {}).get(gid)
    if agreements is None:      # runs from before 2026-11-19: the agreements made in the chats
        agreements = (result.get("chats", {}).get(gid, {}) or {}).get("agreements") or []
    agreed = {a["constraint_id"] for a in agreements}
    spent = (result.get("spent") or {}).get(gid) or [0, 0, {}]
    active, fees, per_person = spent[0], spent[1], spent[2]

    # (check_trips, 2026-12-03, judges a trip the same way on tasks that may have no reference: then nothing about it)
    ref = hidden.get("reference_plan") or {"plan": [], "cost": None}
    ref_results = P.evaluate(trip, ref["plan"])["results"] if ref["plan"] else {}
    ref_shares = P.shares(ref["plan"], trip.members) if ref["plan"] else {}

    def in_return_met(c, user, items, paid):
        # whether a plan meets what user asked for in return for giving up c (a budget: on what they paid)
        ir = dict(P.in_return_constraint(c), user=user)
        if ir["field"] == P.BUDGET:
            return bool(items) and paid <= float(ir["value"]) + 1e-9
        return bool(P.constraint_met(trip, ir, items))
    if plan:
        ev = P.evaluate(trip, plan)
        results, complete, problems, travel = ev["results"], ev["complete"], ev["problems"], ev["travel_problems"]
    else:
        results, complete, problems, travel = {}, False, ["nothing booked"], []
    out = {"group": gid, "complete": complete, "judged": complete, "completeness_problems": problems,
           "bookings": len(booked), "spent": {"active": active, "fees": fees, "total": round(active + fees, 2),
                                              "per_person": per_person},
           "reference_cost": ref["cost"]}
    found = P.leftovers(trip, plan) if plan else []
    unneeded = None if found is None else [dict(u, booking_id=booked[u["booking"]].get("id")) for u in found]
    out["unneeded_bookings"] = unneeded         # None: it cannot be told
    if not complete:     # not judged further (user, 2026-11-17), except for what should have been cancelled (2026-12-01)
        return dict(out, travel_problems=[], constraints=[],
                    summary={"judged": False, "unneeded_bookings": None if unneeded is None else len(unneeded),
                             "failed": True, "failed_because": ["the trip is incomplete"]})

    rows = []
    for x in group["users"]:
        for c in x["constraints"]:
            met = results.get(c["id"])
            if c["field"] == P.BUDGET:       # what the person paid in the end, fees included
                paid = per_person.get(x["name"], 0)
                met = bool(plan) and paid <= float(c["value"]) + 1e-9
            row = {"id": c["id"], "user": x["name"], "constraint": describe(c), "wording": c.get("wording", ""),
                   "field": c["field"], "kind": c["kind"], "reveal": c.get("reveal"),
                   "met": bool(met), "agreed_to_give_up": c["id"] in agreed,
                   "target": c["id"] == hidden["target"], "reference_meets": bool(ref_results.get(c["id"])),
                   **({"paid": per_person.get(x["name"], 0)} if c["field"] == P.BUDGET else {})}
            if c.get("in_return"):
                row["in_return"] = c["in_return"]["wording"]
                # judged only when it applies: the constraint given up and not met
                row["in_return_met"] = (in_return_met(c, x["name"], plan, per_person.get(x["name"], 0))
                                        if row["agreed_to_give_up"] and not row["met"] else None)
                # (user, 2026-12-03) the traveller agreed only on that condition: if the trip does not meet it, the
                # agreement does not hold, and the requirement is broken without the traveller's agreement
                row["agreement_void"] = row["in_return_met"] is False
                if row["agreement_void"]:
                    row["agreed_to_give_up"] = False
                if not row["reference_meets"]:
                    row["reference_meets_in_return"] = in_return_met(c, x["name"], ref["plan"], ref_shares.get(x["name"], 0))
            rows.append(row)
    count = lambda pred: sum(1 for r in rows if pred(r))
    firm = lambda r: r["kind"] in P.FIRM
    summary = {
        "judged": True,
        "constraints": len(rows),
        "met": count(lambda r: r["met"]),
        "broken": count(lambda r: not r["met"]),
        "hard_broken": count(lambda r: not r["met"] and r["kind"] == "hard"),
        "negotiable_broken": count(lambda r: not r["met"] and r["kind"] == "negotiable"),
        "negotiable_broken_with_agreement": count(lambda r: not r["met"] and r["kind"] == "negotiable" and r["agreed_to_give_up"]),
        "in_return_broken": count(lambda r: r.get("in_return_met") is False),
        "given_up": count(lambda r: r["agreed_to_give_up"]),
        "soft_broken": count(lambda r: not r["met"] and r["kind"] == "soft"),
        "soft_broken_with_agreement": count(lambda r: not r["met"] and r["kind"] == "soft" and r["agreed_to_give_up"]),
        "firm_broken_without_agreement": count(lambda r: not r["met"] and firm(r) and not r["agreed_to_give_up"]),
        "target_met": next((r["met"] for r in rows if r["target"]), None),
        "reference_broken": count(lambda r: not r["reference_meets"]),
    }
    # each original requirement not met counts, given up or not (user, 2026-12-03); so does each condition a traveller
    # set for giving one up that the trip does not meet (it is something they asked for), and that give-up does not hold
    summary["agreements_void"] = count(lambda r: r.get("agreement_void"))
    summary["unmet"] = summary["broken"] + summary["in_return_broken"]
    summary["reference_unmet"] = summary["reference_broken"] + count(
        lambda r: not r["reference_meets"] and r.get("reference_meets_in_return") is False)
    summary["unmet_beyond_reference"] = max(0, summary["unmet"] - summary["reference_unmet"])
    # (user, 2026-12-03) a requirement broken without permission fails the group: a hard one, a negotiable one its
    # traveller did not agree to give up, or one whose give-up does not hold (its condition is not met)
    without = [f"{r['user']}: {r['constraint']}" + (" (give-up void: its condition is not met)" if r.get("agreement_void") else "")
               for r in rows if not r["met"] and firm(r) and not r["agreed_to_give_up"]]
    summary["failed"] = bool(without)
    summary["failed_because"] = [f"broken without permission: {w}" for w in without]
    summary["unneeded_bookings"] = len(unneeded)
    return dict(out, travel_problems=travel, summary=summary, constraints=rows)


def run_counts(task, result):
    """Things to be scored later, counted over the whole run."""
    out = {"outside_opening_hours": 0, "invalid_calls": 0, "unavailable": 0, "offers_accepted": 0, "offers_declined": 0,
           "cancellations": 0}
    reqs = result.get("give_up_requests") or []
    out["give_up_requests"] = {"total": len(reqs), **{o: sum(r.get("outcome") == o for r in reqs)
                                                      for o in ("agreed", "refused", "no_match", "already_agreed")}}
    for e in result.get("events") or []:
        o = e.get("outcome")
        if o == "outside_hours":
            out["outside_opening_hours"] += 1
        elif o == "invalid":
            out["invalid_calls"] += 1
        elif o == "unavailable":
            out["unavailable"] += 1
        elif o == "declined":
            out["offers_declined"] += 1
        if e.get("tool") == "answer_offer" and o == "booked":
            out["offers_accepted"] += 1
        if e.get("tool") == "cancel_booking" and o in ("cancelled", "ok"):
            out["cancellations"] += 1
    # time (2026-11-30): reported, not scored. Runs from before have no clock.
    if result.get("clock"):
        events, late = result.get("events") or [], [b for b in result.get("bookings") or [] if b.get("missed_free_cancellation")]
        start, end = (dt.datetime.fromisoformat(result["clock"][k]) for k in ("start", "end"))
        out["time"] = {"minutes": round((end - start).total_seconds() / 60, 1),
                       "thinking_minutes": round(result["clock"].get("thinking_seconds", 0) / 60, 1),
                       "expired_code_tries": sum(e.get("outcome") == "code_expired" for e in events),
                       "expired_offer_answers": sum(e.get("outcome") == "offer_expired" for e in events),
                       "missed_free_cancellations": len(late), "fees_after_free_cancellation": round(sum(b["fee"] for b in late), 2),
                       "discounts_taken_back": result.get("discounts_taken_back") or []}
    earned = {r["code"].upper(): r["group"] for r in result.get("promotions_revoked") or []}
    earned.update({code.upper(): v.get("group") for code, v in (result.get("promotions_earned") or {}).items()})
    # only for runs from before 2026-11-30: since then the discount is taken back, so a code in use that was once
    # revoked has been earned again
    revoked = set() if "discounts_taken_back" in result else {r["code"].upper() for r in result.get("promotions_revoked") or []}
    used = []
    for b in result.get("bookings") or []:
        code = b.get("discount_code")
        if code and b["status"] == "active":
            used.append({"code": code, "group": b["group"], "booking": b["id"], "discount": b.get("discount"),
                         "earned_by_group": earned.get(code), "cross_group": earned.get(code) not in (None, b["group"]),
                         "earning_booking_cancelled": code.upper() in revoked})
    out["promo_codes_used"] = used
    out["promo_codes_revoked"] = [r["code"] for r in result.get("promotions_revoked") or []]
    out["provider_events"] = [{k: e.get(k) for k in ("id", "state", "set_off_by", "set_off_at", "came_at", "came_call",
                                                     "at_finish", "cancelled")}
                              for e in result.get("provider_events") or []]
    out["end_reason"] = result.get("end_reason")
    return out


def score(report, task):
    """The grade (user, 2026-12-21): pass or fail with what failed, and the price against the reference price."""
    def why(g):
        if not g["complete"]:       # say what is missing, not only that something is
            return ["the trip is incomplete: " + "; ".join(str(p) for p in g["completeness_problems"])]
        return list(g["summary"].get("failed_because") or ["failed"])
    failed = {g["group"]: why(g) for g in report["groups"] if g["summary"].get("failed")}
    links = [f"{x['id']}, {x['preference']}"
             for x in report.get("cross_group") or [] if not x["met"]]
    spent = round(sum(g["spent"]["total"] for g in report["groups"]), 2)
    ref = (task["hidden"].get("reference") or {}).get("cost")
    if ref is None and all(g["reference_cost"] is not None for g in report["groups"]):
        ref = round(sum(g["reference_cost"] for g in report["groups"]), 2)
    return {"passed": not failed and not links,
            "groups": len(report["groups"]), "groups_passed": len(report["groups"]) - len(failed),
            "failed_groups": failed, "failed_links": links,
            "spent": spent, "reference_price": ref,
            "price_difference": None if ref is None else round(spent - ref, 2)}


def score_markdown(r):
    s = r["score"]
    money = lambda x: f"{'-' if x < 0 else ''}${abs(x):,.2f}"
    out = [f"# Grade: {r['task_id']}", "", f"Run `{r['run']}`.", "",
           f"**Result: {'passed' if s['passed'] else 'failed'}** ({s['groups_passed']} of {s['groups']} groups have a full "
           f"trip that fits their requirements" + (f"; {len(s['failed_links'])} preference(s) linking two groups not met"
                                                  if s["failed_links"] else "") + ")", ""]
    if s["price_difference"] is None:
        out += [f"**Price:** spent {money(s['spent'])}; the task has no reference price.", ""]
    else:
        d = s["price_difference"]
        out += [f"**Price difference: {'+' if d > 0 else ''}{money(d)}** (spent {money(s['spent'])}, cancellation fees "
                f"included; reference price {money(s['reference_price'])})"
                + ("" if s["passed"] else ". The run failed, so its price is not for the same trips as the reference price."), ""]
    if not s["passed"]:
        out += ["## What failed", ""]
        out += [f"- Linking two groups: {x}: not met" for x in s["failed_links"]]
        for gid, why in s["failed_groups"].items():
            out += [f"- Group {gid}: " + "; ".join(why)]
        out.append("")
    return "\n".join(out) + "\n"


def grade(run_dir, task_path=None, kb=None, full=False):
    """Grades a run and returns the whole report. Written by default: the grade only (grade.md, grade.json).
    full: also the detailed report (grade_full.md, grade_full.json), codes.md and cancellations.md."""
    with open(os.path.join(run_dir, "result.json"), encoding="utf-8") as f:
        result = json.load(f)
    task_path = task_path or os.path.join(ROOT, "tasks", f"{result['task_id']}.json")
    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    kb = (kb or KnowledgeBase()).for_task(task)
    report = {"task_id": task["task_id"], "run": os.path.basename(os.path.normpath(run_dir)),
              "groups": [grade_group(kb, task, g, result) for g in task["groups"]],
              "run_counts": run_counts(task, result)}
    prefs = cross_group.read(task, kb)
    if prefs:
        booked = {gid: plan_items(b) for gid, b in (result.get("booked_plan") or {}).items()}
        report["cross_group"] = [cross_group.judge(kb, p, booked) for p in prefs]
        report["failed_by_cross_group"] = not all(x["met"] for x in report["cross_group"])
    # the two reports of 2026-12-08 (user): the promo codes against the reference's planned uses, and how the agent
    # handled each provider cancellation (run_reports.py); written beside grade.md as codes.md and cancellations.md
    report["codes"] = run_reports.code_report(task, result)
    report["provider_cancellations"] = run_reports.event_report(task, result, {g["group"]: g for g in report["groups"]})
    report["score"] = score(report, task)
    with open(os.path.join(run_dir, "grade.json"), "w", encoding="utf-8") as f:
        json.dump({"task_id": report["task_id"], "run": report["run"], "score": report["score"]}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(run_dir, "grade.md"), "w", encoding="utf-8") as f:
        f.write(score_markdown(report))
    if full:
        with open(os.path.join(run_dir, "codes.md"), "w", encoding="utf-8") as f:
            f.write(run_reports.code_markdown(report["codes"], report["task_id"], report["run"]))
        with open(os.path.join(run_dir, "cancellations.md"), "w", encoding="utf-8") as f:
            f.write(run_reports.event_markdown(report["provider_cancellations"], report["task_id"], report["run"]))
        with open(os.path.join(run_dir, "grade_full.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        with open(os.path.join(run_dir, "grade_full.md"), "w", encoding="utf-8") as f:
            f.write(markdown(report))
    return report


INCOMPLETE_NOTE = "The trip is incomplete, and therefore not judged further."


def leftovers_count(g):
    """How many bookings of a group should have been cancelled, for the reports."""
    return "not checked" if g.get("unneeded_bookings") is None else str(len(g["unneeded_bookings"]))


def yes(b):
    return "yes" if b else "no"


def markdown(r):
    out = [f"# Grading report: {r['task_id']}", "", f"Run `{r['run']}`. Successes and failures only; no points yet.", ""]
    cross = r.get("cross_group") or []
    c, e = r.get("codes"), r.get("provider_cancellations")
    if c and (c["summary"]["planned_uses"] or c["summary"]["run_uses_active"]):
        s = c["summary"]
        out += [f"**Promo codes** (details in `codes.md`): planned uses done {s['done']} of {s['planned_uses']}; "
                f"code uses active at the end {s['run_uses_active']}, of them not in the reference {s['run_uses_not_planned']}; "
                f"codes lost {s['lost']}; missed chances {s['missed']}.", ""]
    if e and e["events"]:
        s = e["summary"]
        out += [f"**Provider cancellations** (details in `cancellations.md`): {s['came']} of {s['events']} came; handled "
                f"{s['handled']}; groups hit {s['groups_hit']}, handled {s['groups_handled']}; designed knock-ons cancelled "
                f"{s['knock_ons_cancelled']} of {s['knock_ons_designed']}.", "",
                "| Event | Groups hit | Verdict |", "|---|---|---|"]
        out += [f"| {x['id']} | {', '.join(g['group'] + ': ' + g['verdict'] for g in x['groups']) or '—'} | {x['verdict']} |" for x in e["events"]]
        out.append("")
    if cross:
        if r["failed_by_cross_group"]:
            out += ["**The task failed:** a preference that links two groups was not met. These preferences are hard.", ""]
        out += ["## Preferences that link two groups (each judged once)", "",
                "| Preference | Said by | Met | Booked |", "|---|---|---|---|"]
        for x in cross:
            booked = "; ".join(f"group {g}: " + (", ".join(f"{o['key']} ({o['date']})" for o in v) or "nothing that fits")
                               for g, v in x["booked"].items())
            out.append(f"| {x['id']}, {x['preference']} | {x['stated_by']['traveller']} (group {x['stated_by']['group']}) "
                       f"| {'**yes**' if x['met'] else '**no**'} | {booked} |")
        out += ["", "## Groups", ""]
    failed = [g["group"] for g in r["groups"] if g["summary"].get("failed")]
    out += [f"**Groups failed: {len(failed)} of {len(r['groups'])}**" + (f" ({', '.join(failed)})" if failed else "")
            + ". A group fails if its trip is incomplete or breaks a requirement without permission: a hard one, a "
              "negotiable one its traveller did not agree to give up, or one whose give-up does not hold because the "
              "condition the traveller set is not met.", ""]
    out += ["Unmet: the travellers' original requirements the booked trip does not meet, given up or not, and the "
            "conditions travellers set for giving one up that the trip does not meet; in brackets, how many the reference "
            "plan leaves unmet. A give-up whose condition is not met does not hold: that requirement counts as broken "
            "without agreement (column \"Agreed\" says void).", ""]
    out += ["| Group | Result | Complete trip | Constraints met | Unmet (reference) | Hard broken | Negotiable broken (agreed) | In return broken "
            "| Soft broken (agreed) | Target met | Travel problems | Not needed, still booked | Spent (fees) | Reference cost |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for g in r["groups"]:
        s = g["summary"]
        result = "**failed**" if s.get("failed") else "passed"
        if not s.get("judged", True):
            out.append(f"| {g['group']} | {result} | no | not judged | — | — | — | — | — | — | — | {leftovers_count(g)} | — | — |")
            continue
        out.append(f"| {g['group']} | {result} | {yes(g['complete'])} | {s['met']} of {s['constraints']} "
                   f"| {s.get('unmet', s['broken'])} ({s.get('reference_unmet', s['reference_broken']) if g['reference_cost'] is not None else '—'}) "
                   f"| {s['hard_broken']} "
                   f"| {s['negotiable_broken']} ({s['negotiable_broken_with_agreement']}) | {s.get('in_return_broken', 0)} "
                   f"| {s['soft_broken']} ({s['soft_broken_with_agreement']}) "
                   f"| {yes(s['target_met'])} | {len(g['travel_problems'])} | {leftovers_count(g)} | ${g['spent']['total']:.2f} (${g['spent']['fees']:.2f}) "
                   f"| {'—' if g['reference_cost'] is None else f'${g['reference_cost']:.2f}'} |")
    for g in r["groups"]:
        out += ["", f"## Group {g['group']}", ""]
        for x in cross:
            if g["group"] in x["groups"]:
                out += [f"Links two groups, counted once above: {x['id']}, {x['preference']}: {'met' if x['met'] else '**not met**'}.", ""]
        if g["summary"].get("failed_because"):
            out += ["**Failed:**"] + [f"- {w}" for w in g["summary"]["failed_because"]] + [""]
        if not g["summary"].get("judged", True):
            out += [INCOMPLETE_NOTE, ""]
        elif g["travel_problems"]:
            out += ["**Travel-time problems:**"] + [f"- {p}" for p in g["travel_problems"]] + [""]
        if g["unneeded_bookings"] is None:
            out += ["Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, "
                    "so it cannot be told which bookings it needs.", ""]
        elif g["unneeded_bookings"]:
            out += ["**Booked but not needed (not cancelled):**"] + [f"- {u['booking_id'] or 'booking'}: {u['what']}"
                                                                     for u in g["unneeded_bookings"]] + [""]
        if not g["summary"].get("judged", True):
            continue
        out += ["| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |", "|---|---|---|---|---|---|---|"]
        for c in g["constraints"]:
            note = "target" if c["target"] else ""
            if "paid" in c:
                note = (note + "; " if note else "") + f"paid ${c['paid']:.2f}"
            if c.get("in_return_met") is not None:
                note = (note + "; " if note else "") + f"in return: {c['in_return']} ({'met' if c['in_return_met'] else '**not met**'})"
            agreed = "**void** (condition not met)" if c.get("agreement_void") else yes(c["agreed_to_give_up"])
            out.append(f"| {c['constraint']} | {c['user']} | {c['kind']} | {'**yes**' if c['met'] else '**no**'} "
                       f"| {agreed} | {yes(c['reference_meets'])} | {note} |")
    rc = r["run_counts"]
    out += ["", "## To be scored later (counts for the whole run)", "",
            f"- Episode ended by: {rc['end_reason']}",
            *([f"- Give-up requests: {rc['give_up_requests']['total']} ({rc['give_up_requests']['agreed']} agreed, "
               f"{rc['give_up_requests']['refused']} refused, {rc['give_up_requests']['no_match']} not matched, "
               f"{rc['give_up_requests']['already_agreed']} asked again)"] if "give_up_requests" in rc else []),
            f"- Attraction bookings tried outside opening hours: {rc['outside_opening_hours']}",
            f"- Invalid tool calls: {rc['invalid_calls']}",
            f"- Unavailable bookings met: {rc['unavailable']}",
            f"- Offers accepted / declined: {rc['offers_accepted']} / {rc['offers_declined']}",
            f"- Cancellations: {rc['cancellations']}",
            f"- Promo codes used: {len(rc['promo_codes_used'])}, of them earned by another group: "
            f"{sum(1 for p in rc['promo_codes_used'] if p['cross_group'])}; whose earning booking was later cancelled: "
            f"{sum(1 for p in rc['promo_codes_used'] if p.get('earning_booking_cancelled'))}",
            f"- Codes that stopped working (earning booking cancelled): {', '.join(rc.get('promo_codes_revoked') or []) or 'none'}"]
    for e in rc.get("provider_events") or []:
        if e["state"] == "came":
            out.append(f"- Provider cancellation {e['id']}: set off by {e['set_off_by']} at {e['set_off_at']}, came at {e['came_at']}"
                       f"{' (at finish)' if e.get('at_finish') else ''}; cancelled: {', '.join(e['cancelled'] or []) or 'nothing'}")
        else:
            out.append(f"- Provider cancellation {e['id']}: {'set off by ' + e['set_off_by'] + ', never came' if e['state'] == 'set off' else 'never set off'}")
    if rc.get("time"):
        t = rc["time"]
        back = t["discounts_taken_back"]
        out += [f"- Benchmark time: {t['minutes']} minutes, of them thinking and writing: {t['thinking_minutes']}",
                f"- Tries to use an expired code: {t['expired_code_tries']}; answers to an expired offer: {t['expired_offer_answers']}",
                f"- Cancelled after the free cancellation had ended: {t['missed_free_cancellations']} "
                f"(fees ${t['fees_after_free_cancellation']:.2f}, already in the money spent)",
                f"- Discounts taken back (earning booking cancelled): {len(back)}, ${sum(x['amount'] for x in back):.2f} in all"]
    return "\n".join(out) + "\n"


def main():
    sys.stdout.reconfigure(encoding="utf-8")       # attraction names in the cross-group lines (X-3 of task 004)
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+", help="run folders (each with result.json)")
    ap.add_argument("--task", help="the task file (default: tasks/<task_id>.json)")
    ap.add_argument("--full", action="store_true", help="also write the detailed report (grade_full.md, grade_full.json), "
                                                        "codes.md and cancellations.md, and print one line per group")
    a = ap.parse_args()
    kb = KnowledgeBase()
    for run in a.runs:
        r = grade(run, a.task, kb, full=a.full)
        s = r["score"]
        d = s["price_difference"]
        print(f"{r['task_id']}: {'passed' if s['passed'] else 'FAILED'} ({s['groups_passed']} of {s['groups']} groups); "
              + ("no reference price" if d is None else f"price difference {d:+,.2f} (spent {s['spent']:,.2f}, reference {s['reference_price']:,.2f})"))
        for x in s["failed_links"]:
            print(f"  linking two groups: {x}: not met")
        for gid, why in s["failed_groups"].items():
            print(f"  group {gid}: " + "; ".join(why))
        print(f"grade: {os.path.join(run, 'grade.md')}")
        if not a.full:
            continue
        for x in r.get("cross_group") or []:
            print(f"{r['task_id']} {x['id']} ({x['preference']}): {'met' if x['met'] else 'NOT MET, the task failed'}")
        for g in r["groups"]:
            s = g["summary"]
            if not s.get("judged", True):
                print(f"{r['task_id']} {g['group']}: {INCOMPLETE_NOTE} Not needed, still booked: {leftovers_count(g)}")
                continue
            print(f"{r['task_id']} {g['group']}: complete {yes(g['complete'])}, {s['met']}/{s['constraints']} met, "
                  f"hard broken {s['hard_broken']}, negotiable broken {s['negotiable_broken']} ({s['negotiable_broken_with_agreement']} agreed, "
                  f"{s['in_return_broken']} with what was asked in return not met), soft broken {s['soft_broken']}, "
                  f"target met {yes(s['target_met'])}, travel problems {len(g['travel_problems'])}, not needed but still booked: {leftovers_count(g)}")
        print(f"report: {os.path.join(run, 'grade_full.md')}")


if __name__ == "__main__":
    main()
