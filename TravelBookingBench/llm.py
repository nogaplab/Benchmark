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
Messages are in the OpenAI format (role / content / tool_calls / tool_call_id).
"""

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
                 extra_body=None, max_retries=8, params=None):
        from openai import OpenAI  # imported here so tests run without the package
        self.model = model
        base_url = base_url or os.environ.get("OPENAI_BASE_URL")
        self.client = OpenAI(api_key=api_key or os.environ.get("OPENAI_API_KEY"), base_url=base_url)
        self.temperature, self.max_tokens = temperature, max_tokens
        self.extra_body, self.max_retries = dict(extra_body or {}), max_retries
        self.params = dict(params or {})   # sent as they are, e.g. {"reasoning_effort": "low"}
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
                r = self.client.chat.completions.create(**params)
                m = r.choices[0].message
                calls = []
                for tc in m.tool_calls or []:
                    try:
                        args = json.loads(tc.function.arguments or "{}")
                    except json.JSONDecodeError:
                        args = {"raw_arguments": tc.function.arguments}
                    calls.append({"id": tc.id, "name": tc.function.name, "arguments": args})
                return {"content": (m.content or "").strip() or None, "tool_calls": calls,
                        "reasoning": _reasoning(m), "usage": r.usage.model_dump() if r.usage else None,
                        "retries": errors}
            except Exception as e:
                errors.append(f"{type(e).__name__}: {e}"[:500])
                if attempt == self.max_retries:
                    raise
                time.sleep(random.uniform(0, min(60, 2 ** attempt)))


class ScriptedLLM:
    """policy(messages, tools) -> str (a text reply) or dict (content / tool_calls / reasoning / usage)."""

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
                "usage": out.get("usage"), "retries": []}
