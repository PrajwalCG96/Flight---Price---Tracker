from __future__ import annotations

import argparse
import os
from datetime import date

from .amadeus import AmadeusClient
from .date_utils import december_dates_in_range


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

    search_dates = december_dates_in_range(start, end)
    if not search_dates:
        raise SystemExit("No December dates found in the provided range.")

    client = AmadeusClient(client_id=client_id, client_secret=client_secret)

    quotes = []
    for dep_date in search_dates:
        quote = client.get_cheapest_price(
            origin=args.origin.upper(),
            destination=args.destination.upper(),
            departure_date=dep_date.isoformat(),
            adults=args.adults,
            max_results=args.max_results,
            non_stop=args.non_stop,
        )
        if quote:
            quotes.append(quote)
            print(
                f"{quote.departure_date}: {quote.price_total:.2f} {quote.currency} "
                f"({quote.offers_found} offers)"
            )
        else:
            print(f"{dep_date.isoformat()}: no offers")

    if not quotes:
        print("\nNo valid offers found for any date.")
        return

    best = min(quotes, key=lambda q: q.price_total)
    print("\nBest option")
    print(
        f"{best.departure_date}: {best.price_total:.2f} {best.currency} "
        f"({best.offers_found} offers)"
    )


if __name__ == "__main__":
    main()
