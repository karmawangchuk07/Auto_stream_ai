from __future__ import annotations

from typing import Dict

from backend.state import AgentState, ConversationPhase


def create_initial_state() -> AgentState:
    return AgentState(
        messages=[],
        phase=ConversationPhase.CHATTING,
        intent=None,
        lead_name=None,
        lead_email=None,
        lead_platform=None,
        turn_count=0,
        context=None,
        last_response=None,
    )


SESSIONS: Dict[str, AgentState] = {}
