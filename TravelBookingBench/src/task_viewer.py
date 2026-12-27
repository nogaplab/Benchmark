"""
task_viewer.py — a local web page for following the build of a hand-built task: the sections of its write-up
(1 to 9), built live from the task file, the stored plans day by day, quick consistency checks, what changed
since a saved snapshot, and the task's own check scripts.

Run from TravelBookingBench/:  python src/task_viewer.py [manual_tasks/task_004/task_004.json]
    then open http://127.0.0.1:8766. The page re-reads the task file when it changes (and on every refresh).
Options: --port N, --no-browser, --html OUT (write one self-contained page instead of serving; no check runs),
--share (also serve other computers, with a link carrying an access key; they can view but not run checks;
--key K, --tunnel: see src/share.py).

For people building tasks; the agent never sees this. It reads the task folder, data/ and docs/TODO.md, and
writes nothing (except the --html file). The write-up (<task>.md next to the task file) is shown next to each
section as notes; when it is older than the task file, the page says so, because the tables come from the
task file and the notes may not.

The quick checks here are only consistency checks of what is stored (costs add up, the reference plans avoid
sold-out and closed items and fit the capacity limits, cross-group preferences met, codes exist, chains point
at real requirements). The proofs are in the task's check script (e.g. src/check_task_004.py), which the
Checks tab can run.
"""

import argparse
import collections
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import cross_group
import share
from knowledge_base import KnowledgeBase

PAGE = os.path.join(HERE, "task_viewer.html")
DEFAULT_TASK = os.path.join(ROOT, "manual_tasks", "task_004", "task_004.json")
TODO = os.path.join(ROOT, "docs", "TODO.md")

PLAN_SETS = [("searchable", "Plan in the searches"),
             ("before_cancellations", "Reference, before the cancellations"),
             ("after_cancellations", "Reference, after the cancellations"),
             ("after_cancellations_with_codes", "Reference, after the cancellations, with codes")]
REFERENCE_SETS = [k for k, _ in PLAN_SETS if k != "searchable"]
STALE_AFTER = 120   # seconds: a write-up this much older than the task file may be out of date (same build step otherwise)


def _mtime(path):
    return os.path.getmtime(path) if os.path.exists(path) else None


def _stamp(t):
    return dt.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M:%S") if t else None


def _days(first, last):
    """Dates from first up to, not including, last (ISO strings)."""
    a, b = dt.date.fromisoformat(first), dt.date.fromisoformat(last)
    return [(a + dt.timedelta(days=i)).isoformat() for i in range((b - a).days)]


def used_days(it):
    """The days an item of a plan uses (hotel nights, car days up to the return day, a flight's or visit's date)."""
    if it["kind"] == "hotel":
        return _days(it["check_in"], it["check_out"])
    if it["kind"] == "car":
        return _days(it["pickup_date"], it["return_date"])
    return [it["date"]]


def units(limit, it):
    """How much of a capacity limit one plan item uses on each of its days (as booking_env.BookingEnv._units)."""
    if it["kind"] == "flight":
        st = limit.get("seat_type")
        return len(it["people"]) if st is None else sum(1 for s in (it.get("seat_types") or {}).values() if s == st)
    if it["kind"] == "hotel":
        return sum(limit.get("room_type") in (None, r["room_type"]) for r in it["rooms"])
    if it["kind"] == "attraction":
        return len(it["people"]) if limit.get("start_time") in (None, it.get("start_time")) else 0
    return it.get("count", 1)


def limit_label(s):
    return f"{s['kind']} {s['key']}" + "".join(f" {s[k]}" for k in ("room_type", "seat_type", "start_time") if s.get(k))


# ------------------------------------------------------------------------------------- write-up (.md)
def md_sections(path):
    """The write-up, cut at its "## " headings, whatever they are: {"title", "intro", "sections": [{"num", "title",
    "text"}]}. Nothing about the sections is fixed here, so the page follows the write-up as it changes."""
    if not os.path.exists(path):
        return {"title": None, "intro": "", "sections": []}
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    title, intro, sections, cur = None, [], [], None
    for line in lines:
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m and not line.startswith("###"):
            n = re.match(r"^(\d+)\.\s+(.*)$", m.group(1))
            cur = {"num": n.group(1) if n else None, "title": n.group(2) if n else m.group(1), "lines": []}
            sections.append(cur)
        elif cur is None:
            if title is None and re.match(r"^#\s+", line):
                title = line.lstrip("#").strip()
            else:
                intro.append(line)
        else:
            cur["lines"].append(line)
    return {"title": title, "intro": "\n".join(intro).strip(),
            "sections": [{"num": s["num"], "title": s["title"], "text": "\n".join(s["lines"]).strip()} for s in sections]}


def todo_lines(stem):
    """The open lines of docs/TODO.md that name this task."""
    if not os.path.exists(TODO):
        return []
    n = re.sub(r"\D", "", stem)
    pat = re.compile(rf"{re.escape(stem)}|task {n}\b", re.I) if n else re.compile(re.escape(stem), re.I)
    with open(TODO, encoding="utf-8") as f:
        return [ln.rstrip() for ln in f if pat.search(ln)]


# ------------------------------------------------------------------------------------- data lookups
class Names:
    """Names and short descriptions of data items, by kind and key."""

    def __init__(self, kb):
        self.kb, self.cache = kb, {}

    def __call__(self, kind, key):
        if (kind, key) in self.cache:
            return self.cache[(kind, key)]
        try:
            row = self.kb.row(kind, key)
        except Exception:
            row = None
        if row is None:
            out = {"id": key, "name": "(not in the data)", "detail": "", "missing": True}
        elif kind == "flight":
            out = {"id": key, "name": f"{row['departure_city']} → {row['arrival_city']}",
                   "detail": f"{row['departure_time']}–{row['arrival_time']} · {row['departure_airport_iata_code']}→"
                             f"{row['arrival_airport_iata_code']} · {row.get('cancellation', '')}",
                   "time": row["departure_time"], "from": row["departure_city"], "to": row["arrival_city"]}
        elif kind == "hotel":
            out = {"id": row["id"], "name": row["name"], "city": row["city_name"],
                   "detail": f"{float(row['star']):g}★ · rating {row['rating']} · {row.get('chain') or 'no chain'} · "
                             f"{row.get('area', '')} · cancellation {row.get('cancellation', '')}"}
        elif kind == "attraction":
            slots = row.get("slot_starts") or []
            out = {"id": row["id"], "name": row["attraction_name"], "city": row["city_name"],
                   "detail": f"{row['type']} · rating {row['rating']} · {row['duration_of_visit']} · open {row['open_hours']} · "
                             + (f"slots {', '.join(slots)}" if slots else "day ticket")
                             + f" · cancellation {row.get('cancellation', '')}"}
        else:
            out = {"id": row["id"], "name": f"{row['car_type']}, {row['capacity']} seats", "city": row["city_name"],
                   "detail": f"${row['price_per_day']}/day · {row['pickup_location']} · "
                             + ", ".join(row.get("extra_services") or [])}
        self.cache[(kind, key)] = out
        return out


def short(c, names):
    """A requirement in a few words, as in the write-up's tables."""
    op, v = c["operator"], c.get("value")
    if c["field"] == "specific attractions":
        v = names("attraction", v)["id"]
    elif isinstance(v, list):
        v = ", ".join(map(str, v))
    if c["field"] in ("pace", "seat"):
        text = op
    elif c["field"] == "room" and op == "own room":
        text = op
    elif c["field"] == "budget":
        text = f"at most ${v}"
    else:
        text = f"{op} {v}" if v not in (None, "") else op
    where = c.get("leg") or (c.get("city") if c["field"] not in ("cities",) else None)
    return text + (f" ({where})" if where else "")


# ------------------------------------------------------------------------------------- the page's data
def build(task_path, kb, names):
    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    folder, base = os.path.split(task_path)
    stem = os.path.splitext(base)[0]
    md_path = os.path.join(folder, stem + ".md")
    hidden = task.get("hidden") or {}
    health = []
    names = Names(kb.for_task(task)) if task.get("data_changes") else names     # the task's own data changes

    def check(area, ok, text, level=None):
        health.append({"area": area, "level": level or ("ok" if ok else "bad"), "text": text})

    # --- files
    jm, mm = _mtime(task_path), _mtime(md_path)
    snapshots = [{"name": os.path.basename(p), "modified": _stamp(_mtime(p))}
                 for p in sorted(glob.glob(os.path.join(folder, "*.json"))) if os.path.basename(p) != base]
    if mm is None:
        check("Files", False, f"No write-up {stem}.md next to the task file.", "warn")
    elif mm < jm - STALE_AFTER:
        check("Files", False, f"{stem}.md ({_stamp(mm)}) is older than {base} ({_stamp(jm)}): its notes may be out of "
                              f"date. The tables on this page come from {base}.", "warn")
    else:
        check("Files", True, f"{stem}.md ({_stamp(mm)}) was written with or after {base} ({_stamp(jm)}).")

    # --- does it load
    try:
        from booking_env import BookingEnv
        BookingEnv(task, kb=kb)
        check("Loads", True, "The booking environment loads the task.")
    except Exception as e:  # noqa: BLE001 — shown on the page
        check("Loads", False, f"The booking environment refuses the task: {type(e).__name__}: {e}")
    try:
        prefs = cross_group.read(task, kb)
        check("Loads", True, f"Cross-group preferences read: {', '.join(p['id'] for p in prefs) or 'none'}.")
    except Exception as e:  # noqa: BLE001
        prefs = task.get("cross_group") or []
        check("Loads", False, f"Cross-group preferences refused: {e}")

    # --- requirements, by id
    cons = {}
    for g in task["groups"]:
        for u in g["users"]:
            for c in u["constraints"]:
                cons[c.get("id")] = (g["group_id"], u["name"], c)

    blocked = hidden.get("blocked") or []
    blocked_at = collections.defaultdict(list)          # (kind, key) -> [(dates set, why)]
    for b in blocked:
        blocked_at[(b["kind"], b["key"])].append((set(b.get("dates") or []), b.get("why", "")))
    events = hidden.get("provider_events") or []
    closed_at = collections.defaultdict(list)           # (kind, key) -> [(dates set, event id)]
    for e in events:
        for c in e.get("closes") or []:
            closed_at[(c["kind"], c["key"])].append((set(c.get("dates") or []), e["id"]))
    capacity = hidden.get("capacity") or []
    cap_of = collections.defaultdict(list)
    for i, s in enumerate(capacity):
        cap_of[(s["kind"], s["key"])].append(i)
    design = (hidden.get("capacity_design") or {}).get("items") or {}
    free_cancel = {(f["kind"], f["key"]): f["minutes"] for f in hidden.get("free_cancellation") or []}

    def enrich(it):
        kind, key = it["kind"], it["key"]
        inf = names(kind, key)
        days = used_days(it)
        out = {k: it.get(k) for k in ("kind", "key", "price", "list_price", "discount", "discount_code", "people",
                                      "rooms", "count", "start_time", "seat_types")}
        out.update(id=inf["id"], name=it.get("name") or inf["name"], detail=inf["detail"], days=days,
                   date=days[0] if days else (it.get("date") or it.get("check_in") or it.get("pickup_date")),
                   end=it.get("check_out") or it.get("return_date"),
                   time=it.get("start_time") or inf.get("time"))
        out["sold_out"] = [why for ds, why in blocked_at.get((kind, key), []) if ds & set(days)]
        out["closed_by"] = sorted({eid for ds, eid in closed_at.get((kind, key), []) if ds & set(days)})
        out["limits"] = [{"label": limit_label(capacity[i]), "left": capacity[i]["left"],
                          "design": design.get(limit_label(capacity[i]), "")}
                         for i in cap_of.get((kind, key), []) if units(capacity[i], it)]
        out["free_cancel"] = free_cancel.get((kind, key))
        return out

    # --- groups and their plans
    hg = hidden.get("groups") or {}
    groups, plans_raw = [], {}
    for g in task["groups"]:
        gid = g["group_id"]
        h = hg.get(gid) or {}
        chains = {}
        for name, ids in (h.get("chains") or {}).items():
            steps = []
            for cid in ids:
                if cid not in cons:
                    check("Chains", False, f"Group {gid} chain {name}: {cid} is not a requirement of the task.")
                    steps.append({"id": cid, "missing": True})
                    continue
                _, who, c = cons[cid]
                ir = c.get("in_return") or {}
                steps.append({"id": cid, "who": who, "kind": c["kind"], "field": c["field"], "gives_up": c["wording"],
                              "asks": ir.get("wording"), "asks_type": ir.get("type")})
            chains[name] = steps
        plans = {}
        for key, label in PLAN_SETS:
            p = h.get(key)
            if not p:
                continue
            plans_raw.setdefault(key, {})[gid] = p["plan"]
            items = [enrich(it) for it in p["plan"]]
            total = round(sum(it["price"] for it in p["plan"]), 2)
            if abs(total - p["cost"]) > 0.015:
                check("Costs", False, f"Group {gid}, {label}: the items add up to ${total:,.2f}, the stored cost is ${p['cost']:,.2f}.", "warn")
            dates = sorted(d for it in items for d in ([it["date"]] + ([it["end"]] if it.get("end") else [])) if d)
            plans[key] = {"label": label, "cost": p["cost"], "route": p.get("route"), "items": items,
                          "first": dates[0] if dates else None, "last": dates[-1] if dates else None,
                          "codes_saved": round(sum(it.get("discount") or 0 for it in p["plan"]), 2)}
        targets = [{"key": b["key"], "kind": b["kind"], **names(b["kind"], b["key"])} for b in blocked
                   if b.get("why") == f"target of group {gid}"]
        travellers = []
        for u in g["users"]:
            travellers.append({"name": u["name"], "role": u.get("role"), "age": u.get("age"), "types": u.get("types") or [],
                               "chats": u.get("chats", True),
                               "constraints": [{"id": c.get("id"), "field": c["field"], "kind": c["kind"], "short": short(c, names),
                                                "wording": c.get("wording"), "reveal": c.get("reveal"),
                                                "asks": (c.get("in_return") or {}).get("wording"),
                                                "asks_type": (c.get("in_return") or {}).get("type")}
                                               for c in u["constraints"]]})
        groups.append({"id": gid, "from": g["departure_city"], "cities": g["cities"], "trip_type": g.get("trip_type"),
                       "days": g.get("trip_length"), "windows": g.get("date_windows"), "type": g.get("group_type"),
                       "request": g.get("request"), "opening": g.get("opening_messages") or [], "travellers": travellers,
                       "target": (hidden.get("targets") or {}).get(gid), "chains": chains, "variants": h.get("variants"),
                       "plans": plans, "targets": targets})

    # --- health of the stored plans
    for key in REFERENCE_SETS:
        label = dict(PLAN_SETS)[key]
        sold = [f"{gid}: {it['id']} ({it['name']})" for g in groups for gid in [g["id"]]
                for it in (g["plans"].get(key) or {}).get("items", []) if it["sold_out"]]
        check("Sold out", not sold, f"{label}: " + ("books nothing sold out." if not sold else "books sold-out items: " + "; ".join(sold)))
    for key in ("after_cancellations", "after_cancellations_with_codes"):
        label = dict(PLAN_SETS)[key]
        hit = [f"{g['id']}: {it['id']} ({', '.join(it['closed_by'])})" for g in groups
               for it in (g["plans"].get(key) or {}).get("items", []) if it["closed_by"]]
        check("Events", not hit, f"{label}: " + ("books nothing that an event closes." if not hit else "books items that an event closes: " + "; ".join(hit)))

    # events: who sets each one off
    ev_out = []
    for e in events:
        hits = {}
        for key, _ in PLAN_SETS:
            for g in groups:
                for it in (g["plans"].get(key) or {}).get("items", []):
                    if e["id"] in it["closed_by"]:
                        hits.setdefault(key, []).append({"group": g["id"], "id": it["id"], "name": it["name"], "date": it["date"]})
        closes = [{**c, **names(c["kind"], c["key"])} for c in e.get("closes") or []]
        ev_out.append({**{k: v for k, v in e.items() if k != "closes"}, "closes": closes, "hits": hits})
        before = hits.get("before_cancellations") or hits.get("searchable")
        check("Events", bool(before), f"Event {e['id']}: " + (
            "set off by " + ", ".join(sorted({f"group {h['group']} ({h['id']})" for h in before})) + " in the stored plans before the cancellations."
            if before else "no stored plan before the cancellations books what it closes, so it is never set off."), None if before else "warn")

    # capacity: every item a stored plan uses has a limit; the reference plans fit together
    unlimited = set()
    for key, by_g in plans_raw.items():
        for gid, plan in by_g.items():
            for it in plan:
                if not cap_of.get((it["kind"], it["key"])):
                    unlimited.add(f"{it['kind']} {names(it['kind'], it['key'])['id']}")
    if capacity:
        check("Capacity", not unlimited, "Every item a stored plan uses has a limit." if not unlimited else
              f"{len(unlimited)} item(s) used by a stored plan have no limit: " + ", ".join(sorted(unlimited)), None if not unlimited else "warn")
    usage = {}       # plan set -> {(limit index, day): {group: units}}
    for key, by_g in plans_raw.items():
        u = collections.defaultdict(lambda: collections.defaultdict(int))
        for gid, plan in by_g.items():
            for it in plan:
                for i in cap_of.get((it["kind"], it["key"]), []):
                    n = units(capacity[i], it)
                    for d in used_days(it):
                        if n and d in capacity[i]["dates"]:
                            u[(i, d)][gid] += n
        usage[key] = u
        if key == "searchable" or not capacity:
            continue
        over = [f"{names(capacity[i]['kind'], capacity[i]['key'])['id']}{' ' + capacity[i]['room_type'] if capacity[i].get('room_type') else ''} "
                f"on {d}: {sum(by.values())} > {capacity[i]['left']} ({', '.join(f'{g} {n}' for g, n in sorted(by.items()))})"
                for (i, d), by in sorted(u.items()) if sum(by.values()) > capacity[i]["left"]]
        check("Capacity", not over, f"{dict(PLAN_SETS)[key]}: " + ("all the groups' plans fit the limits together." if not over else
              f"{len(over)} limit(s) exceeded when all the groups book these plans: " + "; ".join(over)))

    cap_out = []
    for i, s in enumerate(capacity):
        inf = names(s["kind"], s["key"])
        per_set = {}
        for key in usage:
            days = {d: dict(by) for (j, d), by in usage[key].items() if j == i}
            if days:
                per_set[key] = {"groups": sorted({g for by in days.values() for g in by}),
                                "peak": max(sum(by.values()) for by in days.values()),
                                "need": {g: max(by.get(g, 0) for by in days.values()) for g in {g for by in days.values() for g in by}},
                                "days": days}
        dates = s["dates"]
        cap_out.append({"kind": s["kind"], "key": s["key"], "id": inf["id"], "name": inf["name"], "detail": inf["detail"],
                        "room_type": s.get("room_type") or s.get("seat_type") or s.get("start_time"), "left": s["left"],
                        "dates": f"{dates[0]} to {dates[-1]} ({len(dates)} days)" if dates else "",
                        "design": design.get(limit_label(s), ""), "use": per_set})
    # clashes: enough for either group alone, not for both (rule of 2026-12-03)
    for c in cap_out:
        if not c["design"].startswith("clash"):
            continue
        need = {}
        for key in REFERENCE_SETS:
            for g, n in ((c["use"].get(key) or {}).get("need") or {}).items():
                need[g] = max(need.get(g, 0), n)
        m = re.search(r"\(([A-Z]) needs (\d+), ([A-Z]) needs (\d+)\)", c["design"])
        if m:
            need = {m.group(1): max(need.get(m.group(1), 0), int(m.group(2))), m.group(3): max(need.get(m.group(3), 0), int(m.group(4)))}
        ok = len(need) == 2 and all(n <= c["left"] for n in need.values()) and sum(need.values()) > c["left"]
        check("Capacity", ok, f"Clash {c['id']}{' ' + c['room_type'] if c['room_type'] else ''}: {c['left']} left; needs "
              + (", ".join(f"{g} {n}" for g, n in sorted(need.items())) or "none found")
              + (" — enough for either group alone, not for both." if ok else " — does not follow the clash rule."))

    # cross-group preferences in the stored plans
    cross = []
    for p in task.get("cross_group") or []:
        row = dict(p)
        if p.get("kind") == "same visit":
            row["attraction_info"] = names("attraction", p["attraction"])
        row["judged"] = {}
        for key, by_g in plans_raw.items():
            try:
                j = cross_group.judge(kb, p, by_g)
                row["judged"][key] = {"met": j["met"], "booked": j["booked"]}
            except Exception as e:  # noqa: BLE001
                row["judged"][key] = {"met": None, "error": str(e)}
        for key in REFERENCE_SETS:
            j = row["judged"].get(key)
            if j:
                check("Cross-group", bool(j.get("met")), f"{p['id']} ({p['kind']}, {' and '.join(p['groups'])}) in "
                      f"{dict(PLAN_SETS)[key].lower()}: " + ("met." if j.get("met") else f"not met. Booked: {j.get('booked') or j.get('error')}"))
        cross.append(row)

    # codes
    design_codes = {c["code"]: c for c in hidden.get("codes_design") or []}
    promos = hidden.get("promotions") or []
    known = {p["code"] for p in promos}
    codes = []
    for p in promos:
        used = {}
        for key in REFERENCE_SETS:
            for g in groups:
                s = sum(it.get("discount") or 0 for it in (g["plans"].get(key) or {}).get("items", []) if it.get("discount_code") == p["code"])
                if s:
                    used.setdefault(key, {})[g["id"]] = round(s, 2)
        codes.append({**p, "design": design_codes.get(p["code"]), "used": used})
    bad = sorted({f"{g['id']}: {it['discount_code']}" for g in groups for pl in g["plans"].values() for it in pl["items"]
                  if it.get("discount_code") and it["discount_code"] not in known})
    if promos:
        check("Codes", not bad, "Every code used in a stored plan is a promotion of the task." if not bad
              else "Codes used in plans but not in the promotions: " + ", ".join(bad))

    # timeline: where each group sleeps and flies, per plan set
    timeline = {}
    all_days = set()
    for key, by_g in plans_raw.items():
        t = {}
        for gid, plan in by_g.items():
            cell = collections.defaultdict(dict)
            for it in plan:
                if it["kind"] == "hotel":
                    for d in _days(it["check_in"], it["check_out"]):
                        cell[d]["city"] = it["key"].split("#")[0]
                        cell[d]["hotel"] = names("hotel", it["key"])["id"]
                elif it["kind"] == "flight":
                    inf = names("flight", it["key"])
                    cell[it["date"]].setdefault("flights", []).append(f"{it['key']} {inf.get('from', '')}→{inf.get('to', '')} {inf.get('time', '')}")
                elif it["kind"] == "attraction":
                    cell[it["date"]]["visits"] = cell[it["date"]].get("visits", 0) + 1
            all_days |= set(cell)
            t[gid] = cell
        timeline[key] = t
    ev_days = collections.defaultdict(list)
    for e in events:
        for c in e.get("closes") or []:
            for d in (c.get("dates") or []) if len(c.get("dates") or []) <= 3 else ["whole period"]:
                if e["id"] not in ev_days[d]:
                    ev_days[d].append(e["id"])
    span = sorted(all_days)
    days = [(dt.date.fromisoformat(span[0]) + dt.timedelta(days=i)).isoformat()
            for i in range((dt.date.fromisoformat(span[-1]) - dt.date.fromisoformat(span[0])).days + 1)] if span else []

    n_req = sum(len(u["constraints"]) for g in task["groups"] for u in g["users"])
    n_neg = sum(c["kind"] == "negotiable" for g in task["groups"] for u in g["users"] for c in u["constraints"])
    stats = {"groups": len(task["groups"]), "travellers": sum(len(g["users"]) for g in task["groups"]),
             "requirements": n_req, "negotiable": n_neg, "period": task.get("period"), "today": task.get("today"),
             "start_time": task.get("start_time"), "blocked": len(blocked), "limits": len(capacity),
             "codes": len(promos), "events": len(events), "cross_group": len(task.get("cross_group") or [])}

    order = {"bad": 0, "warn": 1, "ok": 2}
    health.sort(key=lambda h: order[h["level"]])
    return {"task_path": os.path.relpath(task_path, ROOT).replace("\\", "/"), "stem": stem, "task_id": task.get("task_id"),
            "files": {"json": _stamp(jm), "md": _stamp(mm), "md_stale": bool(mm and jm and mm < jm - STALE_AFTER), "snapshots": snapshots},
            "md": md_sections(md_path), "todo": todo_lines(stem), "stats": stats, "health": health,
            "groups": groups, "plan_sets": PLAN_SETS, "cross_group": cross, "capacity": cap_out,
            "capacity_rule": (hidden.get("capacity_design") or {}).get("rule"),
            "clash_candidates": [{**c, "name": names(c["kind"], c["key"])["name"]} for c in hidden.get("clash_candidates") or []],
            "codes": codes, "events": ev_out,
            "free_cancellation": [{**f, **names(f["kind"], f["key"])} for f in hidden.get("free_cancellation") or []],
            "blocked": [{**b, **names(b["kind"], b["key"])} for b in blocked],
            "price_change": {"rate": hidden.get("price_change_rate"), "range": hidden.get("price_change_range")},
            "timeline": {"days": days, "by_set": timeline, "events": ev_days},
            "checks": check_commands(stem), "raw": task}


# ------------------------------------------------------------------------------------- what changed
def _ident(x):
    if not isinstance(x, dict):
        return None
    for k in ("id", "code", "group_id", "name"):
        if isinstance(x.get(k), str):
            return x[k]
    if "kind" in x and "key" in x:
        return " ".join(str(x[k]) for k in ("kind", "key", "room_type", "seat_type", "start_time") if x.get(k))
    return None


def _brief(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 140 else s[:137] + "..."


def diff(a, b, path="", out=None, limit=600):
    """What changed from a to b: [{"path", "change": added|removed|changed, "old", "new"}]."""
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k not in b:
                out.append({"path": f"{path}.{k}".lstrip("."), "change": "removed", "old": _brief(a[k])})
        for k in b:
            p = f"{path}.{k}".lstrip(".")
            if k not in a:
                out.append({"path": p, "change": "added", "new": _brief(b[k])})
            elif a[k] != b[k]:
                diff(a[k], b[k], p, out, limit)
        return out
    if isinstance(a, list) and isinstance(b, list):
        ia, ib = [_ident(x) for x in a], [_ident(x) for x in b]
        if all(ia) and all(ib) and len(set(ia)) == len(ia) and len(set(ib)) == len(ib):
            return diff(dict(zip(ia, a)), dict(zip(ib, b)), path, out, limit)
        if len(a) == len(b) and len(a) <= 60:
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    diff(x, y, f"{path}[{i}]", out, limit)
            return out
        out.append({"path": path, "change": "changed", "old": f"{len(a)} items: {_brief(a)}", "new": f"{len(b)} items: {_brief(b)}"})
        return out
    out.append({"path": path, "change": "changed", "old": _brief(a), "new": _brief(b)})
    return out


def diff_with(task_path, snap):
    folder = os.path.dirname(task_path)
    p = os.path.join(folder, os.path.basename(snap))
    with open(p, encoding="utf-8") as f:
        a = json.load(f)
    with open(task_path, encoding="utf-8") as f:
        b = json.load(f)
    return {"snapshot": os.path.basename(p), "modified": _stamp(_mtime(p)), "changes": diff(a, b)}


# ------------------------------------------------------------------------------------- check scripts
def check_commands(stem):
    """The task's own check scripts: src/check_<stem>.py (quick and full if it has --quick) and src/tests/test_<stem>*.py."""
    out = []
    script = os.path.join(HERE, f"check_{stem}.py")
    if os.path.exists(script):
        with open(script, encoding="utf-8") as f:
            quick = "--quick" in f.read()
        rel = os.path.relpath(script, ROOT).replace("\\", "/")
        if quick:
            out.append({"id": "check-quick", "label": f"{rel} --quick", "args": [rel, "--quick"]})
        out.append({"id": "check-full", "label": rel, "args": [rel]})
    for t in sorted(glob.glob(os.path.join(HERE, "tests", f"test_{stem}*.py"))):
        rel = os.path.relpath(t, ROOT).replace("\\", "/")
        out.append({"id": "test-" + os.path.basename(t)[:-3], "label": rel, "args": [rel]})
    return out


class Runner:
    """Runs one check script at a time and keeps the output of the last run of each."""

    def __init__(self):
        self.runs, self.lock = {}, threading.Lock()

    def start(self, cmd):
        with self.lock:
            if any(r["status"] == "running" for r in self.runs.values()):
                return False
            run = {"label": cmd["label"], "status": "running", "started": _stamp(time.time()), "ended": None, "code": None, "output": ""}
            self.runs[cmd["id"]] = run
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")

        def go():
            try:
                p = subprocess.Popen([sys.executable] + cmd["args"], cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
                run["pid"] = p.pid
                for line in p.stdout:
                    run["output"] += line
                run["code"] = p.wait()
                run["status"] = "passed" if run["code"] == 0 else "failed"
            except Exception as e:  # noqa: BLE001
                run["output"] += f"\n{type(e).__name__}: {e}"
                run["status"] = "failed"
            run["ended"] = _stamp(time.time())
        threading.Thread(target=go, daemon=True).start()
        return True

    def state(self):
        return {k: {kk: vv for kk, vv in v.items() if kk != "pid"} for k, v in self.runs.items()}


# ------------------------------------------------------------------------------------- web server
def make_handler(task_path, kb, names, runner, gate=None):
    gate = gate or share.Gate(None)     # with --share: the access key; running checks stays on this computer
    cache = {"stamp": None, "data": None}
    lock = threading.Lock()

    def stamp():
        folder = os.path.dirname(task_path)
        return [(_mtime(p), p) for p in sorted(glob.glob(os.path.join(folder, "*")))] + [(_mtime(TODO), TODO)]

    def data():
        with lock:
            s = stamp()
            if cache["stamp"] != s:
                cache["data"] = json.dumps(build(task_path, kb, names), ensure_ascii=False)
                cache["stamp"] = s
            return cache["data"]

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json"):
            raw = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype + ("; charset=utf-8" if "charset" not in ctype else ""))
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if gate.gate_get(self):
                return
            u = urlparse(self.path)
            q = {k: v[-1] for k, v in parse_qs(u.query).items()}
            try:
                if u.path in ("/", "/index.html"):
                    with open(PAGE, encoding="utf-8") as f:
                        return self._send(200, f.read().replace("/*DATA*/null", "null"), "text/html")
                if u.path == "/api/task":
                    return self._send(200, data())
                if u.path == "/api/stamp":
                    return self._send(200, json.dumps({"stamp": str(hash(tuple(stamp()))), "checks": runner.state()}))
                if u.path == "/api/diff":
                    return self._send(200, json.dumps(diff_with(task_path, q.get("snap", "")), ensure_ascii=False))
                if u.path == "/api/checks":
                    return self._send(200, json.dumps(runner.state(), ensure_ascii=False))
            except Exception as e:  # noqa: BLE001 — shown on the page
                return self._send(500, json.dumps({"error": f"{type(e).__name__}: {e}"}))
            self._send(404, "not found", "text/plain")

        def do_POST(self):
            u = urlparse(self.path)
            q = {k: v[-1] for k, v in parse_qs(u.query).items()}
            if not gate.allowed(self):
                return self._send(403, json.dumps({"error": "no access: open the full link with the key"}))
            if u.path == "/api/run" and not gate.owner(self):
                return self._send(403, json.dumps({"error": "checks can be run only on the computer running the viewer"}))
            if u.path == "/api/run":
                cmd = next((c for c in check_commands(os.path.splitext(os.path.basename(task_path))[0]) if c["id"] == q.get("id")), None)
                if cmd is None:
                    return self._send(404, json.dumps({"error": "no such check"}))
                ok = runner.start(cmd)
                return self._send(200 if ok else 409, json.dumps({"started": ok, "error": None if ok else "another check is running"}))
            self._send(404, "not found", "text/plain")
    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("task", nargs="?", default=DEFAULT_TASK, help="the task file (default: manual_tasks/task_004/task_004.json)")
    ap.add_argument("--port", type=int, default=8766)
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--html", metavar="OUT", help="write one self-contained page to OUT instead of serving")
    share.add_arguments(ap)
    a = ap.parse_args()
    task_path = os.path.abspath(a.task)
    print("Loading the data ...", flush=True)
    kb = KnowledgeBase()
    names = Names(kb)
    if a.html:
        d = build(task_path, kb, names)
        d["static"] = True
        d["diffs"] = {s["name"]: diff_with(task_path, s["name"]) for s in d["files"]["snapshots"]}
        with open(PAGE, encoding="utf-8") as f:
            page = f.read()
        blob = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
        with open(a.html, "w", encoding="utf-8") as f:
            f.write(page.replace("/*DATA*/null", blob))
        print(f"Wrote {a.html}")
        return
    gate = share.Gate.from_args(a)
    server = ThreadingHTTPServer((gate.host, a.port), make_handler(task_path, kb, names, Runner(), gate))
    url = f"http://127.0.0.1:{a.port}"
    print(f"Task viewer for {os.path.relpath(task_path, ROOT)} at {url}  (Ctrl+C to stop)", flush=True)
    gate.print_links(a.port, "the viewer")
    if gate.key:
        print("Others see the viewer as you do and follow your changes live; only this computer can run the checks.", flush=True)
    if not a.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
