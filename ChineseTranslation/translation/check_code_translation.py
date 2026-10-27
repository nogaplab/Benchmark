"""Check the translated copy of the code in TravelBookingBench/group_travelbench/.

Reports: files of the original that have no copy, whether every copy compiles, and every
line of a copy that still contains Chinese.
Usage (from TravelBookingBench/):  python translation/check_code_translation.py
"""
import glob
import os
import re
import sys

HAN = re.compile(r"[一-鿿]")
ORIGINAL = "../GroupTravelBench/group_travelbench"
COPY = "group_travelbench"


def files(root):
    return {os.path.relpath(p, root).replace(os.sep, "/")
            for p in glob.glob(root + "/**/*.py", recursive=True)}


def chinese_lines(path):
    with open(path, encoding="utf-8") as f:
        return [(n, line.strip()) for n, line in enumerate(f, 1) if HAN.search(line)]


sys.stdout.reconfigure(encoding="utf-8")
original, copy = files(ORIGINAL), files(COPY)
print("original files: %d | copied: %d | not copied: %s" % (len(original), len(copy), sorted(original - copy) or "none"))
before = left = 0
for name in sorted(copy):
    path = COPY + "/" + name
    with open(path, encoding="utf-8") as f:
        compile(f.read(), path, "exec")
    if name in original:
        before += len(chinese_lines(ORIGINAL + "/" + name))
    lines = chinese_lines(path)
    left += len(lines)
    for n, text in lines:
        print("%s:%d  %s" % (name, n, text[:110]))
print("all copies compile | lines with Chinese: %d in the original, %d left in the copy" % (before, left))
