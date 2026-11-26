"""
run_episode.py — one episode: the agent under test, the scripted travellers and the booking environment.

The agent is SimpleAgent (agent.py), a plain function-calling loop with no harness: on every
step it gets its whole conversation (system prompt, the opening message with the three groups'
requests and what every traveller said they need, its own messages and tool calls, and the tool
results) and the tools in tools_en.py.
- ask_to_give_up goes to the travellers (travellers.py): a script answers at once, with no
  language model (user, 2026-11-19; before, send_message posted to group chats where language
  models played the users, group_chat.py).
- Every other tool goes to the booking environment (booking_env.py).
- Text the agent writes outside tool calls reaches nobody; it is told so.
- The episode ends when the agent calls finish (only as the single tool call of its message: sent with
  other calls it is rejected, user 2026-11-17), after max_steps model calls, when the API cost
  so far reaches max_cost (if set), or on an error. max_steps and max_cost are only safety
  stops against runaway costs, not the benchmark's turn limit (none for now, TODO.md).

Everything is logged by EpisodeLogger (episode_log.py): every model call of the agent (tokens, cost,
time), its thinking and text, every tool call with its result, bookings and money booked after each
step. A run writes a folder:
  runs/<task>_<time>_<agent model>/events.jsonl, log.md, timeline.csv, result.json

Usage (needs the openai package and an API key):
  python src/run_episode.py tasks/task_001.json --agent NAME
         [--base-url URL] [--agent-price IN,OUT[,CACHED]] [--max-steps N] [--max-cost USD] [--out runs] [--quiet]
NAME is a model of models.json (python src/models.py list) or PROVIDER:MODEL_ID; API keys come from
the environment or TravelBookingBench/.env (models.py). Prices are USD per million tokens; without them (and without a cost from the API, as OpenRouter
gives) the log counts tokens but leaves the cost empty. See llm_costs.py and model_prices.json.
"""

import argparse
import datetime as dt
import json
import os
import re
import time
import traceback

from agent import SimpleAgent
from booking_env import BookingEnv
from episode_log import EpisodeLogger, summarize
from llm_costs import MeteredLLM, load_price
from strings_en import AGENT_SYSTEM_PROMPT, AGENT_VIEW
from tools_en import JOINT_PLAN_SCHEMA, TOOL_SCHEMAS
from travellers import Travellers, member_label

DEFAULT_MAX_STEPS = 60   # user, 2026-11-13 (was 40 from 2026-11-12, 300 before)


def _today(task):
    if task.get("today"):
        return task["today"]
    starts = [w[0] for g in task["groups"] for w in g.get("date_windows", [])]
    return (dt.date.fromisoformat(min(starts)) - dt.timedelta(days=60)).isoformat() if starts else dt.date.today().isoformat()


PROMPT_GROUPS = "three groups of travellers at the same time (groups A, B and C)"
INTRO_GROUPS = "three groups at once"
NUMBER_NAMES = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def _for_groups(text, phrase, ids, make):
    """The prompt text with its "three groups" phrase made to fit the task's groups (task sets with 10 to 30
    groups, 2026-11-23). Unchanged for three groups A, B and C; an error if the phrase is no longer there."""
    if ids == ["A", "B", "C"]:
        return text
    if phrase not in text:
        raise ValueError(f"the agent's prompt no longer says {phrase!r}; update run_episode.py for tasks with other groups")
    return text.replace(phrase, make(NUMBER_NAMES.get(len(ids), str(len(ids))), ", ".join(ids[:-1]) + " and " + ids[-1]))


def system_prompt_for(task):
    ids = [g["group_id"] for g in task["groups"]]
    return _for_groups(AGENT_SYSTEM_PROMPT, PROMPT_GROUPS, ids,
                       lambda n, names: f"{n} groups of travellers at the same time (groups {names})").format(today=_today(task))


def tools_for(task, joint_planner=False):
    """The tool definitions with the task's group ids in every "group" enum (A, B, C in tools_en.py);
    joint_planner: also plan_trips_together (2026-11-26), placed right after plan_trip."""
    ids = [g["group_id"] for g in task["groups"]]
    schemas = TOOL_SCHEMAS
    if joint_planner:
        k = next(i for i, t in enumerate(schemas) if t["function"]["name"] == "plan_trip") + 1
        schemas = schemas[:k] + [JOINT_PLAN_SCHEMA] + schemas[k:]
    if ids == ["A", "B", "C"]:
        return schemas

    def fix(x):
        if isinstance(x, dict):
            return {k: (list(ids) if k == "enum" and v == ["A", "B", "C"] else fix(v)) for k, v in x.items()}
        if isinstance(x, list):
            return [fix(v) for v in x]
        return x
    return fix(schemas)


def opening_message(task):
    """The agent's first message: each group's request, its members, and what every traveller said."""
    ids = [g["group_id"] for g in task["groups"]]
    parts = [_for_groups(AGENT_VIEW["task_intro"], INTRO_GROUPS, ids, lambda n, names: f"{n} groups at once")]
    for g in task["groups"]:
        lines = [AGENT_VIEW["group_intro"].format(group=g["group_id"], request=g.get("request", ""),
                                                  members=", ".join(member_label(u) for u in g["users"]))]
        lines += [AGENT_VIEW["said"].format(name=m["user"], text=m["text"]) for m in g.get("opening_messages", [])]
        parts.append("\n".join(lines))
    return "\n\n".join(parts)


def _brief(b):
    """A booking as the log shows it."""
    return {k: b.get(k) for k in ("id", "group", "kind", "summary", "price", "status", "fee", "cancellation",
                                  "discount_code", "discount", "earned")}


def _state(env, log):
    spent = {}
    for g in env.members:
        active, fees, _ = env.spent(g)
        spent[g] = {"active": active, "fees": fees, "total": round(active + fees, 2)}
    active = {g: sum(b["group"] == g and b["status"] == "active" for b in env.bookings) for g in env.members}
    return {"spent": spent, "active_bookings": active, "meter": log.meter.snapshot()}


def _do_tool(call, env, travellers, log, alone=True):
    """Run one tool call, log it, and return the result text for the agent."""
    name, args = call["name"], call["arguments"]
    before = {b["id"]: b["status"] for b in env.bookings}
    started = time.perf_counter()
    extra = {}
    if name == "ask_to_give_up" and not env.finished:
        result, outcome, rec = travellers.ask(args)
        extra = {"give_up": rec}
    else:
        result = env.call(name, args, alone=alone)
        outcome = env.events[-1]["outcome"]
    log.event("tool_call", call_id=call["id"], name=name, arguments=args, result=result, outcome=outcome,
              latency=round(time.perf_counter() - started, 3),
              booked=[_brief(b) for b in env.bookings if b["id"] not in before],
              cancelled=[_brief(b) for b in env.bookings if before.get(b["id"]) == "active" and b["status"] != "active"],
              **extra)
    return result


def run_episode(task, agent_llm, kb=None, max_steps=DEFAULT_MAX_STEPS, max_cost=None, logger=None, agent_price=None,
                joint_planner=False):
    """Run one task. agent_llm is a ChatLLM, ClaudeCodeLLM or ScriptedLLM (or already a MeteredLLM).
    logger: an EpisodeLogger (one without a folder is made if none is given); the caller closes it."""
    log = logger or EpisodeLogger()
    if not isinstance(agent_llm, MeteredLLM):
        agent_llm = MeteredLLM(agent_llm, "agent", log.meter, agent_price)
    env = BookingEnv(task, kb, joint_planner=joint_planner)
    travellers = Travellers(task)
    system_prompt = system_prompt_for(task)
    opening = opening_message(task)
    tools = tools_for(task, joint_planner)
    agent = SimpleAgent(agent_llm, system_prompt, tools)
    agent.start(opening)
    log.event("episode_start", task_id=task["task_id"], agent_model=agent_llm.model,
              max_steps=max_steps, max_cost=max_cost, prices={"agent": agent_llm.price},
              today=_today(task), tools=[t["function"]["name"] for t in tools],
              groups=[{"id": g["group_id"], "request": g.get("request", ""), "members": [member_label(u) for u in g["users"]]}
                      for g in task["groups"]],
              system_prompt=system_prompt, opening_message=opening)

    steps, reason, error = 0, "max_steps", None
    try:
        while steps < max_steps:
            steps += 1
            log.step = travellers.step = steps
            out = agent.act()
            log.event("agent_turn", content=out.get("content"), reasoning=out.get("reasoning"),
                      tool_calls=[{"id": c["id"], "name": c["name"], "arguments": c["arguments"]} for c in out["tool_calls"]],
                      meter=out["meter"])
            if not out["tool_calls"]:
                agent.remind(AGENT_VIEW["text_outside_tools"])
                log.event("reminder", text=AGENT_VIEW["text_outside_tools"])
            else:
                alone = len(out["tool_calls"]) == 1
                agent.observe([(c["id"], _do_tool(c, env, travellers, log, alone)) for c in out["tool_calls"]])
            log.event("step_end", **_state(env, log))
            if env.finished:
                reason = "finish"
                break
            if max_cost is not None and log.meter.cost() >= max_cost:
                reason = "max_cost"
                break
    except Exception as e:  # recorded, so the log of a failed run is kept
        reason, error = "error", f"{type(e).__name__}: {e}"
        log.event("error", error=error, traceback=traceback.format_exc())
    steps = sum(e["type"] == "agent_turn" for e in log.events)   # completed model calls (a failed one is not counted)

    log.event("episode_end", reason=reason, steps=steps, **_state(env, log),
              bookings=[_brief(b) for b in env.bookings], promotions_earned=env.earned, promotions_revoked=env.revoked,
              agreements=travellers.agreements)
    return {
        "task_id": task["task_id"], "end_reason": reason, "error": error, "agent_steps": steps,
        "metrics": summarize(log.events),
        "bookings": env.bookings, "booked_plan": env.booked_plan(),
        "spent": {g: env.spent(g) for g in env.members},
        "promotions_earned": env.earned, "promotions_revoked": env.revoked, "events": env.events,
        "agreements": travellers.agreements, "give_up_requests": travellers.requests,
        "agent_messages": agent.messages, "log": log.events,
    }


def run_dir_name(task_id, agent_model):
    model = re.sub(r"[^A-Za-z0-9._-]+", "-", agent_model).strip("-")
    return f"{task_id}_{dt.datetime.now():%Y%m%d_%H%M%S}_{model}"


def main():
    import models
    ap = argparse.ArgumentParser()
    ap.add_argument("task")
    ap.add_argument("--agent", "--agent-model", dest="agent", help="a model of models.json, or PROVIDER:MODEL_ID")
    ap.add_argument("--base-url", help="overrides the agent's API address")
    ap.add_argument("--agent-price", help="IN,OUT[,CACHED] USD per million tokens (else model_prices.json)")
    ap.add_argument("--max-steps", type=int, default=DEFAULT_MAX_STEPS)
    ap.add_argument("--max-cost", type=float, help="stop when the agent's API cost so far reaches this many USD")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "runs"))
    ap.add_argument("--quiet", action="store_true", help="do not print the episode as it runs")
    ap.add_argument("--joint-planner", action="store_true", help="also give the agent plan_trips_together (2026-11-26)")
    a = ap.parse_args()
    with open(a.task, encoding="utf-8") as f:
        task = json.load(f)
    agent_cfg = models.resolve(a.agent, "agent")
    agent_llm = models.make_llm(agent_cfg, a.base_url)
    run_dir = os.path.join(a.out, run_dir_name(task["task_id"], agent_cfg["name"]))
    log = EpisodeLogger(run_dir, live=not a.quiet)
    try:
        result = run_episode(task, agent_llm, max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                             agent_price=load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price")),
                             joint_planner=a.joint_planner)
    finally:
        log.close()
    with open(os.path.join(run_dir, "result.json"), "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, indent=1, default=str)
    m = result["metrics"]
    print(f"{result['end_reason']} after {result['agent_steps']} steps, {m['tool_calls']['total']} tool calls, "
          f"API cost ${m['cost_usd']['total']:.4f}{'' if m['cost_usd']['complete'] else ' (some calls unpriced)'}")
    if result["error"]:
        print("error:", result["error"])
    print(f"log: {os.path.join(run_dir, 'log.md')}")


if __name__ == "__main__":
    main()
