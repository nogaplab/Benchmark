"""Collect every place tag (hotel feature, facility, detail tag) that appears in the recorded
search results and place details, once each.

Groups:
  search_feature     the "特色:" line of a search result (hotel features)
  detail_tag         the "特色标签:" line of a place detail
  hotel_feature      the "酒店特色:" line
  hotel_facility     the "酒店设施:" line
  hotel_service      the "服务:" line
  special_policy     the "特殊政策:" line
  facility_group     the heading of each line under "设施服务:"
  facility           the items of each line under "设施服务:"
  discount_group     the heading of each line under "优惠政策:" (who the discount is for)
  discount_value     the value of each line under "优惠政策:"

Damaged text is repaired exactly as in build_keyword_inventory.py and logged. The "user
impression" phrases (用户印象) are not collected (deferred, see TODO.md).

Outputs:
  translation/tags.tsv                      one row per unique tag: zh, groups, occurrences,
                                            and the English if the keyword glossary has it
  translation/work/tag_repair_log.tsv       damaged value -> repaired value
  translation/work/tag_dropped.tsv          values left out, with the reason
Usage (from TravelBookingBench/):  python translation/build_tag_inventory.py
"""
import codecs
import csv
import encodings.aliases
import json
import re
from collections import Counter, defaultdict

HAN = re.compile(r"[一-鿿]")
ODD_LETTER = re.compile(r"[\u0080-¶¸-˿Ͱ-ԯ─-▟֐-ۿ฀-๿]")
SKIP = {"utf_8", "utf_16", "utf_32", "utf_7", "ascii", "idna", "punycode", "raw_unicode_escape",
        "unicode_escape", "undefined", "mbcs", "oem", "charmap", "palmos", "rot_13"}
CACHE = "sandbox_cache/"
GROUPS = ["search_feature", "detail_tag", "hotel_feature", "hotel_facility", "hotel_service",
          "special_policy", "facility_group", "facility", "discount_group", "discount_value"]
LINE_GROUPS = {"特色标签": ("detail_tag", "、"), "酒店特色": ("hotel_feature", "、"),
               "酒店设施": ("hotel_facility", "|"), "服务": ("hotel_service", "|,"),
               "特殊政策": ("special_policy", "|")}
MORE = re.compile(r"等\(\d+项\)$")   # "and others (35 items)" at the end of a shortened list


def single_byte_codecs():
    names = set(encodings.aliases.aliases.values()) | {"kz1048", "ptcp154", "cp737", "cp869", "cp1125", "koi8_t", "mac_latin2", "mac_greek", "mac_turkish", "mac_iceland", "cp720", "cp856", "cp858"}
    out = []
    for n in sorted(names):
        if n in SKIP or n.startswith(("utf", "base64", "bz2", "hex", "quopri", "uu", "zlib")):
            continue
        try:
            info = codecs.lookup(n)
            if len("é".encode(n, errors="replace")) == 1 and len(bytes(range(0x80, 0x100)).decode(n, errors="replace")) == 128:
                out.append(info.name)
        except Exception:
            pass
    return sorted(set(out))


CODECS = single_byte_codecs()


def exact(text):
    """Every distinct valid Chinese reading of a damaged text."""
    results = set()
    for c in CODECS:
        out = bytearray()
        for ch in text:
            try:
                out += ch.encode(c)
            except UnicodeEncodeError:
                if 0x80 <= ord(ch) <= 0x9F:
                    out.append(ord(ch))
                else:
                    out = None
                    break
        if out is None:
            continue
        try:
            d = bytes(out).decode("utf-8")
        except UnicodeDecodeError:
            continue
        if d != text and HAN.search(d) and not ODD_LETTER.search(d):
            results.add(d)
    return results


def exact_with_lost_last_byte(text):
    """Readings of a damaged text whose final byte is missing."""
    results = set()
    for c in CODECS:
        try:
            head = text.encode(c)
        except UnicodeEncodeError:
            continue
        for last in range(0x80, 0xC0):
            try:
                d = (head + bytes([last])).decode("utf-8")
            except UnicodeDecodeError:
                continue
            if HAN.search(d) and not ODD_LETTER.search(d):
                results.add(d)
    return results


counts = defaultdict(Counter)


def add(group, value):
    value = MORE.sub("", value.strip()).strip()
    if value:
        counts[group][value] += 1


with open(CACHE + "search_poi_cache.json", encoding="utf-8") as f:
    for text in json.load(f).values():
        for m in re.finditer(r"^   特色: (.*)$", text, re.M):
            for part in MORE.sub("", m.group(1)).split("、"):
                add("search_feature", part)

with open(CACHE + "get_poi_detail_cache.json", encoding="utf-8") as f:
    for text in json.load(f).values():
        block = None
        for line in text.split("\n"):
            m = re.match(r"    - ([^:：]+)[:：] ?(.*)$", line)
            if m and block == "设施服务":
                add("facility_group", m.group(1))
                for part in m.group(2).split("、"):
                    add("facility", part)
                continue
            if m and block == "优惠政策":
                add("discount_group", m.group(1))
                add("discount_value", m.group(2))
                continue
            m = re.match(r"  ([^\s:：-][^:：]*)[:：] ?(.*)$", line)
            if not m:
                continue
            block = m.group(1)
            if block in LINE_GROUPS:
                group, sep = LINE_GROUPS[block]
                for part in re.split("[%s]" % re.escape(sep), MORE.sub("", m.group(2))):
                    add(group, part)

# ---- cleaning ------------------------------------------------------------------------------
all_clean = {v for c in counts.values() for v in c if len(ODD_LETTER.findall(v)) < 2}
repair_log, dropped = [], []
cleaned = defaultdict(Counter)
for group, c in counts.items():
    for value, n in c.items():
        fixed = re.sub(r"^: ", "", value)
        if re.fullmatch(r"\d+", fixed):
            dropped.append((group, value, n, "a number, not a tag"))
            continue
        # One odd letter alone (such as the degree sign) is not damage.
        if len(ODD_LETTER.findall(fixed)) >= 2:
            readings = exact(fixed)
            known = readings & all_clean
            what = "damaged text repaired"
            if len(readings) == 1:
                fixed = next(iter(readings))
            elif len(known) == 1:
                fixed = next(iter(known))
            else:
                # The last byte of the text was lost: accept the one clean tag it can be completed to.
                known = exact_with_lost_last_byte(fixed) & all_clean
                if len(known) != 1:
                    dropped.append((group, value, n, "damaged text that could not be repaired exactly"))
                    continue
                fixed = next(iter(known))
                what = "damaged text repaired; its lost last byte restored from the matching clean tag"
            repair_log.append((group, value, fixed, what))
        cleaned[group][fixed] += n

terms = defaultdict(dict)
for group, c in cleaned.items():
    for value, n in c.items():
        terms[value][group] = n

with open("translation/glossary/keywords.tsv", encoding="utf-8", newline="") as f:
    keyword_english = {r[0]: r[1] for r in list(csv.reader(f, delimiter="\t"))[1:]}


def sort_key(item):
    value, groups = item
    return (min(GROUPS.index(g) for g in groups), -sum(groups.values()), value)


known = 0
with open("translation/tags.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "groups", "occurrences", "keyword_glossary_en"])
    for value, groups in sorted(terms.items(), key=sort_key):
        ordered = sorted(groups, key=GROUPS.index)
        known += value in keyword_english
        w.writerow([value, ",".join(ordered), ",".join("%s:%d" % (g, groups[g]) for g in ordered),
                    keyword_english.get(value, "")])
with open("translation/work/tag_repair_log.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["group", "value_in_data", "value_used", "what_was_done"])
    w.writerows(sorted(set(repair_log)))
with open("translation/work/tag_dropped.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["group", "value_in_data", "occurrences", "reason"])
    w.writerows(sorted(dropped))

print("unique tags:", len(terms), "| already in the keyword glossary:", known)
for g in GROUPS:
    print("  %-16s %6d" % (g, len(cleaned[g])))
print("repairs logged:", len(set(repair_log)), "| dropped:", len(dropped))
