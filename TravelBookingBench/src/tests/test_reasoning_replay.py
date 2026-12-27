"""
Test that what an OpenRouter model must get back between tool calls (reasoning_details) is kept on the agent's
assistant message, unchanged, and that other clients' conversations stay as before (llm.py "replay", agent.py).
No API: the OpenAI client is replaced by a fake. Run: python src/tests/test_reasoning_replay.py
"""

import os
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent import SimpleAgent
from llm import ChatLLM, ScriptedLLM

DETAILS = [{"type": "reasoning.encrypted", "data": "abc", "id": "r1", "format": "google-gemini-v1", "index": 0}]


def fake_client(extra, sent):
    def create(**params):
        sent.append(params)
        fn = types.SimpleNamespace(name="ping", arguments='{"word": "ok"}')
        m = types.SimpleNamespace(content="", tool_calls=[types.SimpleNamespace(id="c1", function=fn)], model_extra=extra)
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=m)], usage=None)
    return types.SimpleNamespace(chat=types.SimpleNamespace(completions=types.SimpleNamespace(create=create)))


def llm(base_url, extra, sent):
    x = ChatLLM("some/model", api_key="k", base_url=base_url)
    x.client = fake_client(extra, sent)
    return x


# OpenRouter: the details come back on the next call, as they came
sent = []
agent = SimpleAgent(llm("https://openrouter.ai/api/v1", {"reasoning": "thought", "reasoning_details": DETAILS}, sent), "sys", [])
agent.start("go")
out = agent.act()
assert out["reasoning"] == "thought" and out["replay"] == {"reasoning_details": DETAILS}
agent.observe([("c1", "pong")])
agent.act()
second = sent[1]["messages"]
assert second[2]["role"] == "assistant" and second[2]["reasoning_details"] == DETAILS, second[2]
assert second[2]["tool_calls"][0]["id"] == "c1" and second[3] == {"role": "tool", "tool_call_id": "c1", "content": "pong"}
assert "reasoning" not in second[2]         # the plain text is not sent twice

# OpenRouter, a model that gives none: nothing added
sent = []
agent = SimpleAgent(llm("https://openrouter.ai/api/v1", {}, sent), "sys", [])
agent.start("go")
assert "replay" not in agent.act() and set(agent.messages[-1]) == {"role", "content", "tool_calls"}

# another API (DeepSeek refuses thinking in the history): never sent back
sent = []
agent = SimpleAgent(llm("https://api.deepseek.com", {"reasoning_content": "t", "reasoning_details": DETAILS}, sent), "sys", [])
agent.start("go")
assert "replay" not in agent.act() and set(agent.messages[-1]) == {"role", "content", "tool_calls"}

# a scripted model: as before
agent = SimpleAgent(ScriptedLLM(lambda m, t: {"tool_calls": [{"name": "ping", "arguments": {}}]}), "sys", [])
agent.start("go")
agent.act()
assert set(agent.messages[-1]) == {"role", "content", "tool_calls"}

print("reasoning replay: all checks passed")
