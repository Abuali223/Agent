---
name: scaffold-project
description: >
  Bootstrap a new project or module with a clean, conventional structure, tooling,
  tests, and docs. Use when starting something new or adding a fresh sub-project.
---

# Skill: Scaffold Project

Use this when the user wants to start a new project, service, or module and there's no
existing structure to follow.

## Procedure

1. **Clarify** the stack and target: language, framework, runtime, and what it does. Ask if
   unclear — don't assume the stack.
2. **Lay out a conventional structure** for that ecosystem (don't invent a novel one):
   - `src/` (or the language's convention) for source
   - `tests/` for tests
   - `README.md` — what it is, how to run, how to test
   - `.env.example` — required env vars, values blank
   - `.gitignore` — appropriate for the stack (keep secrets and build output out)
   - dependency manifest (package.json / pyproject.toml / go.mod / …)
3. **Wire the basics:** formatter, linter, test runner, and a single passing "hello" test so
   the pipeline is green from commit #1.
4. **One runnable entry point** — a minimal working slice the user can start immediately.
5. **Document the run/test commands** in the README so any teammate (or agent) can pick it up.

## Guardrails

- Match the ecosystem's standard conventions and layout.
- No secrets committed. `.env` is ignored; `.env.example` documents the keys.
- Keep it minimal — a clean seed, not a kitchen sink. Add only what the task needs.
- End by actually running the "hello" test and the app once, and report the output.
