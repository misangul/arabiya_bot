from pydantic import BaseModel
from typing import Literal, List, Optional, Dict, Any

Role = Literal["system", "user", "assistant"]


class Message(BaseModel):
    role: Role
    content: str


class ChatRequest(BaseModel):
    model: str
    user_id: str
    messages: List[Message]
    # Optional lesson number; if provided, backend will load per-lesson vocabulary
    # and update the user's current lesson state.
    lesson: Optional[int] = None


class ChatResponse(BaseModel):
    content: str
    usage: Optional[Dict[str, Any]] = None


