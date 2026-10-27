"""The words the database search understands, Chinese and English side by side.

These are search rules, not text shown to the agent (that is in strings.py). They decide:
  * which place searches count as hotel searches (is_hotel_search),
  * how the keywords of a hotel search are read (keyword_terms),
  * which train types each train filter keeps, and the order seat classes are listed in.

Both languages are always active. A keyword may be typed in Chinese or in English, and a
category stored in the database may be the Chinese word or its English translation, so the same
rules work on today's Chinese data and on the translated data.

The English category, train type and seat class names are the ones in
translation/glossary/keywords.tsv. Run this file to check that they still agree:
    python TravelBookingBench/booking/vocabulary.py
"""
import re
from collections import namedtuple

# ---- trains ---------------------------------------------------------------------------------

# train_type_filter value -> the train types it keeps, as stored in the database.
TRAIN_KINDS = {
    "high_speed": {"高铁", "High-Speed Rail"},
    "high_speed_and_emu": {"高铁", "High-Speed Rail", "动车", "EMU Train", "城际", "Intercity Train"},
    "regular": {"普速", "Conventional Train"},
}
# Seat classes are listed in this order; classes not named here come next; "no seat" comes last.
SEAT_ORDER = [
    ("二等座", "Second Class Seat"),
    ("一等座", "First Class Seat"),
    ("优选一等座", "Premium First Class Seat"),
    ("特等座", "Premier Class Seat"),
    ("商务座", "Business Class Seat"),
    ("硬座", "Hard Seat"),
    ("硬卧", "Hard Sleeper"),
    ("软卧", "Soft Sleeper"),
]
NO_SEAT = ("无座", "No Seat")

# ---- what counts as a hotel search ----------------------------------------------------------

# A place search is a hotel search when its keywords contain one of these words.
# Chinese: also the four hotel classes and "电竞", which in Chinese are only said of hotels.
# English: lodging nouns only. "luxury" or "economy" alone do not make a hotel search,
# because in English they are just as likely to describe a restaurant.
LODGING_ZH = [
    "酒店", "宾馆", "民宿", "客栈", "住宿", "旅馆", "旅舍", "旅社", "旅店", "青旅", "公寓", "招待所",
    "经济型", "舒适型", "高档型", "豪华型", "电竞",
]
LODGING_EN = [
    "hotel", "motel", "inn", "hostel", "guesthouse", "guest house", "homestay", "b&b", "bed and breakfast",
    "lodging", "accommodation", "apartment", "place to stay",
]
# Hotel chains. Naming one makes a hotel search, and the chain is then looked for in hotel names.
BRANDS = [
    ("汉庭", "Hanting"),
    ("如家", "Home Inn"),
    ("7天", "7 Days"),
    ("全季", "Ji Hotel"),
    ("亚朵", "Atour"),
    ("锦江之星", "Jinjiang Inn"),
    ("速8", "Super 8"),
    ("格林豪泰", "GreenTree"),
]

# ---- kinds of hotel --------------------------------------------------------------------------

# One row per kind of hotel a keyword can ask for:
#   key         name of the kind, used only inside the program
#   in_text     True: the words are also looked for in the hotel's name and feature list
#   zh, en      the keyword words that ask for this kind
#   categories  the hotel categories that are of this kind, Chinese and English
Kind = namedtuple("Kind", "key in_text zh en categories")
HOTEL_KINDS = [
    Kind("economy", False, ["经济型", "经济"], ["economy", "budget"],
         {"经济型", "Economy"}),
    Kind("comfort", False, ["舒适型", "舒适", "中档", "三星级", "三星"],
         ["comfort", "comfortable", "mid-range", "midrange", "three-star", "3-star"],
         {"舒适型", "Comfort"}),
    Kind("upscale", False, ["高档型", "高档", "四星级", "四星"], ["upscale", "four-star", "4-star"],
         {"高档型", "Upscale"}),
    Kind("luxury", False, ["豪华型", "豪华", "高端", "奢华", "五星级", "五星"],
         ["luxury", "luxurious", "high-end", "deluxe", "five-star", "5-star"],
         {"豪华型", "Luxury"}),
    Kind("business", True, ["商务型", "商务"], ["business"],
         {"商务酒店", "Business Hotel"}),
    Kind("express", True, ["快捷"], ["express"],
         {"快捷酒店", "Express Hotel", "经济型", "Economy"}),
    Kind("esports", True, ["电竞"], ["esports", "e-sports", "gaming"],
         {"电竞酒店", "Esports Hotel"}),
    Kind("guesthouse", True, ["民宿"], ["guesthouse", "guest house", "homestay", "b&b", "bed and breakfast"],
         {"民宿", "Guesthouse", "客栈", "Traditional Inn"}),
    Kind("traditional_inn", True, ["客栈"], ["traditional inn"],
         {"客栈", "Traditional Inn"}),
    Kind("apartment", True, ["公寓式", "公寓"], ["serviced apartment", "apartment hotel", "aparthotel", "apartment"],
         {"公寓式酒店", "Apartment Hotel"}),
    Kind("resort", True, ["度假村", "度假"], ["resort", "vacation", "holiday"],
         {"度假酒店", "Resort Hotel", "度假村", "Resort"}),
    Kind("themed", True, ["主题"], ["themed", "theme"],
         {"主题酒店", "Themed Hotel"}),
    Kind("hostel", True, ["青年旅舍", "青旅", "旅舍"], ["youth hostel", "hostel"],
         {"青年旅舍", "Youth Hostel", "旅馆", "Inn"}),
    Kind("inn", True, ["旅馆", "旅社"], ["inn"],
         {"旅馆", "Inn", "家庭旅馆", "Family Inn"}),
]

# Words that only say "somewhere to stay", and words that do not describe a hotel. They are dropped.
FILLER_ZH = [
    "大酒店", "酒店", "宾馆", "住宿", "旅店", "招待所",
    "附近", "周边", "市中心", "市区", "连锁", "推荐", "性价比高", "性价比", "便宜",
]
FILLER_EN = [
    "grand hotel", "hotel", "motel", "lodging", "accommodation", "place to stay",
    "nearby", "near", "around", "downtown", "city centre", "city center", "chain", "recommended",
    "good value", "value for money", "cheap",
    "in", "the", "a", "an", "of", "for", "with", "and", "or", "type", "class", "style",
]
# Left-over characters of a Chinese word after its parts were removed ("经济型酒店" -> "型").
STRIP_ZH = "型级式的大店"
# The last word of a district name; "碑林" and "碑林区", or "Beilin" and "Beilin District", are the same district.
REGION_SUFFIX_ZH = "区县市镇"
REGION_SUFFIX_EN = ["district", "county", "city", "town"]

# ---- the rules, built from the lists above -----------------------------------------------------

CJK = re.compile(r"[㐀-鿿]")
SEPARATORS = re.compile(r"[|,，、;；/]+")


def _english(words):
    """A pattern finding any of these English words as whole words, plural or not."""
    words = sorted(words, key=len, reverse=True)
    return re.compile(r"(?<![a-z0-9])(?:%s)(?:es|s)?(?![a-z0-9])" % "|".join(re.escape(w.lower()) for w in words))


_LODGING = re.compile(
    "|".join(re.escape(w) for w in LODGING_ZH + [zh for zh, _ in BRANDS]) + "|" + _english(
        LODGING_EN + [en for _, en in BRANDS]).pattern, re.I)
_BRANDS_EN = [(_english([en]), en.lower()) for _, en in BRANDS]
_KIND_WORDS_ZH = sorted(((word, kind) for kind in HOTEL_KINDS for word in kind.zh), key=lambda x: -len(x[0]))
_KIND_WORDS_EN = sorted(((word, kind) for kind in HOTEL_KINDS for word in kind.en), key=lambda x: -len(x[0]))
_KIND_WORDS_EN = [(_english([word]), kind) for word, kind in _KIND_WORDS_EN]
_FILLER_ZH = sorted(FILLER_ZH, key=len, reverse=True)
_FILLER_EN = _english(FILLER_EN)
_REGION_EN = re.compile(r"\s+(?:%s)$" % "|".join(REGION_SUFFIX_EN), re.I)
# For each kind, a pattern finding its words in a hotel's name or feature list (lower case text).
KIND_IN_TEXT = {
    kind.key: re.compile("|".join(re.escape(w) for w in kind.zh) + "|" + _english(kind.en).pattern)
    for kind in HOTEL_KINDS if kind.in_text}
KINDS = {kind.key: kind for kind in HOTEL_KINDS}
BRAND_NAMES = {zh: (zh, en.lower()) for zh, en in BRANDS}       # a chain's name in both languages, lower case
_SEATS = {name: rank for rank, names in enumerate(SEAT_ORDER) for name in names}


def is_hotel_search(keywords):
    """True when a place search is about lodging and is answered from the hotel inventory."""
    return bool(_LODGING.search(keywords or ""))


def short_region(name):
    """A district name without its last word, so "碑林" and "碑林区" are the same district."""
    name = name.strip()
    if len(name) > 2 and name[-1] in REGION_SUFFIX_ZH:
        return name[:-1]
    return _REGION_EN.sub("", name)


def seat_rank(seat_class):
    """Sorting position of a seat class: the known classes in order, then others, "no seat" last."""
    if seat_class in NO_SEAT:
        return (2, 0)
    return (0, _SEATS[seat_class]) if seat_class in _SEATS else (1, 0)


def keyword_terms(keywords, place_names=()):
    """Read the keywords of a hotel search.

    Returns a list of terms. A term is ("kind", key) for a kind of hotel in HOTEL_KINDS,
    ("brand", Chinese name) for a chain in BRANDS, or ("name", text) for anything else that is
    left: another chain, a street, a landmark (lower case).
    place_names are the names of the city searched in; they are removed from the keywords.
    """
    text = keywords.lower()
    for name in sorted({n.lower() for n in place_names if n}, key=len, reverse=True):
        text = text.replace(name, "" if CJK.search(name) else "|")
    terms = {}
    for (zh, _), (pattern, en) in zip(BRANDS, _BRANDS_EN):
        if zh in text or pattern.search(text):
            terms[("brand", zh)] = None
            text = pattern.sub("|", text.replace(zh, "|"))
    for word, kind in _KIND_WORDS_ZH:
        if word in text:
            terms[("kind", kind.key)] = None
            text = text.replace(word, "")
    for pattern, kind in _KIND_WORDS_EN:
        if pattern.search(text):
            terms[("kind", kind.key)] = None
            text = pattern.sub("|", text)
    for word in _FILLER_ZH:
        text = text.replace(word, "")
    text = _FILLER_EN.sub("|", text)
    for piece in SEPARATORS.split(text):
        if CJK.search(piece):                         # Chinese: every space-separated part is a name
            for part in piece.split():
                part = part.strip(STRIP_ZH)
                if len(part) >= 2:
                    terms[("name", part)] = None
        else:                                         # English: a name may be several words
            piece = " ".join(piece.split()).strip(" -'\".")
            if len(piece) >= 3:
                terms[("name", piece)] = None
    return list(terms)


def check_against_glossary():
    """Every English category, train type and seat class here must be the glossary's translation."""
    import csv
    from pathlib import Path
    path = Path(__file__).resolve().parent.parent / "translation" / "glossary" / "keywords.tsv"
    with open(path, encoding="utf-8", newline="") as f:
        glossary = {row["zh"]: row["en"] for row in csv.DictReader(f, delimiter="\t")}
    english = set(glossary.values())
    problems = []
    for zh, en in SEAT_ORDER + [NO_SEAT]:
        if glossary.get(zh) != en:
            problems.append(f"seat class {zh}: here {en!r}, glossary {glossary.get(zh)!r}")
    groups = [("train type", names) for names in TRAIN_KINDS.values()]
    groups += [(f"hotel kind {kind.key}", kind.categories) for kind in HOTEL_KINDS]
    for label, names in groups:
        chinese = {n for n in names if CJK.search(n)}
        for zh in chinese:
            if glossary.get(zh) not in names:
                problems.append(f"{label}: {zh} is {glossary.get(zh)!r} in the glossary, missing here")
        for en in names - chinese:
            if en not in english:
                problems.append(f"{label}: {en!r} is not a glossary translation")
    return problems


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    found = check_against_glossary()
    if found:
        print("NOT IN LINE WITH THE GLOSSARY:", *found, sep="\n  ")
        sys.exit(1)
    print("OK: the English names here are the glossary's translations.")
