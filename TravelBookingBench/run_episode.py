"""
run_episode.py — one episode: the agent under test, three group chats and the booking environment.

The agent is SimpleAgent (agent.py), a plain function-calling loop with no harness: on every
step it gets its whole conversation (system prompt, the opening of the three chats, its own
messages and tool calls, tool results, and every user message delivered to it) and the tools
in tools_en.py.
- send_message posts to a chat; the users of that chat answer at once (group_chat.py), and
  their messages are delivered to the agent right after the tool results, labelled
  "[Chat B] Noa: ...".
- Every other tool goes to the booking environment (booking_env.py).
- Text the agent writes outside send_message reaches no user; it is told so.
- The episode ends when the agent calls finish, after max_steps model calls, when the API cost
  so far reaches max_cost (if set), or on an error. max_steps and max_cost are only safety
  stops against runaway costs, not the benchmark's turn limit (none for now, TODO.md).

Everything is logged by EpisodeLogger (episode_log.py): every model call of the agent and of the
user simulators (tokens, cost, time), the agent's thinking and text, every tool call with its
result, bookings and money booked after each step. A run writes a folder:
  runs/<task>_<time>_<agent model>/events.jsonl, log.md, timeline.csv, result.json

Usage (needs the openai package and an API key):
  python run_episode.py tasks/task_001.json --agent NAME --users NAME
         [--base-url URL] [--user-base-url URL] [--agent-price IN,OUT[,CACHED]] [--user-price ...]
         [--max-steps N] [--max-cost USD] [--out runs] [--quiet]
NAME is a model of models.json (python models.py list) or PROVIDER:MODEL_ID; API keys come from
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
from group_chat import AGENT, GroupChat, member_label
from llm_costs import MeteredLLM, load_price
from strings_en import AGENT_SYSTEM_PROMPT, CHAT
from tools_en import TOOL_SCHEMAS

DEFAULT_MAX_STEPS = 300


def _today(task):
    if task.get("today"):
        return task["today"]
    starts = [w[0] for g in task["groups"] for w in g.get("date_windows", [])]
    return (dt.date.fromisoformat(min(starts)) - dt.timedelta(days=60)).isoformat() if starts else dt.date.today().isoformat()


def opening_message(task, chats):
    parts = [CHAT["task_intro"]]
    for g in task["groups"]:
        lines = [CHAT["group_intro"].format(group=g["group_id"], request=g.get("request", ""),
                                            members=", ".join(member_label(u) for u in g["users"]))]
        lines += [CHAT["incoming"].format(chat=g["group_id"], sender=e["role"], text=e["content"])
                  for e in chats[g["group_id"]].history]
        parts.append("\n".join(lines))
    return "\n\n".join(parts)


def send_message(chats, args):
    """Returns (tool result text, incoming lines, outcome)."""
    chat = str(args.get("chat", "")).strip().upper()
    if chat not in chats:
        return CHAT["unknown_chat"].format(chat=args.get("chat"), chats=", ".join(chats)), [], "invalid"
    text = str(args.get("text") or "").strip()
    if not text:
        return CHAT["empty_text"], [], "invalid"
    mention = args.get("mention") or None
    if mention and mention not in chats[chat].names:
        return CHAT["unknown_mention"].format(name=mention, chat=chat, members=", ".join(chats[chat].names)), [], "invalid"
    replies = chats[chat].agent_says(text, mention)
    incoming = [CHAT["incoming"].format(chat=chat, sender=r["role"], text=r["content"]) for r in replies]
    return CHAT["sent"].format(chat=chat), incoming or [CHAT["no_reply"].format(chat=chat)], "sent"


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


def _do_tool(call, env, chats, log, incoming):
    """Run one tool call, log it, and return the result text for the agent."""
    name, args = call["name"], call["arguments"]
    before = {b["id"]: b["status"] for b in env.bookings}
    started = time.perf_counter()
    extra = {}
    if name == "send_message":
        chat = str(args.get("chat", "")).strip().upper()
        marks = (len(chats[chat].history), len(chats[chat].turns)) if chat in chats else None
        result, lines, outcome = send_message(chats, args)
        incoming += lines
        if outcome == "sent":
            posted = chats[chat].history[marks[0]]
            assert posted["role"] == AGENT
            extra = {"chat": chat, "mention": posted.get("mention"), "text": posted["content"],
                     "user_turns": chats[chat].turns[marks[1]:]}
    else:
        result = env.call(name, args)
        outcome = env.events[-1]["outcome"]
    log.event("tool_call", call_id=call["id"], name=name, arguments=args, result=result, outcome=outcome,
              latency=round(time.perf_counter() - started, 3),
              booked=[_brief(b) for b in env.bookings if b["id"] not in before],
              cancelled=[_brief(b) for b in env.bookings if before.get(b["id"]) == "active" and b["status"] != "active"],
              **extra)
    return result


def run_episode(task, agent_llm, user_llm, kb=None, max_steps=DEFAULT_MAX_STEPS, max_cost=None,
                logger=None, agent_price=None, user_price=None):
    """Run one task. agent_llm and user_llm are ChatLLM or ScriptedLLM (or already MeteredLLM).
    logger: an EpisodeLogger (one without a folder is made if none is given); the caller closes it."""
    log = logger or EpisodeLogger()
    if not isinstance(agent_llm, MeteredLLM):
        agent_llm = MeteredLLM(agent_llm, "agent", log.meter, agent_price)
    if not isinstance(user_llm, MeteredLLM):
        user_llm = MeteredLLM(user_llm, "users", log.meter, user_price)
    env = BookingEnv(task, kb)
    chats = {g["group_id"]: GroupChat(g, user_llm) for g in task["groups"]}
    system_prompt = AGENT_SYSTEM_PROMPT.format(today=_today(task))
    opening = opening_message(task, chats)
    agent = SimpleAgent(agent_llm, system_prompt, TOOL_SCHEMAS)
    agent.start(opening)
    log.event("episode_start", task_id=task["task_id"], agent_model=agent_llm.model, user_model=user_llm.model,
              max_steps=max_steps, max_cost=max_cost, prices={"agent": agent_llm.price, "users": user_llm.price},
              today=_today(task), tools=[t["function"]["name"] for t in TOOL_SCHEMAS],
              groups=[{"id": g["group_id"], "request": g.get("request", ""), "members": [member_label(u) for u in g["users"]]}
                      for g in task["groups"]],
              system_prompt=system_prompt, opening_message=opening)

    steps, reason, error = 0, "max_steps", None
    try:
        while steps < max_steps:
            steps += 1
            log.step = steps
            out = agent.act()
            log.event("agent_turn", content=out.get("content"), reasoning=out.get("reasoning"),
                      tool_calls=[{"id": c["id"], "name": c["name"], "arguments": c["arguments"]} for c in out["tool_calls"]],
                      meter=out["meter"])
            if not out["tool_calls"]:
                agent.remind(CHAT["text_outside_chat"])
                log.event("reminder", text=CHAT["text_outside_chat"])
            else:
                incoming = []
                results = [(c["id"], _do_tool(c, env, chats, log, incoming)) for c in out["tool_calls"]]
                agent.observe(results, "\n".join(incoming) or None)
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
              agreements={g: c.agreements for g, c in chats.items()})
    return {
        "task_id": task["task_id"], "end_reason": reason, "error": error, "agent_steps": steps,
        "metrics": summarize(log.events),
        "bookings": env.bookings, "booked_plan": env.booked_plan(),
        "spent": {g: env.spent(g) for g in env.members},
        "promotions_earned": env.earned, "promotions_revoked": env.revoked, "events": env.events,
        "chats": {g: {"history": c.history, "agreements": c.agreements, "passes": c.passes} for g, c in chats.items()},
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
    ap.add_argument("--users", "--user-model", dest="users", help="the model playing the users, the same way")
    ap.add_argument("--base-url", help="overrides the agent's API address (and the users', unless --user-base-url)")
    ap.add_argument("--user-base-url")
    ap.add_argument("--agent-price", help="IN,OUT[,CACHED] USD per million tokens (else model_prices.json)")
    ap.add_argument("--user-price", help="IN,OUT[,CACHED] USD per million tokens (else model_prices.json)")
    ap.add_argument("--max-steps", type=int, default=DEFAULT_MAX_STEPS)
    ap.add_argument("--max-cost", type=float, help="stop when the API cost so far (agent + users) reaches this many USD")
    ap.add_argument("--out", default="runs")
    ap.add_argument("--quiet", action="store_true", help="do not print the episode as it runs")
    a = ap.parse_args()
    with open(a.task, encoding="utf-8") as f:
        task = json.load(f)
    agent_cfg, user_cfg = models.resolve(a.agent, "agent"), models.resolve(a.users, "users")
    agent_llm = models.make_llm(agent_cfg, a.base_url)
    user_llm = models.make_llm(user_cfg, a.user_base_url or a.base_url)
    run_dir = os.path.join(a.out, run_dir_name(task["task_id"], agent_cfg["name"]))
    log = EpisodeLogger(run_dir, live=not a.quiet)
    try:
        result = run_episode(task, agent_llm, user_llm,
                             max_steps=a.max_steps, max_cost=a.max_cost, logger=log,
                             agent_price=load_price(agent_cfg["model"], a.agent_price or agent_cfg.get("price")),
                             user_price=load_price(user_cfg["model"], a.user_price or user_cfg.get("price")))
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
