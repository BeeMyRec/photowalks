# === Stage 4: Редактирование записей ===
# Project: PhotoWalks
from dataclasses import dataclass, field
from datetime import time as dtime


WALK_FIELDS = ("name", "district", "time_of_day", "duration")


@dataclass
class Walk:
    name: str
    district: str
    time_of_day: dtime
    duration: str
    id: str = field(default="walk_0001")

    def update(self, changes: dict) -> dict:
        allowed = {}
        for key, value in changes.items():
            if key in WALK_FIELDS:
                allowed[key] = value
        for key, value in allowed.items():
            setattr(self, key, value)
        return allowed

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "district": self.district,
            "time_of_day": self.time_of_day,
            "duration": self.duration,
        }


class WalkRepository:
    def __init__(self):
        self._walks: dict[str, Walk] = {}

    def add(self, walk: Walk) -> Walk:
        if walk.id in self._walks:
            raise ValueError(f"walk {walk.id} already exists")
        self._walks[walk.id] = walk
        return walk

    def get(self, walk_id: str) -> Walk | None:
        return self._walks.get(walk_id)

    def update(self, walk_id: str, changes: dict) -> dict | None:
        walk = self.get(walk_id)
        if walk is None:
            return None
        updated = walk.update(changes)
        if not updated:
            raise ValueError("no valid fields to update")
        return updated

    def list(self) -> list[Walk]:
        return list(self._walks.values())


def sample_usage() -> None:
    repo = WalkRepository()
    repo.add(Walk("Sunset by the river", "Downtown", dtime(18, 30), "45 min"))
    repo.add(Walk("Morning park loop", "Riverside", dtime(7, 0), "30 min"))
    repo.update("walk_0001", {"name": "Golden hour stroll", "duration": "60 min"})
    print(repo.get("walk_0001").to_dict())
    print(repo.update("missing", {"name": "ghost"}))
    try:
        repo.update("walk_0001", {"weather": "sunny"})
    except ValueError as err:
        print(err)
