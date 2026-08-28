# Single Bet Placement - Risk-Based Test Plan

## Scope and assumptions

- Desktop Chrome, football pre-match single bets only.
- User context: `candidate-diuvnsRQKs`; initial configured balance: EUR 125.50.
- The specification conflicts on the minimum stake (`EUR 1.00` in business rules and UI copy, `EUR 1.01` in one validation row). This plan treats EUR 1.00 as valid and tests both EUR 1.00 and adjacent values. Product clarification is recommended.
- Tests are ordered by risk, not by execution sequence.

## SB-01 - Place a valid single bet and verify receipt/state consistency

**Priority:** Critical

**Risk rationale:** This is the revenue-critical journey. Incorrect settlement data, payout, or balance directly affects customer trust and financial reconciliation.

**Steps:**

1. Start with a known balance and select HOME on an upcoming match.
2. Confirm the bet slip contains the same teams, selection and odds.
3. Enter EUR 10.00.
4. Confirm total stake is EUR 10.00 and payout equals `10 x displayed odds`.
5. Select **Place Bet** and observe the in-progress state.
6. Verify the success receipt, then close it.
7. Compare the header, bet slip, receipt and persisted API balance.

**Expected result:** Exactly one request is submitted. The receipt contains a bet ID, home-vs-away match order, selection, stake, placement odds, mathematically correct payout and timestamp. Balance decreases by EUR 10.00 everywhere and the selection is cleared after closing.

## SB-02 - Prevent betting on past events

**Priority:** Critical

**Risk rationale:** Accepting a wager after an event has started or finished creates regulatory, fraud and settlement exposure.

**Steps:**

1. Request the match catalogue and compare each `kickoffDate` with the test date.
2. Inspect the UI match list.
3. If a past match is exposed, try selecting its odds.
4. Submit the same past `matchId` directly to `POST /api/place-bet` with a valid selection and EUR 1.00 stake.

**Expected result:** Only upcoming/pre-match events are returned or displayed. A stale/past match ID is rejected and balance remains unchanged.

## SB-03 - Enforce stake boundaries and numeric format

**Priority:** High

**Risk rationale:** Weak stake validation can create unauthorized financial exposure or inconsistent UI/API behavior.

**Steps:**

1. Select an upcoming match.
2. Try blank, alphabetic text, `0.99`, `1.00`, `1.01`, `100.00`, `100.01` and `1.001`.
3. Compare UI messages/button state with direct API responses.
4. Verify invalid attempts do not change balance.

**Expected result:** Blank/non-numeric values are blocked; `0.99` shows the minimum message; `1.00` and `100.00` are accepted; `100.01` shows the maximum message; more than two decimals are not submitted; invalid API requests return 422 without state change.

## SB-04 - Replace the active selection and clear the bet slip

**Priority:** High

**Risk rationale:** A customer must never place a different outcome from the one they most recently selected.

**Steps:**

1. Select one outcome and enter a stake.
2. Select another outcome on the same match, then one on another match.
3. Verify only the latest outcome remains active.
4. Use per-selection remove, then repeat and use **Remove All**.

**Expected result:** The previous selection is replaced, count remains one, details/odds/payout reflect only the latest selection, and both removal controls clear selection and stake.

## SB-05 - Reject invalid API context and payload semantics

**Priority:** High

**Risk rationale:** Authentication and schema enforcement protect user funds and prevent corrupt or unresolvable bets.

**Steps:**

1. Call `POST /api/place-bet` without `x-user-id`.
2. Repeat with malformed JSON and a non-object payload.
3. Repeat with missing/blank/unknown match ID and invalid selection.
4. Repeat with an unsupported HTTP method.
5. Check balance after each request.

**Expected result:** Responses use the documented classes (401, 400, 422 and 405), contain useful errors, and never change balance.

## SB-06 - Apply inclusive date and odds filters

**Priority:** Medium

**Risk rationale:** Incorrect boundaries can hide eligible bets or expose out-of-scope odds/events, but do not corrupt funds by themselves.

**Steps:**

1. Apply a single-day filter and an inclusive date range.
2. Apply min-only, max-only and equal min/max odds.
3. Enter inverted date and odds ranges.
4. Combine valid date and odds filters, then clear them.

**Expected result:** Every displayed match/odd is within the inclusive criteria. Invalid ranges receive clear feedback and are not applied. Clearing restores the eligible upcoming catalogue.

