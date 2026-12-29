# === Stage 23: Что требует внимания ===
# Project: PhotoWalks
"""PhotoWalks stage 23: attention summary.

Builds a report of walk records that need attention: overdue, stuck,
and incomplete. Pure standard-library module, no external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, time as dtime, timedelta


@dataclass(frozen=True, order=True)
class TimeOfDay:
    """A time of day used to describe when a walk is planned to happen."""

    hour: int
    minute: int

    def __post_init__(self) -> None:
        if not (0 <= self.hour <= 23):
            raise ValueError("hour must be between 0 and 23")
        if not (0 <= self.minute <= 59):
            raise ValueError("minute must be between 0 and 59")


@dataclass(frozen=True, order=True)
class WalkRecord:
    """A single planned walk with its metadata and timing."""

    name: str
    district: str
    time_of_day: TimeOfDay
    duration_minutes: int
    created_at: datetime | None = None

    def __post_init__(self) -> None:
        if self.duration_minutes <= 0:
            raise ValueError("duration must be a positive number of minutes")


@dataclass(frozen=True, order=True)
class AttentionItem:
    """A record flagged together with the reason it needs attention."""

    record: WalkRecord
    kind: str  # "overdue" | "stuck" | "incomplete"
    reason: str


def _is_overdue(record: WalkRecord, now: datetime) -> bool:
    """Return True when the walk's current time is past its planned slot."""

    planned = dtime(record.time_of_day.hour, record.time_of_day.minute)
    return now.time() > planned


def _is_stuck(record: WalkRecord, now: datetime) -> bool:
    """Return True when a walk is still active well past its expected end."""

    if record.created_at is None:
        return False
    end = record.created_at + timedelta(minutes=record.duration_minutes)
    return now < end and now.time() > dtime(
        record.time_of_day.hour, record.time_of_day.minute
    )


def _is_incomplete(record: WalkRecord) -> bool:
    """Return True when a record is missing the data we need to schedule it."""

    return record.created_at is None


def build_attention_summary(
    records: list[WalkRecord],
    now: datetime | None = None,
) -> list[AttentionItem]:
    """Group walk records into the categories that need attention.

    A record may appear in more than one category; each occurrence is
    reported separately so nothing is hidden by an earlier flag.
    """

    if now is None:
        now = datetime.now()

    items: list[AttentionItem] = []

    for record in records:
        if _is_overdue(record, now):
            items.append(
                AttentionItem(
                    record=record,
                    kind="overdue",
                    reason=(
                        f"'{record.name}' was scheduled for "
                        f"{record.time_of_day.hour:02d}:{record.time_of_day.minute:02d} "
                        f"but is now past that time"
                    ),
                )
            )

        if _is_stuck(record, now):
            items.append(
                AttentionItem(
                    record=record,
                    kind="stuck",
                    reason=(
                        f"'{record.name}' is still in progress "
                        f"well after its expected end time"
                    ),
                )
            )

        if _is_incomplete(record):
            items.append(
                AttentionItem(
                    record=record,
                    kind="incomplete",
                    reason=(
                        f"'{record.name}' has no creation timestamp and "
                        f"cannot be scheduled reliably"
                    ),
                )
            )

    return items


def attention_counts(
    records: list[WalkRecord],
    now: datetime | None = None,
) -> dict[str, int]:
    """Return how many records fall into each attention category."""

    summary = build_attention_summary(records, now)
    counts: dict[str, int] = {kind: 0 for kind in ("overdue", "stuck", "incomplete")}
    for item in summary:
        counts[item.kind] += 1
    return counts


def needs_attention(
    records: list[WalkRecord],
    now: datetime | None = None,
) -> bool:
    """Return True when at least one record requires attention."""

    return bool(attention_counts(records, now))
