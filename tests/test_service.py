from cheap_flights_december.models import FlightQuote
from cheap_flights_december.service import best_quote, quote_to_row


def test_best_quote_returns_lowest_price() -> None:
    quotes = [
        FlightQuote("2026-12-20", 500.0, "USD", 3),
        FlightQuote("2026-12-22", 450.0, "USD", 2),
    ]

    best = best_quote(quotes)

    assert best is not None
    assert best.departure_date == "2026-12-22"
    assert best.price_total == 450.0


def test_quote_to_row_maps_fields() -> None:
    row = quote_to_row(FlightQuote("2026-12-20", 500.0, "USD", 3))

    assert row == {
        "date": "2026-12-20",
        "price": 500.0,
        "currency": "USD",
        "offers": 3,
    }
