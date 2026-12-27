"""
shuffle_letters.py — new group letters for a task that is built already (user, 2026-12-17: a group's letter must say
nothing about its role, city or partner, so that nothing learned from the letters of one task helps on another).

In the train tasks built before that date, groups A, B and C always needed the take-back item, D, E and F held it, the
pairs were G-J, H-K or I-L, and every third letter was the same city. This gives every group another letter, drawn per
task, everywhere the letter appears in the task file: ids, keys, lists and sentences. Nothing else changes: the same
groups, stock, codes and reference. Then the reference is replayed through run_episode.py and graded, and the write-up
is written again. A file is replaced only if putting the old letters back gives the old file exactly, and the replay passes.

  python src/shuffle_letters.py <work folder> train_tasks/k*/k*.json
"""

import json
import os
import random
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

L = "ABCDEFGHIJKLMNO"
# text a traveller says: "I" and "A" are words there; a letter is a group's only after "group"
SPOKEN = re.compile(r"\b(as group )([A-O])\b")
CONSTRAINT = re.compile(r"\b([A-O])(-[A-Z][a-z]+-\d+)\b")
# free text of the hidden part: every form a letter takes there
NOTES = [re.compile(p) for p in (
    r"(\bgroups? )([A-O])\b", r"(\bgroups [A-O] and )([A-O])\b", r"(\bgroup\(s\) )([A-O])\b", r"(\bgroup\(s\) (?:[A-O], )+)([A-O])\b",
    r"(['\"])([A-O])(?=['\"])", r"(\btake-back: )([A-O])(?= holds)", r"(, )([A-O])(?= needs it)")]
NOTE_KEYS = {"why", "design", "preference", "design_fixes", "items"}


def retext(s, m, notes):
    """Every match is found in the old text and replaced at once, so no letter is changed twice."""
    at = {}
    for pat in [CONSTRAINT, SPOKEN] + (NOTES if notes else []):
        for x in pat.finditer(s):
            i = x.start(1) if pat is CONSTRAINT else x.start(2)
            at[i] = m[s[i]]
    return "".join(at.get(i, ch) for i, ch in enumerate(s))


def walk(x, m, path=()):
    notes = bool(NOTE_KEYS & set(path)) and "hidden" in path
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            k2 = k
            if re.fullmatch(r"[A-O]", k):
                k2 = m[k]
            elif path[-1:] == ("clusters",):
                assert re.fullmatch(r"[A-O]+", k), k
                k2 = "".join(sorted(m[c] for c in k))
            out[k2] = walk(v, m, path + (k,))
        return {k: out[k] for k in sorted(out)} if out and all(re.fullmatch(r"[A-O]+", k) for k in out) else out
    if isinstance(x, list):
        out = [walk(v, m, path) for v in x]
        if path == ("groups",):
            out.sort(key=lambda g: g["group_id"])
        return out
    if isinstance(x, str):
        return m[x] if re.fullmatch(r"[A-O]", x) else retext(x, m, notes)
    return x


def canon(x):
    """The same whatever the order of keys."""
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def one(path, work):
    import light_reference
    old = json.load(open(path, encoding="utf-8"))
    tid = old["task_id"]
    if (old["hidden"].get("letters") or {}).get("shuffled"):
        return f"{tid}: shuffled already"
    new_letters = list(L)
    random.Random(f"letters-{tid}").shuffle(new_letters)
    m = dict(zip(L, new_letters))
    task = walk(old, m)
    back = walk(task, {v: k for k, v in m.items()})
    if canon(back) != canon(old):
        return f"{tid}: WRONG, the old letters do not give the old file back"
    task["hidden"]["letters"] = {"shuffled": True, "by": "src/shuffle_letters.py", "old_to_new": m}
    out = os.path.join(work, tid)
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"{tid}.json")
    json.dump(task, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    bad = light_reference.replay(p, task["hidden"]["reference"], os.path.join(out, "replay"))
    if bad:
        return f"{tid}: WRONG, replay {bad}"
    task = json.load(open(p, encoding="utf-8"))
    a, b = old["hidden"]["reference"], task["hidden"]["reference"]
    if a["cost"] != b["cost"] or a["replay"] != b["replay"]:
        return f"{tid}: WRONG, the replay differs: {a['replay']} {b['replay']}"
    for cmd in (["check_light_task.py", p, "--quick"], ["light_task_md.py", p]):
        r = subprocess.run([sys.executable, os.path.join(HERE, cmd[0]), *cmd[1:]], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                           env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        open(os.path.join(out, "check.log"), "a", encoding="utf-8").write(r.stdout + r.stderr)
        if r.returncode:
            return f"{tid}: WRONG at {cmd[0]}, see {out}"
    json.dump(old, open(os.path.join(out, "before.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for ext in (".json", ".md"):
        data = open(os.path.splitext(p)[0] + ext, "rb").read()
        open(os.path.splitext(path)[0] + ext, "wb").write(data)
    return f"{tid}: ok"


if __name__ == "__main__":
    import glob
    sys.stdout.reconfigure(encoding="utf-8")
    os.chdir(ROOT)
    files = sorted(f for a in sys.argv[2:] for f in glob.glob(a))
    res = []
    for f in files:
        res.append(one(f, sys.argv[1]))
        print(res[-1], flush=True)
    print(f"{sum('WRONG' not in r for r in res)} of {len(res)} ok")
