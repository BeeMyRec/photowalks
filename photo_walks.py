# === Stage 1: Каркас модуля ===
# Project: PhotoWalks
from dataclasses import dataclass, field
from datetime import time


@dataclass
class Walk:
    name: str
    neighborhood: str
    time_of_day: str
    duration_minutes: int
    tags: list = field(default_factory=list)


def make_demo_walks() -> list:
    walks = [
        Walk(
            name="Golden Hour Loop",
            neighborhood="Riverside",
            time_of_day="evening",
            duration_minutes=45,
            tags=["sunset", "water"],
        ),
        Walk(
            name="Morning Shadows",
            neighborhood="Old Town",
            time_of_day="morning",
            duration_minutes=30,
            tags=["architecture", "light"],
        ),
        Walk(
            name="Blue Hour Stroll",
            neighborhood="Harbor",
            time_of_day="night",
            duration_minutes=60,
            tags=["skyline", "reflection"],
        ),
    ]
    return walks


def print_walk_summary(walks: list) -> None:
    print("PhotoWalks — planned walks")
    print("-" * 32)
    for index, walk in enumerate(walks, start=1):
        print(f"{index}. {walk.name}")
        print(f"   Neighborhood : {walk.neighborhood}")
        print(f"   Time of day : {walk.time_of_day}")
        print(f"   Duration    : {walk.duration_minutes} min")
        print(f"   Tags        : {', '.join(walk.tags)}")
        print()


def main() -> None:
    walks = make_demo_walks()
    print_walk_summary(walks)


if __name__ == "__main__":
    main()
