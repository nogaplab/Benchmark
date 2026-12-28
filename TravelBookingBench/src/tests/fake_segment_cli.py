"""
A stand-in for the Codex and Gemini command lines, for test_harness_codex_gemini.py: it plays scripted assistant
messages, writing the events each CLI writes (Codex: codex exec --json, as documented for 0.177; Gemini:
--output-format stream-json, as 0.73.0's code writes them), and calls the benchmark's MCP server over HTTP with no
id in the call, as they do. The calls of one message are shown first and then sent.

Usage: fake_segment_cli.py MCP_URL KEY STATE_FILE codex|gemini   (the prompt comes on stdin)
STATE_FILE (JSON): {"messages": [...], "pos": 0, "prompts": []}. A message:
  {"content": str, "thinking": str, "tool_calls": [{"name", "arguments"}], "own": [{"name", "input"}],
   "changed": true (the call is sent with other arguments than the stream shows)}
A message with no tool call ends the run; the next run (a resume) goes on from the next message.
"""

import json
import sys
import urllib.request

url, key, state_file, kind = sys.argv[1:5]
with open(state_file, encoding="utf-8") as f:
    state = json.load(f)
state["prompts"].append(sys.stdin.read())
state["runs"] = state.get("runs", 0) + 1


def save():
    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(state, f)


def emit(d):
    sys.stdout.write(json.dumps(d) + "\n")
    sys.stdout.flush()


def mcp(name, args):
    body = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": name, "arguments": args}}
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["result"]["content"][0]["text"]


if kind == "codex":
    state.setdefault("sessions", []).append(sys.argv[5] or None)
save()
if kind == "codex":
    if state["messages"][state["pos"]].get("before_thread"):
        state["pos"] += 1
        save()
        emit({"type": "error", "message": "429"})
        sys.exit(1)
    emit({"type": "thread.started", "thread_id": "thread-1"})
    emit({"type": "turn.started"})
else:
    emit({"type": "init", "session_id": "sess-1", "model": "fake"})
    emit({"type": "message", "role": "user", "content": state["prompts"][-1]})
item = 0        # Codex's item ids start again in every run
while state["pos"] < len(state["messages"]):
    m = state["messages"][state["pos"]]
    state["pos"] += 1
    save()
    uses = [("bench", c["name"], c["arguments"]) for c in m.get("tool_calls", [])]
    uses += [("own", c["name"], c["input"]) for c in m.get("own", [])]
    ids = []
    if kind == "codex":
        if m.get("thinking"):
            item += 1
            emit({"type": "item.completed", "item": {"id": f"item_{item}", "type": "reasoning", "text": m["thinking"]}})
        if m.get("content"):
            item += 1
            emit({"type": "item.completed", "item": {"id": f"item_{item}", "type": "agent_message", "text": m["content"]}})
        for who, name, args in uses:
            item += 1
            ids.append(f"item_{item}")
            emit({"type": "item.started", "item": (
                {"id": ids[-1], "type": "mcp_tool_call", "server": "tbb", "tool": name, "arguments": args, "status": "in_progress"}
                if who == "bench" else {"id": ids[-1], "type": "command_execution", "command": args["command"], "status": "in_progress"})})
    else:
        text = m.get("content") or ""
        for part in (text[:len(text) // 2], text[len(text) // 2:]):
            if part:
                emit({"type": "message", "role": "assistant", "content": part, "delta": True})
        for who, name, args in uses:
            item += 1
            ids.append(f"call_{state['runs']}_{item}")
            emit({"type": "tool_use", "tool_name": ("mcp_tbb_" if who == "bench" else "") + name, "tool_id": ids[-1], "parameters": args})
    if kind == "codex" and "failure" in m:
        emit({"type": "turn.failed", "error": {"message": m["failure"]}})
        sys.exit(1)
    if not uses:
        break
    outs = []
    for who, name, args in uses:
        sent = dict(args, top_k=1) if m.get("changed") else args
        outs.append(mcp(name, sent) if who == "bench" else f"(fake output of {name})")
    for (who, name, args), i, text in zip(uses, ids, outs):
        if kind == "gemini":
            emit({"type": "tool_result", "tool_id": i, "status": "success", "output": text})
        elif who == "bench":
            emit({"type": "item.completed", "item": {"id": i, "type": "mcp_tool_call", "server": "tbb", "tool": name, "arguments": args,
                                                       "result": {"content": [{"type": "text", "text": text}]}, "status": "completed"}})
        else:
            emit({"type": "item.completed", "item": {"id": i, "type": "command_execution", "command": args["command"],
                                                       "aggregated_output": text, "exit_code": 0, "status": "completed"}})
if kind == "codex":
    emit({"type": "turn.completed", "usage": {"input_tokens": 1000, "cached_input_tokens": 400, "output_tokens": 100, "reasoning_output_tokens": 30}})
else:
    emit({"type": "result", "status": "success", "stats": {"total_tokens": 1100, "input_tokens": 1000, "output_tokens": 100, "cached": 400,
                                                           "input": 600, "duration_ms": 5, "tool_calls": 1, "models": {"fake": {}}}})
