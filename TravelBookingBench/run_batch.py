"""
run_batch.py — run the agent on a batch of tasks, grade each run, and write one summary.

Usage:
  python run_batch.py --agent NAME --users NAME [--tasks tasks/task_00*.json ...] [--max-cost 5]
                      [--max-steps N] [--out runs] [--resume runs/batch_...] [--quiet]

- Models are chosen per batch by name (models.json, or PROVIDER:MODEL_ID; see models.py).
- --max-cost is the safety cap per task, in USD, agent and users together (default 5). It only
  counts calls with a known cost: the API's own (OpenRouter) or a price in models.json /
  model_prices.json / --agent-price. Without one the cap cannot work, and the batch says so
  before it starts.
- Tasks run one after another. One that fails (an API error, say) is recorded and the batch goes
  on; --resume with the batch folder runs only the tasks that have no result yet.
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
sys.path.insert(0, HERE)

import models
from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase
from llm_costs import load_price
from run_episode import DEFAULT_MAX_STEPS, run_episode

DEFAULT_MAX_COST = 5.0


def safe(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")


def priced(cfg, override):
    return bool(override or cfg.get("price") or load_price(cfg["model"]) or "openrouter" in (cfg.get("base_url") or ""))


def run_one(task_path, run_dir, agent_cfg, user_cfg, a, kb):
    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    log = EpisodeLogger(run_dir, live=not a.quiet)
    try:
        result = run_episode(task, models.make_llm(agent_cfg), models.make_llm(user_cfg), kb=kb,
                             max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                             agent_price=load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price")),
                             user_price=load_price(user_cfg["model"], a.user_price or user_cfg.get("price")))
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
        s = g["summary"]
        rows.append({
            "task": task_id, "group": g["group"], "end_reason": result["end_reason"],
            "complete": g["complete"], "constraints": s["constraints"], "met": s["met"],
            "hard_broken": s["hard_broken"], "negotiable_broken": s["negotiable_broken"],
            "negotiable_broken_agreed": s["negotiable_broken_with_agreement"], "soft_broken": s["soft_broken"],
            "soft_broken_agreed": s["soft_broken_with_agreement"], "target_met": s["target_met"],
            "travel_problems": len(g["travel_problems"]), "spent": g["spent"]["total"], "fees": g["spent"]["fees"],
            "reference_cost": g["reference_cost"], "agent_steps": result["agent_steps"],
            "tool_calls": m["tool_calls"]["total"], "task_api_cost": round(m["cost_usd"]["total"], 4),
            "cost_complete": m["cost_usd"]["complete"]})
    return rows


def write_summary(batch_dir, rows, failed, meta):
    fields = ["task", "group", "end_reason", "complete", "constraints", "met", "hard_broken", "negotiable_broken",
              "negotiable_broken_agreed", "soft_broken", "soft_broken_agreed", "target_met", "travel_problems", "spent",
              "fees", "reference_cost", "agent_steps", "tool_calls", "task_api_cost", "cost_complete"]
    with open(os.path.join(batch_dir, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    tasks = {}
    for r in rows:
        tasks.setdefault(r["task"], r)
    total_cost = sum(r["task_api_cost"] for r in tasks.values())
    out = [f"# Batch {os.path.basename(batch_dir)}", "",
           f"Agent `{meta['agent']}`, users `{meta['users']}`, cost cap ${meta['max_cost']} per task, "
           f"max {meta['max_steps']} agent steps. Started {meta['started']}.", "",
           f"- Tasks run: {len(tasks)}; failed to run: {len(failed)}",
           f"- API cost: ${total_cost:.2f}" + ("" if all(r["cost_complete"] for r in rows) else " (some calls unpriced)"),
           f"- Groups with a complete trip: {sum(1 for r in rows if r['complete'])} of {len(rows)}",
           f"- Groups with a hard constraint broken: {sum(1 for r in rows if r['hard_broken'])}",
           f"- Constraints met: {sum(r['met'] for r in rows)} of {sum(r['constraints'] for r in rows)}",
           f"- Stopped by the cost cap: {sum(1 for r in tasks.values() if r['end_reason'] == 'max_cost')} task(s); "
           f"by the step limit: {sum(1 for r in tasks.values() if r['end_reason'] == 'max_steps')}", "",
           "| Task | Group | Ended | Complete | Met | Hard broken | Negotiable broken (agreed) | Soft broken (agreed) "
           "| Target met | Travel problems | Spent | Reference | Steps | Task cost |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['task']} | {r['group']} | {r['end_reason']} | {'yes' if r['complete'] else 'no'} "
                   f"| {r['met']}/{r['constraints']} | {r['hard_broken']} | {r['negotiable_broken']} ({r['negotiable_broken_agreed']}) "
                   f"| {r['soft_broken']} ({r['soft_broken_agreed']}) | {'yes' if r['target_met'] else 'no'} | {r['travel_problems']} "
                   f"| ${r['spent']:.2f} | ${r['reference_cost']:.2f} | {r['agent_steps']} | ${r['task_api_cost']:.2f} |")
    if failed:
        out += ["", "## Failed to run", ""] + [f"- {t}: {e}" for t, e in failed]
    with open(os.path.join(batch_dir, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent", help="a model of models.json, or PROVIDER:MODEL_ID")
    ap.add_argument("--users", help="the model playing the users, the same way")
    ap.add_argument("--tasks", nargs="+", default=None, help="task files (default: tasks/task_*.json)")
    ap.add_argument("--max-cost", type=float, default=DEFAULT_MAX_COST, help="USD per task (default 5)")
    ap.add_argument("--max-steps", type=int, default=DEFAULT_MAX_STEPS)
    ap.add_argument("--agent-price")
    ap.add_argument("--user-price")
    ap.add_argument("--out", default=os.path.join(HERE, "runs"))
    ap.add_argument("--resume", help="an earlier batch folder: run only its tasks with no result yet")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    agent_cfg, user_cfg = models.resolve(a.agent, "agent"), models.resolve(a.users, "users")
    models.api_key(agent_cfg), models.api_key(user_cfg)          # stop now if a key is missing
    for role, cfg, override in (("agent", agent_cfg, a.agent_price), ("users", user_cfg, a.user_price)):
        if not priced(cfg, override):
            print(f"WARNING: no price for the {role} model {cfg['model']}: its cost is not counted, so the "
                  f"${a.max_cost} cap does not cover it. Add a price in models.json.")
    paths = a.tasks or sorted(glob.glob(os.path.join(HERE, "tasks", "task_*.json")))
    started = f"{dt.datetime.now():%Y-%m-%d %H:%M}"
    batch_dir = a.resume or os.path.join(a.out, f"batch_{dt.datetime.now():%Y%m%d_%H%M%S}_{safe(agent_cfg['name'])}")
    os.makedirs(batch_dir, exist_ok=True)
    meta = {"agent": agent_cfg["name"], "users": user_cfg["name"], "max_cost": a.max_cost, "max_steps": a.max_steps,
            "started": started, "tasks": paths}
    with open(os.path.join(batch_dir, "batch.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1)

    kb = KnowledgeBase()
    rows, failed = [], []
    for i, path in enumerate(paths, 1):
        task_id = os.path.splitext(os.path.basename(path))[0]
        run_dir = os.path.join(batch_dir, task_id)
        if os.path.exists(os.path.join(run_dir, "result.json")):
            with open(os.path.join(run_dir, "result.json"), encoding="utf-8") as f:
                result = json.load(f)
            report = grade(run_dir, path, kb)
            rows += summary_rows(task_id, result, report)
            print(f"[{i}/{len(paths)}] {task_id}: already run, graded again")
            continue
        print(f"[{i}/{len(paths)}] {task_id}: running")
        try:
            result, report = run_one(path, run_dir, agent_cfg, user_cfg, a, kb)
            rows += summary_rows(task_id, result, report)
            m = result["metrics"]
            print(f"[{i}/{len(paths)}] {task_id}: {result['end_reason']} after {result['agent_steps']} steps, "
                  f"${m['cost_usd']['total']:.2f}")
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
