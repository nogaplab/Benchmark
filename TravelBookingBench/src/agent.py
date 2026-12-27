"""
agent.py — the agent under test: a simple baseline, with no harness around the model.

SimpleAgent is a plain function-calling loop. It holds one conversation: the system prompt,
the task (the three groups' requests and what every traveller said), and then, step by step, its own replies
and tool calls, and the tool results. On every step the model gets the
whole conversation and the tools, and decides what to do. There is no planner, no memory
beyond the conversation, no summarising of old turns and no retries of its own; the only
notepad is the write_note tool, whose note stays in the conversation like any tool call.

The episode loop (run_episode.py) drives it with three calls:
  agent.start(task_text)               once, the opening message
  out = agent.act()                    one model call; out has content, reasoning, tool_calls, meter
                                       (meter["reply_seconds"] is the thinking time, clock.py)
  agent.observe(results, incoming)     the results of those tool calls, then any user messages
  agent.remind(text)                   when the model wrote text but called no tool
A different agent (with a harness) can replace this one by offering the same calls.
"""

import json


class SimpleAgent:
    def __init__(self, llm, system_prompt, tools):
        self.llm = llm
        self.tools = tools
        self.messages = [{"role": "system", "content": system_prompt}]

    def start(self, task_text):
        self.messages.append({"role": "user", "content": task_text})

    def act(self):
        out = self.llm.chat(self.messages, tools=self.tools)
        assistant = {"role": "assistant", "content": out.get("content") or ""}
        if out["tool_calls"]:
            assistant["tool_calls"] = [{"id": c["id"], "type": "function",
                                        "function": {"name": c["name"], "arguments": json.dumps(c["arguments"], ensure_ascii=False)}}
                                       for c in out["tool_calls"]]
        # the model's thinking is logged but not sent back: some APIs (DeepSeek) refuse it in the history.
        # The exception is what the client asks to be put back as it came ("replay", llm.py: OpenRouter's
        # reasoning_details, which Gemini and OpenAI models need between tool calls)
        assistant.update(out.get("replay") or {})
        self.messages.append(assistant)
        return out

    def observe(self, results, incoming=None):
        """results: [(tool_call_id, text)] in the order of the calls; incoming: any further text (none since 2026-11-19)."""
        for call_id, text in results:
            self.messages.append({"role": "tool", "tool_call_id": call_id, "content": text})
        if incoming:
            self.messages.append({"role": "user", "content": incoming})

    def remind(self, text):
        self.messages.append({"role": "user", "content": text})
