# Execution Results and Bug Reports

## Test session

- **Date:** 2026-08-26 (America/La_Paz)
- **Application:** `https://qae-assignment-tau.vercel.app/`
- **User:** `candidate-diuvnsRQKs`
- **Browser:** Google Chrome 151.0.7922.174, desktop
- **Coverage:** Top three risk scenarios plus focused selection, input and API exploration

## Summary

| Scenario | Result | Notes |
|---|---|---|
| SB-01 Valid single bet/receipt consistency | **Failed** | BUG-001 and BUG-002 |
| SB-02 Prevent betting on past events | **Failed** | BUG-003 |
| SB-03 Stake boundaries/format | **Passed with spec clarification** | UI accepted 1.00 and 100.00; rejected 0.99 and 100.01. Extra precision was truncated to two decimals. |

Initial catalogue analysis on 2026-08-26 returned 103 matches: 72 past and 31 future. Invalid API selection returned 422 and did not change balance. Selection replacement/removal worked in the quick exploratory check.

## Automation execution note

- API automated test: **Passed** (`1 passed`).
- UI automated test: collected successfully and the same flow was executed against Chrome through the controlled browser session, where it reproduced BUG-001. A second standalone Chrome process could not start inside the assessment workspace sandbox; the README command is intended for a normal local/CI environment.

## BUG-001 - Receipt reverses match order and calculates the wrong payout

**Severity:** Critical

**Reproduction steps:**

1. Select HOME for `LA Galaxy vs Portland Timbers` at odds 2.20.
2. Enter a stake of EUR 10.00.
3. Observe the bet slip payout of EUR 22.00.
4. Place the bet and inspect the receipt.

**Expected:** Receipt shows `LA Galaxy vs Portland Timbers`, stake EUR 10.00, odds 2.20 and payout EUR 22.00.

**Actual:** Receipt shows `Portland Timbers vs LA Galaxy` and payout EUR 20.00. Stake and odds still show EUR 10.00 and 2.20.

**Business impact:** Customers receive contradictory financial and selection records, creating dispute and settlement risk on the core revenue flow.

**Evidence:** [Before placement](evidence/02-before-placement.png) and [success receipt](evidence/03-success-receipt.png). Bet ID observed: `B-22293`.

## BUG-002 - UI balance remains stale after successful placement

**Severity:** High

**Reproduction steps:**

1. Start with displayed balance EUR 125.50.
2. Place the EUR 10.00 bet described in BUG-001.
3. Inspect the header while the receipt is open and after closing it.
4. Query `GET /api/balance`.

**Expected:** Header and bet slip update to EUR 115.50 after success, matching persisted state.

**Actual:** Both UI balance displays remain EUR 125.50 after the receipt is closed, while the API reports EUR 115.50.

**Business impact:** A stale available balance can mislead customers into attempting stakes they no longer have and undermines trust in wallet state.

**Evidence:** [Success receipt](evidence/03-success-receipt.png); API note: `{"balance":115.5,"currency":"EUR"}` while UI showed EUR 125.50.

## BUG-003 - Past events are exposed and the API accepts bets on them

**Severity:** Critical

**Reproduction steps:**

1. On 2026-08-26, open the application and observe events labelled `PAST`.
2. Request `GET /api/matches`; identify `premier-league-manutd-chelsea` with `kickoffDate: 2026-02-27`.
3. Submit `POST /api/place-bet` with HOME and stake 1.00 for that match.

**Expected:** Only upcoming events are displayed. The API rejects a past match and leaves balance unchanged.

**Actual:** UI shows 72 past events. The API accepts the February match with HTTP 200. It also returns `currency: USD`, payout 2.45 and balance 119; persisted balance becomes EUR 119 rather than the expected EUR 124.50.

**Business impact:** Post-event betting enables customers to wager with known results and can cause severe regulatory and direct financial loss. The accompanying balance/currency corruption compounds the exposure.

**Evidence:** [Past events visible](evidence/04-past-events-visible.png). API response:

```json
{
  "message": "Bet placed successfully",
  "matchId": "premier-league-manutd-chelsea",
  "selection": "HOME",
  "stake": 1,
  "odds": 2.45,
  "payout": 2.45,
  "balance": 119,
  "currency": "USD"
}
```

## BUG-004 - Reset response does not match persisted balance

**Severity:** High

**Reproduction steps:**

1. Change the user's balance by placing a bet.
2. Call `POST /api/reset-balance`.
3. Observe the 200 response, then immediately call `GET /api/balance` and reload the UI.

**Expected:** Response and persisted state all show the initial EUR 125.50 balance.

**Actual:** Reset responds with EUR 125.50, but a subsequent GET and the UI show EUR 120.00.

**Business impact:** Tests cannot reliably isolate their data, and support/operations cannot trust a successful reset response.

**Evidence:** API note: reset returned `{"balance":125.5,"currency":"EUR"}`, followed by balance `{"balance":120,"currency":"EUR"}`.

## Specification clarification

The feature document states a minimum of EUR 1.00 in the business-rules table and UI copy, but EUR 1.01 in one validation row. Observed UI and API behavior accept EUR 1.00. Product should define one canonical boundary and align all documentation and contract examples.
