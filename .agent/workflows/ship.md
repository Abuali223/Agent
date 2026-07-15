---
name: ship
description: ROCKET builds, verifies, and prepares a release.
---

# Workflow: /ship

**Role:** ROCKET (DevOps). Run after review is green.

## Steps

1. **Clean build.** Build from a clean state. Zero errors, no new warnings.
2. **Full test suite + lint** pass. Paste the real results.
3. **Smoke test** the built artifact — run it and hit the critical paths.
4. **Config & secrets.** Confirm env vars are documented in `.env.example`, nothing secret
   is committed, and the target environment is configured.
5. **CI.** If CI exists, ensure it's green. If it isn't, diagnose and fix the pipeline, then
   re-run — don't merge around a red build.
6. **Release notes.** Summarize what changed for users. Bump version if the project uses one.
7. **Hand back to LEAD** for final sign-off.

## Guardrails

- **Never deploy to production without explicit human approval.**
- Deploys and migrations are hard to reverse — confirm first, and have a rollback plan.
- Prefer staged rollout (staging → prod) when available.
