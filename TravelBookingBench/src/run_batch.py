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
- A run can be stopped at any moment and goes on where it was (user, 2026-12-27): every reply is saved in
  the run folder (replies.jsonl, llm.SavedReplies), and --resume replays them and continues live. A run that
  ends in an error is tried again from there, up to --retries times. Not for harness agents.
- Every task gets its own run folder inside the batch folder (log.md, events.jsonl, timeline.csv,
  result.json, grade.md, grade.json). The batch folder gets summary.csv and summary.md: one row per
  task with the grade (user, 2026-12-21): passed or failed, what failed, and the price difference from
  the reference price. All by code, no model.
- --full: also the detailed reports of every run (grade.py --full) and the summary with one row per
  group (summary_full.csv, summary_full.md).
"""

import argparse
import csv
import datetime as dt
import glob
import json
import os
import re
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # TravelBookingBench/: data/, tasks/, runs/ (the code is in src/ since 2026-11-24)
sys.path.insert(0, HERE)

import models
from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase
from llm import SavedReplies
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
    subscription = agent_cfg.get("harness") == "codex-chatgpt"
    log = EpisodeLogger(run_dir, live=not a.quiet, append=subscription)
    price = load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price"))
    try:
        if agent_cfg.get("harness"):        # a whole harness as the agent, in a container (harness_agent.py)
            from harness_agent import run_harness_episode
            result = run_harness_episode(task, agent_cfg, kb=kb, max_steps=a.max_steps, max_cost=a.max_cost,
                                         logger=log, agent_price=price)
        else:
            llm = SavedReplies(models.make_llm(agent_cfg), os.path.join(run_dir, "replies.jsonl"))
            if llm.resumed_from:
                print(f"{task['task_id']}: going on after {llm.resumed_from} saved replies", flush=True)
            result = run_episode(task, llm, kb=kb,
                                 max_steps=a.max_steps, max_cost=a.max_cost, logger=log, agent_price=price)
    finally:
        log.close()
    if subscription and result["end_reason"] == "error":
        raise RuntimeError(result["error"] or "Codex episode interrupted")
    target = os.path.join(run_dir, "result.json")
    with open(target + ".tmp", "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, indent=1, default=str)
    os.replace(target + ".tmp", target)
    report = grade(run_dir, task_path, kb, full=a.full)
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


def score_row(task_id, result, report):
    """One row per task: the grade (grade.score) and how the run ended."""
    s, m = report["score"], result["metrics"]
    what = [f"link {x}" for x in s["failed_links"]] + [f"{g}: " + "; ".join(w) for g, w in s["failed_groups"].items()]
    return {"task": task_id, "passed": s["passed"], "groups_passed": s["groups_passed"], "groups": s["groups"],
            "failed_on": " | ".join(what), "spent": s["spent"], "reference_price": s["reference_price"],
            "price_difference": s["price_difference"], "end_reason": result["end_reason"],
            "agent_steps": result["agent_steps"], "task_api_cost": round(m["cost_usd"]["total"], 4)}


def write_scores(batch_dir, scores, failed, meta):
    with open(os.path.join(batch_dir, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["task", "passed", "groups_passed", "groups", "failed_on", "spent", "reference_price",
                                          "price_difference", "end_reason", "agent_steps", "task_api_cost"])
        w.writeheader()
        w.writerows(scores)
    money = lambda x: "—" if x is None else f"{'-' if x < 0 else ''}${abs(x):,.2f}"
    passed = [r for r in scores if r["passed"]]
    diffs = [r["price_difference"] for r in passed if r["price_difference"] is not None]
    out = [f"# Batch {os.path.basename(batch_dir)}", "",
           f"Agent `{meta['agent']}`, cost cap ${meta['max_cost']} per task, {('max ' + str(meta['max_steps'])) if meta['max_steps'] is not None else 'unlimited'} agent steps. "
           f"Started {meta['started']}.", "",
           f"- Tasks run: {len(scores)}; failed to run: {len(failed)}",
           f"- **Passed: {len(passed)} of {len(scores)}** (every group has a full trip that fits its requirements)",
           "- **Price difference from the reference price, over the tasks passed:** "
           + (f"{money(sum(diffs))} in all, {money(sum(diffs) / len(diffs))} a task" if diffs else "—"), "",
           "| Task | Result | Groups passed | Spent | Reference price | Price difference | Ended | Failed on |",
           "|---|---|---|---|---|---|---|---|"]
    for r in scores:
        d = r["price_difference"]
        out.append(f"| {r['task']} | {'passed' if r['passed'] else '**failed**'} | {r['groups_passed']} of {r['groups']} "
                   f"| {money(r['spent'])} | {money(r['reference_price'])} | {'—' if d is None else ('+' if d > 0 else '') + money(d)} "
                   f"| {r['end_reason']} | {r['failed_on'].replace(' | ', '<br>') or '—'} |")
    if failed:
        out += ["", "## Failed to run", ""] + [f"- {t}: {e}" for t, e in failed]
    with open(os.path.join(batch_dir, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def write_all(batch_dir, scores, rows, failed, meta, full):
    write_scores(batch_dir, scores, failed, meta)
    if full:
        write_summary(batch_dir, rows, failed, meta)


def write_summary(batch_dir, rows, failed, meta):
    """The summary with one row per group; only with --full (summary_full.csv, summary_full.md)."""
    fields = ["task", "group", "end_reason", "complete", "judged", "constraints", "met", "hard_broken", "negotiable_broken",
              "negotiable_broken_agreed", "in_return_broken", "target_met", "travel_problems",
              "not_cancelled", "spent",
              "fees", "reference_cost", "agent_steps", "tool_calls", "task_api_cost", "cost_complete",
              "failed_by_cross_group"]
    with open(os.path.join(batch_dir, "summary_full.csv"), "w", newline="", encoding="utf-8") as f:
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
           f"{('max ' + str(meta['max_steps'])) if meta['max_steps'] is not None else 'unlimited'} agent steps. Started {meta['started']}.", "",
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
    with open(os.path.join(batch_dir, "summary_full.md"), "w", encoding="utf-8") as f:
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
    ap.add_argument("--retries", type=int, default=5, help="times a run that ended in an error goes on from its last step")
    ap.add_argument("--retry-minutes", type=float, default=5)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--full", action="store_true", help="also the detailed reports of every run and the summary per group")
    a = ap.parse_args()

    agent_cfg = models.resolve(a.agent, "agent")
    if a.max_steps == 0:
        if agent_cfg.get("harness") != "codex-chatgpt" or not 0 < a.max_cost < float("inf") or not agent_cfg.get("price"):
            ap.error("Unlimited steps require priced subscription Codex and a positive finite budget")
        a.max_steps = None
    models.api_key(agent_cfg)          # stop now if the key is missing
    if agent_cfg.get("harness"):
        pass                            # its cost is the harness's own estimate when no price is set
    elif not priced(agent_cfg, a.agent_price):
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
    rows, scores, failed = [], [], []
    for i, path in enumerate(paths, 1):
        task_id = os.path.splitext(os.path.basename(path))[0]
        run_dir = os.path.join(batch_dir, task_id)
        done = None
        if os.path.exists(os.path.join(run_dir, "result.json")):
            with open(os.path.join(run_dir, "result.json"), encoding="utf-8") as f:
                done = json.load(f)
        if done is not None and done["end_reason"] != "error":     # a run that ended in an error runs again
            result = done
            report = grade(run_dir, path, kb, full=a.full)
            rows += summary_rows(task_id, result, report)
            scores.append(score_row(task_id, result, report))
            print(f"[{i}/{len(paths)}] {task_id}: already run, graded again")
            continue
        print(f"[{i}/{len(paths)}] {task_id}: running")
        try:
            result, report = run_one(path, run_dir, agent_cfg, a, kb)
            for n in range(0 if agent_cfg.get("harness") else a.retries):
                if result["end_reason"] != "error" or "saved run differs" in result["error"]:
                    break
                print(f"{task_id}: {result['error'][:200]}; going on from the same step in {a.retry_minutes:g} min", flush=True)
                time.sleep(a.retry_minutes * 60)
                result, report = run_one(path, run_dir, agent_cfg, a, kb)
            rows += summary_rows(task_id, result, report)
            scores.append(score_row(task_id, result, report))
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
            if agent_cfg.get("harness") == "codex-chatgpt":
                write_all(batch_dir, scores, rows, failed, meta, a.full)
                raise SystemExit("Batch paused. Review the failed episode before continuing.")
        write_all(batch_dir, scores, rows, failed, meta, a.full)
    write_all(batch_dir, scores, rows, failed, meta, a.full)
    print(f"summary: {os.path.join(batch_dir, 'summary.md')}")


if __name__ == "__main__":
    main()
