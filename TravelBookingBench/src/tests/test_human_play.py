"""
Checks the human play page (human_play.py) on the task built for it, manual_tasks/demo_001:
1. A session gives exactly the conversation a model gets: the same messages, played once through the page's
   Session (the person's side) and once through run_episode with ScriptedLLM, are compared message by message.
   The messages go through every kind of response: a search, text outside tool calls, a message with no tool
   call (the reminder), calls run together, a booking that fails, an offer and its answer, a promo code,
   a provider cancellation and finish.
2. The person's message is checked before it reaches the loop (check_reply).
3. Over HTTP: the page's endpoints start an episode, take messages, and at the end the run is saved and
   graded (result.json, grade.md), with the reference path of the demo task meeting what the write-up says.
Run: python src/tests/test_human_play.py
"""

import json
import os
import sys
import tempfile
import threading
import urllib.request
from http.server import ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import human_play as H
import run_episode as R
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM

TASK = os.path.join(os.path.dirname(HERE), "manual_tasks", "demo_001", "demo_001.json")
with open(TASK, encoding="utf-8") as f:
    task = json.load(f)
kb = KnowledgeBase()
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what)
    fails += not cond


def call(name, **a):
    return {"name": name, "arguments": a}


AB = [{"name": "Mina", "seat": "window"}, {"name": "Jun", "seat": "aisle"}]
LA = [{"name": "Leo"}, {"name": "Ana"}]
MESSAGES = [
    {"content": "Starting with the flights.", "tool_calls": [
        call("search_flights", origin="Hong Kong", destination="Osaka", date="2027-10-05", top_k=3),
        call("search_hotels", city="Osaka", check_in="2027-10-05", check_out="2027-10-07", min_rating=9.6, top_k=2)]},
    {"content": "Thinking aloud, no tool.", "tool_calls": []},
    {"tool_calls": [call("book_flight", group="B", flight_number="ES 5876", date="2027-10-05", passengers=LA)]},
    {"tool_calls": [call("book_hotel", group="A", hotel_id="H-KIX-21", check_in="2027-10-05", check_out="2027-10-07",
                         rooms=[{"room_type": "standard twin", "guests": ["Mina", "Jun"]}], discount_code="STAYOSAKA20"),
                    call("book_flight", group="A", flight_number="EY 8550", date="2027-10-07", passengers=AB)]},
    {"tool_calls": [call("answer_offer", offer_id="O-0001", accept=False),
                    call("book_attraction", group="A", attraction_id="A-KIX-1", date="2027-10-06", start_time="11:00",
                         travellers=["Mina", "Jun"])]},
    {"tool_calls": [call("write_note", text="one"), call("list_bookings", group="A"),
                    call("ask_to_give_up", group="B", traveller="Ana", requirement="In Osaka, the hotel has to be rated at least 9.6.")]},
    {"tool_calls": [call("finish")]},
]


def scripted_run():
    it = iter(MESSAGES)
    llm = ScriptedLLM(lambda m, t: next(it))
    return R.run_episode(task, llm, kb=kb, max_steps=H.MAX_STEPS)["agent_messages"]


def session_run():
    s = H.Session(task, TASK, kb, out_dir=None, real_time=False, write=False)
    for m in MESSAGES:
        ok(s.state()["status"] == "your_turn", f"your turn before sending {[c['name'] for c in m['tool_calls']] or 'text'}")
        s.send(m)
    st = s.state()
    ok(st["status"] == "ended" and st["end"]["reason"] == "finish", "the episode ends with finish")
    return st["messages"]


# 1. the same conversation
a, b = scripted_run(), session_run()
ok(len(a) == len(b), f"same number of messages ({len(a)}, {len(b)})")
same = all(x == y for x, y in zip(a, b))
if not same:
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            print("  first difference at message", i, "\n  model:  ", json.dumps(x)[:400], "\n  person: ", json.dumps(y)[:400])
            break
ok(same, "every message is the same as in the scripted run")
text = "\n".join(str(m.get("content")) for m in b)
for what, needle in [("the reminder", "reaches nobody"), ("the promo code", "STAYOSAKA20"), ("the sold-out hotel", "no rooms left"),
                     ("the offer", "answer_offer(\"O-0001\""), ("the provider cancellation", "NOTICE FROM A PROVIDER"),
                     ("a refusal", "Ana answers"), ("the time line", "Time now: ")]:
    ok(needle in text, f"the conversation shows {what}")

# 2. the person's message is checked
for bad in [[], {"tool_calls": "x"}, {"tool_calls": [{"arguments": {}}]}, {"tool_calls": [{"name": "finish", "arguments": [1]}]},
            {"content": 5}]:
    try:
        H.check_reply(bad)
        ok(False, f"refuses {bad!r}")
    except ValueError:
        ok(True, f"refuses {bad!r}")
ok(H.check_reply({"tool_calls": [{"name": " finish "}]}) == {"content": "", "tool_calls": [{"name": "finish", "arguments": {}}]},
   "a call with no arguments gets {}")

# 3. over HTTP, with the run saved and graded
REFERENCE = [
    [call("book_flight", group="B", flight_number="ES 5876", date="2027-10-05", passengers=LA)],
    [call("book_hotel", group="B", hotel_id="H-KIX-98", check_in="2027-10-05", check_out="2027-10-07",
          rooms=[{"room_type": "standard double", "guests": ["Leo", "Ana"]}], discount_code="STAYOSAKA20")],
    [call("book_hotel", group="A", hotel_id="H-KIX-145", check_in="2027-10-05", check_out="2027-10-07",
          rooms=[{"room_type": "standard twin", "guests": ["Mina", "Jun"]}], discount_code="STAYOSAKA20")],
    [call("book_flight", group="A", flight_number="MV 1685", date="2027-10-05", passengers=AB),
     call("book_flight", group="A", flight_number="LT 0717", date="2027-10-07", passengers=AB),
     call("book_flight", group="B", flight_number="BN 2519", date="2027-10-07", passengers=LA),
     call("book_attraction", group="A", attraction_id="A-KIX-35", date="2027-10-06", start_time="15:00", travellers=["Mina", "Jun"]),
     call("book_attraction", group="B", attraction_id="A-KIX-79", date="2027-10-06", start_time="11:30", travellers=["Leo", "Ana"]),
     call("ask_to_give_up", group="B", traveller="Leo", requirement="We must visit Osaka Skyview Aquarium & Observatory Park in Osaka.")],
    [call("finish")],
]
out = tempfile.mkdtemp()
app = H.App(TASK, out, kb=kb)
server = ThreadingHTTPServer(("127.0.0.1", 0), H.make_handler(app))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}"


def post(path, body):
    req = urllib.request.Request(url + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


with urllib.request.urlopen(url + "/api/meta") as r:
    meta = json.loads(r.read())
ok(meta["task_id"] == "demo_001" and meta["groups"] == {"A": ["Mina", "Jun"], "B": ["Leo", "Ana"]}, "meta: the task and its members")
ok([t["function"]["name"] for t in meta["tools"]] == [t["function"]["name"] for t in R.tools_for(task)], "meta: the agent's tools")
ok("hidden" not in json.dumps(meta) and "Osaka#98" not in json.dumps(meta), "meta: nothing of the hidden part")
code, st = post("/api/send", {"tool_calls": []})
ok(code == 400, "sending before an episode is refused")
code, st = post("/api/start", {"real_time": True})
ok(code == 200 and st["status"] == "your_turn" and len(st["messages"]) == 2, "start: the system prompt and the opening message")
code, st = post("/api/start", {"real_time": False})       # a second start abandons the first, which had no message
ok(code == 200 and st["real_time"] is False, "a new episode replaces the first")
ok(len(os.listdir(out)) == 1, "the abandoned episode with no message leaves no run folder")
code, st = post("/api/send", {"tool_calls": "x"})
ok(code == 400 and "list" in st["error"], "a bad message is refused with the reason")
for m in REFERENCE:
    code, st = post("/api/send", {"tool_calls": m})
ok(code == 200 and st["status"] == "ended", "the reference path ends the episode")
end = st["end"]
ok(end["grade_md"] and not end["grade_error"], "the run is graded")
run_dir = os.path.join(os.path.dirname(HERE), end["run_dir"])     # absolute paths are kept by join
ok(all(os.path.exists(os.path.join(run_dir, f)) for f in ("result.json", "grade.md", "log.md", "events.jsonl")),
   "the run folder has result.json, grade.md, log.md and events.jsonl")
g = {x["group"]: x for x in end["groups"]}
ok(g["A"]["complete"] and g["A"]["met"] == g["A"]["constraints"] == 10, "group A: complete, all 10 requirements met")
ok(g["B"]["complete"] and g["B"]["met"] == 10 and g["B"]["given_up"] == 1, "group B: complete, 10 of 11 met, the aquarium given up")
ok(g["A"]["spent"] == g["A"]["reference_cost"] == 392.32 and g["B"]["spent"] == g["B"]["reference_cost"] == 532.66,
   "both groups spend the reference cost, with the promo code")
server.shutdown()

print("\nall passed" if not fails else f"\n{fails} failed")
sys.exit(1 if fails else 0)
