# === Stage 18: Текстовая гистограмма ===
# Project: PhotoWalks
"""PhotoWalks module: text-based histogram for the time-of-day field.

Renders the distribution of time-of-day values as a block-character
histogram, e.g. using '█' or '#' as bar blocks.
"""

from typing import Dict, List, Sequence


def build_histogram(values: Sequence[str], block_char: str = "#",
                    width: int = 40) -> Dict[str, str]:
    """Return a mapping of value to a histogram line.

    The line is padded so that every bucket is aligned to the same
    width. The tallest bucket occupies ``width`` characters.
    """
    counts: Dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1

    if not counts:
        return {}

    max_count = max(counts.values())
    scale = max(1, max(1, width) // max_count)

    lines: Dict[str, str] = {}
    for value, count in counts.items():
        filled = int(count / scale)
        lines[value] = block_char * filled
    return lines


def render_histogram(values: Sequence[str], block_char: str = "#",
                     width: int = 40) -> str:
    """Return the histogram rendered as a text block.

    Each line is prefixed with its bucket label so the chart is
    readable in a plain terminal.
    """
    histogram = build_histogram(values, block_char, width)
    if not histogram:
        return "no data"

    padded = [line.ljust(width) for line in histogram.values()]
    max_label = max(len(label) for label in histogram.keys())
    lines = [f"{label.ljust(max_label)} {line}" for label, line in histogram.items()]
    return "\n".join(lines)


def summarize_distribution(values: Sequence[str]) -> Dict[str, int]:
    """Return a plain counts mapping for the time-of-day values."""
    counts: Dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts


def format_distribution(values: Sequence[str]) -> str:
    """Return a short one-line summary of the value distribution."""
    counts = summarize_distribution(values)
    total = sum(counts.values())
    if total == 0:
        return "no data"

    parts = []
    for value, count in sorted(counts.items(), key=lambda kv: kv[1],
                               reverse=True):
        ratio = count / total * 100
        parts.append(f"{value}={count}({ratio:.0f}%)")
    return " | ".join(parts)
