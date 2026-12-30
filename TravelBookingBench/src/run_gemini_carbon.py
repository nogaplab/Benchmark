"""Validate the Carbon batch by default. --run starts or resumes the paid batch."""
import argparse
import json
import os
from pathlib import Path
import sys

import models

ROOT = Path(__file__).resolve().parent.parent
MODEL = "hermes-gemini-4-carbon"
OUTPUT = Path("test_runs/gemini_carbon_default")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="Authorize paid generation without step or cost caps")
    parser.add_argument("--agent-price", help="USD per million input,output,cached input tokens")
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    os.chdir(ROOT)
    cfg = models.resolve(MODEL)
    if not os.environ.get(cfg["auth_env"]):
        parser.error("GEMINI_API_KEY is missing")
    tasks = sorted(Path("test_tasks").glob("*/*.json"))
    if len(tasks) != 32 or len({p.stem for p in tasks}) != 32:
        parser.error("Expected exactly 32 unique test tasks")
    for path in tasks:
        if path.parent.name != path.stem or json.loads(path.read_text(encoding="utf-8"))["task_id"] != path.stem:
            parser.error(f"Task identity mismatch in {path}")
    batch = OUTPUT / "batch.json"
    if batch.exists():
        prior = json.loads(batch.read_text(encoding="utf-8"))
        if prior["agent"] != MODEL or prior["tasks"] != list(map(str, tasks)):
            parser.error("Existing batch has a different model or task list")
    if args.agent_price:
        parser.error("Keep the configured Carbon rates for all parallel workers")
    print(f"{MODEL}, {len(tasks)} tasks, no step or dollar cap, full reports in {OUTPUT}", flush=True)
    if args.run:
        import carbon_workers
        os.umask(0o077)
        OUTPUT.mkdir(exist_ok=True, parents=True)
        if not batch.exists():
            import datetime
            prior = dict(agent=MODEL, users="scripted", max_steps=None, max_cost=None,
                         started=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), tasks=list(map(str, tasks)))
            with batch.open("x") as f:
                json.dump(prior, f, indent=1)
        if args.worker:
            return carbon_workers.worker(OUTPUT, prior, cfg)
        return carbon_workers.coordinate(OUTPUT, prior)
    print("Validation only. No tasks started.")


if __name__ == "__main__":
    main()
