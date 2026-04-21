from __future__ import annotations

import argparse
import os
from datetime import date

from .amadeus import AmadeusClient
from .service import best_quote, search_december_flights


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Find cheapest flights on December dates within a custom range."
    )
    parser.add_argument("--origin", required=True, help="IATA origin code (e.g., JFK)")
    parser.add_argument("--destination", required=True, help="IATA destination code (e.g., LHR)")
    parser.add_argument(
        "--start-date",
        default="2026-12-18",
        help="Start date (YYYY-MM-DD), default: 2026-12-18",
    )
    parser.add_argument(
        "--end-date",
        default="2027-12-24",
        help="End date (YYYY-MM-DD), default: 2027-12-24",
    )
    parser.add_argument("--adults", type=int, default=1)
    parser.add_argument("--max-results", type=int, default=10)
    parser.add_argument("--non-stop", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    client_id = os.getenv("AMADEUS_CLIENT_ID")
    client_secret = os.getenv("AMADEUS_CLIENT_SECRET")
    if not client_id or not client_secret:
        raise SystemExit(
            "Set AMADEUS_CLIENT_ID and AMADEUS_CLIENT_SECRET in your environment."
        )

    start = date.fromisoformat(args.start_date)
    end = date.fromisoformat(args.end_date)

    client = AmadeusClient(client_id=client_id, client_secret=client_secret)
    quotes = search_december_flights(
        client=client,
        origin=args.origin,
        destination=args.destination,
        start=start,
        end=end,
        adults=args.adults,
        max_results=args.max_results,
        non_stop=args.non_stop,
    )

    if not quotes:
        print("No valid offers found for December dates in your range.")
        return

    for quote in quotes:
        print(
            f"{quote.departure_date}: {quote.price_total:.2f} {quote.currency} "
            f"({quote.offers_found} offers)"
        )

    best = best_quote(quotes)
    if best:
        print("\nBest option")
        print(
            f"{best.departure_date}: {best.price_total:.2f} {best.currency} "
            f"({best.offers_found} offers)"
        )


if __name__ == "__main__":
    main()
