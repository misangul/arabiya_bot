from fastapi import FastAPI
from pathlib import Path

from app.infra.settings import settings
from app.adapters.llm_openai import OpenAILLM
from app.core.service import ChatOrchestrator
from app.adapters.http_fastapi import build_router


def load_system_prompt(path: str) -> str:
    p = Path(path) / "system.v1.txt"
    return p.read_text(encoding="utf-8") if p.exists() else ""


def create_app() -> FastAPI:
    app = FastAPI(title="tgchat-core")
    llm = OpenAILLM(base_url=settings.OPENAI_BASE_URL, api_key=settings.OPENAI_API_KEY)
    orchestrator = ChatOrchestrator(llm=llm, system_prompt=load_system_prompt(settings.PROMPTS_DIR))
    app.include_router(build_router(orchestrator))
    return app


app = create_app()


