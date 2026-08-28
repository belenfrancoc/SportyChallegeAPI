# Automation Strategy and Recommendations

## Why these two tests were automated

The UI test covers the complete revenue-critical path from a dynamically selected upcoming event through bet slip calculation and receipt. It checks the values most likely to create customer or financial harm: match ordering, stake, odds and payout. It currently exposes the receipt consistency defect rather than hiding it with an expected-failure marker.

The API test verifies that an unsupported selection is rejected with 422 and, importantly, that the user's balance does not change. API-level validation is faster and more diagnostic than exercising every invalid payload through the browser.

## Intentionally manual-only

- Date/odds filter combinations remain manual because their visual feedback and many permutations would add more code than value in this scoped exercise.
- Error-modal retry/close behavior requires deterministic failure injection; automating it against an uncontrolled live backend would be flaky.
- Broad input-format exploration is kept manual while the EUR 1.00/EUR 1.01 requirement is unresolved.
- Protocol matrix checks (400/401/405/422) are better candidates for a later contract-test suite than separate E2E flows.

## Recommendations for scale

1. **Layered CI quality gates:** run API validation/contract tests on every change and a small deterministic Chrome smoke suite on pull requests; run broader cross-browser E2E tests after deployment. Publish screenshots and JUnit/Allure results only on failure.
2. **Deterministic test data and state:** provide a documented test-user factory or reset endpoint that is atomic, verifiable and isolated per run. Seed matches relative to the test clock so “upcoming” data cannot age into past data.
3. **Clarify and enforce contracts:** resolve the EUR 1.00/EUR 1.01 conflict, define timezone semantics for kickoff boundaries, and add server-side eligibility checks for event status. Use one calculation/serialization contract for UI, receipt and API currency/balance values.

