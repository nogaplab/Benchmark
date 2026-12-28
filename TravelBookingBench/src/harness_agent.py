"""
harness_agent.py — a whole agent harness as the agent under test (user, 2026-12-03): Claude Code, and since
2026-12-13 OpenAI's Codex and Google's Gemini CLI (class _Segments says how their streams differ), and since
2026-12-27 Nous Research's Hermes Agent for GLM, Kimi and Qwen (class HermesHarness). The decisions are in docs/BOOKING_LAYER_PLAN.md, "Agents in a harness":
  - the harness keeps its own system prompt; the benchmark's prompt is added to it (Claude Code: --append-system-prompt);
  - it keeps all its own tools except those that reach the internet or files outside its container
    (Claude Code: WebFetch and WebSearch are switched off);
  - it always runs in a container (containers/): an empty /work folder, no route out except through the gate
    container, which lets through only the model's API and the benchmark's tool server;
  - everything the harness does between two messages with benchmark calls counts as the agent's thinking time.

How an episode runs. The environment (BookingEnv, the travellers, the clock, the log) stays in this process, as in
run_episode.py. Its tools are served over MCP (mcp_http.py); the harness is a CLI run with the opening message as
its prompt, and its live event stream (stream-json) is read line by line:
  - every assistant message is a step. When a message ends, its benchmark calls are run at once, as run_episode
    runs a model's message (clock.batches, finish only alone), and their results wait for the harness to fetch them
    over MCP (it does, one at a time, matched by the tool-use id Claude Code sends with each call);
  - the thinking time of a message with benchmark calls is the real time since the results of the previous one
    were ready, so the harness's own work in between (its shell, files, subagents, compacting) counts;
  - a message of the main agent with no tool call at all ends the CLI's run: it gets the usual reminder
    (text_outside_tools, with the time), and the same session is resumed with it as the prompt;
  - finish, max_steps, max_cost or an error stop the episode. The CLI then gets up to STOP_GRACE seconds to end its
    run (its tool calls get "episode over"), so that the run's cost is reported; then it is stopped.
Calls the stream does not show in time (a subagent's, or one sent to the server directly) run on their own, as a
message of one call.

The log gets the same events as run_episode's (agent_turn, tool_call, reminder, step_end), so log.md, timeline.csv,
result.json and grading work as before. agent_turn also has the harness's own calls (harness_calls), whose results
are in harness_call events. The CLI's raw stream is kept as harness_stream.jsonl in the run folder.

Cost: tokens per message from the stream; priced from model_prices.json if the model is there, else each CLI run's
own total (Claude Code's estimate at API list prices) is added when the run ends.

Usage (from TravelBookingBench/):
  python src/harness_agent.py build claude-code     build the images (needs Docker); also: build codex, build gemini,
                                                    build hermes
  python src/harness_agent.py smoke codex           start the containers and check, without a model: the tool server
                                                    is reached through the gate, other hosts are not, the CLI starts
  python src/run_episode.py TASK --agent opus-high-cc
  python src/run_episode.py TASK --agent haiku-cc --no-container
      a check of the plumbing without Docker: the CLI runs on this computer with NO built-in tool (only the
      benchmark's), from an empty folder, as llm.ClaudeCodeLLM. Not a harness run: not for results.
Login in the container: CLAUDE_CODE_OAUTH_TOKEN (from `claude setup-token`, on the subscription), in the
environment or in src/.env; or ANTHROPIC_API_KEY with auth_env set to it in models.json.
"""

import json
import os
import re
import secrets
import shutil
import socket
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import urllib.parse

import clock
import codex_checkpoint as cp
import models
from booking_env import BookingEnv
from episode_log import EpisodeLogger, summarize
from llm import CLI_DATE_NOTE, _find_claude_cli
from llm_costs import call_cost
from mcp_http import ToolServer
from run_episode import DEFAULT_MAX_STEPS, _brief, _do_batch, _state, opening_message, system_prompt_for, tools_for
from strings_en import AGENT_VIEW
from strings_en import ENV as ENV_TEXT
from travellers import Travellers, member_label

HERE = os.path.dirname(os.path.abspath(__file__))
CONTAINERS = os.path.join(HERE, "containers")
SERVER = "tbb"                  # the MCP server's name: Claude Code calls its tools mcp__tbb__<tool>
WAIT_FOR_MESSAGE = 30           # seconds a call waits for its message to end before it runs on its own
GATE_IMAGE = "tbb-gate"
GATE_PROXY_PORT, GATE_MCP_PORT = 8888, 8800
HARNESS_RESULT_CHARS = 4000     # of a harness tool's result, in the log
CODEX_LIMIT_WAIT = 600
# No live limit trace in this checkout. The CLI's simulated 429 says "hit your usage limit".
CODEX_LIMIT = re.compile(r"usage limit|rate limit|quota|\b429\b|limit reached|try again (?:at|in)\b", re.I)
STOP_GRACE = 60                 # seconds the CLI gets after the episode stops to end its run and report its cost
SIBLING_WAIT = 0.3              # Codex, Gemini: seconds a call waits for the other calls of its message to show up
STREAM_WAIT = 3                 # ... and for the stream to show the call at all, before it runs on its own
MCP_KEY_ENV = "TBB_MCP_KEY"     # the tool server's key, for a harness that reads it from the environment (Codex)
HOME = "/home/agent"            # the agent's home in the containers


# ---------------------------------------------------------------------------------------------------- harnesses
class Harness:
    """What the episode needs to know about one harness. Claude Code is the model for the others: its stream gives
    every message an id, marks its end, gives its tokens, and sends each benchmark call with its tool-use id."""
    name = None
    prefix = f"mcp__{SERVER}__"     # of a benchmark tool's name in the events parse() gives
    image = None
    auth_env = None
    allow_hosts = ()
    build_arg, default_version = "CLI_VERSION", "latest"
    call_ids = True                 # the tool server gets each call with the id the stream shows for it
    usage_at_end = False            # tokens only for a whole CLI run, when it ends (Codex, Gemini)
    container_only = False          # no check mode on this computer: the harness would have its shell here

    def bench_name(self, name):
        """The benchmark tool's name, or None for one of the harness's own tools."""
        return name[len(self.prefix):] if (name or "").startswith(self.prefix) else None

    def served_tools(self, tools):
        """The benchmark's tools as this harness is given them."""
        return tools

    def files(self, mcp_url, key, prompt_extra):
        """{path in the container: text} written before the first run: the harness's settings and our prompt."""
        return {}

    def new_run(self):
        pass

    def local_env(self):
        return dict(os.environ)

    def container_env(self):
        """The variables passed into the container (their values are taken from this process's environment)."""
        return [self.auth_env]

    @staticmethod
    def call_id(meta):
        return None

    def version(self):
        return None

    def login_hint(self):
        return ""


class ClaudeCodeHarness(Harness):
    name = "claude-code"
    build_arg = "CLAUDE_CODE_VERSION"

    def __init__(self, cfg, local=False):
        self.model, self.effort, self.local = cfg["model"], cfg.get("effort"), local
        self.image = cfg.get("image", "tbb-claude-code")
        self.auth_env = cfg.get("auth_env", "CLAUDE_CODE_OAUTH_TOKEN")
        self.allow_hosts = cfg.get("allow_hosts", ["api.anthropic.com"])
        self.exe = (os.environ.get("CLAUDE_CLI") or _find_claude_cli()) if local else "claude"

    def args(self, mcp_url, key, prompt_extra, session=None):
        mcp = {"mcpServers": {SERVER: {"type": "http", "url": mcp_url, "headers": {"Authorization": f"Bearer {key}"}}}}
        a = [self.exe, "-p", "--model", self.model, "--output-format", "stream-json", "--verbose",
             "--include-partial-messages", "--strict-mcp-config", "--mcp-config", json.dumps(mcp),
             "--append-system-prompt", prompt_extra, "--allowedTools", f"mcp__{SERVER}"]
        if self.effort:
            a += ["--effort", self.effort]
        if self.local:      # check mode: only the benchmark's tools, nothing of this computer
            a += ["--tools", "", "--setting-sources", "", "--disable-slash-commands"]
        else:               # in the container: all its tools but the web ones (decision 2)
            a += ["--dangerously-skip-permissions", "--disallowedTools", "WebFetch", "WebSearch"]
        if session:
            a += ["--resume", session]
        return a

    def local_env(self):
        env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL")}
        env.update(CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
                   CLAUDE_CODE_DISABLE_ATTACHMENTS="1")
        return env

    def container_env(self):
        """The variables passed into the container (their values are taken from this process's environment)."""
        return [self.auth_env]

    @staticmethod
    def parse(d):
        """One stream-json line -> [(kind, ...)], the events the episode needs."""
        t, parent = d.get("type"), d.get("parent_tool_use_id")
        if t == "stream_event":
            ev, mid = d.get("event") or {}, d.get("api_message_id")
            if ev.get("type") == "message_start":
                return [("start", (ev.get("message") or {}).get("id") or mid, parent, (ev.get("message") or {}).get("usage"))]
            if ev.get("type") == "message_delta":
                return [("delta", mid, parent, ev.get("usage"), (ev.get("delta") or {}).get("stop_reason"))]
            if ev.get("type") == "message_stop":
                return [("stop", mid, parent)]
            return []
        if t == "assistant":
            m = d.get("message") or {}
            return [("block", m.get("id"), parent, b, m.get("usage")) for b in m.get("content") or []]
        if t == "user":
            content = (d.get("message") or {}).get("content")
            return [("tool_result", b.get("tool_use_id"), b.get("content"), parent)
                    for b in (content if isinstance(content, list) else []) if b.get("type") == "tool_result"]
        if t == "result":
            return [("result", d)]
        if t == "system" and d.get("subtype") == "init":
            return [("init", d)]
        return []

    @staticmethod
    def call_id(meta):
        return meta.get("claudecode/toolUseId")

    def login_hint(self):
        return "For Claude Code on the subscription: claude setup-token"

    def version(self):
        try:
            if self.local:
                return subprocess.run([self.exe, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
        except OSError:
            pass
        return None


class _Segments(Harness):
    """For a stream with no message ids and no end-of-message mark (Codex, Gemini): the messages are cut here. A
    message is what the model writes and calls until the first result of one of its calls; the next thing it
    writes starts a new one. The tool server gets the calls without their ids, so they are matched by tool and
    arguments (HarnessRun.on_call)."""
    call_ids = False
    usage_at_end = True
    container_only = True

    def __init__(self, cfg, local=False):
        self.model, self.effort, self.local = cfg["model"], cfg.get("effort"), local
        self.image = cfg.get("image", self.image)
        self.auth_env = cfg.get("auth_env", self.auth_env)
        self.allow_hosts = cfg.get("allow_hosts", list(self.allow_hosts))
        self.run_no, self.count, self.cur, self.answered, self.text, self.session = 0, 0, None, False, "", None
        self.seen, self.errors = set(), []

    def new_run(self):
        self.run_no += 1
        self.cur, self.answered, self.text, self.errors = None, False, "", []
        self.seen = set()

    def _id(self, raw):                 # the ids start again in a resumed run
        return f"r{self.run_no}_{raw}"

    def _begin(self):
        out = []
        if self.cur and self.answered:
            out += self._flush()
            self.cur = None
        if not self.cur:
            self.count += 1
            self.cur, self.answered = f"{self.name}_msg_{self.count}", False
        return out

    def _flush(self):
        out = [("block", self.cur, None, {"type": "text", "text": self.text}, None)] if self.cur and self.text.strip() else []
        self.text = ""
        return out

    def _block(self, block):
        return self._begin() + self._flush() + [("block", self.cur, None, block, None)]

    def _use(self, raw_id, name, args):
        self.seen.add(raw_id)
        return self._block({"type": "tool_use", "id": self._id(raw_id), "name": name, "input": args or {}})

    def _answer(self, raw_id, text):
        out = self._flush()
        if self.cur and not self.answered:
            out.append(("stop", self.cur, None))
        self.answered = True
        return out + [("tool_result", self._id(raw_id), text or "", None)]

    def _end(self, is_error, usage, message=None, **more):
        out = self._flush()
        if self.cur and not self.answered:
            out.append(("stop", self.cur, None))
        self.cur = None
        return out + [("result", {"session_id": self.session, "is_error": bool(is_error), "usage_total": usage,
                                  "subtype": "error" if is_error else "success",
                                  "result": message or "; ".join(self.errors[-3:]) or None, **more})]


class CodexHarness(_Segments):
    """OpenAI's Codex command line (codex exec --json; the events as documented for 0.177, 2026-12-13).
    Our prompt is added as developer_instructions; web search is switched off (it runs at OpenAI, so the gate
    would not stop it); the benchmark's tools are marked safe to run in parallel, so the calls of one message
    arrive together. Login: an OpenAI API key."""
    name = "codex"
    image, auth_env, allow_hosts = "tbb-codex", "OPENAI_API_KEY", ("api.openai.com",)
    default_version = "0.177.4"

    def args(self, mcp_url, key, prompt_extra, session=None):
        a = ["codex", "exec"] + (["resume"] if session else [])
        a += ["--json", "--skip-git-repo-check", "--dangerously-bypass-approvals-and-sandbox", "-m", self.model]
        return a + ([session] if session else []) + ["-"]         # "-": the prompt comes on stdin

    def files(self, mcp_url, key, prompt_extra):
        os.environ[MCP_KEY_ENV] = key
        if self.auth_env and os.environ.get(self.auth_env):       # codex exec reads its key from CODEX_API_KEY
            os.environ["CODEX_API_KEY"] = os.environ[self.auth_env]
        q = lambda x: json.dumps(x, ensure_ascii=False)             # a JSON string is a TOML string
        top = [f"developer_instructions = {q(prompt_extra.strip())}", 'web_search = "disabled"',
               "check_for_update_on_startup = false", 'model_reasoning_summary = "detailed"']
        if self.effort:
            top.append(f"model_reasoning_effort = {q(self.effort)}")
        return {f"{HOME}/.codex/config.toml": "\n".join(top + [
            "", "[analytics]", "enabled = false", "", "[features]", "apps = false", "",
            f"[mcp_servers.{SERVER}]", f"url = {q(mcp_url)}", f"bearer_token_env_var = {q(MCP_KEY_ENV)}",
            "supports_parallel_tool_calls = true", "tool_timeout_sec = 1800",
            'default_tools_approval_mode = "approve"', ""])}

    def container_env(self):
        return [self.auth_env, "CODEX_API_KEY", MCP_KEY_ENV]

    smoke_cmd = ["codex", "mcp", "list"]

    def login_hint(self):
        return "For Codex: an OpenAI API key, as OPENAI_API_KEY=... in src/.env"

    def failed(self, message):
        message = message or "; ".join(self.errors[-3:])
        if CODEX_LIMIT.search(message):
            # _end normally emits a stop, which would execute an incomplete batch
            # or count a fragment as a text-only step before run() sees the error.
            self.cur, self.text = None, ""
        return self._end(True, None, message)

    def parse(self, d):
        t = d.get("type")
        if t == "thread.started":
            self.session = d.get("thread_id")
            return [("init", {"session_id": self.session, "model": self.model})]
        if t in ("item.started", "item.completed"):
            it = d.get("item") or {}
            kind, raw = it.get("type"), it.get("id")
            if kind == "agent_message":
                return self._block({"type": "text", "text": it.get("text") or ""}) if t == "item.completed" else []
            if kind == "reasoning":
                return self._block({"type": "thinking", "thinking": it.get("text") or ""}) if t == "item.completed" else []
            if kind == "error":
                self.errors.append(str(it.get("message")))
                return []
            out = []
            if raw not in self.seen:
                if kind == "mcp_tool_call":
                    out += self._use(raw, f"mcp__{it.get('server')}__{it.get('tool')}", it.get("arguments"))
                else:
                    out += self._use(raw, kind, {k: v for k, v in it.items()
                                                 if k not in ("id", "type", "status", "aggregated_output", "exit_code")})
            if t == "item.completed":
                if kind == "mcp_tool_call":
                    r = it.get("result") or {}
                    text = (it.get("error") or {}).get("message") or "\n".join(
                        c.get("text", "") for c in r.get("content") or [] if isinstance(c, dict))
                else:
                    text = it.get("aggregated_output") or json.dumps(
                        {k: v for k, v in it.items() if k in ("status", "exit_code", "changes")}, ensure_ascii=False)
                out += self._answer(raw, text)
            return out
        if t == "turn.completed":
            u = d.get("usage") or {}
            return self._end(False, {"input": u.get("input_tokens"), "output": u.get("output_tokens"),
                                     "cached": u.get("cached_input_tokens"), "reasoning": u.get("reasoning_output_tokens")})
        if t == "turn.failed":
            error = d.get("error") or {}
            if not isinstance(error, dict):
                return self.failed(str(error))
            details = [error.get(k) for k in ("code", "status", "message")]
            return self.failed(" ".join(str(x) for x in details if x))
        if t == "error":
            self.errors.append(str(d.get("message") or d.get("code") or d.get("status") or ""))
        return []


class GeminiHarness(_Segments):
    """Google's Gemini command line (--output-format stream-json; the events as 0.73.0 writes them, read from its
    code on 2026-12-13). Our prompt is GEMINI.md in the working folder, which the CLI adds to its system prompt;
    google_web_search and web_fetch are switched off (both run at Google). The stream has the model's text and
    calls, not its thinking. Login: a Gemini API key."""
    name = "gemini"
    image, auth_env, allow_hosts = "tbb-gemini", "GEMINI_API_KEY", ("generativelanguage.googleapis.com",)
    default_version = "0.73.0"
    own_prefix = f"mcp_{SERVER}_"       # how the CLI names an MCP tool

    def args(self, mcp_url, key, prompt_extra, session=None):
        a = ["gemini", "-m", self.model, "--output-format", "stream-json", "--approval-mode", "yolo", "--skip-trust"]
        return a + (["--resume", session] if session else [])      # the prompt comes on stdin

    def files(self, mcp_url, key, prompt_extra):
        settings = {"mcpServers": {SERVER: {"httpUrl": mcp_url, "headers": {"Authorization": f"Bearer {key}"},
                                            "trust": True, "timeout": 1800000}},
                    "tools": {"exclude": ["google_web_search", "web_fetch"]},
                    "privacy": {"usageStatisticsEnabled": False},
                    "general": {"enableAutoUpdate": False, "enableAutoUpdateNotification": False},
                    "security": {"auth": {"selectedType": "gemini-api-key"}}}
        return {f"{HOME}/.gemini/settings.json": json.dumps(settings, indent=1), "/work/GEMINI.md": prompt_extra.strip() + "\n"}

    smoke_cmd = ["gemini", "mcp", "list"]

    def login_hint(self):
        return "For the Gemini CLI: a Gemini API key (Google AI Studio), as GEMINI_API_KEY=... in src/.env"

    def parse(self, d):
        t = d.get("type")
        if t == "init":
            self.session = d.get("session_id")
            return [("init", {"session_id": self.session, "model": d.get("model")})]
        if t == "message" and d.get("role") == "assistant":
            out = self._begin()
            self.text += d.get("content") or ""
            return out
        if t == "tool_use":
            name = d.get("tool_name") or ""
            if name.startswith(self.own_prefix):
                name = self.prefix + name[len(self.own_prefix):]
            return self._use(d.get("tool_id"), name, d.get("parameters"))
        if t == "tool_result":
            return self._answer(d.get("tool_id"), d.get("output") or (d.get("error") or {}).get("message"))
        if t == "error":
            self.errors.append(str(d.get("message")))
        if t == "result":
            st = d.get("stats") or {}
            usage = {"input": st.get("input_tokens"), "output": st.get("output_tokens"), "cached": st.get("cached"),
                     "reasoning": None} if st else None
            return self._end(d.get("status") != "success", usage, (d.get("error") or {}).get("message"),
                             duration_ms=st.get("duration_ms"), models=sorted(st.get("models") or {}))
        return []


class HermesHarness(Harness):
    """Nous Research's Hermes Agent, for GLM, Kimi and Qwen at their makers' own APIs (user, 2026-12-27; 0.19.0).
    One harness for several makers, so each model of models.json says how Hermes reaches it: hermes_provider (Hermes's
    name for the maker), base_url, auth_env (the maker's key) and allow_hosts. Hermes's command line has no event
    stream, so containers/hermes/tbb_hermes.py runs it and writes one line per message, before the message's calls run
    and with an id for each call. So the messages, tokens and calls are exact, as for Claude Code.
    Our prompt is added to Hermes's system prompt. Of its tools it keeps the shell, files, code, the to-do list and
    subagents. Off: the web, browser, media and messaging tools (they reach the internet or other models) and memory,
    skills and the search of earlier sessions (what it learns must not pass between tasks). Every episode is a new
    container, so a new Hermes; within a task its session goes on, and it sums up a long one by itself."""
    name = "hermes"
    image, default_version = "tbb-hermes", "0.19.0"
    container_only = True
    toolsets = ("terminal", "file", "code_execution", "todo", "delegation")
    home = f"{HOME}/.hermes"

    def __init__(self, cfg, local=False):
        self.cfg, self.model, self.effort, self.local = cfg, cfg["model"], cfg.get("effort"), local
        self.image = cfg.get("image", self.image)
        self.auth_env, self.allow_hosts = cfg.get("auth_env"), cfg.get("allow_hosts", [])

    def served_tools(self, tools):
        """The benchmark's tools, with every object of free fields (the rows of plan_trip) marked as taking any field.
        Hermes adds an empty list of fields to such an object, and Kimi then writes no field at all: in the first real
        run (2026-12-27) every plan_trip call came without its constraints. The meaning of the schema is unchanged."""
        def mark(node):
            if isinstance(node, list):
                return [mark(x) for x in node]
            if not isinstance(node, dict):
                return node
            node = {k: mark(v) for k, v in node.items()}
            if node.get("type") == "object" and "properties" not in node:
                node.setdefault("additionalProperties", True)
            return node
        return [{**t, "function": {**t["function"], "parameters": mark(t["function"].get("parameters") or {})}} for t in tools]

    def args(self, mcp_url, key, prompt_extra, session=None):
        return ["python", "/opt/tbb_hermes.py", f"{self.home}/tbb.json"] + (["--resume"] if session else [])

    def files(self, mcp_url, key, prompt_extra):
        c = self.cfg
        model = {"default": self.model, "provider": c.get("hermes_provider"), "base_url": c.get("base_url"),
                 **({"context_length": c["context_length"]} if c.get("context_length") else {})}
        config = {"model": model,
                  "mcp_servers": {SERVER: {"url": mcp_url, "headers": {"Authorization": f"Bearer {key}"}, "timeout": 1800,
                                           "supports_parallel_tool_calls": True, "sampling": {"enabled": False}}},
                  "tools": {"tool_search": {"enabled": "off"}},     # the benchmark's tools are shown to the model in full
                  "memory": {"memory_enabled": False, "user_profile_enabled": False, "nudge_interval": 0},
                  "skills": {"creation_nudge_interval": 0}, "curator": {"enabled": False},
                  "auxiliary": {"title_generation": {"enabled": False}},
                  "model_catalog": {"enabled": False}, "security": {"tirith_enabled": False}}
        settings = {"model": self.model, "provider": c.get("hermes_provider"), "base_url": c.get("base_url"),
                    "key_env": self.auth_env, "effort": self.effort, "max_tokens": c.get("max_tokens"),
                    "toolsets": list(self.toolsets), "server": SERVER, "prompt_file": f"{self.home}/tbb_prompt.md",
                    "history_file": f"{self.home}/tbb_history.json", "over_text": ENV_TEXT["episode_over"],
                    "limit_waits": c.get("limit_waits")}
        return {f"{self.home}/config.yaml": json.dumps(config, indent=1),       # JSON is YAML
                f"{self.home}/tbb.json": json.dumps(settings, indent=1),
                f"{self.home}/tbb_prompt.md": prompt_extra.strip() + "\n"}

    def container_env(self):
        return [self.auth_env] if self.auth_env else []

    smoke_cmd = ["hermes", "mcp", "test", SERVER]

    def login_hint(self):
        return f"For {self.model} in Hermes: the maker's API key, as {self.auth_env}=... in src/.env"

    @staticmethod
    def call_id(meta):
        return meta.get("tbb/callId")

    def parse(self, d):
        t = d.get("type")
        if t == "init":
            return [("init", {**d, "claude_code_version": d.get("version")})]
        if t == "message":
            mid, parent, usage = d["id"], d.get("parent"), d.get("usage")
            out = [("start", mid, parent, usage, d.get("seconds") or 0)]
            if d.get("reasoning"):
                out.append(("block", mid, parent, {"type": "thinking", "thinking": d["reasoning"]}, usage))
            if d.get("text"):
                out.append(("block", mid, parent, {"type": "text", "text": d["text"]}, usage))
            out += [("block", mid, parent, {"type": "tool_use", **c}, usage) for c in d.get("calls") or []]
            return out + [("stop", mid, parent)]
        if t == "tool_result":
            return [("tool_result", d.get("id"), d.get("text") or "", None)]
        if t == "waiting":
            return [("waiting", d.get("seconds") or 0, d.get("error"))]
        if t == "side_call":
            return [("side_call", d.get("task"), d.get("model"), d.get("usage"))]
        if t == "result":
            return [("result", {**d, "subtype": "error" if d.get("is_error") else "success"})]
        return []


def _cloud_tls():
    if not os.environ.get("CODEX_PROXY_CERT"):
        return []
    return ["-e", "SSL_CERT_FILE=/tmp/cloud-ca.pem", "-e", "CODEX_CA_CERTIFICATE=/tmp/cloud-ca.pem"]


class ChatGPTCodex(CodexHarness):
    """A fresh Codex home per episode. Only the dedicated login persists."""
    name = "codex-chatgpt"
    auth_env = None
    allow_hosts = ("chatgpt.com", "auth.openai.com")
    volume = "tbb-codex-chatgpt-login"

    def container_env(self):
        return [MCP_KEY_ENV]

    def files(self, mcp_url, key, prompt_extra):
        files = super().files(mcp_url, key, prompt_extra)
        path = f"{HOME}/.codex/config.toml"
        files[path] = 'forced_login_method = "chatgpt"\ncli_auth_credentials_store = "file"\n' + files[path]
        return files

    @classmethod
    def login(cls, action):
        # This helper has no repo mounts, no tasks and no forwarded host credentials.
        args = {"login": ["login", "--device-auth"], "status": ["login", "status"],
                "logout": ["logout"]}[action]
        tls = _cloud_tls()
        if tls:
            tls += ["--mount", "type=bind,src=/etc/ssl/certs/ca-certificates.crt,dst=/tmp/cloud-ca.pem,readonly"]
        return subprocess.call([_docker_exe(), "run", "--rm", "-i", *tls,
                                "--mount", f"type=volume,src={cls.volume},dst=/work",
                                "-e", "CODEX_HOME=/work", cls.image, "codex",
                                "-c", 'forced_login_method="chatgpt"',
                                "-c", 'cli_auth_credentials_store="file"', *args])

    def prepare_login(self, box):
        # Refreshes and session files stay in the disposable container.
        copied = _docker("exec", box, "cp", "/login/auth.json", f"{HOME}/.codex/auth.json", check=False)
        if not copied.returncode:
            status = _docker("exec", box, "codex", "login", "status", check=False)
            if not status.returncode and "logged in using chatgpt" in (status.stdout + status.stderr).lower():
                return
        raise SystemExit("ChatGPT login required. Run python src/harness_agent.py login codex-chatgpt")


HARNESSES = {"hermes": HermesHarness, "codex-chatgpt": ChatGPTCodex, "claude-code": ClaudeCodeHarness, "codex": CodexHarness, "gemini": GeminiHarness}


# ---------------------------------------------------------------------------------------------------- container
def _docker_exe():
    """docker on PATH, or where Docker Desktop puts it on Windows (a shell opened before the install lacks it)."""
    desktop = r"C:\Program Files\Docker\Docker\resources\bin\docker.exe"
    return shutil.which("docker") or (desktop if os.path.exists(desktop) else "docker")


def _docker(*args, check=True, **kw):
    try:
        p = subprocess.run([_docker_exe(), *args], capture_output=True, text=True, encoding="utf-8", **kw)
    except FileNotFoundError:
        raise SystemExit("docker not found: install Docker Desktop (it needs WSL 2), or use --no-container for a check")
    if check and p.returncode:
        raise RuntimeError(f"docker {' '.join(args[:2])}: {p.stderr.strip()[:500]}")
    return p


def host_proxy():
    """(host, port) of the proxy this computer must use for https, or None. Read from HTTPS_PROXY."""
    url = urllib.parse.urlsplit(os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or "")
    return (url.hostname, url.port or 80) if url.hostname else None


def host_ca():
    """The certificates that proxy needs (SSL_CERT_FILE), or None: only on a computer with a proxy."""
    path = os.environ.get("SSL_CERT_FILE")
    return path if host_proxy() and path and os.path.exists(path) else None


class _Relay:
    """Passes connections from the gate on to a proxy that listens only on this computer's own address (127.0.0.1),
    which no container can reach. It listens on Docker's bridge, not on the network."""

    def __init__(self, target):
        bridge = _docker("network", "inspect", "bridge", "-f", "{{(index .IPAM.Config 0).Gateway}}").stdout.strip()

        class Handler(socketserver.BaseRequestHandler):
            def handle(self):
                try:
                    out = socket.create_connection(target, timeout=30)
                except OSError:
                    return
                out.settimeout(None)

                def pump(a, b):
                    try:
                        while data := a.recv(65536):
                            b.sendall(data)
                    except OSError:
                        pass
                    try:
                        b.shutdown(socket.SHUT_WR)
                    except OSError:
                        pass
                back = threading.Thread(target=pump, args=(out, self.request), daemon=True)
                back.start()
                pump(self.request, out)
                back.join()
                out.close()

        class Server(socketserver.ThreadingTCPServer):
            daemon_threads = allow_reuse_address = True
        self.server = Server((bridge, 0), Handler)
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def stop(self):
        self.server.shutdown()
        self.server.server_close()


def _tool_host(harness):
    if not isinstance(harness, CodexHarness):
        return "0.0.0.0"
    if sys.platform == "linux" and "name=rootless" in _docker("info", "--format", "{{json .SecurityOptions}}").stdout:
        return "unix"
    return "0.0.0.0"


class DockerSandbox:
    """The agent's container on an internal network, and the gate container that is its only way out."""

    def __init__(self, harness, mcp_port):
        tag = secrets.token_hex(4)
        self.harness, self.mcp_port = harness, mcp_port
        self.net, self.gate, self.box = f"tbb_net_{tag}", f"tbb_gate_{tag}", f"tbb_agent_{tag}"
        self.mcp_url = f"http://{self.gate}:{GATE_MCP_PORT}/mcp"
        self.started, self.relay = [], None

    def start(self):
        missing = [v for v in self.harness.container_env() if not os.environ.get(v)]
        if missing:
            raise SystemExit(f"{', '.join(missing)} not set (environment or src/.env): the harness cannot log in "
                             f"inside the container. {self.harness.login_hint()}")
        _docker("network", "create", "--internal", self.net)
        self.started.append(("network", self.net))
        upstream, ca = host_proxy(), host_ca()
        if isinstance(self.harness, ChatGPTCodex) and _cloud_tls():
            # Docker supplies its own reachable Cloud proxy address to the gate.
            upstream, ca = None, None
        elif upstream and upstream[0] in ("127.0.0.1", "localhost", "::1"):
            self.relay = _Relay(upstream)
            upstream = ("host.docker.internal", self.relay.port)
        bridge = (["--mount", f"type=bind,src={self.mcp_port},dst=/mcp.sock,readonly"]
                  if isinstance(self.mcp_port, str) else
                  ["--add-host", "host.docker.internal:host-gateway", "-e", f"MCP_PORT={self.mcp_port}"])
        _docker("run", "-d", "--rm", "--name", self.gate, *bridge,
                *(["-e", f"UPSTREAM={upstream[0]}:{upstream[1]}"] if upstream else []),
                "-e", "ALLOW=" + ",".join(self.harness.allow_hosts), GATE_IMAGE)
        self.started.append(("container", self.gate))
        _docker("network", "connect", self.net, self.gate)
        proxy = f"http://{self.gate}:{GATE_PROXY_PORT}"
        mounts = []
        if isinstance(self.harness, ChatGPTCodex):
            mounts = [*_cloud_tls(), "--mount", f"type=volume,src={self.harness.volume},dst=/login,readonly"]
        _docker("run", "-d", "--rm", "--name", self.box, "--network", self.net, *mounts,
                "--memory", "4g", "--cpus", "2", "--pids-limit", "512",
                "-e", f"HTTPS_PROXY={proxy}", "-e", f"HTTP_PROXY={proxy}", "-e", f"https_proxy={proxy}",
                "-e", f"http_proxy={proxy}", "-e", f"NO_PROXY={self.gate}", "-e", f"no_proxy={self.gate}",
                *([x for v in ("SSL_CERT_FILE", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE", "NODE_EXTRA_CA_CERTS")
                   for x in ("-e", f"{v}={HOME}/.proxy-ca.crt")] if ca else []),
                self.harness.image)
        self.started.append(("container", self.box))
        if ca:
            with open(ca, encoding="utf-8") as f:
                self.write(f"{HOME}/.proxy-ca.crt", f.read())
        if isinstance(self.harness, ChatGPTCodex) and _cloud_tls():
            with open("/etc/ssl/certs/ca-certificates.crt") as certs:
                self.write("/tmp/cloud-ca.pem", certs.read())
        return self

    def write(self, path, text):
        """A file in the agent's container (the harness's settings: its home and /work are empty in the image)."""
        _docker("exec", "-i", self.box, "sh", "-c", 'mkdir -p "$(dirname "$1")" && cat > "$1"', "sh", path, input=text)

    def exec_args(self, args):
        env = [x for v in self.harness.container_env() for x in ("-e", v)]   # values from this process, not the command line
        return [_docker_exe(), "exec", "-i", "-w", "/work", *env, self.box, *args]

    def stop(self):
        for kind, name in reversed(self.started):
            _docker(*(["rm", "-f", name] if kind == "container" else ["network", "rm", name]), check=False)
        self.started = []
        if self.relay:
            self.relay.stop()
            self.relay = None


def _build(image, folder, *more):
    """docker build of a folder of containers/. On a computer behind a proxy, the build uses it and its certificates
    (extra-ca.crt, empty elsewhere), through a copy of the folder, so nothing is written in the repository."""
    with tempfile.TemporaryDirectory() as tmp:
        ctx = os.path.join(tmp, folder)
        shutil.copytree(os.path.join(CONTAINERS, folder), ctx)
        ca, proxy = host_ca(), os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
        with open(os.path.join(ctx, "extra-ca.crt"), "wb") as f:
            if ca:
                with open(ca, "rb") as src:
                    f.write(src.read())
        if host_proxy():
            more += ("--network", "host", "--build-arg", f"HTTPS_PROXY={proxy}", "--build-arg", f"https_proxy={proxy}")
        _docker("build", "-t", image, *more, ctx, check=True)


def build_images(harness="claude-code", version=None):
    """docker build the gate and the harness's image. The Claude Code version defaults to the one installed here;
    Codex and the Gemini CLI to the versions their streams were read for (default_version)."""
    _build(GATE_IMAGE, "gate")
    h = HARNESSES[harness]({"model": "-"}, local=True)
    if version is None and harness == "claude-code":
        out = h.version() or ""
        version = out.split()[0] if out and out[0].isdigit() else "latest"
    version = version or h.default_version
    if harness != "codex":
        _build(h.image, harness, "--build-arg", f"{h.build_arg}={version}")
    else:
        ca = "/etc/ssl/certs/ca-certificates.crt"
        build_tls = ["--secret", f"id=ca,src={ca}"] if os.path.isfile(ca) else []
        _docker("build", *build_tls, "-t", h.image, "--build-arg", f"{h.build_arg}={version}",
                os.path.join(CONTAINERS, harness), check=True)
    print(f"built {GATE_IMAGE} and {h.image} ({harness} {version})")


# ---------------------------------------------------------------------------------------------------- the episode
def _canon(args):
    return json.dumps(args or {}, sort_keys=True, ensure_ascii=False)


class HarnessRun:
    def __init__(self, task, cfg, kb, log, price, joint_planner, local, thinking=None):
        self.task, self.cfg, self.log, self.price, self.local = task, cfg, log, price, local
        self.harness = HARNESSES[cfg["harness"]](cfg, local)
        self.env = BookingEnv(task, kb, joint_planner=joint_planner)
        self.travellers = Travellers(task)
        self.system_prompt = system_prompt_for(task)
        self.opening = opening_message(task)
        self.tools = tools_for(task, joint_planner)
        self.thinking = thinking            # tests: seconds -> seconds counted (None: the real seconds)
        self.cond = threading.Condition()
        self.msgs = {}                      # api message id -> {"parent", "blocks", "usage", "streamed", "done", ...}
        self.call_msg = {}                  # tool-use id -> its message id
        self.own_calls = {}                 # tool-use id of a harness tool -> (name, input, step)
        self.planned = {}                   # tool-use id -> (call key, result text): results waiting to be fetched
        self.steps, self.main_messages = 0, 0
        self.reason, self.error, self.stopping = None, None, False
        self.reminder = None
        self.mark = time.perf_counter()
        self.runs = []                      # one record per CLI run (session, cost, turns)
        self.unpriced_in_run = 0
        self.untokened_in_run = 0           # messages whose tokens come only with the run's total (usage_at_end)
        self.served = set()                 # tool-use ids whose call the tool server has answered (calls without ids)
        self.checkpoint = None
        self.proc = None
        self.live_budget = False
        self.max_steps = self.max_cost = None

    # ----------------------------------------------------------- MCP side (server threads)
    def _find(self, name, args=None):
        """(message id, tool-use id) of the first call of this tool the stream showed and the server has not
        answered; with args, only one with these arguments."""
        for mid, m in self.msgs.items():
            for b in m["blocks"]:
                if (b.get("type") == "tool_use" and b["id"] not in self.served
                        and self.harness.bench_name(b.get("name")) == name
                        and (args is None or _canon(b.get("input")) == _canon(args))):
                    return mid, b["id"]
        return None

    def _on_call_by_stream(self, name, args):
        """A call that comes without its id (Codex, Gemini): find it in the stream by tool and arguments. Its
        message runs once the other calls of the message have had the time to show up (SIBLING_WAIT)."""
        key = (name, _canon(args))
        since = time.monotonic()
        with self.cond:
            while True:
                hit = next((k for k, (ck, _) in self.planned.items() if ck == key and k not in self.served), None)
                if hit:
                    self.served.add(hit)
                    return self.planned.pop(hit)[1], False
                if self.stopping:
                    return ENV_TEXT["episode_over"], True
                waited = time.monotonic() - since
                found = self._find(name, args)
                if found and not self.msgs[found[0]]["done"]:
                    if waited >= SIBLING_WAIT:
                        self._process(found[0])
                    else:
                        self.cond.wait(0.05)
                    continue
                if not found and waited < STREAM_WAIT:
                    self.cond.wait(0.05)
                    continue
                # its message has run already (it showed up late), or the stream shows it differently or not at all
                loose = found or self._find(name)
                if loose:
                    self.served.add(loose[1])
                    if loose[1] in self.planned:        # run with the arguments the stream showed
                        return self.planned.pop(loose[1])[1], False
                return self._run_alone(name, args, None), False

    def on_call(self, name, args, meta):
        if not self.harness.call_ids:
            return self._on_call_by_stream(name, args)
        tuid = self.harness.call_id(meta)
        key = (name, _canon(args))
        waited_since = time.monotonic()
        with self.cond:
            while True:
                if tuid in self.planned:
                    return self.planned.pop(tuid)[1], False
                if tuid is None:            # no id: the first waiting result of the same call
                    hit = next((k for k, (ck, _) in self.planned.items() if ck == key), None)
                    if hit:
                        return self.planned.pop(hit)[1], False
                if self.stopping:
                    return ENV_TEXT["episode_over"], True
                mid = self.call_msg.get(tuid)
                m = self.msgs.get(mid)
                if m and m["done"]:         # the call's block came after its message was run
                    return self._run_alone(name, args, tuid), False
                if m and not m["streamed"]:     # a subagent's message: no message_stop comes for it
                    self._process(mid)
                    continue
                if time.monotonic() - waited_since > WAIT_FOR_MESSAGE:
                    if m:
                        self._process(mid)
                        continue
                    return self._run_alone(name, args, tuid), False
                self.cond.wait(0.5)

    def _run_alone(self, name, args, tuid):
        """A call the stream did not show in a message that ended: run it as a message of its own."""
        call = {"id": tuid or f"call_{secrets.token_hex(3)}", "name": name, "arguments": args}
        self._step(blocks=[], usage=None, parent=None, mid=None, bench=[call], own=[], unmatched=True)
        return self.planned.pop(call["id"])[1]

    # ----------------------------------------------------------- stream side (reader thread)
    def _on_event(self, ev):
        kind = ev[0]
        if kind == "start":
            _, mid, parent, usage, *took = ev      # took: the seconds of a message that is shown only when complete
            m = self._msg(mid, parent)
            m.update(streamed=True, usage=usage or m["usage"], t0=time.perf_counter() - sum(took))
        elif kind == "side_call":       # a model call the harness made for itself (Hermes: summing up a long session)
            _, task, model, usage = ev
            rec = self._meter(usage, 0.0, None)
            self.log.event("harness_side_call", task=task, model=model, meter=rec)
        elif kind == "waiting":         # at the maker's usage limit: not the agent's time (user, 2026-12-22, for Claude)
            self.mark += ev[1]
            self.log.event("harness_waiting", seconds=ev[1], error=ev[2])
            print(f"[{time.strftime('%H:%M')}] usage limit: waited {ev[1]:.0f} s, trying again ({str(ev[2])[:160]})", flush=True)
        elif kind == "delta":
            _, mid, parent, usage, stop_reason = ev
            m = self._msg(mid, parent)
            m["usage"], m["stop_reason"] = usage or m["usage"], stop_reason
        elif kind == "block":
            _, mid, parent, block, usage = ev
            m = self._msg(mid, parent)
            m["blocks"].append(block)
            m["usage"] = m["usage"] or usage
            if block.get("type") == "tool_use":
                self.call_msg[block["id"]] = mid
        elif kind == "stop":
            self._process(ev[1])
        elif kind == "tool_result":
            _, tuid, content, parent = ev
            if tuid in self.own_calls:
                name, inp, step = self.own_calls.pop(tuid)
                text = content if isinstance(content, str) else "\n".join(
                    c.get("text", "") for c in content or [] if isinstance(c, dict))
                self.log.event("harness_call", call_id=tuid, name=name, arguments=inp, called_in_step=step,
                               result=text[:HARNESS_RESULT_CHARS], result_chars=len(text), parent_tool_use_id=parent)
        self.cond.notify_all()

    def _msg(self, mid, parent):
        if mid not in self.msgs:
            self.msgs[mid] = {"parent": parent, "blocks": [], "usage": None, "streamed": False, "done": False,
                              "stop_reason": None, "t0": time.perf_counter()}
        return self.msgs[mid]

    def _process(self, mid):
        m = self.msgs.get(mid)
        if not m or m["done"]:
            return
        m["done"] = True
        if self.stopping:           # after the end: not a step; its calls get episode_over (on_call)
            return
        uses = [b for b in m["blocks"] if b.get("type") in ("tool_use", "server_tool_use")]
        name_of = self.harness.bench_name
        bench = [{"id": b["id"], "name": name_of(b.get("name")), "arguments": b.get("input") or {}}
                 for b in uses if name_of(b.get("name")) and b["id"] not in self.served]   # served: it ran on its own
        own = [{"id": b["id"], "name": b.get("name"), "arguments": b.get("input")}
               for b in uses if not name_of(b.get("name"))]
        self._step(m["blocks"], m["usage"], m["parent"], mid, bench, own, latency=time.perf_counter() - m["t0"],
                   all_calls=len(uses))

    def _meter(self, usage, latency, parent):
        u = usage or {}
        cached, created = u.get("cache_read_input_tokens") or 0, u.get("cache_creation_input_tokens") or 0
        tokens = {"input": (u.get("input_tokens") or 0) + cached + created if usage else None,
                  "output": u.get("output_tokens") if usage else None,
                  "reasoning": (u.get("output_tokens_details") or {}).get("thinking_tokens"),
                  "cached": cached if usage else None, "api_cost": None}
        cost, source = call_cost(tokens, self.price)
        if cost is None and usage:
            self.unpriced_in_run += 1       # settled with the CLI's own total when the run ends
        rec = {"model": self.cfg["model"], "served_models": None, "latency": round(latency, 3), "reply_seconds": 0,
               "input": tokens["input"], "output": tokens["output"], "reasoning": tokens["reasoning"],
               "cached": tokens["cached"], "cost": cost, "cost_source": source if usage else "none",
               "retries": 0, "retry_errors": [], "context_messages": self.main_messages, "context_chars": 0,
               "harness": self.harness.name, "subagent": parent is not None}
        self.log.meter.add("agent", rec)
        if not usage and self.harness.usage_at_end:     # its tokens and cost come with the run's total (_settle)
            self.untokened_in_run += 1
            self.unpriced_in_run += 1
        elif not usage:                     # a call run on its own has no model message of its own
            self.log.meter.totals["agent"]["calls"] -= 1
            self.log.meter.totals["agent"]["untokened_calls"] -= 1
            self.log.meter.totals["agent"]["unpriced_calls"] -= 1
        return rec

    def _step(self, blocks, usage, parent, mid, bench, own, latency=0.0, all_calls=None, unmatched=False):
        """One assistant message (or a call run on its own): log it, run its benchmark calls, check the stops."""
        env, log = self.env, self.log
        if self.checkpoint:
            self.checkpoint.begin(blocks)
        self.steps += 1
        log.step = self.travellers.step = self.steps
        if parent is None:
            self.main_messages += 1
        text = "\n".join(b.get("text", "") for b in blocks if b.get("type") == "text").strip() or None
        reasoning = "\n".join(b.get("thinking", "") for b in blocks if b.get("type") == "thinking").strip() or None
        meter = self._meter(usage, latency, parent)
        fields = dict(content=text, reasoning=reasoning, meter=meter,
                      tool_calls=[{"id": c["id"], "name": c["name"], "arguments": c["arguments"]} for c in bench],
                      harness_calls=own, api_message_id=mid, parent_tool_use_id=parent,
                      **({"unmatched": True} if unmatched else {}))
        for c in own:
            self.own_calls[c["id"]] = (c["name"], c["arguments"], self.steps)
        text_only = parent is None and not bench and not own
        if bench or text_only:
            seconds = time.perf_counter() - self.mark
            thinking = env.think(self.thinking(seconds) if self.thinking else seconds)
            meter["reply_seconds"] = thinking["seconds"]
            log.event("agent_turn", **fields, clock=thinking)
            if bench:
                alone = (all_calls if all_calls is not None else len(bench)) == 1
                for batch in clock.batches(bench):
                    for cid, result in _do_batch(batch, env, self.travellers, log, alone):
                        call = next(c for c in batch if c["id"] == cid)
                        self.planned[cid] = ((call["name"], _canon(call["arguments"])), result)
            else:
                self.reminder = env.respond(AGENT_VIEW["text_outside_tools"])
                log.event("reminder", text=self.reminder)
            self.mark = time.perf_counter()
        else:   # the harness's own calls: their time counts in the next message's thinking (decision 3)
            log.event("agent_turn", **fields)
        log.event("step_end", **_state(env, log))
        if env.finished:
            self._stop("finish")
        elif self.max_steps is not None and self.steps >= self.max_steps:
            self._stop("max_steps")
        elif self.max_cost is not None and log.meter.cost() >= self.max_cost:
            self._stop("max_cost")
        self.cond.notify_all()

    def _stop(self, reason, error=None):
        if not self.stopping:
            self.stopping, self.reason, self.error = True, reason, error

    # ----------------------------------------------------------- the CLI runs
    def _one_run(self, prompt, session, mcp_url, key, sandbox, stream_file):
        self.harness.new_run()
        args = self.harness.args(mcp_url, key, self.system_prompt + CLI_DATE_NOTE, session)
        work = None
        if sandbox:
            if self.live_budget:
                with open(os.path.join(HERE, "codex_usage.py"), encoding="utf-8") as relay:
                    args = ["python3", "-I", "-c", relay.read(), *args]
            args, cwd, env = sandbox.exec_args(args), None, None
        else:
            work = tempfile.mkdtemp(prefix="tbb_harness_")
            cwd, env = work, self.harness.local_env()
        result, killer = None, None
        try:
            self.proc = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                         cwd=cwd, env=env, text=True, encoding="utf-8", errors="replace")
            err_lines = []
            reader = threading.Thread(target=err_lines.extend, args=(self.proc.stderr,), daemon=True)
            reader.start()
            self.proc.stdin.write(prompt)
            self.proc.stdin.close()
            for line in self.proc.stdout:
                if stream_file:
                    stream_file.write(line)
                    stream_file.flush()
                try:
                    d = json.loads(line)
                except json.JSONDecodeError:
                    continue
                with self.cond:
                    if self.live_budget and d.get("type") == "tbb.usage":
                        self._usage(d["totals"])
                        if self.stopping:
                            break
                        continue
                    for ev in self.harness.parse(d):
                        if ev[0] == "result":
                            result = ev[1]
                        elif ev[0] == "init":
                            if self.checkpoint and session and ev[1].get("session_id") != session:
                                raise cp.Review("Codex resumed a different thread")
                            self.log.event("harness_init", session_id=ev[1].get("session_id"), tools=ev[1].get("tools"),
                                           mcp_servers=ev[1].get("mcp_servers"), model=ev[1].get("model"),
                                           cli_version=ev[1].get("claude_code_version"))
                        else:
                            self._on_event(ev)
                            if self.checkpoint and ev[0] == "tool_result":
                                self.checkpoint.pending.discard(ev[1])
                                if not self.checkpoint.pending and self.steps > self.checkpoint.saved_step:
                                    self.checkpoint.save_live()
                    stopping = self.stopping
                if stopping and killer is None:     # let the CLI end its run, to get its cost, but not for long
                    killer = threading.Timer(STOP_GRACE, lambda: self.proc.poll() is None and self.proc.kill())
                    killer.daemon = True
                    killer.start()
        finally:
            if killer:
                killer.cancel()
            if self.proc and self.proc.poll() is None:
                self.proc.terminate()
                try:
                    self.proc.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    self.proc.kill()
            if work:
                shutil.rmtree(work, ignore_errors=True)
        if result is None and not self.stopping:
            if isinstance(self.harness, CodexHarness):
                reader.join(timeout=1)
                message = "; ".join(self.harness.errors[-3:]) or "".join(err_lines)[-1500:]
                if CODEX_LIMIT.search(message):
                    return self.harness.failed(message)[-1][1]
            raise RuntimeError(f"{self.harness.name} ended with no result (exit {self.proc.returncode}): "
                               + "".join(err_lines)[-1500:])
        return result

    def _usage(self, totals):
        # Codex session counters already include previous invocations on resume.
        t = self.log.meter.totals["agent"]
        for k in ("input", "output", "cached", "reasoning"):
            if type(totals[k]) is not int or totals[k] < t[k]:
                raise RuntimeError("Invalid cumulative Codex usage")
        if totals["cached"] > totals["input"]:
            raise RuntimeError("Invalid Codex cache count")
        cost, _ = call_cost(dict(totals, api_cost=None), self.price)
        if cost < t["cost"]:
            raise RuntimeError("Codex usage decreased")
        t.update(totals, cost=cost)
        self.log.event("codex_usage", tokens=totals, estimated_usd=cost)
        if self.log.meter.cost() >= self.max_cost:
            self._stop("max_cost")
            self.cond.notify_all()

    def _settle(self, result):
        """The end of a CLI run: its own cost, and the messages it left unpriced."""
        if self.live_budget:
            t = self.log.meter.totals["agent"]
            if not t["input"] and result and not result.get("is_error") and not self.stopping:
                raise RuntimeError("Missing Codex session usage")
            rec = dict(session_id=self.harness.session, is_error=(result or {}).get("is_error"),
                       cumulative_cost_usd=t["cost"], subtype=(result or {}).get("subtype"))
            self.runs.append(rec)
            self.log.event("harness_run_end", **rec)
            self.unpriced_in_run = self.untokened_in_run = 0
            return
        usd = result.get("total_cost_usd") if result else None
        total = (result or {}).get("usage_total")
        t = self.log.meter.totals["agent"]
        if total and total.get("input") is not None:       # a harness that gives its tokens once, for the whole run
            for k in ("input", "output", "reasoning", "cached"):
                t[k] += total.get(k) or 0
            t["untokened_calls"] -= self.untokened_in_run
            if usd is None:
                usd, _ = call_cost({**total, "api_cost": None}, self.price)
        self.untokened_in_run = 0
        rec = {"session_id": (result or {}).get("session_id"), "cost_usd": usd, "num_turns": (result or {}).get("num_turns"),
               "subtype": (result or {}).get("subtype"), "is_error": (result or {}).get("is_error"),
               "duration_ms": (result or {}).get("duration_ms"), "unpriced_messages": self.unpriced_in_run,
               **({"tokens": total} if total else {})}
        if usd is not None and self.unpriced_in_run:
            t["cost"] += usd
            t["unpriced_calls"] -= self.unpriced_in_run
            rec["cost_added"] = True
        self.unpriced_in_run = 0
        self.runs.append(rec)
        self.log.event("harness_run_end", **rec)

    def _wait_codex(self, error, session, waited, spent=0):
        """Called outside the condition. The same sandbox and MCP server stay alive."""
        seconds = self.cfg.get("limit_wait_seconds", CODEX_LIMIT_WAIT)
        prompt = "Continue." if session else self.opening
        hint = ""
        if "insufficient_quota" in error.lower() and self.harness.auth_env:
            hint = " API balance or budget exhausted. Top up or increase the budget to continue."
        self.log.event("harness_waiting", seconds=seconds, error=error, session_id=session,
                       total_wait_seconds=waited, resume_prompt=prompt if session else None)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Codex usage limit. "
              f"Retrying in {seconds}s. Total waited {waited}s.{hint}", flush=True)
        if self.checkpoint:
            self.checkpoint.waited = waited + seconds
            self.checkpoint.not_before = time.time() + seconds
            self.checkpoint.save_live(prompt, spent)
        time.sleep(seconds)
        return prompt, waited + seconds

    def run(self, max_steps, max_cost):
        self.max_steps, self.max_cost = max_steps, max_cost
        if max_steps is None:
            if not (isinstance(self.harness, ChatGPTCodex) and self.price and max_cost and 0 < max_cost < float("inf")):
                raise ValueError("Unlimited steps require a metered subscription budget")
            self.live_budget = True
        log, env = self.log, self.env
        key = secrets.token_urlsafe(24)
        server = ToolServer(self.harness.served_tools(self.tools), self.on_call, key, host="127.0.0.1" if self.local else _tool_host(self.harness)).start()
        sandbox, stream_file = None, None
        try:
            if not self.local:
                sandbox = DockerSandbox(self.harness, server.port)
                files = self.harness.files(sandbox.mcp_url, key, self.system_prompt + CLI_DATE_NOTE)
                sandbox.start()
                for path, text in files.items():
                    sandbox.write(path, text)
                if isinstance(self.harness, ChatGPTCodex):
                    self.harness.prepare_login(sandbox.box)
                mcp_url = sandbox.mcp_url
            else:
                mcp_url = f"http://127.0.0.1:{server.port}/mcp"
            restored = None
            if log.run_dir and isinstance(self.harness, ChatGPTCodex) and sandbox:
                root = os.environ.get("TBB_CHECKPOINT_DIR", os.path.join(os.path.dirname(os.path.dirname(HERE)), ".tbb-checkpoints"))
                self.checkpoint = cp.Checkpoint(self, cp.Files(sandbox.box, _docker_exe()), root)
                restored = self.checkpoint.load()
            if log.run_dir:
                stream_file = open(os.path.join(log.run_dir, "harness_stream.jsonl"),
                                   "a" if self.checkpoint else "w", encoding="utf-8")
            if restored:
                prompt, session, spent = restored
                waited = self.checkpoint.waited
                remaining = self.checkpoint.not_before - time.time()
                if remaining > 0:
                    time.sleep(remaining)
            else:
                log.event("episode_start", task_id=self.task["task_id"], agent_model=self.cfg["name"],
                          max_steps=max_steps, max_cost=max_cost, prices={"agent": self.price},
                          today=clock.today(self.task), clock_start=clock.show(env.now),
                          tools=[t["function"]["name"] for t in self.tools],
                          groups=[{"id": g["group_id"], "request": g.get("request", ""),
                                   "members": [member_label(u) for u in g["users"]]} for g in self.task["groups"]],
                          system_prompt=self.system_prompt, opening_message=self.opening,
                          harness={"name": self.harness.name, "model": self.cfg["model"], "effort": self.cfg.get("effort"),
                                   "container": None if self.local else self.harness.image,
                                   "check_mode_no_container": self.local, "version": self.harness.version()})
                prompt, session = self.opening, None
                waited, spent = 0, None
                if self.checkpoint:
                    self.checkpoint.save(prompt, 0)
            self.mark = time.perf_counter()
            while not self.stopping:
                before = self.steps
                if spent is not None:
                    self.mark = time.perf_counter() - spent
                result = self._one_run(prompt, session, mcp_url, key, sandbox, stream_file)
                limit = (isinstance(self.harness, CodexHarness) and result and result.get("is_error")
                         and CODEX_LIMIT.search(result.get("result") or ""))
                with self.cond:
                    self._settle(result)
                    if self.stopping:
                        if self.checkpoint and self.reason != "error":
                            self.checkpoint.save_live()
                        break
                    if limit:
                        session = result.get("session_id") or self.harness.session or session
                        if spent is None or self.steps != before:
                            spent = time.perf_counter() - self.mark
                        # Unfinished blocks must not match a later MCP request.
                        for mid, msg in list(self.msgs.items()):
                            if not msg["done"]:
                                for block in msg["blocks"]:
                                    self.call_msg.pop(block.get("id"), None)
                                del self.msgs[mid]
                    elif result.get("is_error"):
                        self._stop("error", f"{self.harness.name}: {result.get('result') or result.get('subtype')}")
                        log.event("error", error=self.error, traceback="")
                        break
                    else:
                        spent = None
                        if max_cost is not None and log.meter.cost() >= max_cost:
                            self._stop("max_cost")
                            break
                        session = result.get("session_id") or session
                        if self.reminder is None:       # the run ended without a message of text only (cut short)
                            env.think(time.perf_counter() - self.mark)
                            self.reminder = env.respond(AGENT_VIEW["text_outside_tools"])
                            log.event("reminder", text=self.reminder)
                            self.mark = time.perf_counter()
                        prompt, self.reminder = self.reminder, None
                        if self.checkpoint:
                            self.checkpoint.save_live(prompt, 0)
                if limit:
                    prompt, waited = self._wait_codex(result["result"], session, waited, spent)
        except Exception as e:
            with self.cond:
                self._stop("error", f"{type(e).__name__}: {e}")
                log.event("error", error=self.error, traceback=traceback.format_exc())
        finally:
            with self.cond:
                self.stopping = True
                self.cond.notify_all()
            server.stop()
            if self.checkpoint:
                self.checkpoint.db.close()
            if sandbox:
                sandbox.stop()
            if stream_file:
                stream_file.close()

        steps = sum(e["type"] == "agent_turn" for e in log.events)
        log.event("episode_end", reason=self.reason, steps=steps, **_state(env, log),
                  bookings=[_brief(b) for b in env.bookings], promotions_earned=env.earned, promotions_revoked=env.revoked,
                  discounts_taken_back=env.taken_back, agreements=self.travellers.agreements,
                  provider_events=env.provider_events, harness_runs=self.runs)
        return {
            "task_id": self.task["task_id"], "end_reason": self.reason, "error": self.error, "agent_steps": steps,
            "metrics": summarize(log.events),
            "bookings": env.bookings, "booked_plan": env.booked_plan(),
            "spent": {g: env.spent(g) for g in env.members},
            "promotions_earned": env.earned, "promotions_revoked": env.revoked,
            "discounts_taken_back": env.taken_back, "clock": {"start": clock.show(clock.start(self.task)),
                                                            "end": clock.show(env.now),
                                                            "thinking_seconds": env.thinking_seconds},
            "events": env.events,
            "agreements": self.travellers.agreements, "give_up_requests": self.travellers.requests,
            "provider_events": env.provider_events,
            "agent_messages": None,         # the conversation is the harness's: see harness_stream.jsonl
            "harness_runs": self.runs, "log": log.events,
        }


def run_harness_episode(task, cfg, kb=None, max_steps=DEFAULT_MAX_STEPS, max_cost=None, logger=None, agent_price=None,
                        joint_planner=False, local=False, thinking=None):
    """Run one task with a harness as the agent. cfg: a models.json entry of a harness provider (models.resolve).
    local: the check mode without a container (only the benchmark's tools). Returns what run_episode returns."""
    log = logger or EpisodeLogger()
    if local and HARNESSES[cfg["harness"]].container_only:
        raise SystemExit(f"{cfg['name']}: the {cfg['harness']} harness runs only in a container (no --no-container): "
                         f"on this computer its shell and file tools would reach your files")
    return HarnessRun(task, cfg, kb, log, agent_price, joint_planner, local, thinking).run(max_steps, max_cost)


def smoke(harness):
    """Start the gate and the agent's container as an episode does, with a tool server of one tool, and check
    without any model call: the CLI is there, the tool server answers through the gate, the model's API host is
    reachable through the proxy, another host is not, and the CLI lists the tool server. No login is needed."""
    from mcp_http import ToolServer
    cfg = {"model": "-", "name": harness}
    if harness == "hermes":             # one harness for several makers: check the way to each of them
        reg = models.registry()
        mine = [models.resolve(n, reg=reg) for n in reg["models"] if models.resolve(n, reg=reg).get("harness") == harness]
        cfg = {**mine[0], "allow_hosts": sorted({x for c in mine for x in c["allow_hosts"]})}
    h = HARNESSES[harness](cfg)
    for v in h.container_env():
        os.environ[v] = "smoke-test-no-key"
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    key = secrets.token_urlsafe(24)
    tool = {"type": "function", "function": {"name": "ping", "description": "Answer.", "parameters": {"type": "object", "properties": {}}}}
    calls = []
    server = ToolServer([tool], lambda n, a, m: (calls.append(n) or "pong", False), key, host=_tool_host(h)).start()
    box = DockerSandbox(h, server.port)
    ok = True

    def sh(what, cmd, want=True, show=False):
        nonlocal ok
        p = subprocess.run(box.exec_args(["sh", "-c", cmd]), capture_output=True, text=True, encoding="utf-8", errors="replace")
        good = (p.returncode == 0) == want
        ok &= good
        print(("ok   " if good else "FAIL ") + what + ("" if good and not show else "\n     " + (p.stdout + p.stderr).strip()[-600:].replace("\n", "\n     ")))

    try:
        files = h.files(box.mcp_url, key, "smoke test")
        box.start()
        for path, text in files.items():
            box.write(path, text)
        if isinstance(h, CodexHarness):
            mounts = json.loads(_docker("inspect", "--format", "{{json .Mounts}}", box.box).stdout)
            if isinstance(h, ChatGPTCodex):
                if len(mounts) != 1 or any(mounts[0].get(k) != v for k, v in
                        {"Type": "volume", "Name": h.volume, "Destination": "/login", "RW": False}.items()):
                    raise RuntimeError("Expected only the read-only ChatGPT login volume")
                sh("no API keys", 'test -z "$OPENAI_API_KEY$CODEX_API_KEY"')
            elif mounts:
                raise RuntimeError("Unexpected mounts in Codex container")
            sh("empty workspace, no host checkout or Docker socket",
               'test -z "$(ls -A /work)" && test ! -e /workspace && test ! -e /var/run/docker.sock')
        sh("the CLI is installed", f"{h.smoke_cmd[0] if getattr(h, 'smoke_cmd', None) else h.args(box.mcp_url, key, '')[0]} --version", show=True)
        body = '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"ping","arguments":{}}}'
        sh("the tool server answers through the gate",
           f"curl -sf -m 20 -H 'Content-Type: application/json' -H 'Authorization: Bearer {key}' -d '{body}' {box.mcp_url} | grep -q pong")
        sh("without the key it refuses", f"curl -sf -m 20 -H 'Content-Type: application/json' -d '{body}' {box.mcp_url}", want=False)
        if isinstance(h, ChatGPTCodex):
            for endpoint, expected in [
                ("auth.openai.com/.well-known/openid-configuration", "200"),
                ("chatgpt.com/backend-api/codex/models", "401"),
            ]:
                sh(f"{endpoint} gives expected HTTP {expected}",
                   f"curl -sS -m 30 -o /dev/null -w '%{{http_code}}' https://{endpoint} | grep -x {expected}")
        else:
            for host in h.allow_hosts:
                sh(f"{host} is reachable through the gate", f"curl -s -m 30 -o /dev/null https://{host}/")
        sh("another host is blocked (example.com)", "curl -s -m 20 -o /dev/null https://example.com/", want=False)
        sh("with no proxy there is no way out", "curl -s -m 10 --noproxy '*' -o /dev/null https://example.com/", want=False)
        if getattr(h, "smoke_cmd", None):
            sh("the CLI lists the benchmark's tool server", " ".join(h.smoke_cmd), show=True)
    finally:
        box.stop()
        server.stop()
    print("smoke test passed" if ok else "smoke test FAILED")
    return 0 if ok else 1


def main(argv):
    if len(argv) == 2 and argv[1] == "codex-chatgpt":
        if argv[0] in ("login", "status", "logout"):
            return ChatGPTCodex.login(argv[0])
        if argv[0] == "build":
            argv[1] = "codex"
    if len(argv) >= 2 and argv[0] == "build":
        build_images(argv[1], argv[2] if len(argv) > 2 else None)
        return 0
    if len(argv) >= 2 and argv[0] == "smoke":
        return smoke(argv[1])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
