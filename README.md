# Sports Betting QA Take-Home

Risk-based manual testing and a compact Python automation framework for the Single Bet Placement feature.

## Deliverables

- [Test plan](TEST_PLAN.md) - six prioritized scenarios
- [Execution results and bug reports](EXECUTION_RESULTS.md) - top three scenarios plus exploration
- [Strategy and recommendations](STRATEGY_AND_RECOMMENDATIONS.md)
- `tests/ui/` - one critical Selenium E2E test
- `tests/api/` - one direct API validation test
- `evidence/` - screenshots referenced by bug reports

## Project structure

```text
.
├── src/
│   ├── api_client.py
│   ├── config.py
│   └── pages/betting_page.py
├── tests/
│   ├── api/test_bet_validation.py
│   ├── ui/test_single_bet.py
│   └── conftest.py
├── evidence/
├── TEST_PLAN.md
├── EXECUTION_RESULTS.md
└── STRATEGY_AND_RECOMMENDATIONS.md
```

## Prerequisites

- Python 3.10+
- Latest desktop Google Chrome
- Network access to `https://qae-assignment-tau.vercel.app`

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The supplied candidate ID is the default for reviewer convenience. It can be overridden without changing code:

```bash
export USER_ID="candidate-diuvnsRQKs"
export BASE_URL="https://qae-assignment-tau.vercel.app"
```

Tests run headless by default. To watch the browser:

```bash
HEADLESS=false pytest tests/ui -v
```

## Run tests

```bash
# All two automated tests
pytest -v

# API only
pytest -m api -v

# UI only
pytest -m ui -v
```

The reset endpoint is called before and after stateful tests. During manual execution it returned EUR 125.50 but persisted EUR 120.00; this is documented as BUG-004. The E2E test intentionally asserts the specification and therefore may fail while the known receipt defect is present.

## Design notes

- Page Object Model keeps UI details away from assertions.
- A small API client centralizes headers, URLs and timeouts and supports test-data setup.
- Upcoming match data is discovered dynamically instead of hard-coding a fixture that will expire.
- Decimal arithmetic is used for expected payout calculations.
- Selenium Manager resolves a compatible ChromeDriver automatically.

