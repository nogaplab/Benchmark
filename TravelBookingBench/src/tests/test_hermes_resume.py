"""
Checks that a stopped Hermes run goes on where it was (harness_agent.SavedRun; user, 2026-12-28), with the real Hermes
in its image and the scripted model of test_harness_hermes.py (Docker is needed). A run is made whole; then its folder
is cut at several places, as when the machine stops, and gone on with:
1. from replies.jsonl: the same tool results, clock, bookings and cost, and only the missing replies are asked for;
2. the same from harness_stream.jsonl alone (runs from before replies.jsonl);
3. a changed saved result stops the run with "saved run differs";
4. summing up a long session waits at the usage limit, and its summary is given again too.
Run: python src/tests/test_hermes_resume.py [part ...]     (parts: cuts, side)
"""
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
# the script, the fake API and the no-gate harness of the other test, without running its checks
src = open(os.path.join(HERE, "tests", "test_harness_hermes.py"), encoding="utf-8").read()
exec(compile(src[:src.index("def harness_run(")], "test_harness_hermes.py", "exec"))


def go(messages, run_dir, sub=(), context=1000000, thinking=lambda s: 7, limits=(1, 1)):
    api = FakeAPI(messages, sub)
    HermesNoGate.folder = tempfile.mkdtemp(prefix="tbb_hermes_")
    saved = HA.SavedRun(run_dir)
    log = EpisodeLogger(run_dir)
    cfg = {"name": "hermes-test", "harness": "hermes-no-gate", "model": MODEL, "hermes_provider": "alibaba", "auth_env": "FAKE_KEY",
           "base_url": here(f"http://127.0.0.1:{api.port}/v1"), "context_length": context, "max_tokens": 4096,
           "limit_waits": list(limits), "user_agent": "hermes-agent/1.0"}
    try:
        r = HA.run_harness_episode(task, cfg, kb=kb, max_steps=None, logger=log, agent_price=PRICE, local=True,
                                   thinking=thinking, saved=saved)
    finally:
        log.close()
        api.httpd.shutdown()
        shutil.rmtree(HermesNoGate.folder, ignore_errors=True)
    return r, api


def lines(p):
    with open(p, encoding="utf-8") as f:
        return f.read().splitlines(True)


def write(p, ls):
    with open(p, "w", encoding="utf-8") as f:
        f.writelines(ls)


same = lambda a, b: (pairs(a) == pairs(b), a["clock"] == b["clock"], brief(a) == brief(b),
                     abs(a["metrics"]["cost_usd"]["agent"] - b["metrics"]["cost_usd"]["agent"]) < 1e-9)
pairs = lambda r: [(e["tool"], e["result"]) for e in r["events"]]
brief = lambda r: [(b["id"], b["group"], b["status"], b["price"]) for b in r["bookings"]]
parts = sys.argv[1:] or ["cuts", "side"]
root = tempfile.mkdtemp(prefix="tbb_resume_")

if "cuts" in parts:
    script = MESSAGES[:1] + [SHELL, REFUSED] + MESSAGES[1:]
    whole, _ = go(script, os.path.join(root, "whole"))
    ok(whole["end_reason"] == "finish", "the whole run ends with finish")
    W = os.path.join(root, "whole")
    ok(len(lines(f"{W}/replies.jsonl")) == len(script) + 1,      # Hermes makes one more call after finish
        f"every reply is saved ({len(lines(f'{W}/replies.jsonl'))})")
    for cut, old_trace in ((3, False), (6, False), (9, True)):      # 6: after the reminder, the second run of the session
        d = os.path.join(root, f"cut{cut}")
        os.makedirs(d)
        ev = [json.loads(x) for x in lines(f"{W}/events.jsonl")]
        write(f"{d}/events.jsonl", [json.dumps(e) + "\n" for e in ev if e["step"] < cut])   # the last step was not done
        if old_trace:
            st, n = [], 0
            for x in lines(f"{W}/harness_stream.jsonl"):
                n += json.loads(x)["type"] == "message"
                if n > cut:
                    break
                st.append(x)
            write(f"{d}/harness_stream.jsonl", st)
        else:
            write(f"{d}/replies.jsonl", lines(f"{W}/replies.jsonl")[:cut] + ['{"type": "reply", "kind": "ma'])
        r, api = go(script[cut:], d)
        ok(all(same(r, whole)) and r["end_reason"] == "finish" and len(api.requests) == len(script) + 1 - cut,
           f"cut after {cut} replies{' (old trace)' if old_trace else ''}: goes on the same {same(r, whole)}, "
           f"{len(api.requests)} of {len(script) + 1} model calls, {r['error']}")
        ok(len(lines(f"{d}/replies.jsonl")) == len(script) + 1, "and the file has every reply again")
    d = os.path.join(root, "changed")
    shutil.copytree(W, d)
    write(f"{d}/events.jsonl", [x.replace("Osaka", "Osaca") if '"tool_call"' in x[:20] else x for x in lines(f"{d}/events.jsonl")])
    r, api = go([], d)
    ok("saved run differs" in str(r["error"]) and not api.requests, f"a changed saved result stops the run ({r['error']})")

if "side" in parts:
    # a small context and long notes, so Hermes sums up; the tokens reported grow with the conversation
    note = lambda i: {"tool_calls": [call("write_note", text=f"note {i} " + "some words " * 1500)]}
    script = [note(i) for i in range(14)]
    LIMIT = {"left": 2, "sums": 0}
    orig = FakeAPI.__init__

    def init(self, messages, sub=()):
        orig(self, messages, sub)
        H = self.httpd.RequestHandlerClass
        post = H.do_POST

        def do_POST(h):
            import io
            n = int(h.headers["Content-Length"])
            raw = h.rfile.read(n)
            body = json.loads(raw)
            USAGE.update(prompt_tokens=n // 2, total_tokens=n // 2 + 100)
            if "messages" in body and not body.get("tools"):        # the call that sums up
                if LIMIT["left"]:
                    LIMIT["left"] -= 1
                    return h.reply(429, "application/json", json.dumps({"error": {"message": "usage limit", "type": "rate_limit"}}))
                LIMIT["sums"] += 1
                msg = {"role": "assistant", "content": f"SUMMARY-{LIMIT['sums']} of the work so far."}
                base = {"id": "s", "created": 1, "model": body["model"]}
                if not body.get("stream"):
                    return h.reply(200, "application/json", json.dumps({**base, "object": "chat.completion", "choices": [
                        {"index": 0, "message": msg, "finish_reason": "stop"}], "usage": USAGE}))
                return h.reply(200, "text/event-stream", "".join("data: " + json.dumps(
                    {**base, "object": "chat.completion.chunk", **c}) + "\n\n" for c in (
                        {"choices": [{"index": 0, "delta": msg, "finish_reason": "stop"}]}, {"choices": [], "usage": USAGE})) + "data: [DONE]\n\n")
            h.rfile = io.BytesIO(raw)
            try:
                post(h)
            finally:
                h.rfile = h.connection.makefile("rb", -1)
        H.do_POST = do_POST
    FakeAPI.__init__ = init
    W = os.path.join(root, "side")
    whole, api = go(script + [{"tool_calls": [call("finish")]}], W, context=100000)
    sums, seen = LIMIT["sums"], any("SUMMARY-1" in json.dumps(r["messages"]) for r in api.requests)
    waits = [e for e in whole["log"] if e["type"] == "harness_waiting"]
    ok(whole["end_reason"] == "finish" and sums > 0 and seen and len(waits) == 2,
       f"summing up waits at the limit and the real summary is used ({whole['end_reason']}, {sums} summaries, {len(waits)} waits, used {seen})")
    kinds = [json.loads(x)["kind"] for x in lines(f"{W}/replies.jsonl")]
    ok(kinds.count("side") == sums, f"the summaries are saved ({kinds.count('side')})")
    cut = len(kinds) - 2        # before finish and the one call after it
    main_left = [{"tool_calls": [call("finish")]}]
    d = os.path.join(root, "side_cut")
    os.makedirs(d)
    write(f"{d}/replies.jsonl", lines(f"{W}/replies.jsonl")[:cut])
    write(f"{d}/events.jsonl", [x for x in lines(f"{W}/events.jsonl") if json.loads(x)["step"] < 15])
    r, api = go(main_left, d, context=100000)
    ok(r["end_reason"] == "finish" and all(same(r, whole)) and LIMIT["sums"] == sums and len(api.requests) == 2
       and "SUMMARY-" in json.dumps(api.requests[0]["messages"]),
       f"and given again, not made again ({same(r, whole)}, {len(api.requests)} model calls, {LIMIT['sums']} summaries, {r['error']})")

shutil.rmtree(root, ignore_errors=True)
print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
