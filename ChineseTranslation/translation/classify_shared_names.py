"""Sort the full names that share an English name into allowed and not-yet-decided cases.

  same_meaning   the Chinese names differ only in words that the glossary gives the same
                 English (酒店/宾馆 both "Hotel"), or only in punctuation and spacing,
                 or in simplified/traditional or variant spellings of 市 etc. Allowed.
  sound_alike    anything else: different Chinese characters that came out with the same
                 English spelling. To be decided with the user.
Writes translation/shared_english_names.tsv.
Usage (from TravelBookingBench/):  python translation/classify_shared_names.py
"""
import csv, re
from collections import Counter, defaultdict

G = "translation/glossary/"
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t"))[1:]
words = {}
for r in rd(G + "type_words.tsv"):
    words[r[0]] = r[1]
for r in rd(G + "labels.tsv"):
    words.setdefault(r[1], r[2].replace("No. {n} ", "").replace(" {n}", ""))
words.update({"市": "", "总店": "Main Branch", "旗舰店": "Flagship Branch", "氏": "Family", "家": "Family"})
order = sorted(words, key=len, reverse=True)
rx = re.compile("|".join(map(re.escape, order)))
PUNCT = re.compile(r"[\s·•・.\-—_,，。|丨｜()（）【】\[\]'\"“”]+")


def norm(zh):
    return PUNCT.sub("", rx.sub(lambda m: "<" + words[m.group(0)] + ">", zh)).lower()


groups = defaultdict(set)
occ = {}
inv = {r[0]: int(r[1]) for r in rd("translation/place_names.tsv")}
for r in rd("translation/names_translated.tsv"):
    if r[2] and r[3] != "no Chinese":
        groups[r[2].lower()].add(r[1])
        occ[r[1]] = occ.get(r[1], 0) + inv.get(r[0], 0)
rows, c, n = [], Counter(), Counter()
for e, zs in groups.items():
    if len(zs) < 2:
        continue
    kind = "same_meaning" if len({norm(z) for z in zs}) == 1 else "sound_alike"
    c[kind] += 1; n[kind] += len(zs)
    rows.append([kind, e, len(zs), sum(occ[z] for z in zs), " | ".join(sorted(zs))])
rows.sort(key=lambda x: (x[0], -x[3]))
w = csv.writer(open("translation/shared_english_names.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["kind", "english_lowercase", "different_chinese_names", "occurrences_in_data", "chinese_names"]); w.writerows(rows)
print("groups:", dict(c), "| names:", dict(n))
print("most frequent sound-alike groups:")
for r in [x for x in rows if x[0] == "sound_alike"][:30]:
    print("   ", r[3], r[1], "<-", r[4][:110])
