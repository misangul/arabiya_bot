from typing import Protocol


class LLMPort(Protocol):
    async def chat(self, *, model: str, messages: list[dict]) -> dict: ...


