"""Collect the units whose translation has to be redone by the stronger model, and
fix mechanically the one Haiku error that can be fixed without retranslating.

1. Copied branch labels (mechanical fix). Some Haiku agents translated the example
   column (the full name, with its bracketed branch label) instead of the unit. Where
   a Haiku unit has no round bracket in Chinese, its English ends with "(...)", the
   example shows the unit followed by a bracket, and the bracket text is not part of a
   glossary name, the trailing "(...)" is removed. -> work/units/fix_copied_labels.tsv
2. Redo pool -> work/units/redo/batches/R0001.tsv ... (500 units each, same columns as
   the ordinary batches), and work/units/redo/pool.tsv with the reason for each unit:
     not_attempted      the agent stopped before reaching the unit
     sound_alike_skip   skipped only because it sounds like another name
     glossary           begins with (or is) a glossary place or brand but the English does not use it
     typeword           a common type word at the end is missing from the English
     pinyin_typeword    a type word was written by sound (Shaokao, Jiudian ...)
     long_word          a run-together word of 22+ letters
     weak_block         inside a range that the translating agent itself reported as rushed or weak
   Units already settled by hand (hand_resolved.tsv) or still stuck (still_stuck.tsv) are left out.
Usage (from TravelBookingBench/):  python translation/build_redo_pool.py
"""
import csv, glob, json, os, re, shutil
from collections import Counter

U, G = "translation/work/units/", "translation/glossary/"
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
units = {r[0]: r for r in rd(U + "units.tsv")}
before = set(json.load(open(U + "batches_done_before_haiku_run.json")))
gloss_en = " \n ".join(r[1] for f in ("known_places.tsv", "brands.tsv") for r in rd(G + f))

# Ranges the Haiku agents themselves reported as weak (from their end-of-batch reports).
WEAK = {"0191": (288100, 289222), "0137": (206317, 207141), "0112": (169158, 10**9), "0254": (383595, 10**9),
        "0176": (0, 10**9), "0124": (0, 10**9), "0111": (0, 10**9)}

batch_of, english = {}, {}
for f in sorted(glob.glob(U + "out/*.tsv")):
    b = os.path.basename(f)[:4]
    for r in rd(f):
        batch_of[r[0]] = b
        english[r[0]] = r[1].strip() if len(r) > 1 else ""

fixes = []
for uid, en in english.items():
    b, zh, ex = batch_of[uid], units[uid][2], units[uid][5]
    if b in before or not en or re.search(r"[(（]", zh):
        continue
    m = re.search(r"\s*\(([^()]*)\)\s*$", en)
    if m and re.search(re.escape(zh) + r"\s*[(（]", ex) and "(" + m.group(1) + ")" not in gloss_en and en[:m.start()].strip():
        fixes.append([uid, b, zh, en, en[:m.start()].strip()])
w = csv.writer(open(U + "fix_copied_labels.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["id", "batch", "chinese", "english_before", "english_after"]); w.writerows(fixes)

reason = {}
for r in rd(U + "skipped_units.tsv"):
    if r[3] == "A_not_attempted":
        reason[r[0]] = "not_attempted"
    elif r[3] == "B_sound_alike":
        reason[r[0]] = "sound_alike_skip"
done_by_hand = {r[0] for r in rd(U + "hand_resolved.tsv")}
stuck = {r[0] for r in rd(U + "still_stuck.tsv")}
for uid in english:  # skipped units that the hand review sent back to the pool
    if not english[uid] and uid not in reason and uid not in done_by_hand and uid not in stuck:
        reason[uid] = "sound_alike_skip"
NAME = {"glossary": "glossary", "typeword": "typeword", "pinyin_tw": "pinyin_typeword", "long_word": "long_word"}
for r in rd(U + "audit_flags.tsv"):
    if r[2] == "haiku" and r[3] in NAME and r[0] not in reason:
        reason[r[0]] = NAME[r[3]]
for uid, b in batch_of.items():
    if b in WEAK and english[uid] and uid[0] == "M" and WEAK[b][0] <= int(uid[1:]) <= WEAK[b][1] and uid not in reason:
        reason[uid] = "weak_block"
for uid in list(reason):
    if uid in done_by_hand or uid in stuck:
        del reason[uid]

pool = sorted(reason, key=lambda u: (u[0], units[u][2]))
shutil.rmtree(U + "redo", ignore_errors=True)
os.makedirs(U + "redo/batches")
wr = lambda p, h, d: csv.writer(open(p, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows([h] + d)
wr(U + "redo/pool.tsv", ["id", "reason", "batch", "chinese", "previous_english"],
   [[u, reason[u], batch_of[u], units[u][2], english[u]] for u in pool])
N = 500
for i in range(0, len(pool), N):
    wr(U + f"redo/batches/R{i // N + 1:04d}.tsv", ["id", "kind", "chinese", "place_type", "example"],
       [[u, units[u][1], units[u][2], units[u][4], units[u][5]] for u in pool[i:i + N]])
print("copied branch labels removed:", len(fixes))
print("redo pool:", len(pool), dict(Counter(reason.values()).most_common()))
print("redo batch files:", (len(pool) + N - 1) // N)
