"""Check the translated tag batches in translation/work/tags/out/ against their batch files.

For each batch: the same ids in the same order, no Chinese in the English, and every row
either translated or carrying a note. A note that only says the row was not done counts as a
failure, not as a skip.
Usage (from TravelBookingBench/):  python translation/check_tag_outputs.py
"""
import csv
import glob
import os
import re

HAN = re.compile(r"[\u4e00-\u9fff]")
NOT_DONE = re.compile(r"not (yet )?(translated|done)|todo|pending", re.I)


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))[1:]


done = translated = skipped = 0
for batch in sorted(glob.glob("translation/work/tags/batches/*.tsv")):
    name = os.path.basename(batch)
    out = "translation/work/tags/out/" + name
    if not os.path.exists(out):
        print(name, "MISSING")
        continue
    want, got = read(batch), read(out)
    faults = []
    if [r[0] for r in want] != [r[0] for r in got]:
        faults.append("ids differ (%d rows wanted, %d found)" % (len(want), len(got)))
    for r in got:
        r += [""] * (3 - len(r))
        if HAN.search(r[1]):
            faults.append("Chinese in the English of " + r[0])
        if not r[1].strip() and (not r[2].strip() or NOT_DONE.search(r[2])):
            faults.append("not translated and no reason: " + r[0])
    if faults:
        print(name, "FAILED:", len(faults), "faults, first:", faults[0])
        continue
    done += 1
    translated += sum(1 for r in got if r[1].strip())
    skipped += sum(1 for r in got if not r[1].strip())
    print(name, "ok")
print("batches ok: %d | translated: %d | skipped with a note: %d" % (done, translated, skipped))
