"""
llm_costs.py — tokens and money spent on language-model calls.

Every model call of an episode goes through a MeteredLLM. It times the call, reads the token
counts from the API's usage record, prices them, and adds them to a CostMeter that keeps
the totals of the agent under test ("agent"). Until 2026-11-19 it also kept the user simulators'
("users"); the travellers are scripted since then (travellers.py).

Where a call's price comes from, in this order:
  1. "api": the cost the API itself reports (OpenRouter does, in usage["cost"]);
  2. "prices": the model's price per million tokens, from model_prices.json or from the
     command line (--agent-price);
  3. "unknown": neither is available; the tokens are still counted, the cost is left empty.
No prices are built in: they change, so they are entered by hand for the models being run.
"""

import json
import os
import time

PRICES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model_prices.json")
ROLES = ("agent",)      # "users" until 2026-11-19 (no user simulators since)


def normalize_usage(usage):
    """{"input", "output", "reasoning", "cached", "api_cost"} from an OpenAI-style usage record.
    Token counts are None when the API gave none (for example a scripted model)."""
    if not usage:
        return {"input": None, "output": None, "reasoning": None, "cached": None, "api_cost": None}
    out_details = usage.get("completion_tokens_details") or {}
    in_details = usage.get("prompt_tokens_details") or {}
    return {"input": usage.get("prompt_tokens"), "output": usage.get("completion_tokens"),
            "reasoning": out_details.get("reasoning_tokens"), "cached": in_details.get("cached_tokens"),
            "api_cost": usage.get("cost")}


def parse_price(text):
    """"3,15" or "3,15,0.3" -> {"input": 3.0, "output": 15.0, "cached_input": 0.3} (USD per million tokens)."""
    parts = [float(x) for x in str(text).split(",")]
    if len(parts) not in (2, 3):
        raise ValueError(f"price must be INPUT,OUTPUT or INPUT,OUTPUT,CACHED_INPUT in USD per million tokens, got {text!r}")
    price = {"input": parts[0], "output": parts[1]}
    if len(parts) == 3:
        price["cached_input"] = parts[2]
    return price


def load_price(model, override=None, path=PRICES_FILE):
    """The price for a model: the command-line override, else model_prices.json, else None."""
    if override:
        return parse_price(override) if isinstance(override, str) else override
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            table = json.load(f)
        return table.get(model)
    return None


def call_cost(tokens, price):
    """(cost in USD or None, source)."""
    if tokens["api_cost"] is not None:
        return float(tokens["api_cost"]), "api"
    if price and tokens["input"] is not None and tokens["output"] is not None:
        cached = tokens["cached"] or 0
        cached_rate = price.get("cached_input", price["input"])
        usd = ((tokens["input"] - cached) * price["input"] + cached * cached_rate + tokens["output"] * price["output"]) / 1e6
        return usd, "prices"
    return None, "unknown"


class CostMeter:
    """Running totals per role: calls, tokens, cost, time spent waiting for the model."""

    def __init__(self):
        self.totals = {r: {"calls": 0, "input": 0, "output": 0, "reasoning": 0, "cached": 0,
                           "cost": 0.0, "unpriced_calls": 0, "untokened_calls": 0, "latency": 0.0, "retries": 0}
                       for r in ROLES}

    def add(self, role, rec):
        t = self.totals[role]
        t["calls"] += 1
        t["latency"] += rec["latency"]
        t["retries"] += rec["retries"]
        if rec["input"] is None:
            t["untokened_calls"] += 1
        for k in ("input", "output", "reasoning", "cached"):
            t[k] += rec[k] or 0
        if rec["cost"] is None:
            t["unpriced_calls"] += 1
        else:
            t["cost"] += rec["cost"]

    def cost(self, role=None):
        return sum(self.totals[r]["cost"] for r in ([role] if role else ROLES))

    def snapshot(self):
        return {r: dict(v, cost=round(v["cost"], 6), latency=round(v["latency"], 3)) for r, v in self.totals.items()}


class MeteredLLM:
    """Wraps a ChatLLM or ScriptedLLM. Each reply gets a "meter" record, also added to the meter."""

    def __init__(self, llm, role, meter, price=None):
        assert role in ROLES
        self.llm, self.role, self.meter, self.price = llm, role, meter, price
        self.model = getattr(llm, "model", "?")

    def chat(self, messages, tools=None):
        start = time.perf_counter()
        out = self.llm.chat(messages, tools=tools)
        tokens = normalize_usage(out.get("usage"))
        cost, source = call_cost(tokens, self.price)
        rec = {"model": self.model, "served_models": (out.get("usage") or {}).get("served_models"),
               "latency": round(time.perf_counter() - start, 3),        # with failed attempts and waits
               "reply_seconds": round(out["seconds"], 3),               # without them: the thinking time (clock.py)
               "input": tokens["input"], "output": tokens["output"], "reasoning": tokens["reasoning"],
               "cached": tokens["cached"], "cost": cost, "cost_source": source,
               "retries": len(out.get("retries") or []), "retry_errors": out.get("retries") or [],
               "context_messages": len(messages), "context_chars": sum(len(str(m.get("content") or "")) for m in messages)}
        if out.get("replayed"):         # from an earlier part of a run that was stopped (llm.SavedReplies)
            rec["replayed"] = True
        self.meter.add(self.role, rec)
        out["meter"] = rec
        return out
