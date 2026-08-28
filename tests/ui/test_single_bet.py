"""Critical single-bet E2E test."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

import pytest

from src.api_client import BettingApiClient
from src.config import BASE_URL, USER_ID
from src.pages.betting_page import BettingPage


@pytest.mark.ui
def test_user_places_single_bet_and_receipt_is_consistent(
    driver, api_client: BettingApiClient, reset_balance
) -> None:
    """The revenue-critical journey must preserve match, odds, stake and payout."""
    matches_response = api_client.get_matches()
    assert matches_response.status_code == 200
    match = next(
        item
        for item in matches_response.json()
        if date.fromisoformat(item["kickoffDate"]) > date.today()
    )
    stake = Decimal("10.00")
    odds = Decimal(str(match["odds"]["home"]))
    expected_payout = stake * odds

    page = BettingPage(driver, BASE_URL, USER_ID)
    page.open()
    page.select_outcome(match["id"], "HOME")
    page.enter_stake(stake)

    assert f"{match['homeTeam']} vs {match['awayTeam']}" in page.bet_slip_text()
    assert f"€{expected_payout:.2f}" in page.bet_slip_text()

    page.place_bet()
    receipt = page.receipt_text()

    discrepancies = []
    expected_values = {
        "match": f"{match['homeTeam']} vs {match['awayTeam']}",
        "stake": f"€{stake:.2f}",
        "odds": f"{odds:.2f}",
        "payout": f"€{expected_payout:.2f}",
    }
    for label, expected in expected_values.items():
        if expected not in receipt:
            discrepancies.append(f"{label}: expected {expected!r}")

    assert not discrepancies, "Receipt inconsistencies: " + "; ".join(discrepancies)
