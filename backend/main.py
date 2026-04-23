from __future__ import annotations

from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import HumanMessage

from backend.graph import graph
from backend.lead_capture import mock_lead_capture
from backend.state import ConversationPhase
from backend.schemas import ChatRequest, ChatResponse, CollectedFields, LeadRequest, LeadResponse
from backend.session_store import SESSIONS, create_initial_state

app = FastAPI(title="ServiceHive AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def normalize_intent(raw_intent: str | None) -> str:
    normalized = (raw_intent or "").strip().lower()
    if "high" in normalized:
        return "high_intent"
    if "inquiry" in normalized:
        return "inquiry"
    return "greeting"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    session_id = payload.session_id or str(uuid4())
    state = SESSIONS.get(session_id, create_initial_state())

    state["messages"] = list(state["messages"]) + [HumanMessage(content=message)]
    result = graph.invoke(state)
    state.update(result)
    SESSIONS[session_id] = state

    lead_required = (
        state.get("phase") == ConversationPhase.LEAD_CAPTURE
        and not (state.get("lead_name") and state.get("lead_email") and state.get("lead_platform"))
    )

    return ChatResponse(
        reply=state.get("last_response") or "",
        intent=normalize_intent(state.get("intent")),
        lead_required=lead_required,
        session_id=session_id,
        collected_fields=CollectedFields(
            name=state.get("lead_name"),
            email=state.get("lead_email"),
            platform=state.get("lead_platform"),
        ),
    )


@app.post("/lead", response_model=LeadResponse)
def lead(payload: LeadRequest) -> LeadResponse:
    mock_lead_capture(payload.name, payload.email, payload.platform)

    if payload.session_id and payload.session_id in SESSIONS:
        state = SESSIONS[payload.session_id]
        state["lead_name"] = payload.name
        state["lead_email"] = payload.email
        state["lead_platform"] = payload.platform
        state["phase"] = ConversationPhase.LEAD_CAPTURED
        SESSIONS[payload.session_id] = state

    return LeadResponse(status="captured", message="Lead captured successfully")
