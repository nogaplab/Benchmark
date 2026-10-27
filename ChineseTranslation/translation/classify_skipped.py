"""Collect every skipped unit from the translated batches and sort it by reason.

Writes translation/work/units/skipped_units.tsv with a `reason` column:
  A_not_attempted   the agent stopped before reaching the unit
  B_sound_alike     skipped only because it is pronounced like another name
  C_fandian         cannot tell whether 饭店 is a hotel or a restaurant
  D_pronunciation   unsure how a character is read
  E_damaged         damaged text, or not a place name
  F_other           any other doubt
Usage (from TravelBookingBench/):  python translation/classify_skipped.py
"""
import csv, glob, json, os, re
from collections import Counter

U = "translation/work/units/"
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]


def reason(note):
    l = note.lower()
    if re.search(r"not translated yet|not reached|stopped at|re-run|needs translating|not done|ran out|out of (time|context)|unfinished", l):
        return "A_not_attempted"
    if re.search(r"sound-?alike|same (english )?spelling|same pinyin|collision|collides|homophone|cluster|shared with|spelled the same|pronounced like|sounds like", l):
        return "B_sound_alike"
    if re.search(r"饭店|fandian|hotel or restaurant", l):
        return "C_fandian"
    if re.search(r"pronunc|read|rare|character|polyphon|unsure how", l):
        return "D_pronunciation"
    if re.search(r"damag|cut off|truncat|typo|garbl|incomplete|not a place|not a name", l):
        return "E_damaged"
    return "F_other"


before = set(json.load(open(U + "batches_done_before_haiku_run.json")))
units = {r[0]: r for r in rd(U + "units.tsv")}
rows = []
for f in sorted(glob.glob(U + "out/*.tsv")):
    b = os.path.basename(f)[:4]
    for r in rd(f):
        if not (len(r) > 1 and r[1].strip()):
            u = units[r[0]]
            note = r[2].strip() if len(r) > 2 else ""
            rows.append([r[0], b, "first" if b in before else "haiku", reason(note), u[1], u[2], u[3], u[4], u[5], note])
w = csv.writer(open(U + "skipped_units.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["id", "batch", "model", "reason", "kind", "chinese", "names_using_it", "place_type", "example", "note"])
w.writerows(rows)
print("batches read:", len(glob.glob(U + "out/*.tsv")), "| skipped:", len(rows))
for k, v in sorted(Counter(r[3] for r in rows).items()):
    print(f"  {v:6d}  {k}")
