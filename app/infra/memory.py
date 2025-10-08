from collections import defaultdict
from typing import List, Dict

_store: Dict[str, List[dict]] = defaultdict(list)


def get_history(user_id: str) -> List[dict]:
    return _store[user_id]


def reset_history(user_id: str) -> None:
    _store.pop(user_id, None)


def append_turn(user_id: str, role: str, content: str, max_messages: int) -> None:
    hist = _store[user_id]
    hist.append({"role": role, "content": content})
    # Trim to last N messages
    if len(hist) > max_messages:
        _store[user_id] = hist[-max_messages:]


