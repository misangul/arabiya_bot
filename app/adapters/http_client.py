import httpx


class ChatHttpClient:
    """
    Tiny async client the Telegram bot uses to call our FastAPI backend.
    """

    def __init__(self, base_url: str, timeout: float = 30.0):
        self._client = httpx.AsyncClient(base_url=base_url, timeout=timeout)

    async def reset(self, user_id: str) -> None:
        r = await self._client.post("/reset", params={"user_id": user_id})
        r.raise_for_status()

    async def chat(self, *, model: str, user_id: str, text: str, lesson: int | None = None) -> dict:
        payload = {
            "model": model,
            "user_id": user_id,
            "messages": [{"role": "user", "content": text}],
        }
        if lesson is not None:
            payload["lesson"] = lesson
        r = await self._client.post("/chat", json=payload)
        r.raise_for_status()
        return r.json()


