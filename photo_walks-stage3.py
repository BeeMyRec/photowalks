# === Stage 3: Хранилище в памяти ===
# Project: PhotoWalks
from typing import Dict, Optional


class Walk:
    """A photo walk: a named outing in a district at a given time of day."""

    def __init__(self, walk_id: str, name: str, district: str,
                 time_of_day: str, duration: int) -> None:
        self.walk_id = walk_id
        self.name = name
        self.district = district
        self.time_of_day = time_of_day
        self.duration = duration

    def __repr__(self) -> str:
        return (f"Walk(walk_id={self.walk_id!r}, name={self.name!r}, "
                f"district={self.district!r}, time_of_day={self.time_of_day!r}, "
                f"duration={self.duration})")


class WalkStore:
    """An in-memory store for Walk entities.

    Supports adding walks, retrieving a single walk by its identifier,
    listing all stored walks, and removing a walk by its identifier.
    """

    def __init__(self) -> None:
        self._walks: Dict[str, Walk] = {}

    def add(self, walk: Walk) -> None:
        """Add a walk to the store.

        Raises KeyError if a walk with the same identifier already exists.
        """
        if walk.walk_id in self._walks:
            raise KeyError(f"Walk with id {walk.walk_id!r} already exists")
        self._walks[walk.walk_id] = walk

    def get(self, walk_id: str) -> Optional[Walk]:
        """Return the walk with the given identifier, or None if not found."""
        return self._walks.get(walk_id)

    def list_walks(self) -> list:
        """Return all stored walks as a list."""
        return list(self._walks.values())

    def remove(self, walk_id: str) -> Optional[Walk]:
        """Remove and return the walk with the given identifier, or None."""
        return self._walks.pop(walk_id, None)


def create_sample_walks(store: WalkStore) -> None:
    """Populate the store with a few sample walks for testing."""
    store.add(Walk("w1", "Sunset by the river", "Downtown", "evening", 90))
    store.add(Walk("w2", "City center morning", "Old Town", "morning", 60))
    store.add(Walk("w3", "Park trails", "Green Park", "afternoon", 120))
