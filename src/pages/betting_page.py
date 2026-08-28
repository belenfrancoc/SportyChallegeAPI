"""Page object for the single-bet placement flow."""

from __future__ import annotations

from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BettingPage:
    def __init__(self, driver: WebDriver, base_url: str, user_id: str) -> None:
        self.driver = driver
        self.url = f"{base_url}/?user-id={user_id}"
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        self.driver.get(self.url)
        self.wait.until(
            lambda _: "Showing" in self.driver.find_element(By.TAG_NAME, "body").text
        )

    def select_outcome(self, match_id: str, selection: str) -> None:
        outcome = {"HOME": "home", "DRAW": "draw", "AWAY": "away"}[selection]
        self.wait.until(
            EC.element_to_be_clickable((By.ID, f"odds-{match_id}-{outcome}"))
        ).click()

    def enter_stake(self, stake: Decimal) -> None:
        field = self.wait.until(
            EC.visibility_of_element_located((By.ID, "bet-slip-stake-input"))
        )
        field.clear()
        field.send_keys(f"{stake:.2f}")

    def bet_slip_text(self) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, "aside").text

    def place_bet(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "bet-slip-place-bet"))
        ).click()

    def receipt_text(self) -> str:
        dialog = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role='dialog']")))
        return dialog.text
