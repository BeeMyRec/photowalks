# === Stage 5: Связанная сущность ===
# Project: PhotoWalks
from photo_walks import PhotoWalk


class WalkPoint:
    def __init__(self, walk_id, name, description):
        self.walk_id = walk_id
        self.name = name
        self.description = description

    @property
    def walk(self):
        for walk in PhotoWalk.all_walks:
            if walk.id == self.walk_id:
                return walk
        return None

    def to_dict(self):
        return {
            "id": self.walk_id,
            "name": self.name,
            "description": self.description,
        }

    def __eq__(self, other):
        return (
            isinstance(other, WalkPoint)
            and self.walk_id == other.walk_id
            and self.name == other.name
            and self.description == other.description
        )

    def __hash__(self):
        return hash((self.walk_id, self.name, self.description))


def add_walk_point(walk_id, name, description):
    walk = PhotoWalk.get_by_id(walk_id)
    if walk is None:
        raise ValueError(f"walk {walk_id} not found")
    if not name:
        raise ValueError("name is required")
    point = WalkPoint(walk_id, name, description or "")
    walk.points.append(point)
    return point


def get_walk_points(walk_id):
    walk = PhotoWalk.get_by_id(walk_id)
    if walk is None:
        return []
    return list(walk.points)


def find_points_by_name(walk_id, needle):
    walk = PhotoWalk.get_by_id(walk_id)
    if walk is None:
        return []
    return [p for p in walk.points if needle.lower() in p.name.lower()]
