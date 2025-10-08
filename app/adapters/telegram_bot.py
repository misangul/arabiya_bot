import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from app.infra.settings import settings
from app.adapters.http_client import ChatHttpClient

WELCOME = "Welcome! Your chat history has been reset. Send me a message."


async def main():
    bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()
    client = ChatHttpClient(settings.BACKEND_URL)

    @dp.message(CommandStart())
    async def on_start(msg: Message):
        uid = str(msg.from_user.id)
        try:
            await client.reset(uid)
        except Exception:
            pass
        await msg.answer(WELCOME)

    @dp.message(F.text)
    async def on_text(msg: Message):
        uid = str(msg.from_user.id)
        text = msg.text
        try:
            data = await client.chat(model=settings.MODEL_NAME, user_id=uid, text=text)
            content = data.get("content") or "(no content)"
            await msg.answer(content[:4000])  # Telegram message length safety
        except Exception:
            await msg.answer("Sorry, something went wrong. Please try again.")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


