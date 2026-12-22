# === Stage 14: Избранное ===
# Project: PhotoWalks
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class PhotoWalk:
    name: str
    district: str
    time_of_day: str
    duration_minutes: int
    favorite: bool = False
    favorite_added_at: Optional[int] = None
    favorite_reason: Optional[str] = None

    def is_favorite(self) -> bool:
        return self.favorite

    def add_favorite(self, reason: Optional[str] = None) -> None:
        if self.favorite:
            return
        self.favorite = True
        self.favorite_added_at = int(time.time())
        self.favorite_reason = reason

    def remove_favorite(self) -> None:
        if not self.favorite:
            return
        self.favorite = False
        self.favorite_added_at = None
        self.favorite_reason = None


class FavoriteStore:
    def __init__(self) -> None:
        self.favorites: Dict[str, PhotoWalk] = {}

    def add_favorite(self, walk: PhotoWalk) -> None:
        self.favorites[walk.name] = walk

    def remove_favorite(self, walk: PhotoWalk) -> None:
        self.favorites.pop(walk.name, None)

    def is_favorite(self, walk: PhotoWalk) -> bool:
        return walk.name in self.favorites

    def get_favorite(self, walk: PhotoWalk) -> Optional[PhotoWalk]:
        return self.favorites.get(walk.name)

    def list_favorites(self) -> List[PhotoWalk]:
        return list(self.favorites.values())


def format_favorite_summary(store: FavoriteStore) -> str:
    favorites = store.list_favorites()
    if not favorites:
        return "No favorite walks yet."
    lines: List[str] = ["Favorite walks:"]
    for walk in favorites:
        reason = walk.favorite_reason
        reason_text = f" ({reason})" if reason else ""
        lines.append(f"- {walk.name} [{walk.district}] added at {walk.favorite_added_at}{reason_text}")
    return "\n".join(lines)
