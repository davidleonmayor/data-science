from pydantic import BaseModel
from typing import Optional


class ChatRequest(BaseModel):
    content: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    content: str
    session_id: str
    role: str = "assistant"
