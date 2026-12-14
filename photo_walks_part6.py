# === Stage 6: Генерация идентификаторов ===
# Project: PhotoWalks
from __future__ import annotations


PROJECT_PREFIX = "pw"


def generate_id(length: int = 12) -> str:
    alphabet = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789"
    )
    while True:
        candidate = "".join(alphabet[_randint(0, len(alphabet) - 1)] for _ in range(length))
        if not _is_taken(candidate):
            return candidate


def make_walk_id(name: str, length: int = 12) -> str:
    base = name.strip().lower().replace(" ", "").replace("-", "")
    if not base:
        base = "walk"
    candidate = f"{PROJECT_PREFIX}-{base}-{generate_id(length)}"
    if _is_taken(candidate):
        candidate += _next_suffix()
    return candidate


def make_point_id(location: str, length: int = 12) -> str:
    base = location.strip().lower().replace(" ", "").replace(",", "")
    if not base:
        base = "point"
    return f"{PROJECT_PREFIX}-pt-{base}-{generate_id(length)}"


def _is_taken(candidate: str) -> bool:
    return candidate in _taken_ids


def _next_suffix() -> str:
    counter = 1
    while True:
        suffix = str(counter)
        candidate = f"{PROJECT_PREFIX}-walk-{generate_id(8)}-{suffix}"
        if not _is_taken(candidate):
            return suffix


_taken_ids: set[str] = set()


def register_id(candidate: str) -> None:
    _taken_ids.add(candidate)


def clear_ids() -> None:
    _taken_ids.clear()
