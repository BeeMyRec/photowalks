# === Stage 2: Проверка полей ===
# Project: PhotoWalks
import re


WALK_NAME = "walk"
NEIGHBORHOOD = "neighborhood"
TIME_OF_DAY = "time_of_day"
DURATION = "duration"

VALID_TIME_OF_DAY = {"morning", "afternoon", "evening", "night"}
DURATION_UNIT = "min"


def normalize_walk_name(value):
    cleaned = re.sub(r"\s+", " ", value.strip()).strip().lower()
    return cleaned


def normalize_neighborhood(value):
    cleaned = re.sub(r"\s+", " ", value.strip()).strip()
    return cleaned


def normalize_time_of_day(value):
    cleaned = value.strip().lower()
    return cleaned


def normalize_duration(value):
    text = value.strip().lower()
    match = re.search(r"(\d+)\s*([a-zA-Z]+)?", text)
    if not match:
        raise ValueError("Duration must be a number, e.g. '30' or '45 min'.")
    number = int(match.group(1))
    if number <= 0:
        raise ValueError("Duration must be a positive number of minutes.")
    unit = match.group(2) or DURATION_UNIT
    if unit not in {DURATION_UNIT, "minutes", "minute", "mins", "min"}:
        raise ValueError("Duration unit must be minutes.")
    return number


def validate_walk_name(value):
    if value is None or str(value).strip() == "":
        raise ValueError("Walk name must not be empty.")
    normalized = normalize_walk_name(value)
    if len(normalized) < 2:
        raise ValueError("Walk name must be at least two characters.")
    return normalized


def validate_neighborhood(value):
    if value is None or str(value).strip() == "":
        raise ValueError("Neighborhood must not be empty.")
    normalized = normalize_neighborhood(value)
    if len(normalized) < 2:
        raise ValueError("Neighborhood must be at least two characters.")
    return normalized


def validate_time_of_day(value):
    if value is None or str(value).strip() == "":
        raise ValueError("Time of day must not be empty.")
    normalized = normalize_time_of_day(value)
    if normalized not in VALID_TIME_OF_DAY:
        raise ValueError(
            "Time of day must be one of: "
            + ", ".join(sorted(VALID_TIME_OF_DAY))
            + "."
        )
    return normalized


def validate_duration(value):
    normalized = normalize_duration(value)
    if normalized > 24 * 60:
        raise ValueError("Duration must not exceed 24 hours.")
    return normalized


def validate_walk(name, neighborhood, time_of_day, duration):
    errors = []
    try:
        name = validate_walk_name(name)
    except ValueError as error:
        errors.append(str(error))
    try:
        neighborhood = validate_neighborhood(neighborhood)
    except ValueError as error:
        errors.append(str(error))
    try:
        time_of_day = validate_time_of_day(time_of_day)
    except ValueError as error:
        errors.append(str(error))
    try:
        duration = validate_duration(duration)
    except ValueError as error:
        errors.append(str(error))
    if errors:
        message = "Invalid walk: " + "; ".join(errors)
        raise ValueError(message)
    return name, neighborhood, time_of_day, duration
