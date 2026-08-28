"""Small API client used by tests and test-data fixtures."""

from __future__ import annotations

from typing import Any

import requests


class BettingApiClient:
    def __init__(self, base_url: str, user_id: str, timeout: int = 15) -> None:
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"x-user-id": user_id})

    def get_matches(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/api/matches", timeout=self.timeout)

    def get_balance(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/api/balance", timeout=self.timeout)

    def place_bet(self, payload: dict[str, Any]) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/place-bet", json=payload, timeout=self.timeout
        )

    def reset_balance(self) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/api/reset-balance", timeout=self.timeout
        )

