"""
Multi-user simulator for the multi-person travel planning scenario.
Each instance simulates one user in the group chat.
"""

from typing import Dict, Any, List, Optional

from ..core.config import OpenAIConfig
from ..core.openai_client import OpenAIClient
from ..core.messages import SystemMessage, UserMessage, AssistantMessage, Message
from ..utils.multi_util import build_user_messages
from .multi_prompt import MULTI_USER_USER_SYSTEM_PROMPT


class MultiUserSimulator:
    """
    Simulates a single user in a multi-user travel planning group chat.
    
    Each user has their own system prompt (with user_preference embedded),
    and shares the same conversation context with all other participants.

    Model choice: this is the demanding role. The simulator has to stay in
    character, react to the group, and know when to compromise, so it MUST be a
    strong thinking model — a weak / non-thinking model degrades simulation
    quality badly. Thinking must stay ON (this work uses DeepSeek-V4-Flash).
    """

    def __init__(
        self,
        config: OpenAIConfig,
        user_name: str,
        user_preference: str,
        query: str,
        time: str = "",
        user_list_description: str = "",
        compromisable: bool = False,
    ):
        self.config = config
        self.client = OpenAIClient(config)
        self.user_name = user_name
        self.user_preference = user_preference
        self.query = query
        self.time = time
        self.user_list_description = user_list_description
        # When compromisable=True:
        #   - the user still speaks at their natural preference strength (must stays firm)
        #   - but they may yield when the Agent @-asks "can you accept X / drop Y"
        #   - they must not volunteer a compromise unless asked
        # The flag is mutable: when this user has exhausted their per-user
        # compromise quota, the orchestrator flips it to False and calls
        # `set_compromisable(False)` to rebuild the system prompt accordingly.
        self.compromisable = compromisable

        self.system_prompt = self._build_system_prompt()

    def set_compromisable(self, compromisable: bool) -> None:
        """Update compromisable flag and rebuild the system prompt.

        The system prompt is captured once at __init__; if the orchestrator
        mutates `self.compromisable` directly without calling this method,
        the live system prompt will be stale.
        """
        if self.compromisable == compromisable:
            return
        self.compromisable = compromisable
        self.system_prompt = self._build_system_prompt()

    def _build_system_prompt(self) -> str:
        """Build the system prompt for this user."""
        if self.compromisable:
            compromise_block = (
                "Your compromise attitude: willing to compromise.\n"
                "- You **still express your preferences at their true strength** (must-type preferences must still be stated in a firm tone; avoid giving way right from the start).\n"
                "- But when the Agent takes the initiative to @ you and asks a negotiating question such as 'can you accept X', 'can you give up X / switch to Y', "
                "'...can you make do with it', **you are inclined to agree to give way**:\n"
                "  - Even if what is asked about is a must preference you stated earlier, you can say you accept the Agent's proposal;\n"
                "  - Express it naturally, for example 'Alright then, we'll do it your way', 'OK, I'll give way on that', 'No problem, I can accept that';\n"
                "  - Do not give a long explanation every time; a brief agreement is enough.\n"
                "- **When the Agent has not taken the initiative to ask you, it is strictly forbidden to give up your own preferences on your own initiative** — "
                "do not suddenly say 'I've changed my mind' during free speaking."
            )
        else:
            compromise_block = (
                "Your compromise attitude: not willing to compromise.\n"
                "- Your must / reject-type preferences are your bottom line; even if the Agent @-mentions you and asks 'can you accept it', "
                "you must refuse clearly ('No, I said before that this one absolutely has to...').\n"
                "- On the weak tier (prefer / avoid) you may give way mildly when asked, but not on the strong tier."
            )

        return MULTI_USER_USER_SYSTEM_PROMPT.format(
            user_name=self.user_name,
            user_list_description=self.user_list_description,
            query=self.query,
            time=self.time,
            user_preference=self.user_preference,
            compromise_block=compromise_block,
        )

    @staticmethod
    def check_is_pass(text: str) -> bool:
        """Check if a user reply is the [pass] signal.

        `[pass]` is exclusively a user-side mechanism: the Agent has no
        pass option, so this check should only ever be applied to user
        outputs. The signal must be the *entire* (trimmed) message — a
        message containing extra text alongside `[pass]` is treated as a
        normal substantive reply, not a pass.
        """
        return text.strip() == "[pass]"

    def generate_response(
        self,
        conversation_history: List[Dict[str, Any]],
        is_being_mentioned: bool = False,
        extra_instruction: Optional[str] = None,
    ) -> str:
        """
        Generate a response during the free interaction phase.

        Message construction follows the OpenAI multi-turn convention from
        *this user's perspective*:
          - This user's own prior messages → AssistantMessage
          - All other participants' messages (Agent + other Users) merged
            into UserMessage entries with "RoleName: content" lines.
          - Agent intermediate reasoning and tool entries are skipped
            (Users never see tool details).

        This ensures the model sees its own prior utterances in the
        ``assistant`` role, reinforcing role consistency and preventing
        confusion about "who am I" in long conversations.

        Args:
            conversation_history: The global structured conversation history.
            is_being_mentioned: Whether this user was @mentioned and must reply directly.
            extra_instruction: Optional extra instruction to append to the user message.

        Returns:
            The user's response text.
        """
        system_content = self.system_prompt
        if is_being_mentioned:
            system_content += (
                "\n\n[Important reminder] You have just been @-mentioned, and you must answer the question directly. "
                "You cannot output [pass], and you cannot @ someone else."
            )

        # Build structured message list from this user's perspective
        history_messages = build_user_messages(
            conversation_history, self_role=self.user_name
        )

        # If extra_instruction is provided, append it to the last
        # UserMessage or create a new one.
        if extra_instruction and history_messages:
            last_msg = history_messages[-1]
            if isinstance(last_msg, UserMessage):
                existing_content = last_msg.content or ""
                history_messages[-1] = UserMessage(
                    content=existing_content + f"\n\n{extra_instruction}"
                )
            else:
                history_messages.append(
                    UserMessage(content=extra_instruction)
                )
        elif extra_instruction:
            history_messages.append(
                UserMessage(content=extra_instruction)
            )

        messages: List[Message] = [
            SystemMessage(content=system_content),
        ] + history_messages

        response, _ = self.client.generate_response(messages=messages)
        return (response.content or "").strip()
