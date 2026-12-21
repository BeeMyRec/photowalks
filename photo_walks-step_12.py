# === Stage 12: Поиск дубликатов ===
# Project: PhotoWalks
from typing import Dict, List

WALK_FIELDS = ("name", "district", "time_of_day", "duration")


def normalize(value) -> str:
    text = "" if value is None else str(value)
    return " ".join(text.split()).strip().lower()


def normalize_walk(walk: Dict) -> Dict:
    return {field: normalize(walk.get(field)) for field in WALK_FIELDS}


def _normalize_set(walk: Dict) -> str:
    return "|".join(normalize_walk(walk).values())


def find_duplicate_walks(walks: List[Dict]) -> List[List[Dict]]:
    groups: Dict[str, List[Dict]] = {}
    for walk in walks:
        signature = _normalize_set(walk)
        groups.setdefault(signature, []).append(walk)
    return [group for group in groups.values() if len(group) > 1]


def remove_duplicate_walks(walks: List[Dict]) -> List[Dict]:
    seen: Dict[str, Dict] = {}
    for walk in walks:
        signature = _normalize_set(walk)
        if signature not in seen:
            seen[signature] = walk
    return list(seen.values())


if __name__ == "__main__":
    sample_walks = [
        {"name": "Sunset Park", "district": "Midtown", "time_of_day": "Evening", "duration": 30},
        {"name": "sunset park", "district": "midtown", "time_of_day": "evening", "duration": "30"},
        {"name": "Riverside", "district": "Downtown", "time_of_day": "Morning", "duration": 45},
        {"name": "Riverside", "district": "DOWNTOWN", "time_of_day": "morning", "duration": 45},
    ]
    duplicates = find_duplicate_walks(sample_walks)
    for group in duplicates:
        print([normalize_walk(walk) for walk in group])
    print(len(remove_duplicate_walks(sample_walks)))
