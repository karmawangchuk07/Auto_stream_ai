"""
State definitions — AgentState TypedDict and ConversationPhase enum.
"""

import operator
from enum import Enum
from typing import Annotated, TypedDict, Sequence, Optional

from langchain_core.messages import BaseMessage


class ConversationPhase(str, Enum):
    CHATTING = "chatting"
    LEAD_CAPTURE = "lead_capture"
    LEAD_CAPTURED = "lead_captured"


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    phase: ConversationPhase
    intent: Optional[str]
    lead_name: Optional[str]
    lead_email: Optional[str]
    lead_platform: Optional[str]   
    turn_count: int
    context: Optional[str]
    last_response: Optional[str]