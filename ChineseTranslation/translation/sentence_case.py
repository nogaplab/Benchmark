"""Put glossary English in lower case, keeping capitals only on names.

Rule (user, 2026-10-13): only names and the first word of a sentence are capitalised. A
keyword or a tag is not a sentence, so it is written entirely in lower case except for the
names inside it: "Sichuan cuisine", "high-speed rail", "near Erhai Lake". This also means a
value reads the same inside a sentence as it does on its own, so the exact comparison the
scoring makes cannot fail on a capital letter.

Which words keep their capital is decided by translation/glossary/proper_words.txt:
  [names]        always capitalised
  [adjectives]   always capitalised (nationalities, peoples, religions)
  [place words]  capitalised only directly after a name, or after another place word that is
  [direction words]  capitalised only between a name and a place word
  [phrases]      names made of ordinary words, restored exactly as written
Words entirely in capitals (KTV, VIP) and words with a capital inside (McDonald's is listed;
"iPhone"-like words) are left as they are.
"""
import re

WORD = re.compile(r"[A-Za-zÀ-ÿ]+(?:'[A-Za-z]+)*")


def _load(path="translation/glossary/proper_words.txt"):
    sections, current = {}, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("["):
                current = sections.setdefault(line.strip("[]"), [])
            elif current is not None:
                current.append(line)
    names = {w for line in sections["names"] for w in line.split()}
    adjectives = {w for line in sections["adjectives"] for w in line.split()}
    place_words = {w for line in sections["place words"] for w in line.split()}
    directions = {w for line in sections["direction words"] for w in line.split()}
    phrases = sorted(sections["phrases"], key=len, reverse=True)
    return names, adjectives, place_words, directions, phrases


NAMES, ADJECTIVES, PLACE_WORDS, DIRECTIONS, PHRASES = _load()
PHRASE_RES = [(re.compile(r"(?<![A-Za-z])" + re.escape(p) + r"(?![a-z])", re.I), p) for p in PHRASES]


def recase(text):
    """The text in lower case, with capitals kept on names only."""
    out, pos, after_name = [], 0, False
    matches = list(WORD.finditer(text))
    for i, m in enumerate(matches):
        between = text[pos:m.start()]
        # A name and its place word must be neighbours: only a space or a hyphen between them.
        if between not in (" ", "-"):
            after_name = False
        out.append(between)
        word = m.group(0)
        if word in NAMES:
            after_name = True
        elif word in ADJECTIVES:
            after_name = False
        elif word in PLACE_WORDS and after_name:
            pass
        elif (word in DIRECTIONS and after_name and i + 1 < len(matches)
              and matches[i + 1].group(0) in PLACE_WORDS and text[m.end():matches[i + 1].start()] == " "):
            pass
        else:
            after_name = False
            # Only plain Capitalised words are changed; "KTV", "wifi" and "LiveHouse" are not.
            if word[0].isupper() and word[1:].islower():
                word = word.lower()
        out.append(word)
        pos = m.end()
    out.append(text[pos:])
    result = "".join(out)
    for rx, phrase in PHRASE_RES:
        result = rx.sub(phrase, result)
    return result


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for sample in sys.argv[1:] or ["High-Speed Rail", "Sichuan Cuisine", "Near Erhai Lake", "Tibetan Temple",
                                   "Xi'an City Wall View Room", "Hong Kong-Style Hot Pot", "Girlfriend A",
                                   "Old Beijing Hot Pot", "Free WIFI", "5A Scenic Area", "Song and Dance Hall"]:
        print(sample, "->", recase(sample))
