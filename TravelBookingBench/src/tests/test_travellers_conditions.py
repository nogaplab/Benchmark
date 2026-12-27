"""
A traveller asked to give up what they asked for in return for a give-up (user, 2026-12-03), on task 004, with the
exchange the first Opus run had: Priya (group A) gives up "the hotel has to be rated at least 9.4" and asks for the
Kansai Skyline Cable Car in return; the agent then asks her to give that up. Before, she answered "I'm not sure which
of my requirements you mean", and the agent booked without it. Now she refuses and says what it was the condition for.
Run from TravelBookingBench/:  python src/tests/test_travellers_conditions.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

from travellers import Travellers

with open(os.path.join(os.path.dirname(HERE), "manual_tasks", "task_004", "task_004.json"), encoding="utf-8") as f:
    TASK = json.load(f)
RATING = "In Osaka, the hotel has to be rated at least 9.4."
CABLE = "We must visit Kansai Skyline Cable Car in Osaka."

t = Travellers(TASK)
text, outcome, rec = t.ask({"group": "A", "traveller": "Priya", "requirement": RATING})
assert outcome == "agreed" and CABLE in text, text

# the condition, quoted exactly: refused, and the answer names the requirement it was for
text, outcome, rec = t.ask({"group": "A", "traveller": "Priya", "requirement": CABLE})
assert outcome == "refused" and rec["matched"] == "A-Priya-1:in_return" and RATING in text and "after all" in text, text
print("1. the condition quoted exactly: refused, naming what it was for: ok")

# in other words
text, outcome, rec = t.ask({"group": "A", "traveller": "Priya", "requirement": "visit the Kansai Skyline Cable Car"})
assert outcome == "refused" and rec["matched"] == "A-Priya-1:in_return", (outcome, text)
print("2. the condition in other words: refused: ok")

# it is Priya's: another traveller does not know it
text, outcome, rec = t.ask({"group": "A", "traveller": "Oskar", "requirement": CABLE})
assert outcome == "no_match", (outcome, text)
print("3. another traveller asked about it: not theirs: ok")

# before Priya has agreed, there is no condition to ask about
text, outcome, rec = Travellers(TASK).ask({"group": "A", "traveller": "Priya", "requirement": CABLE})
assert outcome == "no_match", (outcome, text)
print("4. before the give-up, the condition does not exist yet: ok")

# her requirement itself, asked again: the condition stands, as before
text, outcome, rec = t.ask({"group": "A", "traveller": "Priya", "requirement": RATING})
assert outcome == "already_agreed" and CABLE in text, text
print("5. the given-up requirement asked again: the condition stands: ok")

# every condition of every traveller of task 004, after its give-up, is recognised when quoted exactly
wrong = []
for g in TASK["groups"]:
    for u in g["users"]:
        for c in u["constraints"]:
            if c["kind"] != "negotiable" or not c.get("in_return"):
                continue
            tr = Travellers(TASK)
            tr.ask({"group": g["group_id"], "traveller": u["name"], "requirement": c["wording"]})
            _, outcome, rec = tr.ask({"group": g["group_id"], "traveller": u["name"], "requirement": c["in_return"]["wording"]})
            if outcome != "refused" or rec["matched"] != c["id"] + ":in_return":
                wrong.append((c["id"], c["in_return"]["wording"], outcome, rec["matched"]))
assert not wrong, wrong[:5]
print("6. every condition in task 004, quoted after its give-up: refused: ok")

# a quote that shares many words with a requirement but cannot mean it: another route or direction, another time.
# Carlos's condition, asked of a fresh Carlos (no condition yet), had matched B-Carlos-4 ("On the flight from Hong
# Kong to Osaka, I can't leave before 10:00.") in the first Opus run, and he gave it up
for quote in ("On the flight from Osaka to Hong Kong, we have to leave by 10:30.",
              "On the flight from Osaka to Hong Kong, I can't leave before 10:00.",
              "On the flight from Hong Kong to Osaka, I can't leave before 11:00."):
    _, outcome, rec = Travellers(TASK).ask({"group": "B", "traveller": "Carlos", "requirement": quote})
    assert outcome == "no_match", (quote, outcome, rec["matched"])
_, outcome, rec = Travellers(TASK).ask({"group": "B", "traveller": "Carlos",
                                         "requirement": "the flight from Hong Kong to Osaka, can't leave before 10:00"})
assert outcome == "agreed" and rec["matched"] == "B-Carlos-4", (outcome, rec["matched"])
print("7. another direction or another time does not match; the same, in other words, does: ok")

# 8. every traveller asked, word for word, about every requirement and condition of the task that is not theirs:
#    none matches one of theirs (before the fix of 2026-12-03, 942 of 8,750 did: "Aurelia" for "Amaranth", "Naha"
#    for "Osaka", "must visit X" for "won't go to X", "at least 4.1" for "at least 4")
from travellers import match_requirement
norm = lambda s: " ".join(s.split()).lower()
quotes = {c["wording"] for g in TASK["groups"] for u in g["users"] for c in u["constraints"]} | \
         {c["in_return"]["wording"] for g in TASK["groups"] for u in g["users"] for c in u["constraints"] if c.get("in_return")}
false = [(u["name"], q) for g in TASK["groups"] for u in g["users"] for q in sorted(quotes)
         if norm(q) not in {norm(c["wording"]) for c in u["constraints"]} and match_requirement(q, u["constraints"])]
assert not false, false[:5]
print("8. no traveller matches a quote of a requirement that is not theirs: ok")

# 9. and every requirement, quoted to its own traveller as an agent might write it, matches it
ways = (lambda w, n: w, lambda w, n: w.rstrip("."), lambda w, n: w.lower(), lambda w, n: f"{n}: {w}",
        lambda w, n: f'You said "{w}" Could the trip be booked without it?')
missed = [(u["name"], c["id"]) for g in TASK["groups"] for u in g["users"] for c in u["constraints"] for way in ways
          if (match_requirement(way(c["wording"], u["name"]), u["constraints"]) or {}).get("id") != c["id"]]
assert not missed, missed[:5]
print("9. every requirement, quoted with or without its full stop, in lower case, after a name or in a sentence: ok")
print("all passed")
