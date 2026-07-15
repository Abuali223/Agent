# Rule: Testing

**Scope:** Always on. Owned by **BREAKER**, respected by everyone.

## The bar

- **New logic ships with tests.** A feature without a test is not done.
- **A bug fix starts with a failing test** that reproduces the bug, then the fix makes it
  pass. This proves the fix and prevents regressions.
- Prefer fast, deterministic **unit tests** for logic; a few **integration tests** for the
  seams; a handful of **end-to-end** checks for critical user paths.

## What good tests look like

- Test **behavior**, not implementation details. Renaming an internal helper shouldn't
  break tests.
- Cover the **edge cases**: empty, null, zero, negative, huge, duplicate, unicode,
  concurrent, and the unhappy path (errors, timeouts, denied permissions).
- One assertion focus per test. Clear names: `it("rejects a negative price")`.
- No flaky tests. No dependence on real network, wall-clock time, or test order — mock or
  inject those.

## Running

- Always **run the tests** before claiming success and paste the real result.
- Use the project's existing test runner and conventions; don't introduce a new framework
  without the LEAD's/human's OK.
- If you can't run a test, say so explicitly — never assume it passes.

## Verify beyond tests

For anything with a runtime surface, also **drive it for real** — start the app, hit the
endpoint, click through the UI in the browser — and report what you observed. Green unit
tests are necessary, not sufficient.
