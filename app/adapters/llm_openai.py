from openai import AsyncOpenAI


class OpenAILLM:
    """
    Outbound adapter implementing LLMPort using OpenAI-compatible API.
    """

    def __init__(self, base_url: str, api_key: str, timeout: float = 60.0):
        self.client = AsyncOpenAI(base_url=base_url, api_key=api_key, timeout=timeout)

    async def chat(self, *, model: str, messages: list[dict]) -> dict:
        resp = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            stream=False,
        )
        return resp.model_dump(exclude_none=True)


