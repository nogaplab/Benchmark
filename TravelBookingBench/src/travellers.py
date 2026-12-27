"""
travellers.py — the travellers' side of an episode: scripted, with no language model (user, 2026-11-19).

There is no chat. Every traveller states every requirement in the opening (the task's opening
messages, shown to the agent at the start), always as a must. The only exchange is a give-up
request: the agent calls ask_to_give_up(group, traveller, requirement), quoting the requirement as
the traveller stated it, and the traveller answers at once, from a script:
- the quote is matched to the traveller's own requirements by its words (match_requirement); if it
  matches none, or two equally well, the traveller asks which one is meant;
- a hard requirement is refused, and so is a preference that links two groups, which is always hard
  (cross_group.py; user, 2026-12-01): only the one traveller who states it knows about it;
- a negotiable one is given up, and the traveller asks for something in return (the constraint's
  `in_return`, set by the task generator): a cap on their own share or another wish; for a budget,
  a higher cap. The agreement is recorded, and the demand is then a requirement too (grade.py);
- asking again about a requirement already given up repeats the demand;
- asking the traveller to give up what they asked for in return is refused, and the answer says what it was the
  condition for: without it, they need that requirement after all (user, 2026-12-03).

Before 2026-11-19 this was group_chat.py: three group chats with language-model user simulators
(GroupTravelBench's design), where users revealed some preferences only later or when asked.
"""

import re

import cross_group
from strings_en import GIVE_UP

STOP = {"i", "me", "my", "we", "us", "our", "the", "a", "an", "to", "of", "and", "or", "in", "on", "at", "for",
        "with", "has", "have", "be", "is", "are", "it", "that", "this", "can", "t", "will", "ll",
        "want", "has", "every", "place", "places", "s"}
# (2026-12-03: "need", "needs", "must" and "visit" are no longer left out: without them "We must visit X" matched
# "I won't go to X", and "We need a car in Osaka" matched "In Osaka, the car has to be a Sedan")
WORD = re.compile(r"[a-z0-9]+(?:[.:][0-9]+)?")
MATCH_MIN = 0.6     # share of a requirement's words the quote must contain
# and the quote may leave words out but add none the requirement does not have (2026-12-03: a share of the words
# was not enough: "I won't stay at any Aurelia hotel" matched "I won't stay at any Amaranth hotel", "In Naha, ..."
# matched "In Osaka, ...", in 942 of 8,750 quotes of task 004 a traveller had not said)


def member_label(u):
    """"Ema (child, 8)": name with role and age, as the agent sees the group."""
    extra = ", ".join(str(x) for x in (u.get("role"), u.get("age")) if x)
    return f"{u['name']} ({extra})" if extra else u["name"]


def words(text):
    return {w for w in WORD.findall(str(text or "").lower().replace("$", " ")) if w not in STOP}


NUMBER = re.compile(r"\d+(?:[.:,]\d+)*")
ROUTE = re.compile(r"\bfrom ([a-z][a-z .'-]*?) to ([a-z][a-z .'-]*?)(?=[,.;:]| we\b| i\b| you\b|$)")


def _numbers(text):
    return set(NUMBER.findall(str(text or "")))


def _route(text):
    m = ROUTE.search(" ".join(str(text or "").lower().split()))
    return m and (m.group(1).strip(), m.group(2).strip())


def _could_mean(quote, wording):
    """False if the quote cannot mean this wording, whatever words they share (2026-12-03: "On the flight from Osaka
    to Hong Kong, we have to leave by 10:30" had matched "On the flight from Hong Kong to Osaka, I can't leave before
    10:00"): every number of the wording (a time, an amount, a date) must be in the quote, and a route, if both
    name one, must be the same one, in the same direction."""
    if not _numbers(wording) <= _numbers(quote):
        return False
    a, b = _route(quote), _route(wording)
    return not (a and b and a != b)


def match_requirement(quote, constraints):
    """The constraint whose wording the quote covers best (at least MATCH_MIN of its words, and no word that is not
    in it), or None if none does or two do equally well. An exact copy of a wording always matches."""
    q = " ".join(str(quote or "").split()).lower()

    def copied(wording):        # the whole wording in the quote (its last full stop may be left out), not followed by
        w = " ".join(wording.split()).lower().rstrip(".!? ")         # more of a word or a number ("4" is not "4.1")
        return bool(w) and re.search(r"(?<![a-z0-9])" + re.escape(w) + r"(?![a-z0-9]|[.:,]\d)", q) is not None
    exact = [c for c in constraints if copied(c.get("wording", ""))]
    if len(exact) == 1:
        return exact[0]
    qw = words(quote)
    scored = []
    for c in constraints:
        w = words(c.get("wording", ""))
        if w and qw and qw <= w and _could_mean(quote, c.get("wording", "")):
            scored.append((len(qw & w) / len(w), c))
    scored.sort(key=lambda x: -x[0])
    if not scored or scored[0][0] < MATCH_MIN or (len(scored) > 1 and scored[1][0] == scored[0][0]):
        return None
    return scored[0][1]


def _demand(c):
    ir = c["in_return"]
    text = GIVE_UP["agree_raise"] if ir.get("type") == "higher cap" else GIVE_UP["agree"]
    return text.format(demand=ir["wording"], old=c.get("value"))


class Travellers:
    def __init__(self, task):
        self.groups = {g["group_id"]: g for g in task["groups"]}
        self.cross = cross_group.read(task)
        self.agreements = {gid: [] for gid in self.groups}   # {"user", "constraint_id", "step", "in_return"}
        self.requests = []                                    # every ask_to_give_up, for the log
        self.step = 0

    def ask(self, args):
        """One give-up request. Returns (result text for the agent, outcome, record for the log)."""
        gid = str(args.get("group", "")).strip().upper()
        name = str(args.get("traveller", "")).strip()
        quote = str(args.get("requirement") or "").strip()
        rec = {"group": gid, "traveller": name, "requirement": quote, "matched": None}
        if gid not in self.groups:
            return GIVE_UP["unknown_group"].format(group=args.get("group"), groups=", ".join(self.groups)), "invalid", rec
        group = self.groups[gid]
        user = next((x for x in group["users"] if x["name"].lower() == name.lower()), None)
        if user is None:
            return GIVE_UP["not_member"].format(name=name, group=gid, members=", ".join(x["name"] for x in group["users"])), \
                "invalid", rec
        if not user.get("chats", True):
            return GIVE_UP["child"].format(name=user["name"]), "invalid", rec
        if not quote:
            return GIVE_UP["empty"], "invalid", rec
        # what this traveller asked for in return for a give-up is theirs too, and they never drop it (user,
        # 2026-12-03: before, a quote of it got "not sure which of my requirements you mean", and an agent took that
        # to mean the condition did not count)
        conditions = [{"id": a["constraint_id"] + ":in_return", "wording": a["in_return"]["wording"], "kind": "condition",
                       "for": a["constraint_id"]} for a in self.agreements[gid]
                      if a["user"] == user["name"] and a.get("in_return") and a["in_return"].get("wording")]
        c = match_requirement(quote, user.get("constraints", []) + cross_group.requirements(self.cross, gid, user["name"])
                              + conditions)
        if c is None:
            text, outcome = GIVE_UP["no_match"], "no_match"
        elif c["kind"] == "condition":
            given = next(x["wording"] for x in user["constraints"] if x["id"] == c["for"])
            text, outcome = GIVE_UP["condition"].format(given=given), "refused"
        elif c["kind"] != "negotiable":
            text = GIVE_UP["refuse"][sum(map(ord, c["id"])) % len(GIVE_UP["refuse"])]
            outcome = "refused"
        elif any(a["constraint_id"] == c["id"] for a in self.agreements[gid]):
            text, outcome = GIVE_UP["already"].format(demand=c["in_return"]["wording"]), "already_agreed"
        else:
            text, outcome = _demand(c), "agreed"
            self.agreements[gid].append({"user": user["name"], "constraint_id": c["id"], "step": self.step,
                                         "in_return": c.get("in_return")})
        rec.update(matched=c and c["id"], kind=c and c["kind"], answer=text, outcome=outcome)
        self.requests.append(dict(rec, step=self.step))
        return GIVE_UP["answer"].format(name=user["name"], text=text), outcome, rec
