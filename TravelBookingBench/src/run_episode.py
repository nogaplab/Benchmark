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
- Text the agent writes outside tool calls reaches nobody; it is told so, with the time.
- The time the agent takes to think and write each message passes in the benchmark before the message's
  calls run, and every response shows the time (clock.py; user, 2026-12-01). Calls of one message that can
  run at the same time run as one batch, the others one at a time (the mix, clock.batches).
- Provider cancellations (booking_env.py, provider_events; 2026-12-03) come with the result of a tool call,
  ask_to_give_up included, or with finish, which then does not end the episode.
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
         [--no-container]
A NAME of a harness provider (e.g. opus-high-cc: Claude Code in a container) runs the whole harness as the agent,
through harness_agent.py; --no-container is its check mode without Docker (not for results).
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

import clock
from agent import SimpleAgent
from booking_env import BookingEnv
from episode_log import EpisodeLogger, summarize
from llm_costs import MeteredLLM, load_price
from strings_en import AGENT_SYSTEM_PROMPT, AGENT_VIEW
from tools_en import CHECK_SCHEMA, JOINT_PLAN_SCHEMA, TOOL_SCHEMAS
import checker as trip_checker
from travellers import Travellers, member_label

DEFAULT_MAX_STEPS = 80   # user, 2026-12-21 (was 60 from 2026-11-13, 40 from 2026-11-12, 300 before)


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


PARALLEL_TOOLS = "searches, planning, ask_to_give_up, list_bookings,"


def system_prompt_for(task, checker=False):
    ids = [g["group_id"] for g in task["groups"]]
    text = _for_groups(AGENT_SYSTEM_PROMPT, PROMPT_GROUPS, ids,
                       lambda n, names: f"{n} groups of travellers at the same time (groups {names})").format(
                           now=clock.show(clock.start(task)))
    if checker:     # check_trips runs at the same time as its neighbours, like the other calls that change nothing
        if PARALLEL_TOOLS not in text:
            raise ValueError("the agent's prompt no longer lists the calls that run at the same time; update run_episode.py")
        text = text.replace(PARALLEL_TOOLS, "searches, planning, ask_to_give_up, check_trips, list_bookings,")
    return text


def tools_for(task, joint_planner=False, checker=False):
    """The tool definitions with the task's group ids in every "group" enum (A, B, C in tools_en.py);
    joint_planner: also plan_trips_together (2026-11-26), placed right after plan_trip; checker: also check_trips
    (checker.py, 2026-12-03), right after list_bookings."""
    ids = [g["group_id"] for g in task["groups"]]
    schemas = TOOL_SCHEMAS
    if joint_planner:
        k = next(i for i, t in enumerate(schemas) if t["function"]["name"] == "plan_trip") + 1
        schemas = schemas[:k] + [JOINT_PLAN_SCHEMA] + schemas[k:]
    if checker:
        k = next(i for i, t in enumerate(schemas) if t["function"]["name"] == "list_bookings") + 1
        schemas = schemas[:k] + [CHECK_SCHEMA] + schemas[k:]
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
                                  "discount_code", "discount", "earned", "booked_at", "free_until", "cancelled_at",
                                  "missed_free_cancellation", "discount_taken_back", "cancelled_by_provider")}


def _state(env, log):
    spent = {}
    for g in env.members:
        active, fees, _ = env.spent(g)
        spent[g] = {"active": active, "fees": fees, "total": round(active + fees, 2)}
    active = {g: sum(b["group"] == g and b["status"] == "active" for b in env.bookings) for g in env.members}
    return {"spent": spent, "active_bookings": active, "clock": clock.show(env.now), "meter": log.meter.snapshot()}


def _start_tool(call, env, travellers, alone, checker=False):
    """Run one tool call without moving the clock. Returns its record (as BookingEnv.start_call) and what else
    the log has about it."""
    name, args = call["name"], call["arguments"]
    before = {b["id"]: b["status"] for b in env.bookings}
    taken_back = len(env.taken_back)
    started = time.perf_counter()
    extra = {}
    if name == "ask_to_give_up" and not env.finished:
        text, outcome, give_up = travellers.ask(args)
        record = {"result": text, "outcome": outcome, **env.span(clock.call_minutes(name, args))}
        env.after_call(record)      # counts for the provider events, whose notices may come with it (2026-12-03)
        extra = {"give_up": give_up}
    elif name == "check_trips" and checker and not env.finished:
        # here, not in the booking environment: it needs the travellers' agreements (checker.py, 2026-12-03)
        text = trip_checker.check(env.task, env.kb, env, travellers, (args or {}).get("group"))
        record = {"result": text, "outcome": "checked", **env.span(clock.call_minutes(name, args))}
        env.after_call(record)
    else:
        record = env.start_call(name, args, alone=alone)
    return record, dict(latency=round(time.perf_counter() - started, 3), taken_back=env.taken_back[taken_back:],
                        booked=[_brief(b) for b in env.bookings if b["id"] not in before],
                        cancelled=[_brief(b) for b in env.bookings if before.get(b["id"]) == "active" and b["status"] != "active"],
                        **extra)


def _do_batch(batch, env, travellers, log, alone, checker=False):
    """Run the calls of one batch (clock.batches), which all start at the same time, log them, and return
    [(call id, result text for the agent)]."""
    ran = []
    try:
        for call in batch:
            ran.append((call, *_start_tool(call, env, travellers, alone, checker)))
    finally:                    # also when a call crashes: the calls before it are still logged
        env.end_batch([record for _, record, _ in ran])
        for call, record, fields in ran:
            log.event("tool_call", call_id=call["id"], name=call["name"], arguments=call["arguments"],
                      result=record["result"], outcome=record["outcome"],
                      clock={k: record[k] for k in ("minutes", "started", "ended")},
                      **({"provider_events": record["provider_events"]} if record.get("provider_events") else {}), **fields)
    return [(call["id"], record["result"]) for call, record, _ in ran]


def run_episode(task, agent_llm, kb=None, max_steps=DEFAULT_MAX_STEPS, max_cost=None, logger=None, agent_price=None,
                joint_planner=False, checker=False):
    """Run one task. agent_llm is a ChatLLM, ClaudeCodeLLM or ScriptedLLM (or already a MeteredLLM).
    logger: an EpisodeLogger (one without a folder is made if none is given); the caller closes it.
    checker: also give the agent check_trips (checker.py, 2026-12-03)."""
    log = logger or EpisodeLogger()
    if not isinstance(agent_llm, MeteredLLM):
        agent_llm = MeteredLLM(agent_llm, "agent", log.meter, agent_price)
    env = BookingEnv(task, kb, joint_planner=joint_planner)
    travellers = Travellers(task)
    system_prompt = system_prompt_for(task, checker)
    opening = opening_message(task)
    tools = tools_for(task, joint_planner, checker)
    agent = SimpleAgent(agent_llm, system_prompt, tools)
    agent.start(opening)
    log.event("episode_start", task_id=task["task_id"], agent_model=agent_llm.model,
              max_steps=max_steps, max_cost=max_cost, prices={"agent": agent_llm.price},
              today=clock.today(task), clock_start=clock.show(env.now), tools=[t["function"]["name"] for t in tools],
              groups=[{"id": g["group_id"], "request": g.get("request", ""), "members": [member_label(u) for u in g["users"]]}
                      for g in task["groups"]],
              system_prompt=system_prompt, opening_message=opening)

    steps, reason, error = 0, "max_steps", None
    try:
        while max_steps is None or steps < max_steps:
            steps += 1
            log.step = travellers.step = steps
            out = agent.act()
            thinking = env.think(out["meter"]["reply_seconds"])
            log.event("agent_turn", content=out.get("content"), reasoning=out.get("reasoning"),
                      tool_calls=[{"id": c["id"], "name": c["name"], "arguments": c["arguments"]} for c in out["tool_calls"]],
                      meter=out["meter"], clock=thinking)
            if not out["tool_calls"]:
                reminder = env.respond(AGENT_VIEW["text_outside_tools"])
                agent.remind(reminder)
                log.event("reminder", text=reminder)
            else:
                alone = len(out["tool_calls"]) == 1
                agent.observe([result for batch in clock.batches(out["tool_calls"])
                               for result in _do_batch(batch, env, travellers, log, alone, checker)])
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
              discounts_taken_back=env.taken_back, agreements=travellers.agreements,
              provider_events=env.provider_events)
    return {
        "task_id": task["task_id"], "end_reason": reason, "error": error, "agent_steps": steps,
        "metrics": summarize(log.events),
        "bookings": env.bookings, "booked_plan": env.booked_plan(),
        "spent": {g: env.spent(g) for g in env.members},
        "promotions_earned": env.earned, "promotions_revoked": env.revoked,
        "discounts_taken_back": env.taken_back, "clock": {"start": clock.show(clock.start(task)), "end": clock.show(env.now),
                                                        "thinking_seconds": env.thinking_seconds},
        "events": env.events,
        "agreements": travellers.agreements, "give_up_requests": travellers.requests,
        "provider_events": env.provider_events,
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
    ap.add_argument("--checker", action="store_true",
                    help="also give the agent check_trips: whether the trips booked so far are acceptable (2026-12-03)")
    ap.add_argument("--no-container", action="store_true",
                    help="harness agents only: a check of the plumbing without Docker, with no built-in tool (harness_agent.py)")
    a = ap.parse_args()
    with open(a.task, encoding="utf-8") as f:
        task = json.load(f)
    agent_cfg = models.resolve(a.agent, "agent")
    if agent_cfg.get("harness"):
        models.load_env()       # the harness's login for the container (harness_agent.py)
    agent_llm = None if agent_cfg.get("harness") else models.make_llm(agent_cfg, a.base_url)
    label = agent_cfg["name"] + ("-nocontainer" if agent_cfg.get("harness") and a.no_container else "")
    run_dir = os.path.join(a.out, run_dir_name(task["task_id"], label))
    log = EpisodeLogger(run_dir, live=not a.quiet)
    price = load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price"))
    try:
        if agent_cfg.get("harness"):
            if a.checker:
                raise SystemExit("--checker is not built for harness agents (harness_agent.py) yet")
            from harness_agent import run_harness_episode
            result = run_harness_episode(task, agent_cfg, max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                                         agent_price=price, joint_planner=a.joint_planner, local=a.no_container)
        else:
            result = run_episode(task, agent_llm, max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                                 agent_price=price, joint_planner=a.joint_planner, checker=a.checker)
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
