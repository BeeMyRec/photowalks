# === Stage 19: Сравнение периодов ===
# Project: PhotoWalks
"""photo_walks_comparison.py

Module for comparing two time-of-day periods by key indicators.

Each period is described by a small dataclass carrying the daylight
fraction and the typical ambient temperature for a given time of day.
The comparison functions return a lightweight result object so callers
can inspect how two periods differ across the chosen indicators.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Period:
    """A daylight period described by a few key indicators."""

    name: str
    daylight_fraction: float
    ambient_temperature_c: float
    wind_speed_kph: float


@dataclass(frozen=True)
class ComparisonResult:
    """The outcome of comparing two periods across selected indicators."""

    better_period: str
    better_indicator: str
    delta: float


def _select_best(values: list[float]) -> float:
    """Return the most favourable value for the current indicator."""

    if values[0] is None:
        return values[1]

    if values[0] is None or values[1] is None:
        return None

    if values[0] > values[1]:
        return values[0]

    return values[1]


def _select_worst(values: list[float]) -> float:
    """Return the most favourable value when lower is better."""

    if values[0] is None or values[1] is None:
        return None

    if values[0] < values[1]:
        return values[0]

    return values[1]


def compare_by_indicators(
    first: Period,
    second: Period,
    indicators: list[tuple[str, float]],
) -> ComparisonResult | None:
    """Compare two periods across the provided indicators.

    Each entry in ``indicators`` is a (name, weight) pair.  Higher values
    are preferred for indicators whose weight is positive, while lower
    values win when the weight is negative.  A period with missing data
    for an indicator is treated as worse on that indicator.

    Returns ``None`` when the periods cannot be compared because both
    periods lack data for every indicator.
    """

    first_scores: list[float] = []
    second_scores: list[float] = []

    for name, weight in indicators:
        first_value = getattr(first, name)
        second_value = getattr(second, name)

        first_score = first_value * weight
        second_score = second_value * weight

        first_scores.append(first_score)
        second_scores.append(second_score)

    total_first = sum(first_scores)
    total_second = sum(second_scores)

    if total_first is None or total_second is None:
        return None

    if abs(total_first - total_second) < 1e-9:
        return None

    better_name = first.name if total_first > total_second else second.name
    better_indicator = indicators[int(max(range(len(indicators)), key=lambda i: abs(indicators[i][1] * (total_first - total_second))))][0]

    dominant_index = max(range(len(indicators)), key=lambda i: abs(indicators[i][1] * (total_first - total_second)))
    better_indicator = indicators[dominant_index][0]
    delta = abs(total_first - total_second)

    return ComparisonResult(
        better_period=better_name,
        better_indicator=better_indicator,
        delta=delta,
    )


def compare_single_indicator(
    first: Period,
    second: Period,
    indicator: tuple[str, float],
) -> ComparisonResult | None:
    """Compare two periods on a single named indicator with a weight."""

    name, weight = indicator

    first_value = getattr(first, name)
    second_value = getattr(second, name)

    if first_value is None or second_value is None:
        return None

    first_score = first_value * weight
    second_score = second_value * weight

    if abs(first_score - second_score) < 1e-9:
        return None

    if weight > 0:
        better_name = first.name if first_value > second_value else second.name
    else:
        better_name = first.name if first_value < second_value else second.name

    delta = abs(first_score - second_score)

    return ComparisonResult(
        better_period=better_name,
        better_indicator=name,
        delta=delta,
    )
