"""Build the keyword glossary from the hand-written English and check it.

Input:
  translation/keywords.tsv              every unique keyword (build_keyword_inventory.py)
  translation/work/keywords_en_*.txt    hand-written English, one line per keyword:
                                        Chinese = English ## optional note
Output:
  translation/glossary/keywords.tsv                 zh, en, groups, note
  translation/work/keyword_vs_name_glossary.tsv     keywords whose English differs from the
                                                    English the place-name glossary gives the
                                                    same Chinese word

Checks (the script stops if one fails):
  - every keyword has exactly one English, and no English is given for an unknown keyword
  - no English is empty or still contains Chinese
  - no two different keywords have the same English (capital letters ignored). The scoring
    compares category words by exact match, so two categories that shared an English word
    would be merged into one.
Usage (from TravelBookingBench/):  python translation/merge_keyword_glossary.py
"""
import csv
import glob
import re
import sys
from collections import defaultdict

from sentence_case import recase

HAN = re.compile(r"[一-鿿]")


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))[1:]


inventory = read_tsv("translation/keywords.tsv")
groups = {r[0]: r[1] for r in inventory}

english, notes, problems = {}, {}, []
for path in sorted(glob.glob("translation/work/keywords_en_*.txt")):
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            body, _, note = line.partition(" ## ")
            zh, sep, en = body.partition(" = ")
            if not sep:
                problems.append("%s line %d: no ' = '" % (path, number))
                continue
            if zh in english:
                problems.append("%s line %d: %s is translated twice" % (path, number, zh))
            english[zh] = en.strip()
            notes[zh] = note.strip()

for zh in groups:
    if zh not in english:
        problems.append("no English for %s" % zh)
for zh, en in english.items():
    if zh not in groups:
        problems.append("%s is not in the inventory" % zh)
    if not en:
        problems.append("empty English for %s" % zh)
    if HAN.search(en):
        problems.append("Chinese left in the English of %s: %s" % (zh, en))

# Lower case except names (see sentence_case.py). Airline and aircraft names are names as a whole.
for zh in list(english):
    if zh in groups and not set(groups[zh].split(",")) & {"airline", "aircraft"}:
        english[zh] = recase(english[zh])

by_english = defaultdict(list)
for zh, en in english.items():
    by_english[en.lower()].append(zh)
for en, zhs in by_english.items():
    if len(zhs) > 1:
        problems.append("same English '%s' for: %s" % (en, ", ".join(zhs)))

if problems:
    sys.stdout.reconfigure(encoding="utf-8")
    print("%d problems:" % len(problems))
    for p in problems:
        print("  " + p)
    sys.exit(1)

with open("translation/glossary/keywords.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "en", "groups", "note"])
    for r in inventory:
        w.writerow([r[0], english[r[0]], r[1], notes[r[0]]])

# Compare with the place-name glossary (information only).
name_english = defaultdict(set)
for name in ("type_words", "brands", "known_places"):
    for r in read_tsv("translation/glossary/%s.tsv" % name):
        name_english[r[0]].add(r[1])
for r in read_tsv("translation/glossary/labels.tsv"):
    name_english[r[1]].add(r[2])
same = different = 0
with open("translation/work/keyword_vs_name_glossary.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "keyword_glossary", "name_glossary", "note"])
    for r in inventory:
        zh = r[0]
        if zh not in name_english:
            continue
        if english[zh].lower() in {e.lower() for e in name_english[zh]}:
            same += 1
        else:
            different += 1
            w.writerow([zh, english[zh], " / ".join(sorted(name_english[zh])), notes[zh]])

print("keywords in the glossary:", len(english))
print("with a note:", sum(1 for n in notes.values() if n))
print("also in the place-name glossary: %d (same English: %d, different: %d)" % (same + different, same, different))
