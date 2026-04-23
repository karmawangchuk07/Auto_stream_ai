from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal


PlatformType = Literal["YouTube", "Instagram", "TikTok"]


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    session_id: Optional[str] = None


class CollectedFields(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    platform: Optional[str] = None


class ChatResponse(BaseModel):
    reply: str
    intent: Literal["greeting", "inquiry", "high_intent"]
    lead_required: bool
    session_id: str
    collected_fields: CollectedFields


class LeadRequest(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    platform: PlatformType
    session_id: Optional[str] = None


class LeadResponse(BaseModel):
    status: Literal["captured"]
    message: str
