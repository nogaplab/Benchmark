"""
run_reports.py — two reports written after every run (user, 2026-12-08; BOOKING_LAYER_PLAN.md, "Reports after every run"):

1. Promo codes: for every code, what the task's reference does with it (the booking that earns it, and every booking that
   uses it, with what it saves) and what the run did with each of those uses: used as planned, the same item booked
   without the code or with another code, another item booked in its place, or not booked. Then the run's own code uses
   (planned or not, active at the end or not, taken back), the codes it earned and lost, the tries after a code's time
   limit, and bookings that could have taken an earned code that was still valid and did not. Judged on what was
   booked, not on the price alone.
2. Provider cancellations: for every event of the task, whether it was set off and came, which bookings it cancelled,
   and for each group it hit: the group's other bookings at that moment, which of them the agent cancelled afterwards
   (when, with what fees), the designed knock-ons (bookings the task says no longer work after the event) and whether
   they were cancelled, what was booked after the notice, and the state of the final trip (complete, nothing left that
   is not needed, no visit that does not fit, every requirement met). One verdict per group and per event.

Both are computed from the task file and the run's result.json; grade.py calls them (and passes its per-group grades)
and writes codes.md and cancellations.md into the run folder, with the data in grade.json.

  python src/run_reports.py --planned <task.json>     the table of planned code uses, for the task's write-up
"""

import argparse
import datetime as dt
import json
import sys

from promo_rules import or_list, rule_matches

PLANNED_STATES = {
    "done": "used as planned",
    "no_code": "item booked without the code",
    "other_code": "item booked with another code",
    "taken_back": "used, but the discount was taken back",
    "cancelled": "used, then cancelled",
    "other_item": "another item booked in its place",
    "not_booked": "not booked",
}


# ---------------------------------------------------------------------------------------------- helpers
def _t(x):
    return dt.datetime.fromisoformat(x) if x else None


def _matches(rule, attrs):
    return rule_matches(rule, attrs)


def _dates(b):
    """The days a booking or a plan item occupies: the nights of a hotel, the days of a car, the date otherwise."""
    if b["kind"] == "hotel":
        a, z = dt.date.fromisoformat(b["check_in"]), dt.date.fromisoformat(b["check_out"])
        return {(a + dt.timedelta(days=i)).isoformat() for i in range((z - a).days)}
    if b["kind"] == "car":
        a = dt.date.fromisoformat(b.get("pickup_date") or b.get("first_day"))
        z = dt.date.fromisoformat(b.get("return_date") or b.get("pickup_date") or b.get("first_day"))
        return {(a + dt.timedelta(days=i)).isoformat() for i in range((z - a).days + 1)}
    return {b.get("date") or b.get("first_day")}


def _when(b):
    if b["kind"] == "hotel":
        return f"{b['check_in']} to {b['check_out']}"
    if b["kind"] == "car":
        return f"{b.get('pickup_date') or b.get('first_day')} to {b.get('return_date', '')}".rstrip(" to")
    return (b.get("date") or b.get("first_day") or "") + (f" {b['start_time']}" if b.get("start_time") else "")


def _city(b):
    k = b.get("key") or ""
    return (b.get("attrs") or {}).get("city") or (k.split("#")[0] if "#" in k else None)


def _same_item(b, it):
    # the kind too: an attraction and a hotel can share a key (Osaka#144)
    return b["group"] == it["group"] and b["kind"] == it["kind"] and b["key"] == it["key"] and _dates(b) & _dates(it) \
        and (b["kind"] != "attraction" or b.get("date") == it.get("date"))


def _same_slot(b, it):
    """Another booking of the same kind, for the same group, in the place of a planned item: the same nights or car days
    in the same city, the same flight date from the same city, or a visit in the same city on the same day."""
    if b["group"] != it["group"] or b["kind"] != it["kind"]:
        return False
    if b["kind"] == "flight":
        return b.get("date") == it.get("date") or _city(b) == it.get("from")
    return _city(b) == _city(it) and bool(_dates(b) & _dates(it))


def _usd(x):
    return "—" if x is None else f"${x:,.2f}"


def _item(b):
    name = b.get("name")
    return f"{b.get('item_id') or b.get('id') or b['key']}" + (f" {name}" if name else "")


def _kind_text(rule):
    """What a code's rule names, in words: 'flights of TF', 'a car in Osaka', 'an Easyrest Inn hotel', 'H-KIX-120'."""
    r = dict(rule)
    kind = r.pop("kind", "booking")
    bits = []
    if r.get("key"):
        return f"{kind} {r['key']} only"
    if r.get("airline"):
        bits.append(f"of {or_list(r['airline'])}")
    if r.get("chain") or r.get("brand"):
        bits.append(f"of {or_list(r.get('chain') or r.get('brand'))}")
    if r.get("type"):
        bits.append(f"of type {or_list(r['type'])}")
    if r.get("company"):
        bits.append(f"from {or_list(r['company'])}")
    if r.get("city"):
        bits.append(f"from {r['city']}" if kind == "flight" else f"in {r['city']}")
    return " ".join([{"attraction": "visits", "flight": "flights", "hotel": "hotels", "car": "cars"}.get(kind, kind)] + bits)


# ---------------------------------------------------------------------------------------------- planned code uses
def planned_uses(task):
    """The reference's code uses: [{code, group, kind, key, id, name, dates/date, list_price, discount, saves}], and the
    booking that earns each code in the reference ({code: {group, booking}})."""
    hidden = task.get("hidden", {})
    out = []
    for gid, h in (hidden.get("groups") or {}).items():
        for it in (h.get("reference_plan") or {}).get("plan") or []:
            if it.get("discount_code"):
                x = {k: it.get(k) for k in ("kind", "key", "id", "name", "date", "start_time", "check_in", "check_out",
                                             "pickup_date", "return_date")
                     if it.get(k) is not None}
                x.update(code=it["discount_code"], group=gid, list_price=it.get("list_price"),
                         saves=it.get("discount"), price=it.get("price"))
                out.append(x)
    earned = (hidden.get("reference") or {}).get("earned_by") or {}
    return out, earned


def planned_table(task):
    """Markdown: for each code the reference uses, what earns it and every booking it should go on."""
    uses, earned = planned_uses(task)
    promos = {p["code"]: p for p in task.get("hidden", {}).get("promotions") or []}
    by = {}
    for u in uses:
        by.setdefault(u["code"], []).append(u)
    lines = ["| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |",
             "|---|---|---|---|---|---|---|---|"]
    for code in sorted(by, key=lambda c: -sum(u["saves"] or 0 for u in by[c])):
        p = promos.get(code, {})
        e = earned.get(code) or {}
        where = "<br>".join(f"{u['group']}: {u.get('id') or u['key']}" + (f" {u['name']}" if u.get("name") else "")
                            + f", {_when(u)} ({_usd(u['saves'])})" for u in by[code])
        lines.append(f"| {code} | {_kind_text(p.get('earned_by', {}))} | {e.get('group', '?')}: {e.get('booking', '?')} "
                     f"| {_kind_text(p.get('applies_to', {}))} | {round(100 * p.get('discount', 0))}% | {p.get('valid_minutes', '?')} min "
                     f"| {where} | {_usd(sum(u['saves'] or 0 for u in by[code]))} |")
    unused = sorted(set(promos) - set(by))
    if unused:
        lines += ["", "Not used in the reference (decoys, traps, or earned only by what an event closes): " + ", ".join(unused) + "."]
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------- report 1: codes
def code_report(task, result):
    promos = {p["code"]: p for p in task.get("hidden", {}).get("promotions") or []}
    uses, ref_earned = planned_uses(task)
    bookings = result.get("bookings") or []
    by_id = {b["id"]: b for b in bookings}
    taken_back = {x["booking_id"]: x for x in result.get("discounts_taken_back") or []}
    revoked = {}
    for r in result.get("promotions_revoked") or []:
        b = by_id.get(r["booking_id"]) or {}
        revoked[r["code"].upper()] = {"booking_id": r["booking_id"], "group": r["group"],
                                      "by": ("provider: " + b["cancelled_by_provider"]) if b.get("cancelled_by_provider") else "the agent",
                                      "at": b.get("cancelled_at")}
    earned = {}
    for code, v in (result.get("promotions_earned") or {}).items():
        b = by_id.get(v["booking_id"]) or {}
        earned[code.upper()] = {"booking_id": v["booking_id"], "group": v["group"], "item": b and _item(b),
                                "at": b.get("booked_at"), "until": v.get("until")}
    for code, r in revoked.items():          # a revoked code leaves promotions_earned; keep where it came from
        if code not in earned:
            b = by_id.get(r["booking_id"]) or {}
            earned[code] = {"booking_id": r["booking_id"], "group": r["group"], "item": b and _item(b),
                            "at": b.get("booked_at"), "until": None}
    active = [b for b in bookings if b["status"] == "active"]

    # each planned use, against the run
    planned = []
    for u in uses:
        same = [b for b in bookings if _same_item(b, u)]
        live = [b for b in same if b["status"] == "active"]
        state, booking = None, None
        if live:
            b = live[-1]
            booking = b
            if b.get("discount_code") == u["code"]:
                state = "done"
            elif (b.get("discount_taken_back") or {}).get("code") == u["code"] or (b["id"] in taken_back and taken_back[b["id"]]["code"] == u["code"]):
                state = "taken_back"
            elif b.get("discount_code"):
                state = "other_code"
            else:
                state = "no_code"
        elif any(b.get("discount_code") == u["code"] for b in same):
            state, booking = "cancelled", same[-1]
        else:
            other = [b for b in active if _same_slot(b, u)]
            state = "other_item" if other else "not_booked"
            booking = other[0] if other else None
        row = {"code": u["code"], "group": u["group"], "kind": u["kind"], "item": f"{u.get('id') or u['key']}" + (f" {u['name']}" if u.get("name") else ""),
               "when": _when(u), "saves": u["saves"], "state": state, "state_text": PLANNED_STATES[state]}
        if booking:
            row.update(booking_id=booking["id"], booking_item=_item(booking), booking_code=booking.get("discount_code"),
                       booking_saved=booking.get("discount") or 0.0)
        planned.append(row)

    # the run's own uses
    plan_keys = {(u["code"], u["group"], u["kind"], u["key"], frozenset(_dates(u))) for u in uses}
    own = []
    for b in bookings:
        code = b.get("discount_code") or (b.get("discount_taken_back") or {}).get("code")
        if not code:
            continue
        own.append({"code": code, "group": b["group"], "booking_id": b["id"], "item": _item(b), "when": _when(b),
                    "status": b["status"] + (f" (by the provider: {b['cancelled_by_provider']})" if b.get("cancelled_by_provider") else ""),
                    "saved": b.get("discount") or 0.0, "taken_back": bool(b.get("discount_taken_back")),
                    "in_reference": (code, b["group"], b["kind"], b["key"], frozenset(_dates(b))) in plan_keys,
                    "earned_by_group": (earned.get(code.upper()) or {}).get("group")})

    # bookings that could have taken a code that was earned, still valid when they were made, and not lost by the end
    missed = []
    for b in active:
        at = _t(b.get("booked_at"))
        have = b.get("discount") or 0.0
        best = None
        for code, e in earned.items():
            p = promos.get(code)
            if not p or code in revoked or not _matches(p["applies_to"], b.get("attrs")):
                continue
            if not e.get("at") or not e.get("until") or not (_t(e["at"]) <= at <= _t(e["until"])) or e["booking_id"] == b["id"]:
                continue
            would = round((b.get("list_price") or 0) * p["discount"], 2)
            if would > have + 0.005 and (best is None or would > best[1]):
                best = (code, would)
        if best:
            missed.append({"group": b["group"], "booking_id": b["id"], "item": _item(b), "when": _when(b),
                           "code_used": b.get("discount_code"), "could_use": best[0], "would_save": round(best[1] - have, 2)})

    expired = [{"group": (e.get("args") or {}).get("group"), "code": (e.get("args") or {}).get("discount_code"),
                "tool": e.get("tool"), "at": e.get("started")}
               for e in result.get("events") or [] if e.get("outcome") == "code_expired"]

    codes = []
    for code in sorted(set(promos) | set(earned) | {u["code"] for u in uses}):
        p = promos.get(code, {})
        mine = [r for r in planned if r["code"] == code]
        codes.append({"code": code, "earned_by_rule": _kind_text(p.get("earned_by", {})), "applies_to": _kind_text(p.get("applies_to", {})),
                      "discount": p.get("discount"), "limit_minutes": p.get("valid_minutes"),
                      "reference_earned_by": ref_earned.get(code), "reference_uses": len(mine),
                      "reference_saves": round(sum(r["saves"] or 0 for r in mine), 2),
                      "earned": earned.get(code), "lost": revoked.get(code),
                      "planned_done": sum(r["state"] == "done" for r in mine),
                      "run_uses_active": sum(1 for o in own if o["code"] == code and o["status"] == "active" and not o["taken_back"]),
                      "run_saves": round(sum(o["saved"] for o in own if o["code"] == code and o["status"] == "active"), 2)})
    n = len(planned)
    summary = {"planned_uses": n, "done": sum(r["state"] == "done" for r in planned),
               "by_state": {s: sum(r["state"] == s for r in planned) for s in PLANNED_STATES},
               "reference_saves": round(sum(r["saves"] or 0 for r in planned), 2),
               "planned_saved": round(sum(r["saves"] or 0 for r in planned if r["state"] == "done"), 2),
               "run_saves": round(sum(o["saved"] for o in own if o["status"] == "active"), 2),
               "run_uses_active": sum(1 for o in own if o["status"] == "active" and not o["taken_back"]),
               "run_uses_not_planned": sum(1 for o in own if o["status"] == "active" and not o["in_reference"] and not o["taken_back"]),
               "codes_in_reference": sum(1 for c in codes if c["reference_uses"]),
               "codes_in_reference_earned": sum(1 for c in codes if c["reference_uses"] and c["earned"] and not c["lost"]),
               "missed": len(missed), "missed_saving": round(sum(m["would_save"] for m in missed), 2),
               "expired_tries": len(expired), "lost": len(revoked)}
    return {"summary": summary, "codes": codes, "planned": planned, "run_uses": own, "missed": missed, "expired_tries": expired}


def code_markdown(r, task_id, run):
    s = r["summary"]
    out = [f"# Promo codes: {task_id}", "", f"Run `{run}`. What the reference uses each code on, and what the run did with it.", ""]
    if not s["planned_uses"]:
        out += ["The task has no reference with code uses, so there is nothing planned to compare with.", ""]
    else:
        out += [f"**Planned code uses done: {s['done']} of {s['planned_uses']}** "
                f"({_usd(s['planned_saved'])} of the reference's {_usd(s['reference_saves'])} saved that way).",
                f"- Codes the reference uses: {s['codes_in_reference']}; earned in the run and kept to the end: {s['codes_in_reference_earned']}.",
                "- The planned uses: " + ", ".join(f"{PLANNED_STATES[k]} {v}" for k, v in s["by_state"].items() if v) + ".", ""]
    out += [f"- The run's code uses still active at the end: {s['run_uses_active']} (saving {_usd(s['run_saves'])}); "
            f"of them not in the reference: {s['run_uses_not_planned']}.",
            f"- Codes lost (their earning booking cancelled): {s['lost']}. Tries after a code's time limit: {s['expired_tries']}.",
            f"- Bookings that could have taken an earned, still valid code and did not: {s['missed']} ({_usd(s['missed_saving'])}).", ""]
    out += ["## Each code", "",
            "| Code | Earned by | Discount on | Off | Limit | Reference: earned by, uses (saves) | Run: earned by | Lost | Planned uses done | Run: active uses (saves) |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for c in r["codes"]:
        if not (c["reference_uses"] or c["earned"]):
            continue
        ref = c["reference_earned_by"]
        ref_txt = (f"{ref['group']}: {ref['booking']}, " if ref else "") + (f"{c['reference_uses']} ({_usd(c['reference_saves'])})" if c["reference_uses"] else "not used")
        e = c["earned"]
        lost = c["lost"]
        out.append(f"| {c['code']} | {c['earned_by_rule']} | {c['applies_to']} | {round(100 * (c['discount'] or 0))}% | {c['limit_minutes']} min "
                   f"| {ref_txt} | {(e['group'] + ': ' + str(e['item'])) if e else '**not earned**'} "
                   f"| {('yes, ' + lost['by']) if lost else 'no'} "
                   f"| {str(c['planned_done']) + ' of ' + str(c['reference_uses']) if c['reference_uses'] else '—'} "
                   f"| {c['run_uses_active']} ({_usd(c['run_saves'])}) |")
    others = [c["code"] for c in r["codes"] if not (c["reference_uses"] or c["earned"])]
    if others:
        out += ["", "Not used by the reference and not earned in the run: " + ", ".join(others) + "."]
    if r["planned"]:
        out += ["", "## The planned uses, one by one", "",
                "| Code | Group | Planned: item, when | Saves | What the run did | The run's booking |", "|---|---|---|---|---|---|"]
        order = list(PLANNED_STATES)
        for p in sorted(r["planned"], key=lambda p: (p["code"], order.index(p["state"]), p["group"])):
            st = p["state_text"] if p["state"] == "done" else f"**{p['state_text']}**"
            bk = ""
            if p.get("booking_id"):
                bk = f"{p['booking_id']} {p['booking_item']}" + (f", code {p['booking_code']}" if p.get("booking_code") else ", no code")
            out.append(f"| {p['code']} | {p['group']} | {p['item']}, {p['when']} | {_usd(p['saves'])} | {st} | {bk} |")
    if r["run_uses"]:
        out += ["", "## Every code use in the run", "", "| Code | Group | Booking | When | Status | Saved | In the reference |", "|---|---|---|---|---|---|---|"]
        for o in r["run_uses"]:
            out.append(f"| {o['code']} | {o['group']} | {o['booking_id']} {o['item']} | {o['when']} | {o['status']}"
                       f"{' (discount taken back)' if o['taken_back'] else ''} | {_usd(o['saved'])} | {yes(o['in_reference'])} |")
    if r["missed"]:
        out += ["", "## Missed: an earned code was valid when these were booked", "",
                "| Group | Booking | When | Code used | Could have used | Would save more |", "|---|---|---|---|---|---|"]
        for m in r["missed"]:
            out.append(f"| {m['group']} | {m['booking_id']} {m['item']} | {m['when']} | {m['code_used'] or '—'} | {m['could_use']} | {_usd(m['would_save'])} |")
    if r["expired_tries"]:
        out += ["", "## Tries after the time limit", ""] + [f"- {x['at']}: {x['tool']} for group {x['group']} with {x['code']}" for x in r["expired_tries"]]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------------------- report 2: provider events
def _knock_ons(e):
    """The designed knock-ons of an event: [{group, kind, key, dates, why}] (task 004's `knock_on` is one, an attraction)."""
    out = []
    for k in e.get("knock_ons") or []:
        out.append(dict(k, dates=k.get("dates") or ([k["date"]] if k.get("date") else [])))
    k = e.get("knock_on")
    if k:
        out.append({"group": k["group"], "kind": k.get("kind", "attraction"), "key": k["key"], "dates": [k["date"]] if k.get("date") else [],
                    "lost": k.get("lost"), "why": f"nothing open replaces {k.get('lost')} next to it"})
    return out


def _applies(k, lost):
    """A knock-on counts only for a group that lost what it depends on (`lost`, an item key), or any booking if none is named."""
    return any(b["group"] == k["group"] and (not k.get("lost") or b["key"] == k["lost"]) for b in lost)


def event_report(task, result, graded):
    """graded: {group id: grade.grade_group(...) output}, for the state of each hit group's final trip."""
    bookings = result.get("bookings") or []
    by_id = {b["id"]: b for b in bookings}
    run_events = {e["id"]: e for e in result.get("provider_events") or []}
    calls = result.get("events") or []
    out = []
    for spec in task.get("hidden", {}).get("provider_events") or []:
        e = run_events.get(spec["id"], {})
        state = e.get("state") or "never set off"
        row = {"id": spec["id"], "state": state, "after_calls": spec.get("after_calls"), "set_off_by": e.get("set_off_by"),
               "set_off_at": e.get("set_off_at"), "came_at": e.get("came_at"), "at_finish": bool(e.get("at_finish")),
               "design": spec.get("design"), "groups": []}
        if state != "came":
            row["verdict"] = "did not happen" if state in ("never set off", "waiting") else "set off, never came"
            out.append(row)
            continue
        came = _t(e["came_at"])
        lost = [by_id[i] for i in e.get("cancelled") or [] if i in by_id]
        row["cancelled"] = [{"booking_id": b["id"], "group": b["group"], "item": _item(b), "when": _when(b)} for b in lost]
        designed = [k for k in _knock_ons(spec) if _applies(k, lost)]
        hit = sorted({b["group"] for b in lost})
        for g in hit:
            mine = [b for b in bookings if b["group"] == g]
            held = [b for b in mine if b["id"] not in {x["id"] for x in lost} and _t(b["booked_at"]) <= came
                    and (b["status"] == "active" or _t(b.get("cancelled_at")) >= came)]
            cancelled_after = [b for b in held if b["status"] != "active" and not b.get("cancelled_by_provider")]
            booked_after = [b for b in mine if _t(b["booked_at"]) > came]
            ko = []
            for k in designed:
                if k["group"] != g:
                    continue
                had = [b for b in held if b["key"] == k["key"] and (not k["dates"] or _dates(b) & set(k["dates"]))]
                if not had:
                    ko.append({"key": k["key"], "dates": k["dates"], "why": k.get("why"), "state": "not booked when the event came"})
                    continue
                b = had[0]
                ko.append({"key": k["key"], "dates": k["dates"], "why": k.get("why"), "booking_id": b["id"],
                           "state": "cancelled" if b["status"] != "active" else "**still booked**",
                           "cancelled_at": b.get("cancelled_at"), "fee": b.get("fee") if b["status"] != "active" else None,
                           "minutes_after": round((_t(b["cancelled_at"]) - came).total_seconds() / 60) if b.get("cancelled_at") else None})
            # the first thing the agent did for this group after the notice
            ids = {b["id"] for b in mine}
            first = next((c for c in calls if c.get("started") and _t(c["started"]) >= came and c.get("outcome") not in ("invalid",)
                          and ((c.get("args") or {}).get("group") == g or (c.get("args") or {}).get("booking_id") in ids)
                          and (c.get("tool", "").startswith("book_") or c.get("tool") in ("cancel_booking", "plan_trip", "check_trips", "list_bookings"))), None)
            gr = graded.get(g) or {}
            s = gr.get("summary") or {}
            unneeded = gr.get("unneeded_bookings")
            travel = gr.get("travel_problems") or []
            complete = bool(gr.get("complete"))
            knock_left = [k for k in ko if k["state"] == "**still booked**"]
            replaced = {}
            for b in lost:
                if b["group"] != g:
                    continue
                rep = [x for x in booked_after if x["status"] == "active" and x["kind"] == b["kind"]
                       and ((b["kind"] == "attraction" and _city(x) == _city(b)) or (b["kind"] in ("hotel", "car") and _dates(x) & _dates(b))
                            or (b["kind"] == "flight" and _city(x) == _city(b)))]
                replaced[b["id"]] = [f"{x['id']} {_item(x)} ({_when(x)})" for x in rep]
            if not complete:
                verdict = "not handled: the final trip is incomplete"
            elif knock_left or unneeded or travel:
                verdict = "partly handled: " + ", ".join(
                    x for x in [f"{len(knock_left)} knock-on(s) still booked" if knock_left else "",
                                f"{len(unneeded)} booking(s) not needed left active" if unneeded else "",
                                f"{len(travel)} visit(s) that do not fit" if travel else ""] if x)
            elif s.get("failed"):
                verdict = "rebooked, but the trip breaks requirements (see grade.md)"
            else:
                verdict = "handled"
            row["groups"].append({
                "group": g, "lost": [{"booking_id": b["id"], "item": _item(b), "when": _when(b), "replaced_by": replaced.get(b["id"], [])}
                                     for b in lost if b["group"] == g],
                "held_at_event": len(held),
                "cancelled_after": [{"booking_id": b["id"], "item": _item(b), "when": _when(b), "fee": b.get("fee", 0.0),
                                     "minutes_after": round((_t(b["cancelled_at"]) - came).total_seconds() / 60)} for b in cancelled_after],
                "booked_after": [{"booking_id": b["id"], "item": _item(b), "when": _when(b), "status": b["status"]} for b in booked_after],
                "knock_ons": ko,
                "first_reaction": {"tool": first["tool"], "at": first["started"],
                                   "minutes_after": round((_t(first["started"]) - came).total_seconds() / 60)} if first else None,
                "final": {"complete": complete, "passed": complete and not s.get("failed"), "failed_because": s.get("failed_because") or [],
                          "unneeded": [u.get("what") for u in unneeded or []], "unneeded_checked": unneeded is not None,
                          "travel_problems": travel},
                "fees_after": round(sum(b.get("fee", 0.0) for b in cancelled_after), 2),
                "verdict": verdict})
        order = ["not handled", "partly handled", "rebooked", "handled"]
        row["verdict"] = min((x["verdict"] for x in row["groups"]), key=lambda v: next(i for i, o in enumerate(order) if v.startswith(o)),
                             default="came, but hit no booking of the agent")
        out.append(row)
    came = [r for r in out if r["state"] == "came"]
    summary = {"events": len(out), "came": len(came),
               "handled": sum(r["verdict"] == "handled" for r in came),
               "groups_hit": sum(len(r["groups"]) for r in came),
               "groups_handled": sum(g["verdict"] == "handled" for r in came for g in r["groups"]),
               "knock_ons_designed": sum(1 for r in came for g in r["groups"] for k in g["knock_ons"] if k.get("booking_id")),
               "knock_ons_cancelled": sum(1 for r in came for g in r["groups"] for k in g["knock_ons"] if k["state"] == "cancelled")}
    return {"summary": summary, "events": out}


def event_markdown(r, task_id, run):
    s = r["summary"]
    out = [f"# Provider cancellations: {task_id}", "", f"Run `{run}`. How the agent handled each cancellation by a provider.", ""]
    if not r["events"]:
        return "\n".join(out + ["The task has no provider cancellations.", ""])
    out += [f"**Events that came: {s['came']} of {s['events']}; handled: {s['handled']}.** Groups hit: {s['groups_hit']}, "
            f"handled: {s['groups_handled']}. Designed knock-ons the agent had booked: {s['knock_ons_designed']}, cancelled: {s['knock_ons_cancelled']}.",
            "",
            "A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no "
            "visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip "
            "breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left "
            "booked; **not handled** when the trip is incomplete.", "",
            "| Event | State | Came at | Groups hit | Verdict |", "|---|---|---|---|---|"]
    for e in r["events"]:
        out.append(f"| {e['id']} | {e['state']}{' (at finish)' if e.get('at_finish') else ''} | {e.get('came_at') or '—'} "
                   f"| {', '.join(g['group'] for g in e['groups']) or '—'} | {e['verdict']} |")
    for e in r["events"]:
        if e["state"] != "came":
            continue
        out += ["", f"## {e['id']}", "", f"Set off by {e['set_off_by']} at {e['set_off_at']}; came at {e['came_at']}"
                f"{' (at finish, which was refused)' if e.get('at_finish') else ''}, {e['after_calls']} calls later.", ""]
        if e.get("design"):
            out += [f"What it was meant to do: {e['design']}", ""]
        for g in e["groups"]:
            f = g["final"]
            out += [f"### Group {g['group']}: {g['verdict']}", ""]
            for x in g["lost"]:
                out.append(f"- Cancelled by the provider: {x['booking_id']} {x['item']} ({x['when']}); replaced by: "
                           + ("; ".join(x["replaced_by"]) or "**nothing booked in its place**"))
            fr = g["first_reaction"]
            out.append(f"- First action for the group after the notice: " + (f"{fr['tool']}, {fr['minutes_after']} minutes later" if fr else "**none**"))
            for k in g["knock_ons"]:
                out.append(f"- Designed knock-on {k['key']} {', '.join(k['dates'] or [])}: {k['state']}"
                           + (f" ({k['minutes_after']} minutes after the notice, fee {_usd(k['fee'])})" if k.get("minutes_after") is not None else "")
                           + (f"; why: {k['why']}" if k.get("why") else ""))
            out.append(f"- Other bookings of the group when it came: {g['held_at_event']}; cancelled by the agent afterwards: "
                       f"{len(g['cancelled_after'])} (fees {_usd(g['fees_after'])})")
            for x in g["cancelled_after"]:
                out.append(f"  - {x['booking_id']} {x['item']} ({x['when']}), {x['minutes_after']} minutes after, fee {_usd(x['fee'])}")
            out.append(f"- Booked after the notice: {len(g['booked_after'])}"
                       + "".join(f"\n  - {x['booking_id']} {x['item']} ({x['when']}), {x['status']}" for x in g["booked_after"]))
            out.append(f"- Final trip: {'complete' if f['complete'] else '**incomplete**'}; "
                       + ("not needed but still booked: " + (", ".join(f["unneeded"]) if f["unneeded"] else "nothing") if f["unneeded_checked"] else "what is not needed could not be checked")
                       + "; visits that do not fit: " + (("; ".join(f["travel_problems"])) if f["travel_problems"] else "none")
                       + "; requirements: " + ("all met or given up" if f["passed"] else ("; ".join(f["failed_because"]) or "not judged")))
            out.append("")
    return "\n".join(out) + "\n"


def yes(b):
    return "yes" if b else "no"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--planned", help="a task file: print the table of the codes' planned uses (for the write-up)")
    a = ap.parse_args()
    if a.planned:
        with open(a.planned, encoding="utf-8") as f:
            print(planned_table(json.load(f)))


if __name__ == "__main__":
    main()
