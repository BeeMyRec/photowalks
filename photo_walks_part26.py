# === Stage 26: Импорт из CSV ===
# Project: PhotoWalks
import csv
from io import StringIO


def _normalize_header(fieldname):
    if fieldname is None:
        return ""
    return fieldname.strip().lower()


def parse_walks_from_csv(text):
    """Parse walks from a CSV string with header mapping and skip empty rows."""
    reader = csv.DictReader(StringIO(text))
    rows = []
    for raw in reader:
        if not any((value or "").strip() for value in raw.values()):
            continue
        rows.append(_build_walk_from_row(raw))
    return rows


def _build_walk_from_row(raw):
    walk = {
        "name": (raw.get("name") or "").strip(),
        "district": (raw.get("district") or "").strip(),
        "time_of_day": (raw.get("time_of_day") or "").strip(),
        "duration": (raw.get("duration") or "").strip(),
    }
    return walk
