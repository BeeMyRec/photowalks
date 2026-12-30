# === Stage 25: Импорт из JSON ===
# Project: PhotoWalks
import json


class PhotoWalksImportError(Exception):
    def __init__(self, message, rejected=None):
        super().__init__(message)
        self.rejected = rejected or []


def _coerce_number(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return None
    return None


def _coerce_location(value):
    if isinstance(value, str):
        parts = value.split(",")
        if len(parts) == 2:
            lon = _coerce_number(parts[0])
            lat = _coerce_number(parts[1])
            if lon is not None and lat is not None:
                return (lon, lat)
    return None


def import_walks_from_json(json_string):
    if not isinstance(json_string, str):
        raise PhotoWalksImportError("Input must be a JSON string")

    data = None
    try:
        data = json.loads(json_string)
    except (json.JSONDecodeError, TypeError) as exc:
        raise PhotoWalksImportError("Invalid JSON: {}".format(exc))

    if not isinstance(data, dict):
        raise PhotoWalksImportError("JSON root must be an object")

    walks_raw = data.get("walks")
    if walks_raw is None:
        raise PhotoWalksImportError("Missing 'walks' key")

    if not isinstance(walks_raw, list):
        raise PhotoWalksImportError("'walks' must be a list")

    accepted = []
    rejected = []

    for index, record in enumerate(walks_raw):
        if not isinstance(record, dict):
            rejected.append({"index": index, "reason": "not an object"})
            continue

        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            rejected.append({"index": index, "reason": "missing or invalid name"})
            continue

        district = record.get("district")
        if not isinstance(district, str) or not district.strip():
            rejected.append({"index": index, "reason": "missing or invalid district"})
            continue

        time_of_day = record.get("time_of_day")
        if not isinstance(time_of_day, str) or not time_of_day.strip():
            rejected.append({"index": index, "reason": "missing or invalid time_of_day"})
            continue

        duration = _coerce_number(record.get("duration"))
        if duration is None:
            rejected.append({"index": index, "reason": "missing or invalid duration"})
            continue

        if duration <= 0:
            rejected.append({"index": index, "reason": "duration must be positive"})
            continue

        location = _coerce_location(record.get("location"))
        if location is None:
            rejected.append({"index": index, "reason": "missing or invalid location"})
            continue

        accepted.append({
            "name": name.strip(),
            "district": district.strip(),
            "time_of_day": time_of_day.strip(),
            "duration": duration,
            "location": location,
        })

    return accepted, rejected
