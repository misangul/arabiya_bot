from fastapi import APIRouter, HTTPException, Query
from app.core.service import ChatOrchestrator
from app.core.schemas import ChatRequest, ChatResponse
from app.infra.memory import get_history, append_turn, reset_history
from app.infra.settings import settings


def build_router(orchestrator: ChatOrchestrator) -> APIRouter:
    router = APIRouter()

    @router.get("/healthz")
    async def healthz():
        return {"ok": True}

    @router.post("/reset")
    async def reset(user_id: str = Query(...)):
        reset_history(user_id)
        return {"cleared": True}

    @router.post("/chat", response_model=ChatResponse)
    async def chat(req: ChatRequest):
        try:
            # Compose conversation: prior history + the new user message
            history = list(get_history(req.user_id))  # copy
            if not req.messages:
                raise HTTPException(status_code=422, detail="messages must be non-empty")
            new_user_msg = {"role": "user", "content": req.messages[-1].content}
            messages = history + [new_user_msg]

            # Call orchestrator (adds system prompt if configured)
            raw = await orchestrator.chat(model=req.model, messages=messages)

            # Normalize provider response
            choice = (raw.get("choices") or [{}])[0]
            content = (choice.get("message") or {}).get("content") or ""
            usage = raw.get("usage")

            # Persist to in-memory history
            append_turn(req.user_id, "user", new_user_msg["content"], settings.MEMORY_MAX_MESSAGES)
            append_turn(req.user_id, "assistant", content, settings.MEMORY_MAX_MESSAGES)

            return {"content": content, "usage": usage}
        except HTTPException:
            raise
        except Exception:
            # Generic error (no internals leaked)
            raise HTTPException(status_code=502, detail="Upstream error")

    return router


