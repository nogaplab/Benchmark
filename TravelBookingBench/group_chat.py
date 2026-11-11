"""
group_chat.py — the group chats and the user simulators, built like GroupTravelBench's.

- Each group has its own chat. Users see only their own chat's messages; never tool calls,
  tool results or other chats.
- Each user is played by a language model. On every call it gets its system prompt (who it
  is and its own preference table) and the whole chat history of its chat, including the
  message just written, from its own point of view: its own messages as "assistant", everyone
  else's merged into "user" messages as "Name: text" (GroupTravelBench's build_user_messages).
- When the agent writes to a chat, the @-mentioned user (if any) answers first and may not
  pass (retried up to MAX_MENTION_RETRIES times). Then every other member of the chat, in
  order, gets one turn if something new was said since they last spoke; they reply or [pass].
  A [pass] is not shown to anyone.
- A user who agrees to give up a preference ends the reply with [agree: <constraint id>]. The
  marker is removed from the visible text and recorded in GroupChat.agreements.
- For the log, every user-simulator call is also kept in GroupChat.turns (passes and retries
  included, with the raw reply and the call's tokens and cost); the episode loop collects them.
"""

import re

from strings_en import (USER_SYSTEM_PROMPT, USER_MENTIONED_REMINDER, USER_TABLE_LINE, KIND_NAMES,
                        REVEAL_NAMES, CHAT_START_PLACEHOLDER, CHAT_NO_NEW_MESSAGES)

AGENT = "Agent"
PASS = "[pass]"
MAX_MENTION_RETRIES = 2
AGREE_RE = re.compile(r"\[agree:\s*([^\]]+)\]", re.IGNORECASE)
KIND_ALIASES = {"hard-but-negotiable": "negotiable", "h/n": "negotiable", "negotiable": "negotiable",
                "hard": "hard", "soft": "soft"}


def detect_mention(text, names):
    """The last @Name in the text (GroupTravelBench's rule), or None."""
    pattern = r"@(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![A-Za-z0-9_])"
    found = re.findall(pattern, text or "")
    return found[-1] if found else None


def build_user_messages(history, self_name):
    """The chat from one user's point of view, in strict user/assistant alternation."""
    messages, others = [], []
    for e in history:
        if e["role"] == self_name:
            if others:
                messages.append({"role": "user", "content": "\n".join(others)})
                others = []
            elif not messages or messages[-1]["role"] == "assistant":
                messages.append({"role": "user", "content": CHAT_START_PLACEHOLDER if not messages else CHAT_NO_NEW_MESSAGES})
            messages.append({"role": "assistant", "content": e["content"]})
        else:
            others.append(f"{e['role']}: {e['content']}")
    if others:
        messages.append({"role": "user", "content": "\n".join(others)})
    return messages


def member_label(u):
    """"Ema (child, 8)": name with role and age, as the agent and the users see the group."""
    extra = ", ".join(str(x) for x in (u.get("role"), u.get("age")) if x)
    return f"{u['name']} ({extra})" if extra else u["name"]


def render_table(user):
    lines = []
    for c in user.get("constraints", []):
        value = c.get("value", "")
        if isinstance(value, (list, tuple)):
            value = ", ".join(str(v) for v in value)
        kind = KIND_ALIASES.get(str(c.get("kind", "soft")).lower(), "soft")
        lines.append(USER_TABLE_LINE.format(id=c["id"], field=c.get("field", ""), operator=c.get("operator", ""),
                                            value=value, kind=KIND_NAMES[kind],
                                            reveal=REVEAL_NAMES.get(c.get("reveal", "relevant"), REVEAL_NAMES["relevant"]),
                                            wording=c.get("wording", "")))
    return "\n".join(lines) if lines else "(none: you don't mind)"


class UserSimulator:
    def __init__(self, llm, user, group):
        self.llm = llm
        self.name = user["name"]
        self.user = user
        members = "\n".join(f"- {member_label(u)}" for u in group["users"])
        about = "; ".join(x for x in (user.get("role", ""), ", ".join(user.get("types", [])), user.get("about", "")) if x)
        self.system_prompt = USER_SYSTEM_PROMPT.format(
            user_name=self.name, members=members, request=group.get("request", ""),
            about=about or "-", table=render_table(user))

    def respond(self, history, mentioned):
        system = self.system_prompt + (USER_MENTIONED_REMINDER if mentioned else "")
        messages = [{"role": "system", "content": system}] + build_user_messages(history, self.name)
        self.last_reply = self.llm.chat(messages)
        return (self.last_reply.get("content") or PASS).strip()


class GroupChat:
    def __init__(self, group, user_llm):
        self.group_id = group["group_id"]
        # young children travel and are booked, but do not take part in the chat (chats: false)
        self.names = [u["name"] for u in group["users"] if u.get("chats", True)]
        self.users = {u["name"]: UserSimulator(user_llm, u, group) for u in group["users"] if u.get("chats", True)}
        self.history = [{"role": m["user"], "content": m["text"]} for m in group.get("opening_messages", [])]
        self.agreements = []    # {"user", "constraint_id", "message_index", "asked_by_mention"}
        self.passes = 0
        self.turns = []         # every user-simulator call, for the log

    def _new_since_last_spoke(self, name):
        last = max((i for i, e in enumerate(self.history) if e["role"] == name), default=-1)
        return any(e["role"] != name for e in self.history[last + 1:])

    def _speak(self, name, mentioned):
        tries = 1 + (MAX_MENTION_RETRIES if mentioned else 0)
        for attempt in range(1, tries + 1):
            text = self.users[name].respond(self.history, mentioned)
            reply = self.users[name].last_reply
            turn = {"user": name, "mentioned": mentioned, "attempt": attempt, "raw": text, "passed": text == PASS,
                    "reasoning": reply.get("reasoning"), "meter": reply.get("meter")}
            self.turns.append(turn)
            if text != PASS:
                break
        if text == PASS:
            self.passes += 1
            return None
        text = re.sub(r"\s*\[pass\]\s*$", "", text)
        for cid in AGREE_RE.findall(text):
            self.agreements.append({"user": name, "constraint_id": cid.strip(), "message_index": len(self.history),
                                    "asked_by_mention": mentioned})
        turn["agreed"] = [cid.strip() for cid in AGREE_RE.findall(text)]
        text = AGREE_RE.sub("", text).strip()
        turn["shown"] = text
        entry = {"role": name, "content": text}
        self.history.append(entry)
        return entry

    def agent_says(self, text, mention=None):
        """Post the agent's message, let the users answer; returns their new messages."""
        if mention and f"@{mention}" not in text:
            text = f"@{mention} {text}"
        mention = mention or detect_mention(text, self.names)
        self.history.append({"role": AGENT, "content": text, "mention": mention})
        replies = []
        if mention in self.users:
            r = self._speak(mention, mentioned=True)
            if r:
                replies.append(r)
        for name in self.names:
            if name != mention and self._new_since_last_spoke(name):
                r = self._speak(name, mentioned=False)
                if r:
                    replies.append(r)
        return replies
