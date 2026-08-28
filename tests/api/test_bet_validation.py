"""API-level business validation tests."""

from __future__ import annotations

import pytest

from src.api_client import BettingApiClient


@pytest.mark.api
def test_invalid_selection_is_rejected_without_changing_balance(
    api_client: BettingApiClient, reset_balance
) -> None:
    """Invalid selections are high risk because accepting one creates an unresolvable bet."""
    matches_response = api_client.get_matches()
    assert matches_response.status_code == 200
    match_id = matches_response.json()[-1]["id"]
    balance_before = api_client.get_balance().json()

    response = api_client.place_bet(
        {"matchId": match_id, "selection": "INVALID", "stake": 10.00}
    )

    assert response.status_code == 422
    assert response.json()["error"] == "invalid_selection"
    assert api_client.get_balance().json() == balance_before

