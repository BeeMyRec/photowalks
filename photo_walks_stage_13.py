# === Stage 13: Слияние записей ===
# Project: PhotoWalks
def merge_walks(walk_a, walk_b, tie_breaker="first"):
    """Merge two walk records, choosing a winner for each field.

    Args:
        walk_a (dict): First walk record with keys: title, district, time_of_day, duration.
        walk_b (dict): Second walk record with the same structure.
        tie_breaker (str): How to resolve equal values. One of:
            "first"   - keep walk_a when values are equal
            "second"  - keep walk_b when values are equal
            "merge"   - keep the value when equal, otherwise pick walk_a
            "longest" - prefer the record with the longer duration
            "shortest"- prefer the record with the shorter duration

    Returns:
        dict: A new merged walk record.
    """
    fields = ("title", "district", "time_of_day", "duration")
    merged = {}

    for field in fields:
        value_a = walk_a.get(field)
        value_b = walk_b.get(field)

        if value_a == value_b:
            merged[field] = value_a
            continue

        if tie_breaker == "longest":
            merged[field] = value_a if value_a is _longer(value_a, value_b) else value_b
        elif tie_breaker == "shortest":
            merged[field] = value_a if value_a is _shorter(value_a, value_b) else value_b
        else:
            merged[field] = value_a if tie_breaker == "first" else value_b

    return merged


def _longer(a, b):
    return a if a >= b else b


def _shorter(a, b):
    return a if a <= b else b


if __name__ == "__main__":
    first = {
        "title": "Sunset by the River",
        "district": "Midtown",
        "time_of_day": "evening",
        "duration": 45,
    }
    second = {
        "title": "Morning Park Loop",
        "district": "Midtown",
        "time_of_day": "morning",
        "duration": 30,
    }

    chosen = merge_walks(first, second, tie_breaker="longest")
    print("Merged walk:")
    for field, value in chosen.items():
        print(f"  {field}: {value}")
