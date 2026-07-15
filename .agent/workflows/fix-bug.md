---
name: fix-bug
description: Reproduce, fix, and regression-guard a bug.
---

# Workflow: /fix-bug

**Roles:** BREAKER (reproduce), CORE/FACE (fix), GATE (review).

## Steps

1. **Reproduce.** Get exact steps, inputs, and the observed vs. expected behavior. If you
   can't reproduce it, gather more info before changing anything.
2. **Write a failing test** that captures the bug (`.agent/rules/04-testing.md`). This is
   the proof of the bug and the guard against its return.
3. **Find the root cause.** Fix the cause, not the symptom. Note *why* it happened.
4. **Make the test pass** with the smallest correct change. Don't refactor unrelated code
   in the same commit.
5. **Check for siblings.** Does the same bug pattern exist elsewhere? Fix or file them.
6. **Run the full suite** — make sure the fix didn't break anything else.
7. **Verify for real** in the running app/flow that first showed the bug.
8. **Commit** as `fix: <what>` and briefly explain the root cause in the body.

## Output

Root cause in one or two sentences · the failing→passing test · confirmation it's gone.
