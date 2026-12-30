"""
episode_log.py — everything that happens in an episode, as an event stream and a readable log.

EpisodeLogger collects events while the episode runs and writes them, one JSON object per line,
to events.jsonl in the run folder as they happen (so a crashed or stopped run keeps its log, and a
running one can be followed). At the end it renders the other files from those events:

  events.jsonl   every event, in order (the source for everything else)
  log.md         the readable log: summary, final bookings, then every step with the agent's
                 thinking, its text, and each tool call with arguments and result (for a give-up
                 request, the traveller's scripted answer)
  timeline.csv   one row per agent step: running cost, tokens, actions and money booked, for plots
  (result.json is written by run_episode.py)

The readable files can be rebuilt from events.jsonl at any time:
  python src/episode_log.py runs/<run folder>

Every event has: type, step (0 before the first agent step), t (seconds since the start), and the
running API cost so far, cost_agent (USD; logs from before 2026-11-19 also have cost_users, the
user simulators'). The types:
  episode_start  task, models, limits, prices, groups, system prompt, opening message, tool names
  agent_turn     one model call of the agent: text, thinking, tool calls, and its meter record
                 (tokens in / out / reasoning / cached, cost, latency, retries, context size); since
                 2026-12-01 its thinking and writing time in the benchmark (clock: seconds, started,
                 ended; clock.py)
  tool_call      one tool call: arguments, result text, outcome, latency, bookings made or
                 cancelled by it; since 2026-11-30 its benchmark time (clock: minutes, started,
                 ended; clock.py) and the discounts it took back (taken_back); for ask_to_give_up
                 also the request as matched (give_up)
  reminder       the agent wrote text but called no tool, and was told the text reaches nobody
  step_end       after each step: money booked per group, active bookings, meter totals
  error          an exception stopped the episode (with the traceback)
  episode_end    why the episode ended, the final bookings, agreements, promotions, meter totals

Text in the log is for the researcher reading it, not for the agent, so it stays here and not in
strings_en.py.
"""

import csv
import datetime as dt
import json
import os
import sys
import time
from collections import Counter, defaultdict

from llm_costs import CostMeter

FREE_TOOLS = ("write_note", "compute_travel_time", "list_room_types")   # not counted as actions (the first two free in TREK)
SHORT_RESULT_LINES, SHORT_RESULT_CHARS = 8, 700        # longer tool results are folded in log.md
LONG_THINKING_CHARS = 1500                             # longer thinking is folded in log.md


# ---------------------------------------------------------------------------- the logger

class EpisodeLogger:
    def __init__(self, run_dir=None, live=False):
        self.meter = CostMeter()
        self.events = []
        self.step = 0
        self.run_dir = run_dir
        self.live = live
        self.started_at = dt.datetime.now().isoformat(timespec="seconds")
        self._t0 = time.perf_counter()
        self._file = None
        if run_dir:
            os.makedirs(run_dir, exist_ok=True)
            self._file = open(os.path.join(run_dir, "events.jsonl"), "w", encoding="utf-8")

    def event(self, type_, **fields):
        e = {"type": type_, "step": self.step, "t": round(time.perf_counter() - self._t0, 3),
             "cost_agent": round(self.meter.cost("agent"), 6)}
        if type_ == "episode_start":
            e["started_at"] = self.started_at
        e.update(fields)
        self.events.append(e)
        if self._file:
            self._file.write(json.dumps(e, ensure_ascii=False, default=str) + "\n")
            self._file.flush()
        if self.live:
            for line in live_lines(e):
                _print(line)
        return e

    def close(self):
        """Close events.jsonl and write log.md and timeline.csv next to it."""
        if self._file:
            self._file.close()
            self._file = None
        if self.run_dir:
            write_reports(self.events, self.run_dir)


def read_events(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_reports(events, run_dir):
    with open(os.path.join(run_dir, "log.md"), "w", encoding="utf-8") as f:
        f.write(render_markdown(events))
    rows = timeline(events)
    if rows:
        with open(os.path.join(run_dir, "timeline.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


# ---------------------------------------------------------------------------- numbers

def _first(events, type_):
    return next((e for e in events if e["type"] == type_), None)


def _last(events, *types):
    return next((e for e in reversed(events) if e["type"] in types), None)


def summarize(events):
    """The episode's numbers, computed from the events alone (so it also works on an old events.jsonl)."""
    start = _first(events, "episode_start") or {}
    end = _last(events, "episode_end")
    final = _last(events, "episode_end", "step_end") or {}
    turns = [e for e in events if e["type"] == "agent_turn"]
    calls = [e for e in events if e["type"] == "tool_call"]
    meter = final.get("meter") or CostMeter().snapshot()

    seen, repeated = set(), Counter()
    by_tool_outcome = defaultdict(Counter)
    for c in calls:
        by_tool_outcome[c["name"]][c["outcome"]] += 1
        key = (c["name"], json.dumps(c["arguments"], sort_keys=True, ensure_ascii=False))
        if key in seen:
            repeated[c["name"]] += 1
        seen.add(key)

    blank = lambda: {"requests": 0, "agreed": 0, "refused": 0, "no_match": 0, "already_agreed": 0, "invalid": 0, "agreements": []}
    give_ups = {g["id"]: blank() for g in start.get("groups", [])}
    booked, cancelled = [], []
    for c in calls:
        booked += c.get("booked", [])
        cancelled += c.get("cancelled", [])
        if c["name"] != "ask_to_give_up" or "give_up" not in c:
            continue
        rec = c["give_up"]
        if rec["group"] not in give_ups:      # an unknown group: only an invalid call
            continue
        gu = give_ups[rec["group"]]
        gu["requests"] += 1
        gu[c["outcome"]] = gu.get(c["outcome"], 0) + 1
        if c["outcome"] == "agreed":
            gu["agreements"].append({"user": rec["traveller"], "constraint_id": rec["matched"], "step": c["step"]})

    # benchmark time (clock.py): none in logs from before 2026-11-30
    timed = [e for e in events if e["type"] in ("agent_turn", "tool_call") and "clock" in e]
    thinking = sum(e["clock"]["seconds"] for e in timed if e["type"] == "agent_turn")
    began = start.get("clock_start") or (timed[0]["clock"]["started"] if timed else None)
    ended = max((e["clock"]["ended"] for e in timed), default=None)      # the last call is not always the last to end
    minutes_by_tool = Counter()
    for c in calls:
        minutes_by_tool[c["name"]] += (c.get("clock") or {}).get("minutes", 0)
    outcomes = Counter(c["outcome"] for c in calls)
    per_step = Counter(c["step"] for c in calls)
    agent_inputs = [t["meter"]["input"] for t in turns if t["meter"].get("input") is not None]
    first_step = lambda pred: next((c["step"] for c in calls if pred(c)), None)
    return {
        "task_id": start.get("task_id"), "agent_model": start.get("agent_model"),
        "started_at": start.get("started_at"),
        "end_reason": end["reason"] if end else "incomplete log",
        "agent_steps": len(turns),
        "wall_time_s": round(events[-1]["t"], 1) if events else 0,
        "cost_usd": {"agent": meter["agent"]["cost"],
                     "total": round(sum(m["cost"] for m in meter.values()), 6),
                     "complete": all(m["unpriced_calls"] == 0 for m in meter.values())},
        "llm": meter,
        "agent_context": {"peak_input_tokens": max(agent_inputs, default=None),
                          "peak_messages": max((t["meter"]["context_messages"] for t in turns), default=0),
                          "peak_chars": max((t["meter"]["context_chars"] for t in turns), default=0)},
        "agent_turns": {"with_tool_calls": sum(bool(t["tool_calls"]) for t in turns),
                        "text_only": sum(not t["tool_calls"] and not t.get("harness_calls") for t in turns),
                        "harness_calls_only": sum(not t["tool_calls"] and bool(t.get("harness_calls")) for t in turns),
                        "with_thinking": sum(bool(t.get("reasoning")) for t in turns),
                        "with_text_besides_calls": sum(bool(t.get("content")) and bool(t["tool_calls"]) for t in turns),
                        "max_calls_in_one_step": max(per_step.values(), default=0)},
        "tool_calls": {"total": len(calls), "counted": sum(c["name"] not in FREE_TOOLS for c in calls),
                       "by_tool": dict(Counter(c["name"] for c in calls).most_common()),
                       "by_outcome": dict(outcomes.most_common()),
                       "by_tool_and_outcome": {k: dict(v) for k, v in by_tool_outcome.items()},
                       "repeated": sum(repeated.values()), "repeated_by_tool": dict(repeated),
                       "tool_time_s": round(sum(c["latency"] for c in calls), 3)},
        "give_ups": give_ups,
        "bookings": {"made": len(booked), "cancelled": len(cancelled),
                     "unavailable": outcomes["unavailable"], "offers": outcomes["offer"],
                     "offers_accepted": by_tool_outcome["answer_offer"]["booked"],
                     "offers_declined": by_tool_outcome["answer_offer"]["declined"],
                     "invalid_calls": outcomes["invalid"],
                     "cancellation_fees": round(sum(b.get("fee") or 0 for b in cancelled), 2),
                     "promo_codes_used": [b["discount_code"] for b in booked if b.get("discount_code")],
                     "promo_codes_earned": [code for b in booked for code in b.get("earned", [])]},
        "time": None if not timed else {
            "start": began, "end": ended,       # the time that passed: calls that ran at the same time count once
            "minutes": round((dt.datetime.fromisoformat(ended) - dt.datetime.fromisoformat(began)).total_seconds() / 60, 1),
            "thinking_minutes": round(thinking / 60, 1),
            "by_tool": {k: v for k, v in minutes_by_tool.most_common() if v},
            "expired_code_tries": outcomes["code_expired"], "expired_offer_answers": outcomes["offer_expired"],
            "missed_free_cancellations": sum(bool(b.get("missed_free_cancellation")) for b in cancelled),
            "fees_after_free_cancellation": round(sum(b.get("fee") or 0 for b in cancelled if b.get("missed_free_cancellation")), 2),
            "discounts_taken_back": round(sum(x["amount"] for c in calls for x in c.get("taken_back", [])), 2)},
        "spent": final.get("spent", {}),
        "first_step": {"give_up_request": first_step(lambda c: c["name"] == "ask_to_give_up"),
                       "search": first_step(lambda c: c["name"].startswith("search_")),
                       "booking": first_step(lambda c: bool(c.get("booked"))),
                       "finish": first_step(lambda c: c["name"] == "finish")},
    }


def timeline(events):
    """One row per agent step, from the step_end events and the calls of that step."""
    calls_by_step = defaultdict(list)
    for e in events:
        if e["type"] == "tool_call":
            calls_by_step[e["step"]].append(e)
    turns = {e["step"]: e for e in events if e["type"] == "agent_turn"}
    groups = [g["id"] for g in (_first(events, "episode_start") or {}).get("groups", [])]
    rows, totals = [], Counter()
    for e in events:
        if e["type"] != "step_end":
            continue
        calls = calls_by_step[e["step"]]
        totals["calls"] += len(calls)
        totals["counted"] += sum(c["name"] not in FREE_TOOLS for c in calls)
        totals["give_up_requests"] += sum(c["name"] == "ask_to_give_up" for c in calls)
        totals["bookings_made"] += sum(len(c.get("booked", [])) for c in calls)
        totals["failures"] += sum(c["outcome"] == "unavailable" for c in calls)
        m = turns.get(e["step"], {}).get("meter", {})
        mt = e["meter"]
        row = {"step": e["step"], "elapsed_s": e["t"],
               "cost_agent": e["cost_agent"], "cost_total": round(e["cost_agent"] + e.get("cost_users", 0), 6),
               "agent_calls": mt["agent"]["calls"], "agent_unpriced_calls": mt["agent"]["unpriced_calls"],
               "agent_input_tokens": m.get("input"), "agent_output_tokens": m.get("output"),
               "agent_reasoning_tokens": m.get("reasoning"),
               "agent_context_messages": m.get("context_messages"), "agent_context_chars": m.get("context_chars"),
               "tools_this_step": " ".join(c["name"] for c in calls),
               "tool_calls_total": totals["calls"], "actions_total": totals["counted"],
               "give_up_requests_total": totals["give_up_requests"], "bookings_made_total": totals["bookings_made"],
               "unavailable_total": totals["failures"],
               "active_bookings": sum(e["active_bookings"].values())}
        for g in groups:
            row[f"booked_{g}"] = e["spent"][g]["total"]
        row["fees_total"] = round(sum(s["fees"] for s in e["spent"].values()), 2)
        row["benchmark_time"] = e.get("clock")      # the clock after the step; none in logs from before 2026-11-30
        rows.append(row)
    return rows


# ---------------------------------------------------------------------------- formatting helpers

def _usd(x):
    return "—" if x is None else f"${x:.4f}"


def _money(x):
    return f"${x:,.2f}"


def _clock(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def _k(n):
    return "?" if n is None else (f"{n / 1000:.1f}k" if n >= 10000 else f"{n:,}")


def _args(args):
    return ", ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in (args or {}).items())


def _fence(text):
    text = str(text).replace("```", "'''")
    return f"```text\n{text}\n```"


def _quote(text):
    return "\n".join("> " + line if line else ">" for line in str(text).splitlines())


def _details(summary, body):
    return f"<details><summary>{summary}</summary>\n\n{body}\n\n</details>"


def _cost_line(meter, role):
    m = meter[role]
    if not m["calls"]:
        return "no calls"
    cost = _usd(m["cost"]) if m["unpriced_calls"] == 0 else (
        "unknown (no price)" if m["unpriced_calls"] == m["calls"] else f"{_usd(m['cost'])} + {m['unpriced_calls']} unpriced calls")
    tokens = "tokens unknown" if m["untokened_calls"] == m["calls"] else (
        f"{m['input']:,} in ({m['cached']:,} cached) · {m['output']:,} out ({m['reasoning']:,} reasoning)")
    return f"{cost} · {m['calls']} calls · {tokens} · {m['latency']:.1f}s waiting · {m['retries']} retries"


def _booking_text(b):
    parts = [f"{b['id']}", f"group {b['group']}", b["summary"], _money(b["price"])]
    if b.get("discount_code"):
        parts.append(f"code {b['discount_code']} used (−{_money(b.get('discount') or 0)})")
    if b.get("earned"):
        parts.append("earned " + ", ".join(b["earned"]))
    return " · ".join(parts)


def _table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join(out)


# ---------------------------------------------------------------------------- the readable log

def render_markdown(events):
    s = summarize(events)
    start = _first(events, "episode_start") or {}
    end = _last(events, "episode_end") or {}
    meter = s["llm"]
    groups = [g["id"] for g in start.get("groups", [])]
    tc, bk = s["tool_calls"], s["bookings"]
    steps, cost = start.get("max_steps"), start.get("max_cost")
    limits = "No step or cost cap" if steps is None and cost is None else (
        f"max {steps} steps · max cost {_usd(cost) if cost is not None else 'none'}")
    out = [f"# Episode {s['task_id']}", ""]

    out += [_table(["", ""], [
        ["Agent model", f"`{s['agent_model']}`"],
        ["Started", s["started_at"]],
        ["Ended", f"**{s['end_reason']}** after {s['agent_steps']} agent steps, {_clock(s['wall_time_s'])}"],
        ["Limits", limits],
        ["API cost", f"**total {_usd(s['cost_usd']['total'])}**" + ("" if s["cost_usd"]["complete"] else " (incomplete: some calls had no price)")],
        ["Agent calls", _cost_line(meter, "agent")],
        ["Agent context at its largest", f"{_k(s['agent_context']['peak_input_tokens'])} tokens · "
                                         f"{s['agent_context']['peak_messages']} messages · {s['agent_context']['peak_chars']:,} characters"],
    ]), ""]

    # --- summary
    at = s["agent_turns"]
    out += ["## Summary", "",
            f"- **Actions:** {tc['total']} tool calls ({tc['counted']} without the free tools {', '.join(FREE_TOOLS)}), "
            f"at most {at['max_calls_in_one_step']} in one step; {tc['repeated']} repeated an earlier call exactly.",
            f"- **Agent steps:** {s['agent_steps']}: {at['with_tool_calls']} with tool calls, {at['text_only']} text only "
            f"(reminded that text reaches no one); thinking returned in {at['with_thinking']}.",
            f"- **Bookings:** {bk['made']} made, {bk['cancelled']} cancelled (fees {_money(bk['cancellation_fees'])}), "
            f"{bk['unavailable']} unavailable, {bk['offers']} offers ({bk['offers_accepted']} accepted, {bk['offers_declined']} declined), "
            f"{bk['invalid_calls']} invalid calls.",
            f"- **Promo codes:** earned {', '.join(bk['promo_codes_earned']) or 'none'}; used {', '.join(bk['promo_codes_used']) or 'none'}.",
            f"- **First step with:** a give-up request {s['first_step']['give_up_request']}, a search {s['first_step']['search']}, "
            f"a booking {s['first_step']['booking']}, finish {s['first_step']['finish']}.",
            *([] if s["time"] is None else [
                f"- **Benchmark time:** {s['time']['minutes']} minutes, from {s['time']['start']} to {s['time']['end']} ("
                f"thinking and writing {s['time']['thinking_minutes']}; calls, each with its full time, also when they ran "
                "at the same time: " + (", ".join(f"{k} {v}" for k, v in s["time"]["by_tool"].items()) or "none") + "). "
                f"Expired: {s['time']['expired_code_tries']} tries to use a code, {s['time']['expired_offer_answers']} answers to an offer. "
                f"Cancelled after the free cancellation had ended: {s['time']['missed_free_cancellations']} "
                f"(fees {_money(s['time']['fees_after_free_cancellation'])}). "
                f"Discounts taken back: {_money(s['time']['discounts_taken_back'])}."]),
            f"- **Real time:** {_clock(s['wall_time_s'])} in all; agent model {meter['agent']['latency']:.1f}s, "
            f"tools {tc['tool_time_s']:.1f}s.", ""]

    outcomes = sorted({o for v in tc["by_tool_and_outcome"].values() for o in v})
    out += ["### Tool calls", "", _table(["Tool", "Calls"] + outcomes, [
        [f"`{name}`", n] + [tc["by_tool_and_outcome"][name].get(o, "") for o in outcomes] for name, n in tc["by_tool"].items()
    ]) if tc["by_tool"] else "(none)", ""]

    out += ["### Give-up requests", "", _table(["Group", "Requests", "Agreed", "Refused", "Not matched", "Asked again", "Agreements"], [
        [g, c["requests"], c["agreed"], c["refused"], c["no_match"], c["already_agreed"],
         ", ".join(f"{a['user']} gave up {a['constraint_id']} (step {a['step']})" for a in c["agreements"]) or "—"]
        for g, c in s["give_ups"].items()]), ""]

    # --- bookings at the end
    out += ["### Bookings at the end", ""]
    all_bookings = end.get("bookings", [])
    for g in groups:
        sp = s["spent"].get(g, {"active": 0, "fees": 0, "total": 0})
        out.append(f"**Group {g}:** {_money(sp['total'])} ({_money(sp['active'])} active bookings + {_money(sp['fees'])} fees)")
        out.append("")
        mine = [b for b in all_bookings if b["group"] == g]
        out += [f"- {_booking_text(b)} · {b['cancellation']}" if b["status"] == "active" else
                f"- ~~{b['id']} · {b['summary']}~~ cancelled, fee {_money(b.get('fee') or 0)}" for b in mine] or ["- (nothing booked)"]
        out.append("")

    # --- timeline
    rows = timeline(events)
    if rows:
        out += [_details(f"Timeline: cost, actions and money booked after each step ({len(rows)} steps; also in timeline.csv)",
                         _table(["Step", "Time", "Agent $", "Agent tokens in", "Tool calls", "Actions",
                                 "Give-up requests", "Unavailable", "Active bookings"] + [f"Booked {g}" for g in groups], [
                             [r["step"], _clock(r["elapsed_s"]), _usd(_known(r, "agent")),
                              _k(r["agent_input_tokens"]), r["tool_calls_total"], r["actions_total"], r["give_up_requests_total"],
                              r["unavailable_total"], r["active_bookings"]] + [_money(r[f"booked_{g}"]) for g in groups]
                             for r in rows])), ""]

    # --- setup
    out += ["## Setup", "", _details("System prompt", _fence(start.get("system_prompt", ""))), "",
            "**Opening message to the agent:**", "", _quote(start.get("opening_message", "")), ""]

    # --- steps
    out += ["## Steps", ""]
    by_step = defaultdict(list)
    for e in events:
        if e["type"] in ("agent_turn", "tool_call", "reminder", "step_end", "error"):
            by_step[e["step"]].append(e)
        elif e["type"] == "harness_call":       # a harness's own tool (harness_agent.py), under the step that called it
            by_step[e["called_in_step"]].append(e)
    prev = {"cost_agent": 0.0, "spent": None, "meter": CostMeter().snapshot()}
    for step in sorted(by_step):
        out += _render_step(step, by_step[step], prev, groups)
    err = _last(events, "error")
    if err:
        out += ["## Error", "", f"**{err['error']}**", "", _fence(err.get("traceback", ""))]
    out += ["", f"_End: {s['end_reason']}._", ""]
    return "\n".join(out)


def _known(row, role):
    """A timeline row's running cost for a role, or None while all its calls so far had no price."""
    calls, unpriced = row[f"{role}_calls"], row[f"{role}_unpriced_calls"]
    return None if calls and unpriced == calls else row[f"cost_{role}"]


def _step_cost(role, last, prev):
    """What one step cost a role: "+$0.0040", or how many calls had no price."""
    d = last[f"cost_{role}"] - prev[f"cost_{role}"]
    if "meter" in last:
        calls = last["meter"][role]["calls"] - prev["meter"][role]["calls"]
        unpriced = last["meter"][role]["unpriced_calls"] - prev["meter"][role]["unpriced_calls"]
        if not calls:
            return "no calls"
        if unpriced == calls:
            return f"{calls} call{'s' if calls > 1 else ''}, cost unknown"
        if unpriced:
            return f"+{_usd(d)} and {unpriced} unpriced call(s)"
    return f"+{_usd(d)}"


def _render_step(step, evs, prev, groups):
    turn = next((e for e in evs if e["type"] == "agent_turn"), None)
    end = next((e for e in evs if e["type"] == "step_end"), None)
    last = end or evs[-1]
    m = (turn or {}).get("meter", {})
    head = [f"### Step {step}", _clock(last["t"]),
            f"agent {_step_cost('agent', last, prev)} ({_k(m.get('input'))} in, {_k(m.get('output'))} out, {m.get('latency', 0):.1f}s)",
            f"total so far {_usd(last['cost_agent'] + last.get('cost_users', 0))}"]
    if turn and turn.get("clock"):
        head.append(f"thinking and writing {turn['clock']['seconds']} s of benchmark time, until {turn['clock']['ended']}")
    out = [" · ".join(head), ""]
    if m.get("retries"):
        out += [f"_The model call was retried {m['retries']} time(s): {'; '.join(m.get('retry_errors', []))}_", ""]
    if turn and turn.get("reasoning"):
        r = turn["reasoning"]
        out += [_details(f"Thinking ({len(r):,} characters)", _quote(r)) if len(r) > LONG_THINKING_CHARS
                else "**Thinking:**\n\n" + _quote(r), ""]
    if turn and turn.get("parent_tool_use_id"):
        out += [f"_A subagent's message (of the harness's call {turn['parent_tool_use_id']})._", ""]
    if turn and turn.get("content"):
        out += ["**Text** (reaches nobody):", "", _quote(turn["content"]), ""]
    n = 0
    for e in evs:
        if e["type"] == "tool_call":
            n += 1
            out += _render_call(n, e)
        elif e["type"] == "reminder":
            out += ["_No tool call: the agent was reminded that text outside tool calls reaches nobody._", ""]
        elif e["type"] == "error":
            out += [f"**Error:** {e['error']}", ""]
        elif e["type"] == "harness_call":
            res = e.get("result", "") + ("\n[...]" if e.get("result_chars", 0) > len(e.get("result", "")) else "")
            out += [f"**Harness tool `{e['name']}`**({_args(e['arguments'])})", "",
                    _details(f"Result ({e.get('result_chars', len(res)):,} characters)", _fence(res)), ""]
    if end:
        changed = end["spent"] != prev["spent"] if prev["spent"] is not None else any(x["total"] for x in end["spent"].values())
        if changed:
            out += ["_Booked so far:_ " + " · ".join(f"{g} {_money(end['spent'][g]['total'])}" for g in groups)
                    + f" (fees {_money(sum(x['fees'] for x in end['spent'].values()))})", ""]
        prev["spent"], prev["meter"] = end["spent"], end["meter"]
    prev["cost_agent"] = last["cost_agent"]
    return out


def _render_call(n, e):
    if e["name"] == "ask_to_give_up" and e.get("give_up"):
        g = e["give_up"]
        matched = f" → matched **{g['matched']}** ({g.get('kind')})" if g.get("matched") else ""
        return [f"**{n}. `ask_to_give_up`** group {g['group']}, {g['traveller']}: \"{g['requirement']}\"{matched} "
                f"→ **{e['outcome'].upper()}**", "", _quote(e["result"]), ""]      # the result ends with the time line
    outcome = e["outcome"]
    label = outcome if outcome in ("ok", "sent") else f"**{outcome.upper()}**"
    extra = "".join(f" · {_booking_text(b)}" for b in e.get("booked", []))
    extra += "".join(f" · {b['id']} cancelled, fee {_money(b.get('fee') or 0)}" for b in e.get("cancelled", []))
    out = [f"**{n}. `{e['name']}`**({_args(e['arguments'])}) → {label}{extra} · {e['latency']:.2f}s", ""]
    res = str(e.get("result", ""))
    lines = res.count("\n") + 1
    out += [_fence(res) if lines <= SHORT_RESULT_LINES and len(res) <= SHORT_RESULT_CHARS
            else _details(f"Result ({lines} lines, {len(res):,} characters)", _fence(res)), ""]
    return out


# ---------------------------------------------------------------------------- live console output

def _short(text, n=110):
    text = " ".join(str(text or "").split())
    return text if len(text) <= n else text[:n - 3] + "..."


def live_lines(e):
    pre = f"[{_clock(e['t'])} ${e['cost_agent'] + e.get('cost_users', 0):.4f}]"
    t = e["type"]
    if t == "episode_start":
        return [f"{pre} start {e['task_id']}: agent {e['agent_model']}"]
    if t == "agent_turn":
        bits = [f"{pre} step {e['step']}"]
        if e.get("reasoning"):
            bits.append(f"thinks ({len(e['reasoning'])} chars)")
        if e.get("content"):
            bits.append(f"says: {_short(e['content'], 60)}")
        if e.get("harness_calls"):
            bits.append("harness: " + ", ".join(c["name"] for c in e["harness_calls"]))
        if e["tool_calls"] or not e.get("harness_calls"):
            bits.append("calls " + ", ".join(c["name"] for c in e["tool_calls"]) if e["tool_calls"] else "no tool call")
        return [" | ".join(bits)]
    if t == "tool_call":
        if e["name"] == "ask_to_give_up" and e.get("give_up"):
            g = e["give_up"]
            return [f"    -> {g['group']} {g['traveller']}: {_short(g['requirement'], 70)} -> {e['outcome']} ({g.get('matched') or '-'})",
                    f"       {_short(e['result'])}"]
        extra = "".join(f" {b['id']} {b['group']} ${b['price']:.2f}" for b in e.get("booked", []))
        extra += "".join(f" cancelled {b['id']}" for b in e.get("cancelled", []))
        return [f"    {e['name']} -> {e['outcome']}{extra}"]
    if t == "error":
        return [f"{pre} ERROR {e['error']}"]
    if t == "episode_end":
        return [f"{pre} end: {e['reason']} after {e['steps']} steps"]
    return []


def _print(line):
    try:
        print(line, flush=True)
    except UnicodeEncodeError:
        enc = sys.stdout.encoding or "ascii"
        print(line.encode(enc, "replace").decode(enc), flush=True)


# ---------------------------------------------------------------------------- rebuild from a run folder

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python episode_log.py RUN_FOLDER (or the path of its events.jsonl)")
    path = sys.argv[1]
    run_dir = path if os.path.isdir(path) else os.path.dirname(path)
    write_reports(read_events(os.path.join(run_dir, "events.jsonl")), run_dir)
    print(f"wrote {os.path.join(run_dir, 'log.md')} and timeline.csv")
