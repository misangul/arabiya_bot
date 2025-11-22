import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

from app.infra.settings import settings
from app.adapters.http_client import ChatHttpClient


WELCOME = (
    "Привет! Я бот-репетитор арабского языка для носителей русского.\n\n"
    "1) Выберите урок от 1 до 9 с помощью кнопок ниже.\n"
    "2) Я буду давать упражнения по лексике выбранного урока и проверять ваши ответы.\n"
    "В любой момент вы можете написать номер другого урока, чтобы переключиться."
)


def build_lessons_keyboard() -> ReplyKeyboardMarkup:
    """
    Простейшая клавиатура с кнопками 1–9 для выбора урока.
    """
    rows = [
        [KeyboardButton(text=str(i)) for i in range(1, 4)],
        [KeyboardButton(text=str(i)) for i in range(4, 7)],
        [KeyboardButton(text=str(i)) for i in range(7, 10)],
    ]
    return ReplyKeyboardMarkup(
        keyboard=rows,
        resize_keyboard=True,
        one_time_keyboard=False,
    )


async def main():
    bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()
    client = ChatHttpClient(settings.BACKEND_URL)
    lessons_kb = build_lessons_keyboard()

    @dp.message(CommandStart())
    async def on_start(msg: Message):
        uid = str(msg.from_user.id)
        try:
            # Сбрасываем историю диалога на бэкенде при /start
            await client.reset(uid)
        except Exception:
            # Не ломаем /start, если бэкенд временно недоступен
            pass

        await msg.answer(WELCOME, reply_markup=lessons_kb)

    @dp.message(F.text)
    async def on_text(msg: Message):
        uid = str(msg.from_user.id)
        text = (msg.text or "").strip()

        # Если пользователь прислал число 1–9, считаем, что он выбирает урок.
        lesson: int | None = None
        if text.isdigit():
            num = int(text)
            if 1 <= num <= 9:
                lesson = num

        try:
            data = await client.chat(
                model=settings.MODEL_NAME,
                user_id=uid,
                text=text,
                lesson=lesson,
            )
            content = data.get("content") or "(no content)"
            await msg.answer(content[:4000], reply_markup=lessons_kb)  # сохраняем клавиатуру
        except Exception:
            await msg.answer(
                "Извините, что-то пошло не так. Попробуйте ещё раз чуть позже."
            )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

