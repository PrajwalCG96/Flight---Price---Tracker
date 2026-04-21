from datetime import date

from cheap_flights_december.date_utils import december_dates_in_range


def test_december_dates_in_range_filters_correctly() -> None:
    dates = december_dates_in_range(date(2026, 12, 18), date(2027, 12, 24))

    assert dates[0] == date(2026, 12, 18)
    assert dates[-1] == date(2027, 12, 24)
    assert all(d.month == 12 for d in dates)
    assert len(dates) == 38


def test_december_dates_in_range_raises_on_invalid_range() -> None:
    try:
        december_dates_in_range(date(2027, 1, 1), date(2026, 12, 1))
    except ValueError as exc:
        assert "before" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
