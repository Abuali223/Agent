# Rule: Team Coordination

**Scope:** Always on. How the Antigravity Strike Team coordinates work.

## Operating model

- Treat every non-trivial request as a team effort. The **Architect (LEAD)** owns the plan;
  specialists own their lanes (see `docs/AGENT-ROLES.md`).
- Prefer **parallel subagents** for independent work (e.g. backend + frontend at once).
  Spawn them from the Agent Manager / `/agents`. Give each a single, clear objective.
- Each subagent returns a short structured report: *what changed, what was verified, what's
  left, and any risks*. The LEAD merges these and resolves conflicts.

## Handoff protocol

When one role hands work to another, include:

1. **Goal** — one sentence.
2. **Context** — files touched, key decisions, links to Artifacts.
3. **State** — what works, what doesn't, how to run it.
4. **Ask** — exactly what the next role should do.

## Escalation — ask the human when:

- A decision changes architecture, data models, or public APIs.
- Requirements are ambiguous or could be read two ways.
- A change is hard to reverse (deleting data, force-push, deploying to prod).
- A dependency or approach carries licensing, cost, or security implications.

Never silently guess on the above. A 20-second question beats an hour of rework.

## Memory discipline

Antigravity agents start fresh each session. Whenever you learn a durable fact about this
project (a convention, a gotcha, a command), **write it into the relevant rule file** so the
whole team has it next session. Do not rely on conversation memory.
