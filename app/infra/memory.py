from collections import defaultdict
from typing import List, Dict, Optional

_store: Dict[str, List[dict]] = defaultdict(list)
_lesson_store: Dict[str, int] = {}


def get_history(user_id: str) -> List[dict]:
    return _store[user_id]


def reset_history(user_id: str) -> None:
    _store.pop(user_id, None)
    _lesson_store.pop(user_id, None)


def append_turn(user_id: str, role: str, content: str, max_messages: int) -> None:
    hist = _store[user_id]
    hist.append({"role": role, "content": content})
    # Trim to last N messages
    if len(hist) > max_messages:
        _store[user_id] = hist[-max_messages:]


def set_lesson(user_id: str, lesson: int) -> None:
    """
    Remember the current lesson for a user (e.g. 1–9).
    """
    _lesson_store[user_id] = lesson


def get_lesson(user_id: str) -> Optional[int]:
    return _lesson_store.get(user_id)


