"""
run_batch.py — run the agent on a batch of tasks, grade each run, and write one summary.

Usage:
  python src/run_batch.py --agent NAME [--tasks tasks/task_00*.json ...] [--max-cost 5]
                      [--max-steps N] [--out runs] [--resume runs/batch_...] [--quiet]

- The agent's model is chosen per batch by name (models.json, or PROVIDER:MODEL_ID; see models.py).
  The travellers are scripted (travellers.py; since 2026-11-19 there is no user model, --users is gone).
- --max-cost is the safety cap per task, in USD (default 40). It only
  counts calls with a known cost: the API's own (OpenRouter) or a price in models.json /
  model_prices.json / --agent-price. Without one the cap cannot work, and the batch says so
  before it starts.
- Tasks run one after another. One that fails (an API error, say) is recorded and the batch goes
  on, except at a usage limit (the subscription's, or the API's quota), where the batch stops;
  --resume with the batch folder runs the tasks that have no result yet or ended in an error.
- Every task gets its own run folder inside the batch folder (log.md, events.jsonl, timeline.csv,
  result.json, grade.md, grade.json). The batch folder gets summary.csv (one row per group) and
  summary.md.
"""

import argparse
import csv
import datetime as dt
import glob
import json
import os
import re
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # TravelBookingBench/: data/, tasks/, runs/ (the code is in src/ since 2026-11-24)
sys.path.insert(0, HERE)

import models
from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase
from llm_costs import load_price
from run_episode import DEFAULT_MAX_STEPS, run_episode

DEFAULT_MAX_COST = 40.0   # user, 2026-11-13 (was 30 from 2026-11-12, 5 before)
USAGE_LIMIT = re.compile(r"hit your .*limit|usage limit|rate limit|quota", re.I)   # stop the batch: later tasks would fail too


def safe(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")


def priced(cfg, override):
    return bool(override or cfg.get("price") or load_price(cfg["model"]) or "openrouter" in (cfg.get("base_url") or "")
                or cfg.get("cli"))      # the Claude Code command line reports an estimated cost itself


def run_one(task_path, run_dir, agent_cfg, a, kb):
    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    log = EpisodeLogger(run_dir, live=not a.quiet)
    try:
        result = run_episode(task, models.make_llm(agent_cfg), kb=kb,
                             max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                             agent_price=load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price")))
    finally:
        log.close()
    with open(os.path.join(run_dir, "result.json"), "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, indent=1, default=str)
    report = grade(run_dir, task_path, kb)
    return result, report


def summary_rows(task_id, result, report):
    m = result["metrics"]
    rows = []
    for g in report["groups"]:
        s = dict.fromkeys(("constraints", "met", "hard_broken", "negotiable_broken", "negotiable_broken_with_agreement",
                           "in_return_broken", "target_met"))
        s.update(g["summary"])     # an incomplete trip is not judged: its counts stay empty
        rows.append({
            "task": task_id, "group": g["group"], "end_reason": result["end_reason"], "judged": s.get("judged", True),
            "complete": g["complete"], "constraints": s["constraints"], "met": s["met"],
            "hard_broken": s["hard_broken"], "negotiable_broken": s["negotiable_broken"],
            "negotiable_broken_agreed": s["negotiable_broken_with_agreement"], "in_return_broken": s["in_return_broken"],
            "target_met": s["target_met"],
            "travel_problems": len(g["travel_problems"]),
            "not_cancelled": s.get("unneeded_bookings"),       # empty: it could not be checked
            "spent": g["spent"]["total"], "fees": g["spent"]["fees"],
            "reference_cost": g["reference_cost"], "agent_steps": result["agent_steps"],
            "tool_calls": m["tool_calls"]["total"], "task_api_cost": round(m["cost_usd"]["total"], 4),
            "cost_complete": m["cost_usd"]["complete"],
            "failed_by_cross_group": report.get("failed_by_cross_group")})     # empty: the task has no such preference
    return rows


def write_summary(batch_dir, rows, failed, meta):
    fields = ["task", "group", "end_reason", "complete", "judged", "constraints", "met", "hard_broken", "negotiable_broken",
              "negotiable_broken_agreed", "in_return_broken", "target_met", "travel_problems",
              "not_cancelled", "spent",
              "fees", "reference_cost", "agent_steps", "tool_calls", "task_api_cost", "cost_complete",
              "failed_by_cross_group"]
    with open(os.path.join(batch_dir, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    tasks = {}
    for r in rows:
        tasks.setdefault(r["task"], r)
    total_cost = sum(r["task_api_cost"] for r in tasks.values())
    judged = [r for r in rows if r["judged"]]
    linked = {t: r for t, r in tasks.items() if r["failed_by_cross_group"] is not None}
    lost = [t for t, r in linked.items() if r["failed_by_cross_group"]]
    out = [f"# Batch {os.path.basename(batch_dir)}", "",
           f"Agent `{meta['agent']}`, scripted travellers, cost cap ${meta['max_cost']} per task, "
           f"max {meta['max_steps']} agent steps. Started {meta['started']}.", "",
           f"- Tasks run: {len(tasks)}; failed to run: {len(failed)}",
           f"- API cost: ${total_cost:.2f}" + ("" if all(r["cost_complete"] for r in rows) else " (some calls unpriced)"),
           f"- Groups with a complete trip: {sum(1 for r in rows if r['complete'])} of {len(rows)}",
           f"- Groups judged (complete trips only): {len(judged)}; with a hard constraint broken: {sum(1 for r in judged if r['hard_broken'])}",
           f"- Constraints met, in the judged groups: {sum(r['met'] for r in judged)} of {sum(r['constraints'] for r in judged)}",
           f"- Groups with bookings that should have been cancelled: {sum(1 for r in rows if r['not_cancelled'])}; "
           f"not checked: {sum(1 for r in rows if r['not_cancelled'] is None)}",
           *([f"- Tasks failed by a preference that links two groups: {len(lost)} of the {len(linked)} that have one"
              + (f" ({', '.join(lost)})" if lost else "")] if linked else []),
           f"- Stopped by the cost cap: {sum(1 for r in tasks.values() if r['end_reason'] == 'max_cost')} task(s); "
           f"by the step limit: {sum(1 for r in tasks.values() if r['end_reason'] == 'max_steps')}", "",
           "| Task | Group | Ended | Complete | Met | Hard broken | Negotiable broken (agreed) | In return broken "
           "| Target met | Travel problems | Spent | Reference | Steps | Task cost |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if not r["judged"]:
            out.append(f"| {r['task']} | {r['group']} | {r['end_reason']} | no | not judged | — | — | — | — | — | — | — "
                       f"| {r['agent_steps']} | ${r['task_api_cost']:.2f} |")
            continue
        out.append(f"| {r['task']} | {r['group']} | {r['end_reason']} | {'yes' if r['complete'] else 'no'} "
                   f"| {r['met']}/{r['constraints']} | {r['hard_broken']} | {r['negotiable_broken']} ({r['negotiable_broken_agreed']}) "
                   f"| {r['in_return_broken']} | {'yes' if r['target_met'] else 'no'} | {r['travel_problems']} "
                   f"| ${r['spent']:.2f} | ${r['reference_cost']:.2f} | {r['agent_steps']} | ${r['task_api_cost']:.2f} |")
    if failed:
        out += ["", "## Failed to run", ""] + [f"- {t}: {e}" for t, e in failed]
    with open(os.path.join(batch_dir, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent", help="a model of models.json, or PROVIDER:MODEL_ID")
    ap.add_argument("--tasks", nargs="+", default=None, help="task files (default: tasks/task_*.json)")
    ap.add_argument("--max-cost", type=float, default=DEFAULT_MAX_COST, help="USD per task (default 40)")
    ap.add_argument("--max-steps", type=int, default=DEFAULT_MAX_STEPS)
    ap.add_argument("--agent-price")
    ap.add_argument("--out", default=os.path.join(ROOT, "runs"))
    ap.add_argument("--resume", help="an earlier batch folder: run only its tasks with no result yet")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    agent_cfg = models.resolve(a.agent, "agent")
    models.api_key(agent_cfg)          # stop now if the key is missing
    if not priced(agent_cfg, a.agent_price):
        print(f"WARNING: no price for the agent model {agent_cfg['model']}: its cost is not counted, so the "
              f"${a.max_cost} cap does not cover it. Add a price in models.json.")
    paths = a.tasks or sorted(glob.glob(os.path.join(ROOT, "tasks", "task_*.json")))
    started = f"{dt.datetime.now():%Y-%m-%d %H:%M}"
    batch_dir = a.resume or os.path.join(a.out, f"batch_{dt.datetime.now():%Y%m%d_%H%M%S}_{safe(agent_cfg['name'])}")
    os.makedirs(batch_dir, exist_ok=True)
    meta = {"agent": agent_cfg["name"], "users": "scripted", "max_cost": a.max_cost, "max_steps": a.max_steps,
            "started": started, "tasks": paths}
    with open(os.path.join(batch_dir, "batch.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1)

    kb = KnowledgeBase()
    rows, failed = [], []
    for i, path in enumerate(paths, 1):
        task_id = os.path.splitext(os.path.basename(path))[0]
        run_dir = os.path.join(batch_dir, task_id)
        done = None
        if os.path.exists(os.path.join(run_dir, "result.json")):
            with open(os.path.join(run_dir, "result.json"), encoding="utf-8") as f:
                done = json.load(f)
        if done is not None and done["end_reason"] != "error":     # a run that ended in an error runs again
            result = done
            report = grade(run_dir, path, kb)
            rows += summary_rows(task_id, result, report)
            print(f"[{i}/{len(paths)}] {task_id}: already run, graded again")
            continue
        print(f"[{i}/{len(paths)}] {task_id}: running")
        try:
            result, report = run_one(path, run_dir, agent_cfg, a, kb)
            rows += summary_rows(task_id, result, report)
            m = result["metrics"]
            print(f"[{i}/{len(paths)}] {task_id}: {result['end_reason']} after {result['agent_steps']} steps, "
                  f"${m['cost_usd']['total']:.2f}")
            if result["end_reason"] == "error" and USAGE_LIMIT.search(result.get("error") or ""):
                print(f"stopped: the model's usage limit was reached ({result['error'][:200]}). "
                      f"Run again later with --resume {batch_dir}")
                break
        except (Exception, SystemExit) as e:
            failed.append((task_id, f"{type(e).__name__}: {e}"))
            with open(os.path.join(batch_dir, f"{task_id}_error.txt"), "w", encoding="utf-8") as f:
                f.write(traceback.format_exc())
            print(f"[{i}/{len(paths)}] {task_id}: FAILED, {type(e).__name__}: {e}")
        write_summary(batch_dir, rows, failed, meta)
    write_summary(batch_dir, rows, failed, meta)
    print(f"summary: {os.path.join(batch_dir, 'summary.md')}")


if __name__ == "__main__":
    main()
