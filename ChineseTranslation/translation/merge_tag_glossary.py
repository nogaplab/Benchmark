"""Build the tag glossary from the translated batches and report on it.

Input:
  translation/tags.tsv                        every unique tag (build_tag_inventory.py)
  translation/work/tags/batches/NN.tsv        the batches (id, zh, groups)
  translation/work/tags/out/NN.tsv            the translations (id, en, note)
  translation/glossary/keywords.tsv           the keyword glossary
  translation/work/tags/overrides.tsv         hand corrections (zh, en, reason), applied last
Output:
  translation/glossary/tags.tsv               zh, en, groups, source, note
                                              source = keyword_glossary or batch
  translation/work/tags/untranslated.tsv      tags left empty by the translator, with the reason
  translation/work/tags/same_english.tsv      every English text that more than one Chinese text
                                              has (tags and keywords together), with how the
                                              Chinese texts differ
A tag that is also a keyword always takes the keyword glossary's English.
Usage (from TravelBookingBench/):  python translation/merge_tag_glossary.py
"""
import csv
import glob
import os
import re
import sys
from collections import Counter, defaultdict

from sentence_case import recase

HAN = re.compile(r"[一-鿿]")


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))[1:]


def skeleton(text):
    """The text without punctuation and spaces: equal skeletons differ only in punctuation."""
    return re.sub(r"[\W_]+", "", text)


keywords = {r[0]: r[1] for r in read("translation/glossary/keywords.tsv")}
inventory = read("translation/tags.tsv")

english, notes = {}, {}
for batch in sorted(glob.glob("translation/work/tags/batches/*.tsv")):
    out = "translation/work/tags/out/" + os.path.basename(batch)
    want, got = read(batch), read(out)
    if [r[0] for r in want] != [r[0] for r in got]:
        sys.exit("ids differ in " + out)
    for w, g in zip(want, got):
        g += [""] * (3 - len(g))
        if HAN.search(g[1]):
            sys.exit("Chinese in the English of %s in %s" % (g[0], out))
        english[w[1]] = g[1].strip()
        notes[w[1]] = g[2].strip()

# Hand corrections by Claude: tags whose batch English was the same as a keyword's English.
for zh, en, reason in read("translation/work/tags/overrides.tsv"):
    english[zh], notes[zh] = en, reason

rows, untranslated = [], []
for r in inventory:
    zh = r[0]
    if zh in keywords:
        rows.append([zh, keywords[zh], r[1], "keyword_glossary", ""])
    elif zh not in english:
        sys.exit("no translation row for " + zh)
    elif not english[zh]:
        untranslated.append([zh, r[1], r[2], notes[zh]])
    else:
        rows.append([zh, recase(english[zh]), r[1], "batch", notes[zh]])

with open("translation/glossary/tags.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "en", "groups", "source", "note"])
    w.writerows(rows)
with open("translation/work/tags/untranslated.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "groups", "occurrences", "translator_note"])
    w.writerows(untranslated)

# Same English for different Chinese, tags and keywords together.
by_english = defaultdict(set)
for zh, en in keywords.items():
    by_english[en.lower()].add(zh)
for zh, en, *_ in rows:
    by_english[en.lower()].add(zh)
kinds = Counter()
with open("translation/work/tags/same_english.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["en", "how_many", "kind", "involves_keyword", "zh_texts"])
    for en, zhs in sorted(by_english.items()):
        if len(zhs) < 2:
            continue
        kind = "punctuation only" if len({skeleton(z) for z in zhs}) == 1 else "different wording"
        with_keyword = "yes" if any(z in keywords for z in zhs) else "no"
        kinds[(kind, with_keyword)] += 1
        w.writerow([en, len(zhs), kind, with_keyword, " | ".join(sorted(zhs))])

print("tags in the glossary: %d (from the keyword glossary: %d, from the batches: %d)" % (
    len(rows), sum(1 for r in rows if r[3] == "keyword_glossary"), sum(1 for r in rows if r[3] == "batch")))
print("left untranslated with a reason:", len(untranslated))
print("translated tags that carry a note:", sum(1 for r in rows if r[4]))
print("English texts shared by more than one Chinese text:", sum(kinds.values()))
for (kind, with_keyword), n in sorted(kinds.items()):
    print("  %-18s involves a keyword: %-3s %d" % (kind, with_keyword, n))
