"""
A stand-in for the Claude Code command line, for test_harness_agent.py: it plays scripted assistant messages,
writing Claude Code's stream-json events (as the CLI 2.1.334 writes them, checked 2026-12-03) and calling the
benchmark's MCP server over HTTP one call at a time, with the tool-use id in _meta, as the CLI does.

Usage: fake_harness_cli.py MCP_URL KEY STATE_FILE   (the prompt comes on stdin)
STATE_FILE (JSON): {"messages": [...], "pos": 0, "prompts": []}. A message:
  {"content": str, "tool_calls": [{"name", "arguments"}], "own": [{"name", "input"}],
   "parent": a tool-use id (a subagent's message: no stream events, as for subagents), "no_meta": true}
A message with no tool call ends the run (result event); the next run (a resume) goes on from the next message.
"""

import json
import sys
import urllib.request

url, key, state_file = sys.argv[1:4]
with open(state_file, encoding="utf-8") as f:
    state = json.load(f)
state["prompts"].append(sys.stdin.read())
USAGE = {"input_tokens": 10, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 5}


def save():
    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(state, f)


def emit(d):
    sys.stdout.write(json.dumps(d) + "\n")
    sys.stdout.flush()


def mcp(name, args, tuid):
    params = {"name": name, "arguments": args}
    if tuid:
        params["_meta"] = {"claudecode/toolUseId": tuid, "progressToken": 1}
    req = urllib.request.Request(url, json.dumps({"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": params}).encode(),
                                 {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["result"]["content"][0]["text"]


def result():
    emit({"type": "result", "subtype": "success", "is_error": False, "session_id": "sess-1",
          "total_cost_usd": 0.01, "num_turns": state["pos"], "result": "done"})


save()
emit({"type": "system", "subtype": "init", "session_id": "sess-1", "tools": ["mcp__tbb__finish"], "model": "fake"})
while state["pos"] < len(state["messages"]):
    m, n = state["messages"][state["pos"]], state["pos"]
    state["pos"] += 1
    save()
    mid, parent = f"msg_{n}", m.get("parent")
    streamed = parent is None

    def se(event):
        emit({"type": "stream_event", "event": event, "parent_tool_use_id": parent, "api_message_id": mid})

    if streamed:
        se({"type": "message_start", "message": {"id": mid, "usage": USAGE}})
    blocks = ([{"type": "text", "text": m["content"]}] if m.get("content") else [])
    uses = [{"type": "tool_use", "id": f"toolu_{n}_{i}", "name": "mcp__tbb__" + c["name"], "input": c["arguments"]}
            for i, c in enumerate(m.get("tool_calls", []))]
    uses += [{"type": "tool_use", "id": f"toolu_{n}_own{i}", "name": c["name"], "input": c["input"]}
             for i, c in enumerate(m.get("own", []))]
    for b in blocks + uses:
        emit({"type": "assistant", "message": {"id": mid, "content": [b], "usage": USAGE}, "parent_tool_use_id": parent})
    if streamed:
        se({"type": "message_delta", "delta": {"stop_reason": "tool_use" if uses else "end_turn"}, "usage": USAGE})
        se({"type": "message_stop"})
    if not uses:
        result()
        sys.exit(0)
    for u in uses:
        if u["name"].startswith("mcp__tbb__"):
            text = mcp(u["name"][len("mcp__tbb__"):], u["input"], None if m.get("no_meta") else u["id"])
        else:
            text = f"(fake output of {u['name']})"
        emit({"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": u["id"],
              "content": [{"type": "text", "text": text}]}]}, "parent_tool_use_id": parent})
result()
