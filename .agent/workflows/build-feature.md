---
name: build-feature
description: End-to-end feature delivery from an approved plan.
---

# Workflow: /build-feature

**Roles:** CORE + FACE (build), SHIELD (if sensitive), BREAKER (tests), GATE (review).
**Precondition:** an approved plan exists (run `/plan` first).

## Steps

1. **Branch.** `feature/<short-name>` off the current base.
2. **Build in slices.** For each step of the plan:
   - Implement the smallest working slice.
   - Follow `.agent/rules/01-code-quality.md` and `03-security.md`.
   - Write tests alongside the code (`.agent/rules/04-testing.md`).
   - Run it. Confirm the slice works before moving on.
3. **Wire it together.** Integrate backend + frontend. Handle errors and edge cases.
4. **Test pass (BREAKER).** Run the full suite. Add edge-case and unhappy-path tests.
   Fix what breaks.
5. **Security pass (SHIELD).** For anything touching input, auth, or data, run the
   **/security-audit** skill.
6. **Review (GATE).** Check the diff against every rule file. Fix findings.
7. **Verify for real.** Start the app / hit the endpoint / click the UI. Report what you
   observed, with output.
8. **Document.** Update README/docs and any relevant rule file with new conventions.
9. **Commit** with Conventional Commits. **Do not open a PR unless asked.**

## Done when

Builds ✅ · tests pass ✅ · security-checked ✅ · reviewed ✅ · docs updated ✅ · seen working ✅
