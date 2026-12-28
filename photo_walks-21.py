# === Stage 21: Взвешенный рейтинг ===
# Project: PhotoWalks
import math
from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class WalkRating:
    score: float
    components: Dict[str, float]

    def __str__(self) -> str:
        return f"WalkRating(score={self.score:.2f}, components={self.components})"


@dataclass
class WalkWeights:
    diversity: float = 0.25
    light_quality: float = 0.35
    path_length: float = 0.20
    safety: float = 0.20

    def total(self) -> float:
        return sum(self.values())

    def normalize(self) -> "WalkWeights":
        total = self.total()
        if total <= 0:
            raise ValueError("WalkWeights total must be positive")
        return WalkWeights(
            diversity=self.diversity / total,
            light_quality=self.light_quality / total,
            path_length=self.path_length / total,
            safety=self.safety / total,
        )


@dataclass
class Point:
    name: str
    x: float
    y: float
    light_score: float = 0.0
    safety_score: float = 0.0


@dataclass
class Walk:
    name: str
    district: str
    time_of_day: str
    duration: float
    points: List[Point] = field(default_factory=list)


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def _time_light_quality(time_of_day: str) -> float:
    mapping = {
        "dawn": 0.95,
        "morning": 0.70,
        "noon": 0.35,
        "afternoon": 0.60,
        "dusk": 0.90,
        "night": 0.20,
    }
    return mapping.get(time_of_day, 0.5)


def _path_length_score(points: List[Point], duration: float) -> float:
    if len(points) < 2:
        return 0.0
    total_distance = 0.0
    for idx in range(len(points) - 1):
        a = points[idx]
        b = points[idx + 1]
        total_distance += math.hypot(b.x - a.x, b.y - a.y)
    optimal = duration * 100.0
    if optimal <= 0:
        return 0.0
    ratio = total_distance / optimal
    return _clamp(1.0 - abs(ratio - 1.0))


def _diversity_score(points: List[Point]) -> float:
    if len(points) < 2:
        return 0.0
    names = [p.name for p in points]
    return 1.0 - (len(set(names)) / len(names))


def _average(points: List[Point], key: str) -> float:
    if not points:
        return 0.0
    return sum(getattr(p, key) for p in points) / len(points)


def rate_walk(walk: Walk, weights: WalkWeights) -> WalkRating:
    normalized = weights.normalize()
    diversity = _diversity_score(walk.points)
    light_quality = _time_light_quality(walk.time_of_day)
    path_length = _path_length_score(walk.points, walk.duration)
    safety = _average(walk.points, "safety_score")

    components = {
        "diversity": diversity,
        "light_quality": light_quality,
        "path_length": path_length,
        "safety": safety,
    }
    score = (
        normalized.diversity * diversity
        + normalized.light_quality * light_quality
        + normalized.path_length * path_length
        + normalized.safety * safety
    )
    return WalkRating(score=score, components=components)


def rank_walks(walks: List[Walk], weights: WalkWeights) -> List[Tuple[Walk, WalkRating]]:
    ranked = [(rate_walk(walk, weights), walk) for walk in walks]
    ranked.sort(key=lambda pair: pair[0].score, reverse=True)
    return ranked
