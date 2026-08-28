"""Runtime configuration loaded from environment variables."""

from __future__ import annotations

import os


BASE_URL = os.getenv("BASE_URL", "https://qae-assignment-tau.vercel.app").rstrip("/")
USER_ID = os.getenv("USER_ID", "candidate-diuvnsRQKs")
HEADLESS = os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes"}

