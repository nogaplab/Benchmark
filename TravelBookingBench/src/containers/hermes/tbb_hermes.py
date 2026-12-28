"""
tbb_hermes.py — runs Hermes Agent (Nous Research) once, inside its container, and reports what it does as one JSON
object per line on stdout (harness_agent.py, HermesHarness; user, 2026-12-27). Hermes's own one-shot command prints
only the last text, so this file builds the same agent (run_agent.AIAgent) and listens to it. It has nothing of the
benchmark: the benchmark's tools reach Hermes as an MCP server, set in ~/.hermes/config.yaml.

Usage: python /opt/tbb_hermes.py SETTINGS.json [--resume]      (the prompt comes on stdin)
SETTINGS: {"model", "provider", "base_url", "key_env", "effort", "max_tokens", "toolsets", "server", "prompt_file",
           "history_file", "over_text", "limit_waits", "replay_file"}
--resume goes on with the conversation the last run left in history_file, so one task is one Hermes session.

The lines:
  {"type": "init", "session_id", "model", "version", "tools"}
  {"type": "message", "id", "parent", "text", "reasoning", "calls": [{"id", "name", "input"}], "usage", "seconds"}
      one reply of the model, written before its tools run. "parent": the delegate_task call of a subagent's reply.
      Two names in "calls" are ours: hermes_rejected_call (Hermes refused the call before running it, for example an
      unknown tool or arguments that are not JSON) and hermes_continued (Hermes went on by itself after this reply).
  {"type": "tool_result", "id", "text"}
  {"type": "side_call", "task", "model", "usage"}      a model call Hermes makes for itself (summing up a long session)
  {"type": "waiting", "seconds", "error"}      waited at the maker's usage limit (error 429) before trying again
  {"type": "result", "session_id", "is_error", "result", "num_turns"}
  {"type": "reply", "kind", "reply"}      every reply of the model as it came, so that a stopped run can go on (user,
      2026-12-28). kind: "main", "side" (summing up) or "sub_<digest>" (a subagent). The replies in replay_file are
      given again in the same order, without calling the model; the run is live after the last one.
Every benchmark call carries the id of its line above (MCP _meta "tbb/callId").
"""

import contextvars
import hashlib
import json
import os
import sys
import threading
import time
from types import SimpleNamespace

OUT = os.fdopen(os.dup(1), "w", encoding="utf-8")       # our lines; whatever Hermes prints goes to stderr
os.dup2(2, 1)
LOCK = threading.RLock()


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


def plain(x):
    """An SDK object or namespace -> plain JSON data."""
    if hasattr(x, "model_dump"):
        return x.model_dump(exclude_none=True)
    if isinstance(x, SimpleNamespace):
        return {k: plain(v) for k, v in vars(x).items() if v is not None}
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items() if v is not None}
    return [plain(v) for v in x] if isinstance(x, (list, tuple)) else x


def spaces(x):
    if isinstance(x, dict):
        return SimpleNamespace(**{k: spaces(v) for k, v in x.items()})
    return [spaces(v) for v in x] if isinstance(x, list) else x


class Replies:
    """Saves every reply (a "reply" line) and gives the saved ones again. How many were given is kept in a file, since
    one task can take several runs of this program (--resume)."""

    def __init__(self, path):
        self.saved, self.pos, self.pos_file = {}, {}, f"{path}.given"
        if path and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for line in f:
                    d = json.loads(line)
                    self.saved.setdefault(d["kind"], []).append(d["reply"])
            if os.path.exists(self.pos_file):
                with open(self.pos_file, encoding="utf-8") as f:
                    self.pos = json.load(f)

    def next(self, kind):
        with LOCK:
            if kind not in self.saved and kind.startswith("sub_"):
                kind = "sub"            # made from a trace that does not say which subagent
            i, all_ = self.pos.get(kind, 0), self.saved.get(kind, [])
            if i >= len(all_):
                return None
            self.pos[kind] = i + 1
            with open(self.pos_file, "w", encoding="utf-8") as f:
                json.dump(self.pos, f)
            return all_[i]

    @staticmethod
    def save(kind, response, seconds):
        c = response.choices[0]
        m = c.message
        reasoning = getattr(m, "reasoning_content", None) or getattr(m, "reasoning", None)
        emit(type="reply", kind=kind, reply={
            "id": getattr(response, "id", None), "model": getattr(response, "model", None), "finish_reason": c.finish_reason,
            "content": m.content, "reasoning_content": reasoning, "tool_calls": plain(getattr(m, "tool_calls", None) or []),
            "usage": plain(getattr(response, "usage", None)), "seconds": round(seconds, 3)})

    @staticmethod
    def response(r):
        calls = [SimpleNamespace(id=c["id"], type=c.get("type") or "function", extra_content=c.get("extra_content"),
                                 function=SimpleNamespace(name=c["function"]["name"], arguments=c["function"]["arguments"]))
                 for c in r.get("tool_calls") or []]
        message = SimpleNamespace(role="assistant", content=r.get("content"), tool_calls=calls or None,
                                  reasoning_content=r.get("reasoning_content"))
        return SimpleNamespace(id=r.get("id"), model=r.get("model"), usage=spaces(r["usage"]) if r.get("usage") else None,
                               choices=[SimpleNamespace(index=0, message=message, finish_reason=r.get("finish_reason"))])


class Reporter:
    """Turns what Hermes does into the lines above."""

    def __init__(self, cfg):
        self.cfg, self.run = cfg, f"{int(time.time() * 1000):x}"
        self.agent = None
        self.count = 0
        self.waiting = {}           # session id -> its last reply, not reported yet
        self.ids = {}               # (session id, Hermes's call id) -> the id we gave the call
        self.delegate = None        # the delegate_task call that is running
        self.replies = 0
        self.took = {}              # session id -> the seconds a saved reply took when it was made

    # a reply arrives (Hermes's hook after every model call): keep it until we know what becomes of it
    def on_reply(self, session_id="", assistant_message=None, usage=None, api_duration=0, **_):
        with LOCK:
            self.flush(session_id, last=False)
            self.replies += 1
            m = assistant_message
            reasoning = getattr(m, "reasoning_content", None) or getattr(m, "reasoning", None) or ""
            self.waiting[session_id] = {"text": m.content or "", "reasoning": reasoning if isinstance(reasoning, str) else str(reasoning),
                                        "calls": list(m.tool_calls or []), "usage": usage_of(usage),
                                        "seconds": round(self.took.pop(session_id, None) or api_duration or 0, 3)}

    def is_main(self, session_id):
        return self.agent is None or session_id == self.agent.session_id

    def report(self, r, calls, main):
        self.count += 1
        emit(type="message", id=f"hermes_{self.run}_{self.count}", parent=None if main else (self.delegate or "subagent"),
             text=r["text"], reasoning=r["reasoning"], calls=calls, usage=r["usage"], seconds=r["seconds"])

    def flush(self, session_id, last):
        """Report a reply whose tools never ran: the last one of a run, or one Hermes went on from by itself."""
        r = self.waiting.pop(session_id, None)
        if not r:
            return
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
            r = self.waiting.pop(sid, None) or {"text": message.content or "", "reasoning": "", "usage": None, "seconds": 0}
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
                    for other in [s for s in self.waiting if s != sid]:
                        self.flush(other, last=True)
                for m in messages[before:]:
                    if m.get("role") == "tool" and m.get("tool_call_id") in mine:
                        text = m.get("content")
                        emit(type="tool_result", id=mine[m["tool_call_id"]],
                             text=text if isinstance(text, str) else json.dumps(text, ensure_ascii=False, default=str))

    def on_side_call(self, response, task, **_):
        from agent.usage_pricing import normalize_usage
        raw = getattr(response, "usage", None)
        emit(type="side_call", task=task, model=getattr(response, "model", None),
             usage=usage_of(normalize_usage(raw, provider=self.cfg["provider"])) if raw else None)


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
    replies, inside = Replies(cfg.get("replay_file")), threading.local()

    def at_limit(e):
        code, text = getattr(e, "status_code", None), str(e).lower()
        return code == 429 or (code == 403 and "usage limit" in text and "billing cycle" not in text)

    def wait_at_limit(e, tries, interrupted):
        """Wait before the next try; False if the episode ended meanwhile."""
        start, pause = time.time(), waits[min(tries, len(waits) - 1)]
        while time.time() - start < pause and not interrupted():
            time.sleep(0.5)
        emit(type="waiting", seconds=round(time.time() - start, 3), error=str(e)[:300])
        return not interrupted()

    def patient(name):
        call = getattr(run_agent.AIAgent, name)

        def wrapped(self, *a, **k):
            if getattr(inside, "call", False):      # one of the two calls the other: the outer one waits and saves
                return call(self, *a, **k)
            kind = "main"
            if getattr(self, "_delegate_depth", 0):
                messages = (a[0] if a else k.get("api_kwargs") or {}).get("messages") or []
                first = next((m.get("content") for m in messages if m.get("role") == "user"), "")
                kind = "sub_" + hashlib.sha256(json.dumps(first, default=str).encode()).hexdigest()[:16]
            saved = replies.next(kind)
            if saved:
                rep.took[self.session_id or ""] = saved.get("seconds")
                return Replies.response(saved)
            tries = 0
            while True:
                start, inside.call = time.time(), True
                try:
                    out = call(self, *a, **k)
                    replies.save(kind, out, time.time() - start)
                    return out
                except Exception as e:
                    if not at_limit(e) or not wait_at_limit(e, tries, lambda: getattr(self, "_interrupt_requested", False)):
                        raise
                    tries += 1
                finally:
                    inside.call = False
        setattr(run_agent.AIAgent, name, wrapped)
    patient("_interruptible_api_call")
    patient("_interruptible_streaming_api_call")

    # the call that sums up a long session: saved and given again too, and it also waits at the limit (in create, below:
    # Hermes would else turn to another way at once and keep a poorer summary)
    import agent.context_compressor as compressor
    call_llm = compressor.call_llm

    def side_call(*a, **k):
        saved = replies.next("side")
        if saved:
            out = Replies.response(saved)
            rep.on_side_call(out, k.get("task") or "compression")
            return out
        start, inside.side = time.time(), True
        try:
            out = call_llm(*a, **k)
        finally:
            inside.side = False
        replies.save("side", out, time.time() - start)
        return out
    compressor.call_llm = side_call

    # Hermes may turn to another model for its own calls when one fails; here only the tested model is ever called
    for cls in (Completions, AsyncCompletions):
        def only_this_model(create=cls.create):
            def wrapped(self, *a, **k):
                if k.get("model") != cfg["model"]:
                    raise RuntimeError(f"blocked a call to another model: {k.get('model')}")
                if cfg.get("user_agent"):       # Hermes 0.19.0 calls itself Claude Code at api.kimi.com: say what it is
                    k["extra_headers"] = {**(k.get("extra_headers") or {}), "User-Agent": cfg["user_agent"]}
                tries = 0
                while True:
                    try:
                        return create(self, *a, **k)
                    except Exception as e:
                        if not getattr(inside, "side", False) or not at_limit(e) or not wait_at_limit(
                                e, tries, lambda: getattr(rep.agent, "_interrupt_requested", False)):
                            raise
                        tries += 1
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
    rep = Reporter(cfg)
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
