from __future__ import annotations

from dataclasses import asdict
from datetime import date
from typing import Protocol

from .date_utils import december_dates_in_range
from .models import FlightQuote


class FlightSearchClient(Protocol):
    def get_cheapest_price(
        self,
        origin: str,
        destination: str,
        departure_date: str,
        adults: int,
        max_results: int,
        non_stop: bool,
    ) -> FlightQuote | None: ...


def search_december_flights(
    client: FlightSearchClient,
    origin: str,
    destination: str,
    start: date,
    end: date,
    adults: int = 1,
    max_results: int = 10,
    non_stop: bool = False,
) -> list[FlightQuote]:
    """Return all available quotes for December dates in the range."""
    dates = december_dates_in_range(start, end)

    quotes: list[FlightQuote] = []
    for dep_date in dates:
        quote = client.get_cheapest_price(
            origin=origin.upper(),
            destination=destination.upper(),
            departure_date=dep_date.isoformat(),
            adults=adults,
            max_results=max_results,
            non_stop=non_stop,
        )
        if quote is not None:
            quotes.append(quote)

    return sorted(quotes, key=lambda q: q.price_total)


def best_quote(quotes: list[FlightQuote]) -> FlightQuote | None:
    if not quotes:
        return None
    return min(quotes, key=lambda q: q.price_total)


def quote_to_row(quote: FlightQuote) -> dict[str, str | float | int]:
    row = asdict(quote)
    row["date"] = row.pop("departure_date")
    row["price"] = row.pop("price_total")
    row["offers"] = row.pop("offers_found")
    return row
