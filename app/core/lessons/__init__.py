from pathlib import Path

from app.infra.settings import settings


def load_lesson_prompt(lesson: int) -> str | None:
    """
    Load raw vocabulary for a lesson from text file and wrap it into
    a short Russian instruction for the LLM.

    File naming convention:
        LESSONS_DIR / f"lesson{lesson}.txt"
    where each line is typically "арабское_слово - русский перевод".
    """
    base = Path(settings.LESSONS_DIR)
    path = base / f"lesson{lesson}.txt"
    if not path.exists():
        return None

    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return None

    return (
        f"Текущий урок: {lesson}.\n"
        "Вот список словарных пар арабский — русский, по которым нужно строить упражнения "
        "и проверять ответы для этого урока:\n"
        f"{text}\n\n"
        "Сгенерируй интересные и разнообразные упражнения ТОЛЬКО на основе этих слов и простых предлогов.\n"
        "Важно:\n"
        "- Выдавай по ОДНОМУ упражнению за раз.\n"
        "- Не ограничивайся простым переводом одного слова; делай мини‑предложения, короткие ситуации, выбор из вариантов и т.п.\n"
        "- В арабских словах в упражнениях старайся ставить огласовки.\n"
        "- Чередуй форматы заданий, чтобы пользователю было весело и не однообразно.\n"
    )



