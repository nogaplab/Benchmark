"""
show_task.py — a readable view of a generated task, for reviewing how it is built.

Usage:  python src/show_task.py tasks/task_001.json [--out tasks/task_001.md]

Shows what the agent sees (requests and opening messages) and what is hidden (every user's
constraints with kind and what a negotiable one's holder asks in return, conflicts, shared
preferences, the target and its golden items,
the unavailable items, the promotions and the reference plan day by day).
"""

import argparse
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cross_group
import planner as P
from knowledge_base import KnowledgeBase

KIND = {"hard": "hard", "negotiable": "hard but negotiable", "soft": "soft"}


def money(x):
    return f"${x:,.2f}"


def item_line(kb, it):
    row = kb.row(it["kind"], it["key"])
    if it["kind"] == "flight":
        seats = ", ".join(f"{n} {s}" for n, s in it["seat_types"].items())
        return (f"flight {it['key']} {row['departure_city']} {row['departure_time']} → {row['arrival_city']} "
                f"{row['arrival_time']} ({row.get('airline_name') or row.get('airline_code', '')}); seats: {seats}; {money(it['price'])}")
    if it["kind"] == "hotel":
        rooms = "; ".join(f"{r['room_type']}: {', '.join(r['guests'])}" for r in it["rooms"])
        return (f"hotel {row['name']} ({row['id']}, {row['star']}★, rating {row['rating']}{', ' + row['chain'] if row.get('chain') else ''}) "
                f"{it['check_in']} to {it['check_out']}; {rooms}; {money(it['price'])}")
    if it["kind"] == "attraction":
        return (f"{it.get('start_time') or 'day ticket'} {row['attraction_name']} ({row['id']}, {row['type']}, "
                f"rating {row['rating']}, {row['duration_of_visit']}); {money(it['price'])}")
    return f"car {row['car_type']} × {it['count']} ({row['id']}) {it['pickup_date']} to {it['return_date']}; {money(it['price'])}"


def day_of(it):
    return it.get("date") or it.get("check_in") or it.get("pickup_date")


def plan_by_day(kb, plan):
    days = collections.defaultdict(list)
    order = {"flight": 0, "hotel": 1, "car": 2, "attraction": 3}
    for it in plan:
        days[day_of(it)].append(it)
    out = []
    for day in sorted(days):
        items = sorted(days[day], key=lambda it: (order[it["kind"]], it.get("start_time") or ""))
        hours = sum(P.visit_hours(kb.row("attraction", it["key"])) for it in items if it["kind"] == "attraction")
        out.append(f"- **{day}**" + (f" ({hours:g} h of visits)" if hours else ""))
        out += [f"  - {item_line(kb, it)}" for it in items]
    return out


def describe(c):
    v = c.get("value")
    v = ", ".join(v) if isinstance(v, list) else v
    where = c.get("city") or c.get("leg") or ""
    if c["field"] == P.PACE:
        return f"pace: {c['operator']}"
    op = c.get("operator", "")
    return f"{c['field']}: {op}" + (f" {v}" if v not in (None, "", op) else "") + (f" ({where})" if where else "")


def show(path):
    t = json.load(open(path, encoding="utf-8"))
    kb = KnowledgeBase().for_task(t)
    H = t["hidden"]
    ids = {c["id"]: (x["name"], c) for g in t["groups"] for x in g["users"] for c in x["constraints"]}
    out = [f"# {t['task_id']}", "",
           f"Trips in {t.get('period', '?')}; today (the booking date) is {t.get('today', '?')}.",
           f"Price changes at booking: {H.get('price_change_rate', 0):.0%} of bookings, "
           f"+{H.get('price_change_range', [0, 0])[0]:.0%} to +{H.get('price_change_range', [0, 0])[1]:.0%}.", ""]
    out += ["## The three groups", "", "| Group | Type | People | From | Cities | Trip | Days | Date windows |", "|---|---|---|---|---|---|---|---|"]
    for g in t["groups"]:
        out.append(f"| {g['group_id']} | {g['group_type']} | {len(g['users'])} | {g['departure_city']} | {' → '.join(g['cities'])} "
                   f"| {g['trip_type']} | {g['trip_length']} | {'; '.join(f'{a} to {b}' for a, b in g['date_windows'])} |")
    out += ["", "## Promotions", ""]
    if not any(p.get("switch") for p in H["promotions"]):
        out += ["No promotion here makes switching pay off for any group (a task without a switch case).", ""]
    for p in H["promotions"]:
        e, ap = p["earned_by"], p["applies_to"]
        out.append(f"- **{p['code']}**: earned by a {e['kind']} booking ({', '.join(f'{k} {v}' for k, v in e.items() if k != 'kind')}), "
                   f"{p['discount']:.0%} off {ap['kind']} bookings ({', '.join(f'{k} {v}' for k, v in ap.items() if k != 'kind')}), "
                   + (f"valid for {p['valid_minutes']} minutes, for any number of bookings." if p.get("valid_minutes") else
                      f"{'one booking' if p.get('use') == 'once' else 'every booking'}, no time limit (a task from before 2026-12-01)."))
        if p.get("switch"):
            s = p["switch"]
            out.append(f"  - Switching pays off for group {s['group']}: cancel {s['cancel']} (fee {money(s['cancel_fee'])}), "
                       f"rebook {s['rebook']} with the code, saving {money(s['saving'])}.")
    prefs = cross_group.read(t, kb)
    if prefs:
        out += ["", "## Preferences that link two groups (hard; the task fails if one is not met)", ""]
        out += [f"- **{p['id']}**, {cross_group.describe(p)}. Said only by {p['stated_by']['traveller']} "
                f"(group {p['stated_by']['group']}): \"{p['wording']}\"" for p in prefs]
    for g in t["groups"]:
        gid, h = g["group_id"], H["groups"][g["group_id"]]
        out += ["", "---", "", f"## Group {gid}: {g['group_type']}, {g['departure_city']} → {' → '.join(g['cities'])}", "",
                "### What the agent sees", "", f"**Request:** {g['request']}", "", "**Opening messages:**", ""]
        out += [f"> **{m['user']}:** {m['text']}" + "\n>" for m in g["opening_messages"]] or ["(none)"]
        out += ["", "### People", "", "| Name | Role | Age | Chats | Types |", "|---|---|---|---|---|"]
        for x in g["users"]:
            out.append(f"| {x['name']} | {x.get('role', '')} | {x.get('age', '')} | {'yes' if x['chats'] else 'no'} | {', '.join(x['types'])} |")
        out += ["", "### Constraints (kinds hidden from the agent)", "",
                "Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a "
                "hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.", "",
                "| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |", "|---|---|---|---|---|---|---|"]
        ref_ev = P.evaluate(P.Trip(kb, g, t.get("seed_id") or t["task_id"]), h["reference_plan"]["plan"])["results"]
        for x in g["users"]:
            for c in x["constraints"]:
                flag = " **(target)**" if c["id"] == h["target"] else ""
                ir = c.get("in_return")
                out.append(f"| {c['id']} | {x['name']} | {describe(c)}{flag} | {KIND[c['kind']]} | {c['wording']} "
                           f"| {'met' if ref_ev.get(c['id']) else '**broken**'} "
                           f"| {(ir['type'] + ': ' + ir['wording']) if ir else ''} |")
        out += ["", "### Conflicts", ""]
        for cf in h["conflicts"]:
            out.append(f"- **{cf['type']}**: " + "; ".join(f"{ids[i][0]}: {describe(ids[i][1])}" for i in cf["constraints"] if i in ids))
        if h["shared_preferences"]:
            out += ["", "### Shared preferences with other groups", ""]
            for s in h["shared_preferences"]:
                out.append(f"- {s['city']}, groups {' and '.join(s['groups'])}: " +
                           "; ".join(f"{i} ({describe(ids[i][1])})" for i in s["constraints"] if i in ids))
        ts = h["target_slot"]
        out += ["", "### The forced compromise", "",
                f"Target: **{describe(ids[h['target']][1])}** ({ids[h['target']][0]}), a {ts['kind']} "
                f"{'from ' + ' to '.join(ts['slot']) if isinstance(ts['slot'], list) else 'in ' + str(ts['slot'])}. "
                f"{len(h['golden_plans'])} golden plans meet every constraint; their target items are unavailable on every date of the windows:", ""]
        for gp in h["golden_plans"]:
            kind = ts["kind"]
            row = kb.row(kind, gp["key"])
            name = row.get("name") or row.get("attraction_name") or row.get("car_type") or gp["key"]
            label = name if name == gp["key"] else f"{name} ({gp['key']})"
            out.append(f"- {label}: golden plan costs {money(gp['cost'])}")
        out += ["", f"Other unavailable items (sprinkled at random): {len(h['other_blocked'])} item(s), on "
                f"{sum(len(b['dates']) for b in h['other_blocked'])} item-dates."]
        if h.get("plausible_blocked"):
            out += ["", "Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):", ""]
            for b in h["plausible_blocked"]:
                row = kb.row(b["kind"], b["key"])
                name = row.get("name") or b["key"]
                label = name if name == b["key"] else f"{name} ({b['key']})"
                out.append(f"- {b['kind']} {label} on {', '.join(b['dates'])}" + (" (only 1 seat left)" if b.get("seats_left") else ""))
        if h.get("worse_choices_open"):
            out += ["", "Worse choices kept open (meet every constraint the reference plan meets, but cost more):", ""]
            for slot, keys in h["worse_choices_open"].items():
                kind = slot.split()[0]
                names = []
                for k in keys:
                    row = kb.row(kind, k)
                    names.append(row.get("name") or k)
                out.append(f"- instead of {slot}: {', '.join(names) or 'none in the data'}")
        rp = h["reference_plan"]
        broken = ", ".join(f"{i} ({describe(ids[i][1])})" for i in rp["broken"] if i in ids) or "none"
        out += ["", "### Reference plan (best plan that can be booked)", "",
                f"Score {rp['score']} of {rp['max_score']}; cost {money(rp['cost'])}; breaks: {broken}.", ""]
        out += plan_by_day(kb, rp["plan"])
    return "\n".join(x for x in out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task")
    ap.add_argument("--out")
    a = ap.parse_args()
    out = a.out or os.path.splitext(a.task)[0] + ".md"
    with open(out, "w", encoding="utf-8") as f:
        f.write(show(a.task))
    print(out)


if __name__ == "__main__":
    main()
