# === Stage 24: Экспорт в JSON ===
# Project: PhotoWalks
import json


def build_walk_record(walk):
    """Return a plain dict describing a single walk with normalized values."""
    return {
        "name": walk["name"],
        "district": walk["district"],
        "time_of_day": walk["time_of_day"],
        "duration_minutes": int(walk["duration"]),
    }


def build_point_record(point):
    """Return a plain dict describing a single point with normalized values."""
    return {
        "name": point["name"],
        "latitude": float(point["latitude"]),
        "longitude": float(point["longitude"]),
        "tags": list(point.get("tags", [])),
    }


def sort_walks(walks):
    """Sort walks by name, then by start time, then by district."""
    return sorted(
        walks,
        key=lambda w: (
            w["name"].lower(),
            w["time_of_day"].lower(),
            w["district"].lower(),
        ),
    )


def sort_points(points):
    """Sort points by latitude, then by longitude, then by name."""
    return sorted(
        points,
        key=lambda p: (
            p["latitude"],
            p["longitude"],
            p["name"].lower(),
        ),
    )


def dumps_walks(walks, indent=2):
    """Serialize a list of walk records to a JSON string with sorted keys."""
    payload = [build_walk_record(w) for w in sort_walks(walks)]
    return json.dumps(payload, indent=indent, sort_keys=True, ensure_ascii=False)


def dumps_points(points, indent=2):
    """Serialize a list of point records to a JSON string with sorted keys."""
    payload = [build_point_record(p) for p in sort_points(points)]
    return json.dumps(payload, indent=indent, sort_keys=True, ensure_ascii=False)


def dumps_walking_plan(walks, points, indent=2):
    """Serialize the full walking plan (walks plus points) to a JSON string."""
    payload = {
        "walks": [build_walk_record(w) for w in sort_walks(walks)],
        "points": [build_point_record(p) for p in sort_points(points)],
    }
    return json.dumps(payload, indent=indent, sort_keys=True, ensure_ascii=False)
