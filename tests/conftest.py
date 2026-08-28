"""Shared test fixtures."""

from __future__ import annotations

import os
import shutil
import tempfile

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from src.api_client import BettingApiClient
from src.config import BASE_URL, HEADLESS, USER_ID


@pytest.fixture
def api_client() -> BettingApiClient:
    return BettingApiClient(BASE_URL, USER_ID)


@pytest.fixture
def reset_balance(api_client: BettingApiClient):
    response = api_client.reset_balance()
    assert response.status_code == 200
    yield
    api_client.reset_balance()


@pytest.fixture
def driver():
    selenium_cache = tempfile.mkdtemp(prefix="selenium-cache-")
    chrome_profile = tempfile.mkdtemp(prefix="chrome-profile-")
    os.environ["SE_CACHE_PATH"] = selenium_cache
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={chrome_profile}")
    browser = None
    try:
        browser = webdriver.Chrome(options=options)
        yield browser
    finally:
        if browser is not None:
            browser.quit()
        shutil.rmtree(selenium_cache, ignore_errors=True)
        shutil.rmtree(chrome_profile, ignore_errors=True)
