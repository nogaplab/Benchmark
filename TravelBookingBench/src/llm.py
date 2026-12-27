"""
llm.py — language-model clients for the agent and the user simulators.

ChatLLM talks to any OpenAI-compatible chat API (OpenAI, OpenRouter, vLLM, ...), with native
function calling, as GroupTravelBench does. ScriptedLLM stands in for a model in tests: a
Python function decides each reply.

Both return a dict:
  content     str or None, the text of the reply
  tool_calls  [{"id", "name", "arguments"}]
  reasoning   str or None, the model's thinking when the API returns it
              ("reasoning_content" for DeepSeek and some providers, "reasoning" for vLLM and OpenRouter)
  usage       the API's usage record as a dict, or None
  retries     failed attempts before this reply, and their errors
  replay      (ChatLLM on OpenRouter only, when the reply has it) fields the agent must put back, unchanged, on
              its assistant message in the conversation: {"reasoning_details": [...]}. Models that think between
              tool calls need them on the next call (Gemini's thought signatures, OpenAI's encrypted reasoning),
              and some refuse the call without them (2026-12-13)
  seconds     how long the model took to reply, in real seconds: the agent's thinking and writing time in the
              benchmark (clock.py). Only the attempt that gave the reply counts, not failed attempts or the
              waiting between them. It includes the time to send the request and read the input, which the
              APIs do not report apart from hidden thinking.
Messages are in the OpenAI format (role / content / tool_calls / tool_call_id).
"""

import re
import json
import os
import random
import time


def _reasoning(message):
    for field in ("reasoning_content", "reasoning"):
        value = getattr(message, field, None)
        if value is None:
            value = (getattr(message, "model_extra", None) or {}).get(field)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return None


class ChatLLM:
    def __init__(self, model, api_key=None, base_url=None, temperature=0.7, max_tokens=None,
                 extra_body=None, max_retries=8, params=None, replay=None):
        from openai import OpenAI  # imported here so tests run without the package
        self.model = model
        base_url = base_url or os.environ.get("OPENAI_BASE_URL")
        # max_retries=0: the package would retry inside one call (twice by default), and the failed attempts
        # and waits would count as thinking; chat() does the retrying
        self.client = OpenAI(api_key=api_key or os.environ.get("OPENAI_API_KEY"), base_url=base_url, max_retries=0)
        self.temperature, self.max_tokens = temperature, max_tokens
        self.extra_body, self.max_retries = dict(extra_body or {}), max_retries
        self.params = dict(params or {})   # sent as they are, e.g. {"reasoning_effort": "low"}
        self.replay_reasoning = bool(base_url and "openrouter" in base_url)
        # "reasoning_content": the thinking text goes back in the assistant message on later calls, for makers' own
        # APIs that want it there (Moonshot's and Z.AI's thinking models; models.json "replay")
        self.replay_field = replay
        if base_url and "openrouter" in base_url:
            # OpenRouter then reports what each call cost in usage["cost"]
            self.extra_body.setdefault("usage", {"include": True})

    def chat(self, messages, tools=None):
        params = {"model": self.model, "messages": messages, **self.params}
        if self.temperature is not None:      # None: left out, for models that refuse it
            params["temperature"] = self.temperature
        if self.max_tokens:
            params["max_tokens"] = self.max_tokens
        if tools:
            params["tools"], params["tool_choice"] = tools, "auto"
        if self.extra_body:
            params["extra_body"] = self.extra_body
        errors = []
        for attempt in range(1, self.max_retries + 1):
            try:
                started = time.perf_counter()
                r = self.client.chat.completions.create(**params)
                seconds = time.perf_counter() - started
                m = r.choices[0].message
                calls = []
                for tc in m.tool_calls or []:
                    try:
                        args = json.loads(tc.function.arguments or "{}")
                    except json.JSONDecodeError:
                        args = {"raw_arguments": tc.function.arguments}
                    calls.append({"id": tc.id, "name": tc.function.name, "arguments": args})
                out = {"content": (m.content or "").strip() or None, "tool_calls": calls,
                       "reasoning": _reasoning(m), "usage": r.usage.model_dump() if r.usage else None,
                       "retries": errors, "seconds": seconds}
                details = (getattr(m, "model_extra", None) or {}).get("reasoning_details")
                if self.replay_reasoning and details:
                    out["replay"] = {"reasoning_details": details}
                elif self.replay_field and out["reasoning"]:
                    out["replay"] = {self.replay_field: out["reasoning"]}
                return out
            except Exception as e:
                errors.append(f"{type(e).__name__}: {e}"[:500])
                if attempt == self.max_retries:
                    raise
                time.sleep(random.uniform(0, min(60, 2 ** attempt)))


CLI_PROTOCOL = """

[How you call tools here]
The tools listed below are not called directly: the only thing you can call is StructuredOutput, once, to give your reply. To use the tools, write the calls into the "tool_calls" list of that reply: each call is {{"name": tool name, "arguments": {{...}}}}, with the arguments the tool's parameters describe. The system then carries them out, as described above, and all their results come back to you in the next message. "content" is optional text that reaches nobody. Only the listed tools exist.

[Tools]
{tools}"""

# added to every call (agent and users), as the user chose on 2026-11-12: the CLI adds the real date. Since
# 2026-11-30 it covers the time too, and names the tool results, where the benchmark's clock is shown; since
# 2026-12-01 also the messages (the reply to a message with no tool call shows it too).
CLI_DATE_NOTE = """

The date and time that count are the ones given in these instructions, in the tool results and in the messages you get; ignore any other date, time or environment information you may see."""

CLI_SCHEMA = {"type": "object", "properties": {
    "content": {"type": ["string", "null"]},
    "tool_calls": {"type": "array", "items": {"type": "object", "properties": {
        "name": {"type": "string"}, "arguments": {"type": "object"}}, "required": ["name", "arguments"]}}},
    "required": ["tool_calls"]}


def _render(messages):
    """The conversation (OpenAI format, without system messages) as one text, oldest first."""
    names, out = {}, []
    for m in messages:
        role = m["role"]
        if role == "system":
            continue
        if role == "assistant":
            part = ["=== your earlier reply ==="]
            if m.get("content"):
                part.append(m["content"])
            for tc in m.get("tool_calls") or []:
                fn = tc.get("function") or tc
                args = fn.get("arguments")
                args = args if isinstance(args, str) else json.dumps(args, ensure_ascii=False)
                names[tc.get("id")] = fn.get("name")
                part.append(f"tool call {fn.get('name')}({args})")
            out.append("\n".join(part))
        elif role == "tool":
            out.append(f"=== result of {names.get(m.get('tool_call_id'), 'tool')} ===\n{m.get('content') or ''}")
        else:
            out.append(f"=== message ===\n{m.get('content') or ''}")
    return "\n\n".join(out)


class ClaudeCodeLLM:
    """A Claude model run through the Claude Code command line (`claude -p`), on the user's Claude
    subscription instead of an API key (asked by the user on 2026-11-12).

    Each call is one fresh, stateless `claude -p` run: the system prompt is the benchmark's, plus
    the tool list and how to call tools (CLI_PROTOCOL); the conversation so far is the prompt; the
    reply comes back as structured output (CLI_SCHEMA) and is turned into tool calls.
    Isolation: run from a new empty folder outside the repository, with every built-in tool,
    MCP server, settings file, slash command and CLAUDE.md switched off, and no session saved. The
    model has no way to read files. What the CLI still adds and cannot be switched off on a
    subscription login: a short environment block (the empty folder's path, the OS, the real
    date) and the account's email. (`--bare` removes them but needs an API key.)
    usage["cost"] is the CLI's own estimate at API list prices; a subscription is not billed per call.
    "seconds" is the time the CLI reports for its model requests (duration_api_ms), without starting the
    program (about 1.5 s in a check on 2026-12-01); if it is not reported, the whole run's time. Requests the
    CLI retries by itself may be in it.
    "reasoning" (user, 2026-12-03: save the agent's reasoning): the CLI is read as a stream (stream-json), which
    also has what the model wrote before its reply; the plain json output kept only the reply. The text of its
    thinking is not given on a subscription login (the thinking blocks come empty, checked 2026-12-03, also with
    --include-partial-messages); only its length is (usage completion_tokens_details.reasoning_tokens). So
    "reasoning" is the thinking text if the CLI ever gives it, and the text the model wrote around its reply.
    """

    # (user, 2026-12-21) at the subscription's usage limit the call waits and tries again until the window resets, so
    # the episode goes on where it was instead of ending in an error. The wait is not the agent's time: "seconds" is
    # measured on the attempt that succeeds only. Since 2026-12-27 it waits as long as it takes (a weekly limit can
    # take days); with limit_wait_hours set, the error is raised after that many hours. A run whose program is stopped
    # while it waits goes on later from the same step (SavedReplies).
    USAGE_LIMIT = re.compile(r"hit your .*limit|usage limit|rate limit|quota|limit reached|resets? (at|in)", re.I)

    def __init__(self, model, effort=None, exe=None, timeout=1800, max_retries=4, limit_wait_hours=None, limit_poll_minutes=10):
        self.model, self.effort, self.timeout, self.max_retries = model, effort, timeout, max_retries
        self.limit_wait_hours, self.limit_poll_minutes = limit_wait_hours, limit_poll_minutes
        self.exe = exe or os.environ.get("CLAUDE_CLI") or _find_claude_cli()

    def chat(self, messages, tools=None):
        import shutil
        import subprocess
        import tempfile
        system = "\n\n".join(m["content"] for m in messages if m["role"] == "system" and m.get("content"))
        if tools:
            listing = "\n".join(json.dumps({"name": t["function"]["name"], "description": t["function"].get("description", ""),
                                            "parameters": t["function"].get("parameters", {})}, ensure_ascii=False)
                                for t in tools)
            system += CLI_PROTOCOL.format(tools=listing)
        system += CLI_DATE_NOTE
        prompt = _render(messages) + ("\n\nYour next step." if tools else "")
        args = [self.exe, "-p", "--model", self.model, "--tools", "", "--strict-mcp-config", "--setting-sources", "",
                "--no-session-persistence", "--disable-slash-commands", "--output-format", "stream-json", "--verbose"]
        if self.effort:
            args += ["--effort", self.effort]
        if tools:
            args += ["--json-schema", json.dumps(CLI_SCHEMA)]
        # Inside a Claude Code session (a cloud session, say) the session's own variables make the CLI tell the model
        # about that session: git, the proxy, a link to it (seen 2026-12-27). Only a login or settings folder is kept.
        env = {k: v for k, v in os.environ.items() if k in ("CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CONFIG_DIR")
               or not k.startswith(("CLAUDE", "CCR_", "ANTHROPIC_", "MCP_"))}
        env.update(CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
                   CLAUDE_CODE_DISABLE_ATTACHMENTS="1")
        errors = []
        attempt, waiting_since = 0, None
        while True:
            attempt += 1
            work = tempfile.mkdtemp(prefix="tbb_agent_")
            try:
                with open(os.path.join(work, "..", os.path.basename(work) + "_system.txt"), "w", encoding="utf-8") as f:
                    sys_path = f.name
                    f.write(system)
                started = time.perf_counter()
                p = subprocess.run(args + ["--system-prompt-file", sys_path], input=prompt, cwd=work, env=env,
                                   capture_output=True, text=True, encoding="utf-8", timeout=self.timeout)
                seconds = time.perf_counter() - started
                events = [json.loads(line) for line in p.stdout.splitlines() if line.strip().startswith("{")]
                d = next((e for e in reversed(events) if e.get("type") == "result"), None)
                if d is None:
                    raise RuntimeError(f"claude -p gave no result: {(p.stderr or p.stdout)[-300:]}")
                blocks = [b for e in events if e.get("type") == "assistant"
                          for b in (e.get("message") or {}).get("content") or []]
                thought = [b["thinking"].strip() for b in blocks if b.get("type") == "thinking" and (b.get("thinking") or "").strip()]
                said = [b["text"].strip() for b in blocks if b.get("type") == "text" and (b.get("text") or "").strip()]
                if d.get("duration_api_ms"):
                    seconds = min(seconds, d["duration_api_ms"] / 1000)     # side requests can overlap: never more than the run
                if d.get("is_error"):
                    raise RuntimeError(f"claude -p: {d.get('result') or d.get('subtype')}")
                u = d.get("usage") or {}
                cached, created = u.get("cache_read_input_tokens") or 0, u.get("cache_creation_input_tokens") or 0
                usage = {"prompt_tokens": (u.get("input_tokens") or 0) + cached + created,
                         "completion_tokens": u.get("output_tokens"),
                         "prompt_tokens_details": {"cached_tokens": cached},
                         "completion_tokens_details": {"reasoning_tokens": (u.get("output_tokens_details") or {}).get("thinking_tokens")},
                         "cost": d.get("total_cost_usd"),
                         # the models the CLI reports having used (it may add a small internal call)
                         "served_models": sorted((d.get("modelUsage") or {}).keys())}
                if usage["served_models"] and self.model not in usage["served_models"]:
                    print(f"WARNING: asked for {self.model}, the CLI used {usage['served_models']}", flush=True)
                if tools:
                    so = d.get("structured_output")
                    if so is None:
                        so = json.loads(d.get("result") or "{}")
                    calls = [{"id": f"call_{attempt}_{i}_{os.urandom(3).hex()}", "name": c["name"],
                              "arguments": c.get("arguments") or {}} for i, c in enumerate(so.get("tool_calls") or [])]
                    content = (so.get("content") or "").strip() or None
                    reasoning = "\n\n".join(thought + said) or None
                else:
                    calls, content = [], (d.get("result") or "").strip() or None
                    reasoning = "\n\n".join(thought + [s for s in said if s != content]) or None
                return {"content": content, "tool_calls": calls, "reasoning": reasoning, "usage": usage, "retries": errors,
                        "seconds": seconds}
            except Exception as e:
                errors.append(f"{type(e).__name__}: {e}"[:500])
                if self.USAGE_LIMIT.search(str(e)):
                    waiting_since = waiting_since or time.time()
                    waited = (time.time() - waiting_since) / 3600
                    if self.limit_wait_hours is not None and waited >= self.limit_wait_hours:
                        raise
                    print(f"[{time.strftime('%H:%M')}] usage limit ({str(e)[:160]}): waiting, next try in "
                          f"{self.limit_poll_minutes} min (waited {waited:.1f} h)", flush=True)
                    errors[:] = errors[-3:]        # the same error many times: keep the log short
                    attempt -= 1                   # waiting for the window does not use up the retries
                    time.sleep(self.limit_poll_minutes * 60)
                    continue
                if attempt >= self.max_retries:
                    raise
                time.sleep(random.uniform(0, min(60, 2 ** attempt)))
            finally:
                shutil.rmtree(work, ignore_errors=True)
                try:
                    os.remove(sys_path)
                except (OSError, UnboundLocalError):
                    pass


def _find_claude_cli():
    """The `claude` executable: on PATH, or the one bundled with the VS Code extension (newest)."""
    import glob
    import shutil
    found = shutil.which("claude")
    if found:
        return found
    pattern = os.path.join(os.path.expanduser("~"), ".vscode", "extensions", "anthropic.claude-code-*",
                           "resources", "native-binary", "claude*")
    hits = sorted(glob.glob(pattern), key=os.path.getmtime)
    if not hits:
        raise SystemExit("claude command line not found: install Claude Code or set CLAUDE_CLI to its path")
    return hits[-1]


class SavedReplies:
    """Freezes a run (user, 2026-12-27: at the usage limit "freeze it and keep going from that point"): every reply of
    the model is written to a file as soon as it comes. If the program is stopped, at any moment, and the run is
    started again with the same file, the saved replies are given again, without calling the model, and the run goes on
    live after the last one. The benchmark does the same with the same replies (the clock counts the saved seconds, not
    the real time), so the environment comes back to exactly the same state. Each saved reply has a digest of the
    conversation it answered; if the replay ever differs from it (other prompt, task or code), the run stops with an
    error instead of going on wrongly."""

    def __init__(self, llm, path):
        self.llm, self.path, self.model = llm, path, getattr(llm, "model", "?")
        self.saved = []
        if os.path.exists(path):
            with open(path, "rb") as f:
                data = f.read()
            whole = data[:data.rfind(b"\n") + 1]            # a last line cut off by the stop is dropped
            if len(whole) < len(data):
                with open(path, "wb") as f:
                    f.write(whole)
            self.saved = [json.loads(line) for line in whole.decode("utf-8").splitlines() if line.strip()]
        self.resumed_from, self.calls = len(self.saved), 0

    @staticmethod
    def digest(messages, tools):
        import hashlib
        text = json.dumps([messages, tools], sort_keys=True, ensure_ascii=False, default=str)
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:20]

    def chat(self, messages, tools=None):
        digest, i = self.digest(messages, tools), self.calls
        self.calls += 1
        if i < len(self.saved):
            if self.saved[i]["conversation"] != digest:
                raise RuntimeError(f"saved run differs at reply {i + 1}: {self.path} is from another prompt, task or code")
            return {**self.saved[i]["reply"], "replayed": True}
        out = self.llm.chat(messages, tools=tools)
        line = json.dumps({"n": i + 1, "at": time.strftime("%Y-%m-%d %H:%M:%S"), "conversation": digest, "reply": out},
                          ensure_ascii=False)
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
            f.flush()
            os.fsync(f.fileno())
        return json.loads(line)["reply"]        # the same object a replay gives


class ScriptedLLM:
    """policy(messages, tools) -> str (a text reply) or dict (content / tool_calls / reasoning / usage / seconds).
    seconds, the thinking and writing time, is 0 if left out, so a scripted run always takes the same time."""

    def __init__(self, policy, model="scripted"):
        self.policy = policy
        self.model = model
        self.calls = 0

    def chat(self, messages, tools=None):
        self.calls += 1
        out = self.policy(messages, tools)
        if isinstance(out, str):
            out = {"content": out}
        calls = [dict(c, id=c.get("id", f"call_{self.calls}_{i}")) for i, c in enumerate(out.get("tool_calls", []))]
        return {"content": out.get("content"), "tool_calls": calls, "reasoning": out.get("reasoning"),
                "usage": out.get("usage"), "retries": [], "seconds": out.get("seconds", 0)}
