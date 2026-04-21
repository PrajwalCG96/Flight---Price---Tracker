from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


AUTH_URL = "https://test.api.amadeus.com/v1/security/oauth2/token"
SEARCH_URL = "https://test.api.amadeus.com/v2/shopping/flight-offers"


@dataclass
class FlightQuote:
    departure_date: str
    price_total: float
    currency: str
    offers_found: int


class AmadeusClient:
    def __init__(self, client_id: str, client_secret: str, timeout: float = 20.0) -> None:
        self.client_id = client_id
        self.client_secret = client_secret
        self.timeout = timeout
        self._token: str | None = None

    def _ensure_token(self) -> str:
        if self._token:
            return self._token

        response = requests.post(
            AUTH_URL,
            data={
                "grant_type": "client_credentials",
                "client_id": self.client_id,
                "client_secret": self.client_secret,
            },
            timeout=self.timeout,
        )
        response.raise_for_status()
        payload = response.json()
        self._token = payload["access_token"]
        return self._token

    def get_cheapest_price(
        self,
        origin: str,
        destination: str,
        departure_date: str,
        adults: int,
        max_results: int,
        non_stop: bool,
    ) -> FlightQuote | None:
        token = self._ensure_token()
        params = {
            "originLocationCode": origin,
            "destinationLocationCode": destination,
            "departureDate": departure_date,
            "adults": adults,
            "max": max_results,
            "nonStop": str(non_stop).lower(),
            "currencyCode": "USD",
        }
        response = requests.get(
            SEARCH_URL,
            headers={"Authorization": f"Bearer {token}"},
            params=params,
            timeout=self.timeout,
        )

        if response.status_code == 401:
            self._token = None
            token = self._ensure_token()
            response = requests.get(
                SEARCH_URL,
                headers={"Authorization": f"Bearer {token}"},
                params=params,
                timeout=self.timeout,
            )

        if response.status_code == 400:
            return None

        response.raise_for_status()
        payload: dict[str, Any] = response.json()
        offers = payload.get("data", [])
        if not offers:
            return None

        cheapest = min(offers, key=lambda offer: float(offer["price"]["total"]))
        return FlightQuote(
            departure_date=departure_date,
            price_total=float(cheapest["price"]["total"]),
            currency=cheapest["price"]["currency"],
            offers_found=len(offers),
        )
