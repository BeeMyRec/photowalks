# === Stage 15: Месячный отчёт ===
# Project: PhotoWalks
from collections import Counter

MONTHS = ("January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December")


def month_index(name):
    for i, value in enumerate(MONTHS, start=1):
        if value.lower() == name.lower():
            return i
    raise ValueError("Unknown month: %r" % name)


def summarize_by_month(records):
    totals = Counter()
    for record in records:
        totals[record["month"]] += 1
    return totals


def compare_to_previous(current_totals, previous_totals):
    delta = current_totals - previous_totals
    return {name: delta[name] for name in sorted(delta)}


def monthly_report(records, previous_totals=None):
    current_totals = summarize_by_month(records)
    comparison = compare_to_previous(current_totals, previous_totals)
    return {
        "months": MONTHS,
        "current": dict(current_totals),
        "previous": dict(previous_totals or {}),
        "delta": comparison,
    }


if __name__ == "__main__":
    sample = [
        {"month": "March", "walks": 10},
        {"month": "March", "walks": 12},
        {"month": "February", "walks": 5},
    ]
    previous = {"March": 8, "February": 6}
    report = monthly_report(sample, previous)
    for name in report["months"]:
        print("%-10s current=%-4d previous=%-4d delta=%+4d"
              % (name, report["current"][name], report["previous"].get(name, 0),
                 report["delta"].get(name, 0)))
