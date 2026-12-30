"""Add two reverse-order workers to the original sequential Carbon batch (Linux)."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import run_batch as batch

def lock(file):
    try:
        fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False


def claim(out, tasks):
    # The already-running sequential runner opens events.jsonl for writing
    # before starting Hermes. Reserve an empty, non-writable directory atomically.
    # If that runner created the directory first, it owns the task.
    for path in reversed(tasks):
        name = Path(path).stem
        dest = out / name
        work = out / '.workers' / name
        if work.exists() or (out / (name + '_error.txt')).exists():
            continue
        try:
            dest.mkdir(mode=0o500)
        except FileExistsError:
            continue
        if os.access(dest, os.W_OK):
            raise RuntimeError('Reservation requires an unprivileged user')
        work.mkdir()
        return path, work, dest
    return None


def publish(work, dest):
    # Publish the entire graded directory at once. Protect the trace even
    # if the sequential runner checked result.json just before the rename.
    (work / 'events.jsonl').chmod(0o400)
    work.replace(dest)


def worker(out, meta, cfg):
    kb = batch.KnowledgeBase()
    args = SimpleNamespace(quiet=True, full=True, max_steps=None, max_cost=None, agent_price=None)
    while not (out / '.workers/paused').exists():
        job = claim(out, meta['tasks'])
        if job is None:
            return
        path, work, dest = job
        print('claimed', dest.name, flush=True)
        try:
            result, _ = batch.run_one(path, str(work), cfg, args, kb)
            publish(work, dest)
            print(dest.name, result['end_reason'], result['agent_steps'], flush=True)
            if result['end_reason'] == 'error':
                (out / '.workers/paused').touch()
                return
        except BaseException:
            (out / '.workers/paused').touch()
            raise


def summarize(out, meta):
    scores, rows, failed = [], [], []
    for path in meta['tasks']:
        name = Path(path).stem
        run = out / name
        if not (run / 'result.json').exists():
            failed.append((name, 'No completed result. Check worker logs before retrying.'))
            continue
        result = json.loads((run / 'result.json').read_text())
        report = json.loads((run / 'grade_full.json').read_text())
        scores.append(batch.score_row(name, result, report))
        rows.extend(batch.summary_rows(name, result, report))
        # Keep any legacy runner reservation warning out of the final report.
        warning = out / (name + '_error.txt')
        if warning.exists() and 'PermissionError' in warning.read_text():
            warning.replace(out / '.workers' / warning.name)
    batch.write_all(str(out), scores, rows, failed, meta, True)
    print('Consolidated', len(scores), 'results.', flush=True)


def coordinate(out, meta):
    folder = out / '.workers'
    folder.mkdir(exist_ok=True)
    with (folder / 'controller.lock').open('a') as controller, (out / '.batch.lock').open('a') as original:
        if not lock(controller):
            raise SystemExit('Carbon coordinator already running')
        solo = lock(original)
        children = []
        for i in range(3 if solo else 2):
            with (folder / f'worker-{i+1}.log').open('a') as log:
                children.append(subprocess.Popen([sys.executable, '-u', 'src/run_gemini_carbon.py', '--run', '--worker'],
                    stdout=log, stderr=subprocess.STDOUT, pass_fds=(controller.fileno(), original.fileno())))
        print('Started', len(children), 'workers. Original active:', not solo, flush=True)
        for child in children:
            child.wait()
        # Only one summary writer. Wait for the old sequential batch to exit.
        if not solo:
            fcntl.flock(original, fcntl.LOCK_EX)
        summarize(out, meta)
        if any(c.returncode for c in children):
            raise SystemExit('Check worker logs')
