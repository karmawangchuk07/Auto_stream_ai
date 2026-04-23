"""
Intent Detection — classifies user messages into Casual / Inquiry / High-Intent.
"""

from enum import Enum
from langchain_core.messages import SystemMessage, HumanMessage

from backend.config import llm


class Intent(str, Enum):
    CASUAL = "Casual"
    INQUIRY = "Inquiry"
    HIGH_INTENT = "High-Intent"


INTENT_SYSTEM_PROMPT = """You are an intent classifier for AutoStream.

Classify the user's LATEST message into exactly ONE:
Casual
Inquiry
High-Intent

Return ONLY the label.
"""


def classify_intent(user_message: str) -> Intent:
    messages = [
        SystemMessage(content=INTENT_SYSTEM_PROMPT),
        HumanMessage(content=user_message),
    ]

    result = llm.invoke(messages)
    raw = result.content.strip().lower()

    # ✅ STRONG NORMALIZATION
    if "high" in raw:
        return Intent.HIGH_INTENT
    elif "inquiry" in raw:
        return Intent.INQUIRY
    elif "casual" in raw:
        return Intent.CASUAL

    return Intent.CASUAL