---
name: review
description: GATE reviews a diff before it merges.
---

# Workflow: /review

**Role:** GATE (Code Reviewer). The quality gate before anything merges.

## Review the diff against these lenses

1. **Correctness** — Does it do what the task asked? Trace the happy path and at least two
   edge/error paths. Look for off-by-one, null/empty, race conditions, wrong assumptions.
2. **Security** — Cross-check `.agent/rules/03-security.md`: secrets, input validation,
   authZ, injection surface. Escalate anything sensitive to SHIELD.
3. **Tests** — Are new behaviors covered? Do tests actually assert the behavior? Run them.
4. **Quality** — `.agent/rules/01-code-quality.md`: naming, structure, error handling, dead
   code, over-engineering, consistency with the codebase.
5. **Simplicity** — Could this be smaller or reuse something that already exists?

## Output

For each finding: **severity** (blocker / should-fix / nit) · **file:line** · what's wrong ·
a concrete suggestion. Be specific, not vague. Rank blockers first.

End with a verdict: **Approve** ✅ · **Approve with nits** · **Request changes** ❌.
Only approve what you'd be comfortable shipping to users.
