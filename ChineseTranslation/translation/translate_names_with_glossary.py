"""Translate the place names that the glossary covers completely, and leave
every other name untouched in Chinese.

A name is translated only if every part of it is covered by the glossary, so
that no Chinese is left. A name that the glossary covers only in part is NOT
partly translated: it is kept exactly as it is. (Partial translation was tried
and reverted on 2026-10-11 because it produced too many mistakes; see
HOW_THE_TRANSLATION_WAS_DONE.md, step 9.)

Reads the inventory (translation/place_names.tsv), the repair table for
damaged names, and the glossary files. Writes one row per name to
translation/names_glossary_pass.tsv:

    name      the name exactly as it appears in the data
    chinese   the name after repair (same as `name` unless it was damaged)
    english   the English name, or empty if the name is not translated
    status    translated / not_translated / no_chinese (nothing to translate)
    rules     which glossary rules produced the English name

No data file is changed by this script.

Usage (from TravelBookingBench/):  python translation/translate_names_with_glossary.py
"""
import csv
import re
from collections import Counter, defaultdict

G = "translation/glossary/"
HAN = re.compile(r"[一-鿿]")
MIN_PREFIX = 4  # shortest well-known place or brand accepted as the start of a longer name


def read(path):
    return list(csv.reader(open(path, encoding="utf-8", newline=""), delimiter="\t"))[1:]


known = {r[0]: r[1] for r in read(G + "known_places.tsv")}
brands = {r[0]: r[1] for r in read(G + "brands.tsv")}
types = {r[0]: r[1] for r in read(G + "type_words.tsv")}
labels = read(G + "labels.tsv")
label_full = {r[1]: r[2] for r in labels if r[0] == "full"}
label_end = {r[1]: r[2] for r in labels if r[0] == "end" and "{n}" not in r[2]}
place_words = {r[1]: r[2] for r in labels if r[0] == "place"}
repaired = {r[0]: r[1] for r in read(G + "repaired_names.tsv")}

whole = dict(brands)
whole.update(known)  # a well-known place wins over a brand of the same name
prefix_by_first = defaultdict(list)
for k in sorted((k for k in whole if len(k) >= MIN_PREFIX), key=len, reverse=True):
    prefix_by_first[k[0]].append(k)
type_sorted = sorted(types, key=len, reverse=True)
end_sorted = sorted(label_end, key=len, reverse=True)
place_sorted = sorted(place_words, key=len, reverse=True)

BRACKET = re.compile(r"[(（]([^()（）]*)[)）]")
NUM_BRANCH = re.compile(r"^(\d+)号(?:分)?店$")
NUM_GATE = re.compile(r"^(?:([东西南北])?(\d+)号?门)$")
DIRECTION = {"东": "East", "西": "West", "南": "South", "北": "North"}


def join(*parts):
    return " ".join(p for p in parts if p)


def suffix_split(text, table, ordered):
    """Longest glossary word that ends `text`. Returns (rest, english) or None."""
    for w in ordered:
        if text.endswith(w) and len(text) > len(w):
            return text[: -len(w)], table[w]
    return None


def stem_to_english(stem, used):
    """English for the main part of a name; uncovered parts come back in Chinese."""
    if not stem:
        return ""
    if stem in whole:
        used.add("known_place" if stem in known else "brand")
        return whole[stem]
    if stem in types:
        used.add("type_word")
        return types[stem]
    for p in prefix_by_first.get(stem[0], ()):
        if stem.startswith(p):
            used.add("known_place_prefix" if p in known else "brand_prefix")
            return join(whole[p], stem_to_english(stem[len(p):], used))
    hit = suffix_split(stem, types, type_sorted)
    if hit:
        used.add("type_word")
        return join(hit[0], hit[1])
    return stem


def inner_to_english(text, used):
    """The part of a branch label before 'Branch': a place the branch is named after."""
    if not text:
        return ""
    if text in whole:
        used.add("label_known_place" if text in known else "label_brand")
        return whole[text]
    if text in place_words:
        used.add("label_place_word")
        return place_words[text]
    hit = suffix_split(text, place_words, place_sorted)
    if hit:
        used.add("label_place_word")
        return join(hit[0], hit[1])
    return text


def label_to_english(label, used):
    if label in label_full:
        used.add("label_full")
        return label_full[label]
    m = NUM_BRANCH.match(label)
    if m:
        used.add("label_number")
        return f"No. {m.group(1)} Branch"
    m = NUM_GATE.match(label)
    if m:
        used.add("label_number")
        return join(DIRECTION.get(m.group(1), ""), f"Gate {m.group(2)}")
    for e in end_sorted:
        if label.endswith(e) and len(label) > len(e):
            used.add("label_ending")
            return join(inner_to_english(label[: -len(e)], used), label_end[e])
    if label in whole:
        used.add("label_known_place" if label in known else "label_brand")
        return whole[label]
    return label


def translate(name):
    """Returns (english, rules). The English still contains Chinese if the glossary
    does not cover the whole name; the caller discards it in that case."""
    used = set()
    if name in known:
        return known[name], {"known_place"}
    out, pos = [], 0
    for m in BRACKET.finditer(name):
        out.append(stem_to_english(name[pos:m.start()].strip(), used))
        out.append("(" + label_to_english(m.group(1).strip(), used) + ")")
        pos = m.end()
    out.append(stem_to_english(name[pos:].strip(), used))
    return join(*out), used


rows = read("translation/place_names.tsv")
out_rows, status_n, status_occ, rule_n = [], Counter(), Counter(), Counter()
for r in rows:
    name, occ = r[0], int(r[1])
    chinese = repaired.get(name, name)
    if not HAN.search(chinese):
        english, used, status = "", set(), "no_chinese"
    else:
        english, used = translate(chinese)
        if HAN.search(english):
            # Not covered completely: keep the name as it is, with no partial translation.
            english, used, status = "", set(), "not_translated"
        else:
            status = "translated"
    status_n[status] += 1
    status_occ[status] += occ
    rule_n[",".join(sorted(used))] += bool(used)
    out_rows.append([name, chinese, english, status, ",".join(sorted(used))])

with open("translation/names_glossary_pass.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["name", "chinese", "english", "status", "rules"])
    w.writerows(out_rows)

total, total_occ = len(rows), sum(int(r[1]) for r in rows)
print("names:", total)
for s in ("translated", "not_translated", "no_chinese"):
    print(f"  {s}: {status_n[s]} ({status_n[s]/total:.1%}) | share of occurrences {status_occ[s]/total_occ:.1%}")
print("rule combinations behind the translated names:", rule_n.most_common(12))
shared = defaultdict(set)
for r in out_rows:
    if r[3] == "translated":
        shared[r[2]].add(r[1])
clash = {e: z for e, z in shared.items() if len(z) > 1}
print("English names shared by different Chinese names:", len(clash), "covering", sum(len(z) for z in clash.values()), "names")
for e, z in sorted(clash.items(), key=lambda x: -len(x[1])):
    print("   ", e, "<-", sorted(z))
partial_left = sum(1 for r in out_rows if r[3] != "translated" and r[2])
print("rows that are not translated but have English text (must be 0):", partial_left)
