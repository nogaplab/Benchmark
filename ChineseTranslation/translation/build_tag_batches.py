"""Cut the tags that still need English into batch files for translation by hand.

Tags the keyword glossary already covers keep that English and are not put in a batch.
The rest are sorted by their text, so that similar tags sit together, and written to
translation/work/tags/batches/NN.tsv (id, zh, groups), 1,000 per file.
Usage (from TravelBookingBench/):  python translation/build_tag_batches.py
"""
import csv
import os

SIZE = 1000
with open("translation/tags.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f, delimiter="\t"))[1:]
todo = sorted((r for r in rows if not r[3]), key=lambda r: r[0])
os.makedirs("translation/work/tags/batches", exist_ok=True)
os.makedirs("translation/work/tags/out", exist_ok=True)
for start in range(0, len(todo), SIZE):
    path = "translation/work/tags/batches/%02d.tsv" % (start // SIZE + 1)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "zh", "groups"])
        for i, r in enumerate(todo[start:start + SIZE], start + 1):
            w.writerow(["t%05d" % i, r[0], r[1]])
print("tags to translate:", len(todo), "| batches:", (len(todo) + SIZE - 1) // SIZE)
