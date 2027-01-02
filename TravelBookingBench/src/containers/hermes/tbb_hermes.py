"""
tbb_hermes.py — runs Hermes Agent (Nous Research) once, inside its container, and reports what it does as one JSON
object per line on stdout (harness_agent.py, HermesHarness; user, 2026-12-27). Hermes's own one-shot command prints
only the last text, so this file builds the same agent (run_agent.AIAgent) and listens to it. It has nothing of the
benchmark: the benchmark's tools reach Hermes as an MCP server, set in ~/.hermes/config.yaml.

Usage: python /opt/tbb_hermes.py SETTINGS.json [--resume]      (the prompt comes on stdin)
SETTINGS: {"model", "provider", "base_url", "key_env", "effort", "max_tokens", "toolsets", "server", "prompt_file",
           "history_file", "over_text", "limit_waits", "tape_file"}
--resume goes on with the conversation the last run left in history_file, so one task is one Hermes session.

The lines:
  {"type": "init", "session_id", "model", "version", "tools"}
  {"type": "message", "id", "parent", "text", "reasoning", "calls": [{"id", "name", "input"}], "usage", "seconds"}
      one reply of the model, written before its tools run. "parent": the delegate_task call of a subagent's reply.
      Two names in "calls" are ours: hermes_rejected_call (Hermes refused the call before running it, for example an
      unknown tool or arguments that are not JSON) and hermes_continued (Hermes went on by itself after this reply).
  {"type": "tool_result", "id", "text"}
  {"type": "side_call", "task", "model", "text", "usage"}      a model call Hermes makes for itself (summing up a long
      session); "text" is what the model wrote, the summary itself (since 2026-12-28, kept in harness_stream.jsonl)
  {"type": "waiting", "seconds", "error"}      waited at the maker's usage limit (error 429) before trying again
  {"type": "result", "session_id", "is_error", "result", "num_turns"}
  {"type": "tape_run", "run", "now"}, {"type": "tape_reply", "digest", "headers", "body"}      for the tape, below
  "message" also has "key", which says what reply it is, for the tape.

The tape (user, 2027-01-02: a stopped run goes on where it was). Every whole answer of the model's API is printed as
a tape_reply, and the runner keeps it in the run folder with the order and the times of the replies. When a stopped
run starts again, it gets that file (tape_file) and the same Hermes runs again from the beginning, but each request
it made before gets its saved answer, without a call to the model. Hermes's own tools run again, so its files are
there again; the model still sees the results they gave the first time. After the last saved answer it goes on live.
A request that the saved run did not make stops the run with an error, instead of going on wrongly.
Every benchmark call carries the id of its line above (MCP _meta "tbb/callId").
"""

import base64
import collections
import contextvars
import datetime
import hashlib
import json
import os
import sys
import threading
import time
import zlib

OUT = os.fdopen(os.dup(1), "w", encoding="utf-8")       # our lines; whatever Hermes prints goes to stderr
os.dup2(2, 1)
LOCK = threading.RLock()
TURN = threading.Condition(LOCK)
TAPE_WAIT = 120         # seconds a request that is not on the tape waits for the rest of the tape to be used


def emit(**d):
    with LOCK:
        OUT.write(json.dumps(d, ensure_ascii=False, default=str) + "\n")
        OUT.flush()


def parsed(arguments):
    if isinstance(arguments, dict):
        return arguments
    try:
        d = json.loads(arguments or "{}")
        return d if isinstance(d, dict) else {"_raw": arguments}
    except (TypeError, ValueError):
        return {"_raw": arguments}


def usage_of(u):
    """Hermes's token buckets -> the names of Claude Code's stream, which harness_agent.py reads."""
    if not u:
        return None
    get = u.get if isinstance(u, dict) else lambda k: getattr(u, k, None)
    return {"input_tokens": get("input_tokens") or 0, "cache_read_input_tokens": get("cache_read_tokens") or 0,
            "cache_creation_input_tokens": get("cache_write_tokens") or 0, "output_tokens": get("output_tokens") or 0,
            "output_tokens_details": {"thinking_tokens": get("reasoning_tokens") or 0}}


def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()[:20]


def reply_key(message):
    """What identifies a reply: its text and its calls, with the ids the model's API gave them."""
    return digest([message.content or "", [[c.id, c.function.name, c.function.arguments] for c in message.tool_calls or []]])


def give_up(why):
    emit(type="result", session_id=None, is_error=True, num_turns=0, result=f"saved run differs: {why}")
    sys.stderr.flush()
    os._exit(1)


class Tape:
    """The saved part of this run (see the top). Empty for a run that starts."""

    def __init__(self, path, wait=None):
        self.wait = wait or TAPE_WAIT
        self.replies, self.turns, self.results = collections.defaultdict(collections.deque), collections.deque(), {}
        self.left, self.run, self.now = 0, None, None
        if path and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for d in map(json.loads, f):
                    if d["type"] == "tape_run":
                        self.run, self.now = d["run"], d["now"]
                    elif d["type"] == "tape_reply":
                        self.replies[d["digest"]].append(d)
                        self.left += 1
                    elif d["type"] == "turn" and d.get("key"):
                        self.turns.append(d)
                    elif d["type"] == "own_result":
                        self.results[d["id"]] = d["text"]
        if self.run is None:
            self.run, self.now = f"{int(time.time() * 1000):x}", datetime.datetime.now().astimezone().isoformat()
            emit(type="tape_run", run=self.run, now=self.now)

    def take(self, key):
        """The saved answer to this request, or None when the tape is used up."""
        with TURN:
            left, since = self.left, time.time()
            while self.left and not self.replies[key]:
                TURN.wait(1)            # another subagent may still be on the tape
                if self.left != left:
                    left, since = self.left, time.time()
                elif time.time() - since > self.wait:
                    give_up(f"a request that is not among the saved ones, with {self.left} saved replies left")
            if not self.left:
                return None
            self.left -= 1
            TURN.notify_all()
            return self.replies[key].popleft()

    def turn(self, key):
        """Wait until this reply is the next one in the saved order, which subagents that run together could change;
        its saved seconds, or None for a new reply. Called with LOCK held."""
        since = time.time()
        while self.turns and self.turns[0]["key"] != key:
            if time.time() - since > 10 * self.wait:
                give_up("the replies came in another order")
            TURN.wait(1)
        if not self.turns:
            return None
        seconds = self.turns.popleft().get("seconds") or 0
        TURN.notify_all()
        return seconds

    def place(self, r):
        return next((i for i, d in enumerate(self.turns) if d["key"] == r["key"]), len(self.turns))


class Reporter:
    """Turns what Hermes does into the lines above."""

    def __init__(self, cfg, tape):
        self.cfg, self.tape, self.run = cfg, tape, tape.run
        self.agent = None
        self.count = 0
        self.waiting = {}           # session id -> its last reply, not reported yet
        self.ids = {}               # (session id, Hermes's call id) -> the id we gave the call
        self.delegate = None        # the delegate_task call that is running
        self.replies = 0

    # a reply arrives (Hermes's hook after every model call): keep it until we know what becomes of it
    def on_reply(self, session_id="", assistant_message=None, usage=None, api_duration=0, **_):
        with LOCK:
            self.flush(session_id, last=False)
            self.replies += 1
            m = assistant_message
            reasoning = getattr(m, "reasoning_content", None) or getattr(m, "reasoning", None) or ""
            self.waiting[session_id] = {"text": m.content or "", "reasoning": reasoning if isinstance(reasoning, str) else str(reasoning),
                                        "calls": list(m.tool_calls or []), "usage": usage_of(usage), "key": reply_key(m),
                                        "seconds": round(api_duration or 0, 3)}

    def is_main(self, session_id):
        return self.agent is None or session_id == self.agent.session_id

    def report(self, r, calls, main):
        self.count += 1
        emit(type="message", id=f"hermes_{self.run}_{self.count}", parent=None if main else (self.delegate or "subagent"),
             text=r["text"], reasoning=r["reasoning"], calls=calls, usage=r["usage"], seconds=r["seconds"], key=r["key"])

    def in_turn(self, r):
        seconds = self.tape.turn(r["key"])
        if seconds is not None:
            r["seconds"] = seconds

    def flush(self, session_id, last):
        """Report a reply whose tools never ran: the last one of a run, or one Hermes went on from by itself."""
        r = self.waiting.pop(session_id, None)
        if not r:
            return
        self.in_turn(r)
        calls, results = [], []
        for i, c in enumerate(r["calls"]):
            cid = f"{self.run}_{self.count + 1}_{i}"
            calls.append({"id": cid, "name": "hermes_rejected_call",
                          "input": {"tool": c.function.name, "arguments": c.function.arguments}})
            results.append((cid, "Hermes refused this call before running it."))
        if not calls and not last:
            cid = f"{self.run}_{self.count + 1}_0"
            calls.append({"id": cid, "name": "hermes_continued", "input": {}})
            results.append((cid, "Hermes went on by itself after this reply."))
        self.report(r, calls, self.is_main(session_id))
        for cid, text in results:
            emit(type="tool_result", id=cid, text=text)

    def running(self, agent, message, messages, execute):
        """Around AIAgent._execute_tool_calls: report the reply with its calls, run them, report their results."""
        sid, main = agent.session_id or "", not getattr(agent, "_delegate_depth", 0)
        with LOCK:
            r = self.waiting.pop(sid, None) or {"text": message.content or "", "reasoning": "", "usage": None, "seconds": 0,
                                                "key": reply_key(message)}
            self.in_turn(r)
            calls, mine = [], {}
            for i, c in enumerate(message.tool_calls):
                cid = f"{self.run}_{self.count + 1}_{i}"
                mine[c.id] = self.ids[(sid, c.id)] = cid
                calls.append({"id": cid, "name": c.function.name, "input": parsed(c.function.arguments)})
                if main and c.function.name == "delegate_task":
                    self.delegate = cid
            self.report(r, calls, main)
        before = len(messages)
        try:
            return execute()
        finally:
            with LOCK:
                if main:            # the subagents of this message have ended: their last replies
                    for other in sorted((s for s in self.waiting if s != sid), key=lambda s: self.tape.place(self.waiting[s])):
                        self.flush(other, last=True)
                for m in messages[before:]:
                    if m.get("role") == "tool" and m.get("tool_call_id") in mine:
                        text = self.tape.results.get(mine[m["tool_call_id"]], m.get("content"))
                        m["content"] = text         # unchanged, unless an own tool runs again for the tape
                        emit(type="tool_result", id=mine[m["tool_call_id"]],
                             text=text if isinstance(text, str) else json.dumps(text, ensure_ascii=False, default=str))

    def on_side_call(self, response, task, **_):
        from agent.usage_pricing import normalize_usage
        raw = getattr(response, "usage", None)
        try:
            text = response.choices[0].message.content or ""
        except Exception:
            text = ""
        emit(type="side_call", task=task, model=getattr(response, "model", None), text=str(text),
             usage=usage_of(normalize_usage(raw, provider=self.cfg["provider"])) if raw else None)


def record(tape):
    """Every whole answer to a chat request goes to the tape; a request of the saved part gets its answer from it."""
    import httpx

    class Kept(httpx.SyncByteStream):
        def __init__(self, stream, key, headers):
            self.stream, self.key, self.headers, self.data, self.saved = stream, key, headers, [], False

        def save(self):
            if not self.saved:
                self.saved = True
                emit(type="tape_reply", digest=self.key, headers=self.headers,
                     body=base64.b64encode(zlib.compress(b"".join(self.data))).decode())

        def __iter__(self):
            for chunk in self.stream:
                self.data.append(chunk)
                if b"[DONE]" in b"".join(self.data[-2:]):       # the reader may stop here
                    self.save()
                yield chunk
            self.save()

        def close(self):
            self.stream.close()

    send = httpx.HTTPTransport.handle_request

    def handle_request(self, request):
        if request.method != "POST" or not request.url.path.endswith("/chat/completions"):
            return send(self, request)
        body = json.loads(request.read())
        key = digest([body.get("model"), body.get("messages"), body.get("tools")])
        saved = tape.take(key)
        if saved:
            return httpx.Response(200, headers=saved["headers"], request=request,
                                  stream=httpx.ByteStream(zlib.decompress(base64.b64decode(saved["body"]))))
        request.headers["accept-encoding"] = "identity"
        response = send(self, request)
        if response.status_code == 200:
            keep = {k: v for k, v in response.headers.items() if k.lower() in ("content-type", "content-encoding")}
            response.stream = Kept(response.stream, key, keep)
        return response
    httpx.HTTPTransport.handle_request = handle_request

    async def no_async(self, request):
        raise RuntimeError("blocked an asynchronous model call: it would not be on the tape")
    asend = httpx.AsyncHTTPTransport.handle_async_request

    async def handle_async_request(self, request):
        chat = request.method == "POST" and request.url.path.endswith("/chat/completions")
        return await (no_async if chat else asend)(self, request)
    httpx.AsyncHTTPTransport.handle_async_request = handle_async_request

    # Hermes writes the date in its prompt and in its summaries: for the whole run, the date the run started
    import hermes_time
    started = datetime.datetime.fromisoformat(tape.now)
    hermes_time.now = lambda: started


def install(rep, cfg):
    """The places in Hermes we listen to. Nothing here changes what the model sees."""
    import agent.aux_accounting as aux
    import model_tools
    import run_agent
    from hermes_cli.plugins import discover_plugins, get_plugin_manager
    from mcp import ClientSession
    from openai.resources.chat.completions import AsyncCompletions, Completions

    discover_plugins()
    get_plugin_manager()._hooks.setdefault("post_api_request", []).append(rep.on_reply)

    execute = run_agent.AIAgent._execute_tool_calls
    run_agent.AIAgent._execute_tool_calls = lambda self, message, messages, *a, **k: rep.running(
        self, message, messages, lambda: execute(self, message, messages, *a, **k))

    # each benchmark call is sent with the id its message was reported with
    current = contextvars.ContextVar("tbb_call", default=None)
    handle = model_tools.handle_function_call

    def handle_with_id(*a, **k):
        token = current.set(rep.ids.get((k.get("session_id") or "", k.get("tool_call_id"))))
        try:
            return handle(*a, **k)
        finally:
            current.reset(token)
    model_tools.handle_function_call = run_agent.handle_function_call = handle_with_id

    from tools.registry import registry
    dispatch, id_key = registry.dispatch, "_tbb_call_id"

    def dispatch_with_id(name, args, **k):
        cid = current.get()
        if cid and name.startswith(f"mcp__{cfg['server']}__"):
            args = {**(args or {}), id_key: cid}
        return dispatch(name, args, **k)
    registry.dispatch = dispatch_with_id

    call_tool = ClientSession.call_tool

    async def call_with_id(self, name, arguments=None, *a, **k):
        if arguments and id_key in arguments:
            arguments = dict(arguments)
            k["meta"] = {**(k.get("meta") or {}), "tbb/callId": arguments.pop(id_key)}
        result = await call_tool(self, name, arguments, *a, **k)
        if result.isError and any(cfg["over_text"] in (getattr(c, "text", "") or "") for c in result.content or []):
            rep.agent.interrupt()       # the episode has ended: no more model calls
        return result
    ClientSession.call_tool = call_with_id

    aux.record_aux_usage = rep.on_side_call

    # at a usage limit (429: too many requests, or a plan's credits are used up) the run waits and tries again, with no
    # end, so the task goes on where it was; the runner does not count the wait as the agent's time
    waits = cfg.get("limit_waits") or [60, 600]

    def patient(name):
        call = getattr(run_agent.AIAgent, name)

        def wrapped(self, *a, **k):
            tries = 0
            while True:
                try:
                    return call(self, *a, **k)
                except Exception as e:
                    if getattr(e, "status_code", None) != 429:
                        raise
                    start, pause = time.time(), waits[min(tries, len(waits) - 1)]
                    tries += 1
                    while time.time() - start < pause and not getattr(self, "_interrupt_requested", False):
                        time.sleep(0.5)
                    emit(type="waiting", seconds=round(time.time() - start, 3), error=str(e)[:300])
                    if getattr(self, "_interrupt_requested", False):
                        raise
        setattr(run_agent.AIAgent, name, wrapped)
    patient("_interruptible_api_call")
    patient("_interruptible_streaming_api_call")

    # Hermes may turn to another model for its own calls when one fails; here only the tested model is ever called
    for cls in (Completions, AsyncCompletions):
        def only_this_model(create=cls.create):
            def wrapped(self, *a, **k):
                if k.get("model") != cfg["model"]:
                    raise RuntimeError(f"blocked a call to another model: {k.get('model')}")
                return create(self, *a, **k)
            return wrapped
        cls.create = only_this_model()


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        cfg = json.load(f)
    resume = "--resume" in sys.argv[2:]
    prompt = sys.stdin.read()
    os.environ.update(HERMES_YOLO_MODE="1", HERMES_ACCEPT_HOOKS="1")    # no one is there to approve a command
    key = os.environ[cfg["key_env"]]

    from importlib.metadata import version
    from gateway.session_context import declare_stateless_channel
    from tools.mcp_tool import discover_mcp_tools
    import run_agent

    declare_stateless_channel()         # a subagent's result comes back in the same turn
    tape = Tape(cfg.get("tape_file"), cfg.get("tape_wait"))
    record(tape)
    rep = Reporter(cfg, tape)
    install(rep, cfg)
    found = discover_mcp_tools()
    if not found:
        raise RuntimeError(f"the tool server {cfg['server']} gave no tools")
    with open(cfg["prompt_file"], encoding="utf-8") as f:
        ours = f.read()
    history, session = None, None
    if resume:
        with open(cfg["history_file"], encoding="utf-8") as f:
            saved = json.load(f)
        history, session = saved["messages"], saved["session_id"]

    agent = run_agent.AIAgent(
        base_url=cfg["base_url"], api_key=key, provider=cfg["provider"], api_mode="chat_completions", model=cfg["model"],
        max_iterations=1_000_000,       # the runner's step cap ends an episode, never Hermes's own
        enabled_toolsets=cfg["toolsets"] + [cfg["server"]], quiet_mode=True, platform="cli", session_id=session,
        ephemeral_system_prompt=ours,   # added to Hermes's own system prompt
        skip_memory=True, max_tokens=cfg.get("max_tokens"),
        reasoning_config={"enabled": True, "effort": cfg["effort"]} if cfg.get("effort") else None)
    agent.suppress_status_output = True
    agent.stream_delta_callback = agent.tool_gen_callback = None
    rep.agent = agent
    emit(type="init", session_id=agent.session_id, model=agent.model, version=version("hermes-agent"),
         tools=sorted(agent.valid_tool_names))
    result = agent.run_conversation(prompt, conversation_history=history)
    with LOCK:
        for sid in list(rep.waiting):
            rep.flush(sid, last=True)
    with open(cfg["history_file"], "w", encoding="utf-8") as f:
        json.dump({"session_id": agent.session_id, "messages": result.get("messages") or []}, f, ensure_ascii=False, default=str)
    bad = bool(result.get("failed")) or (rep.replies == 0 and not result.get("interrupted"))
    emit(type="result", session_id=agent.session_id, is_error=bad, num_turns=rep.replies,
         result=str(result.get("error") or result.get("final_response") or "")[:2000])


if __name__ == "__main__":
    code = 0
    try:
        main()
    except BaseException as e:
        import traceback
        traceback.print_exc()
        emit(type="result", session_id=None, is_error=True, num_turns=0, result=f"{type(e).__name__}: {e}"[:2000])
        code = 1
    sys.stderr.flush()
    os._exit(code)          # Hermes leaves threads running
