"""Check every translated batch in translation/work/units/out/ against its batch file.

A batch is valid when its output has the same ids in the same order as the
batch, no Chinese characters in any English cell, and every row has either an
English value or a note. Prints the batch numbers that are missing or invalid
(as a JSON list on the last line), and with --delete-invalid removes invalid
output files so that those batches can be redone.

Usage (from TravelBookingBench/):  python translation/check_unit_outputs.py [--delete-invalid]
"""
import csv
import glob
import json
import os
import re
import sys

HAN = re.compile(r"[\u4e00-\u9fff]")
B, O = "translation/work/units/batches/", "translation/work/units/out/"
read = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]

valid, invalid, missing = [], [], []
translated = skipped = 0
for bf in sorted(glob.glob(B + "*.tsv")):
    n = os.path.basename(bf)[:4]
    of = O + n + ".tsv"
    if not os.path.exists(of):
        missing.append(n)
        continue
    try:
        src, out = read(bf), read(of)
        problem = None
        if [r[0] for r in src] != [r[0] for r in out if r]:
            problem = "ids differ"
        elif any(len(r) > 1 and HAN.search(r[1]) for r in out):
            problem = "Chinese left in English"
        elif any(not (len(r) > 1 and r[1].strip()) and not (len(r) > 2 and r[2].strip()) for r in out):
            problem = "row with neither English nor note"
    except Exception as exc:  # unreadable file
        problem = f"unreadable: {exc}"
    if problem:
        invalid.append(n)
        print("INVALID", n, problem)
        if "--delete-invalid" in sys.argv:
            os.remove(of)
    else:
        valid.append(n)
        translated += sum(1 for r in out if len(r) > 1 and r[1].strip())
        skipped += sum(1 for r in out if not (len(r) > 1 and r[1].strip()))
print(f"valid {len(valid)} | invalid {len(invalid)} | missing {len(missing)} | translated {translated} | skipped {skipped}")
print(json.dumps(sorted(invalid + missing)))
