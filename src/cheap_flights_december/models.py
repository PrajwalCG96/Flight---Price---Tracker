from __future__ import annotations

from dataclasses import dataclass


@dataclass
class FlightQuote:
    departure_date: str
    price_total: float
    currency: str
    offers_found: int
