"""
LangGraph State Machine — FINAL STABLE VERSION
"""

import re
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, END

from backend.config import llm, MAX_HISTORY_TURNS
from backend.state import AgentState, ConversationPhase
from backend.intent import Intent, classify_intent
from backend.knowledge_base import retrieve_context
from backend.lead_capture import mock_lead_capture


# ---------------- MEMORY ----------------

def trim_history(messages):
    system_msgs = [m for m in messages if isinstance(m, SystemMessage)]
    non_system = [m for m in messages if not isinstance(m, SystemMessage)]
    trimmed = non_system[-(MAX_HISTORY_TURNS * 2):]
    return system_msgs + trimmed


# ---------------- NODE 1: INTENT ----------------

def node_classify_intent(state: AgentState):
    last_user_msg = ""

    for m in reversed(state["messages"]):
        if isinstance(m, HumanMessage):
            last_user_msg = m.content
            break

    intent = classify_intent(last_user_msg)
    context = retrieve_context(last_user_msg)

    phase = state.get("phase", ConversationPhase.CHATTING)

    if intent == Intent.HIGH_INTENT and phase == ConversationPhase.CHATTING:
        phase = ConversationPhase.LEAD_CAPTURE

    return {
        "intent": intent.value,
        "context": context,
        "phase": phase,
        "messages": [],
        "turn_count": state.get("turn_count", 0),
    }


# ---------------- NODE 2: EXTRACT ----------------

def node_extract_lead_info(state: AgentState):
    last_user_msg = ""

    for m in reversed(state["messages"]):
        if isinstance(m, HumanMessage):
            last_user_msg = m.content.strip()
            break

    lead_name = state.get("lead_name")
    lead_email = state.get("lead_email")
    lead_platform = state.get("lead_platform")

    # EMAIL
    email_match = re.search(r"[\w\.-]+@[\w\.-]+", last_user_msg)
    if email_match and not lead_email:
        lead_email = email_match.group(0)

    # NAME
    if not lead_name:
        name_match = re.search(r"(?:i am|i'm|my name is)\s+([A-Za-z ]+)", last_user_msg, re.I)
        if name_match:
            lead_name = name_match.group(1).strip()
        elif len(last_user_msg.split()) <= 3 and not email_match:
            lead_name = last_user_msg

    # PLATFORM
    platforms = ["youtube", "instagram", "tiktok", "linkedin"]
    if not lead_platform:
        for p in platforms:
            if p in last_user_msg.lower():
                lead_platform = p.capitalize()

    return {
        "lead_name": lead_name,
        "lead_email": lead_email,
        "lead_platform": lead_platform,
        "messages": [],
    }


# ---------------- NODE 3: RESPONSE ----------------

def node_generate_response(state: AgentState):
    history = trim_history(list(state["messages"]))
    phase = state.get("phase")

    # ---------------- STOP AFTER CAPTURE ----------------
    if phase == ConversationPhase.LEAD_CAPTURED:
        msg = f"Thanks {state.get('lead_name')}! Our team will contact you at {state.get('lead_email')} shortly."
        return {
            "messages": [AIMessage(content=msg)],
            "last_response": msg,
            "turn_count": state.get("turn_count", 0) + 1,
        }

    # ---------------- LEAD CAPTURE FLOW ----------------
    if phase == ConversationPhase.LEAD_CAPTURE:
        if not state.get("lead_name"):
            msg = "Great! Can I have your full name?"
        elif not state.get("lead_email"):
            msg = "Thanks! Could you share your email address?"
        elif not state.get("lead_platform"):
            msg = "Awesome. Which platform do you create content on (YouTube, Instagram, etc.)?"
        else:
            msg = "Thanks for the info! Processing your sign-up..."

        return {
            "messages": [AIMessage(content=msg)],
            "last_response": msg,
            "turn_count": state.get("turn_count", 0) + 1,
        }

    # ---------------- NORMAL LLM RESPONSE ----------------

    # Check if user is asking about pricing — return exact format
    last_user_msg = ""
    for m in reversed(state["messages"]):
        if isinstance(m, HumanMessage):
            last_user_msg = m.content.lower()
            break

    if any(kw in last_user_msg for kw in ["price", "pricing", "plan", "cost"]):
        msg = (
            "We have two pricing plans:\n\n"
            "1. AutoStream Basic Plan -- $29/month\n"
            "   - Up to 10 videos per month\n"
            "   - 720p resolution\n"
            "   - Email support (48-hour response)\n\n"
            "2. AutoStream Pro Plan -- $79/month\n"
            "   - Unlimited videos\n"
            "   - 4K resolution\n"
            "   - AI-powered captions\n"
            "   - Priority rendering\n"
            "   - Advanced analytics\n"
            "   - 24/7 live support"
        )
        return {
            "messages": [AIMessage(content=msg)],
            "last_response": msg,
            "turn_count": state.get("turn_count", 0) + 1,
        }
    system_prompt = f"""
You are AutoStream assistant.

Context:
{state.get("context", "")}

Answer ONLY using the provided context when relevant.
Do NOT make up pricing or policies.
Be concise.
"""

    messages = [SystemMessage(content=system_prompt)] + history
    result = llm.invoke(messages)

    return {
        "messages": [result],
        "last_response": result.content,
        "turn_count": state.get("turn_count", 0) + 1,
    }


# ---------------- NODE 4: CAPTURE ----------------

def node_capture_lead(state: AgentState):
    name = state["lead_name"]
    email = state["lead_email"]
    platform = state["lead_platform"]

    mock_lead_capture(name, email, platform)

    msg = AIMessage(content=f"Thanks {name}! Your details have been saved. Our team will reach out to {email} shortly to get you started with AutoStream. Welcome aboard!")

    return {
        "messages": [msg],
        "last_response": msg.content,
        "phase": ConversationPhase.LEAD_CAPTURED,
    }


# ---------------- ROUTING ----------------

def route_after_classify(state):
    if state["phase"] == ConversationPhase.LEAD_CAPTURE:
        return "extract"
    return "response"


def route_after_extract(state):
    # ✅ CRITICAL: DIRECT TO CAPTURE (SKIP RESPONSE)
    if state.get("lead_name") and state.get("lead_email") and state.get("lead_platform"):
        return "capture"
    return "response"


# ---------------- GRAPH ----------------

def build_graph():
    g = StateGraph(AgentState)

    g.add_node("intent", node_classify_intent)
    g.add_node("extract", node_extract_lead_info)
    g.add_node("response", node_generate_response)
    g.add_node("capture", node_capture_lead)

    g.set_entry_point("intent")

    g.add_conditional_edges("intent", route_after_classify)

    g.add_conditional_edges("extract", route_after_extract)

    g.add_edge("response", END)
    g.add_edge("capture", END)

    return g.compile()


graph = build_graph()