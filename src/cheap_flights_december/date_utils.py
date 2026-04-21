from __future__ import annotations

from datetime import date, timedelta


DECEMBER = 12


def december_dates_in_range(start: date, end: date) -> list[date]:
    """Return all dates that are in December within [start, end]."""
    if end < start:
        raise ValueError("end date cannot be before start date")

    days: list[date] = []
    cursor = start
    while cursor <= end:
        if cursor.month == DECEMBER:
            days.append(cursor)
        cursor += timedelta(days=1)

    return days
