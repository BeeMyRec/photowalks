# === Stage 20: Календарная сетка ===
# Project: PhotoWalks
from calendar import monthcalendar


def render_month_grid(year: int, month: int) -> str:
    """Render a text calendar grid for a given month.

    Args:
        year: The year of the month to render.
        month: The month of the year (1-12).

    Returns:
        A string representation of the month calendar grid.
    """
    month_name = _month_name(year, month)
    grid = _build_grid(year, month)
    return _format_grid(month_name, grid)


def _month_name(year: int, month: int) -> str:
    names = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    return f"{names[month - 1]} {year}"


def _build_grid(year: int, month: int) -> list:
    weeks = monthcalendar(year, month)
    grid = []
    for week in weeks:
        row = []
        for day in week:
            if day == 0:
                row.append("")
            else:
                row.append(f"{day:<2}")
        grid.append(row)
    return grid


def _format_grid(month_name: str, grid: list) -> str:
    lines = [month_name, "M T W T F S S"]
    for row in grid:
        lines.append(" ".join(row))
    return "\n".join(lines)
