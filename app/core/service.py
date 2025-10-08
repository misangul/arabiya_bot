from .ports import LLMPort


class ChatOrchestrator:
    """
    Core application/service layer.
    Owns business flow for a chat turn; depends only on LLMPort (no HTTP/SDK).
    """

    def __init__(self, llm: LLMPort, system_prompt: str | None = None):
        self.llm = llm
        self.system_prompt = system_prompt

    async def chat(self, *, model: str, messages: list[dict]) -> dict:
        if self.system_prompt:
            messages = [{"role": "system", "content": self.system_prompt}] + messages
        return await self.llm.chat(model=model, messages=messages)


