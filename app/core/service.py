from .ports import LLMPort


class ChatOrchestrator:
    """
    Core application/service layer.
    Owns business flow for a chat turn; depends only on LLMPort (no HTTP/SDK).
    """

    def __init__(self, llm: LLMPort, system_prompt: str | None = None):
        self.llm = llm
        # Base, lesson-agnostic system prompt (role, language, general rules).
        self.system_prompt = system_prompt

    async def chat(
        self,
        *,
        model: str,
        messages: list[dict],
        lesson_prompt: str | None = None,
    ) -> dict:
        """
        Compose final message list:
        - base system prompt (common tutor instructions)
        - optional lesson-specific prompt (loaded from a per-lesson file)
        - conversation history + last user message
        """
        system_messages: list[dict] = []
        if self.system_prompt:
            system_messages.append({"role": "system", "content": self.system_prompt})
        if lesson_prompt:
            system_messages.append({"role": "system", "content": lesson_prompt})

        return await self.llm.chat(model=model, messages=system_messages + messages)


