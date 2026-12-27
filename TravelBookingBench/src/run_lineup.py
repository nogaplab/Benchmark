"""
run_lineup.py — run the same tasks with several models, one batch per model (run_batch.py), one after another.

Usage (from TravelBookingBench/):
  python src/run_lineup.py --check                       one small call per model: key, model id, tool calling
  python src/run_lineup.py --tasks manual_tasks/task_008_new/task_008_new.json [more tasks]
                           [--set lineup] [--models NAME ...] [--max-cost USD] [--max-steps N] [--out runs] [--quiet]

- The models are a set of models.json ("sets"; default "lineup": the models of 2026-12-13) or the
  names after --models. Each model gets its own batch folder in runs/ (batch_<time>_<model>), graded as usual.
- --tasks has no default, on purpose: run only tasks that have a reference (CLAUDE.md).
- A model whose batch fails does not stop the others; the end prints which failed. --max-cost is per task.
- What a model sees. The OpenRouter models run in the plain loop (agent.py): each call sends the conversation (the
  benchmark's prompt, the model's own messages, the tool results) and the tool list, and nothing else. The GPT and
  Gemini models run in their makers' coding agents (Codex, the Gemini CLI; harness_agent.py), each in a container
  with an empty folder and no way out but the model's API and the benchmark's tools. Docker must be running.
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import models


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default="lineup", help='a set of models.json (default "lineup")')
    ap.add_argument("--models", nargs="+", help="model names, instead of a set")
    ap.add_argument("--tasks", nargs="+", help="task files")
    ap.add_argument("--check", action="store_true", help="only test each model with one small call")
    ap.add_argument("--max-cost", type=float, help="USD per task (run_batch's default if left out)")
    ap.add_argument("--max-steps", type=int)
    ap.add_argument("--out")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--full", action="store_true", help="also the detailed reports (run_batch.py --full)")
    ap.add_argument("--test-runs", action="store_true",
                    help="write each model's runs to test_runs/<model folder>/<task>/ (user, 2026-12-21) instead of a dated "
                         "batch folder: the folder is the model's \"folder\" in models.json, or its name with - turned to _. "
                         "Runs already there are kept and graded again")
    a = ap.parse_args()

    reg = models.registry()
    names = models.expand(a.models or [a.set], reg)
    if not a.models and names == [a.set]:
        raise SystemExit(f"no set {a.set!r} in models.json; sets: {', '.join(k for k, v in (reg.get('sets') or {}).items() if isinstance(v, list))}")
    for n in names:
        models.api_key(models.resolve(n, reg=reg))      # stop now on an unknown model or a missing key

    if a.check:
        bad = []
        for n in names:
            cfg = models.resolve(n, reg=reg)
            if cfg.get("harness"):      # a whole harness in a container: no single small call to make
                print(f"{n}: a {cfg['harness']} harness; check its container with: python src/harness_agent.py smoke {cfg['harness']}")
                continue
            try:
                ok = models.check(n)
            except (Exception, SystemExit) as e:
                print(f"{n}: FAILED, {type(e).__name__}: {str(e)[:400]}")
                ok = False
            if not ok:
                bad.append(n)
        print(f"{len(names) - len(bad)} of {len(names)} models answered with a tool call" + (f"; not: {', '.join(bad)}" if bad else ""))
        return 1 if bad else 0

    if not a.tasks:
        raise SystemExit("--tasks is needed (or --check)")
    extra = [x for flag, v in (("--max-cost", a.max_cost), ("--max-steps", a.max_steps), ("--out", a.out)) if v is not None
             for x in (flag, str(v))] + (["--quiet"] if a.quiet else []) + (["--full"] if a.full else [])
    failed = []
    for i, n in enumerate(names, 1):
        print(f"===== [{i}/{len(names)}] {n} =====", flush=True)
        where = []
        if a.test_runs:
            folder = (reg["models"].get(n) or {}).get("folder") or n.replace("-", "_")
            where = ["--resume", os.path.join(os.path.dirname(HERE), "test_runs", folder)]
        code = subprocess.run([sys.executable, os.path.join(HERE, "run_batch.py"), "--agent", n, "--tasks", *a.tasks, *extra, *where]).returncode
        if code:
            failed.append(n)
    print(f"done: {len(names) - len(failed)} of {len(names)} batches ran" + (f"; failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
