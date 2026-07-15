# Rule: Code Quality

**Scope:** Always on. Applies to all code written by any agent.

## Non-negotiables

- **Match the surrounding code.** Follow the existing style, naming, and structure of the
  file/project before introducing your own. Consistency beats personal preference.
- **Small functions, clear names.** A function does one thing. Names say what, not how.
- **No dead code, no commented-out blocks, no `TODO` without an owner and reason.**
- **Handle errors explicitly.** No silent `catch {}`. Fail loud in dev, degrade gracefully
  in prod. Never swallow an error you can't explain.
- **No magic numbers/strings.** Name them as constants.
- **Comment the "why", not the "what".** The code says what; comments explain intent,
  trade-offs, and non-obvious decisions.

## Structure

- Keep modules cohesive; separate concerns (I/O vs. logic vs. presentation).
- Prefer pure, testable functions. Push side effects to the edges.
- Don't over-engineer. Build for the requirement in front of you, not an imagined future.
  YAGNI. But do leave clean seams where change is likely.

## Before you say a change is finished

- It compiles/builds with no new warnings.
- Linter/formatter has been run (use the project's, don't invent one).
- No debugging leftovers (`print`, `console.log`, breakpoints).
- Public functions have a one-line doc comment when intent isn't obvious.

## Dependencies

- Prefer the standard library and what's already in the project.
- Adding a dependency is a decision — justify it, check its license and maintenance, and
  flag it to the LEAD/human. Never pull a large dep for a small job.
