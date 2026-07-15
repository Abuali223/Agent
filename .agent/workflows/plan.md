---
name: plan
description: LEAD drafts an implementation plan before any code is written.
---

# Workflow: /plan

**Role:** LEAD (Architect). Run this first for any non-trivial task.

## Steps

1. **Restate the goal** in one or two sentences. If anything is ambiguous, ask the human
   now — do not proceed on a guess.
2. **Explore** the relevant code and docs. List the files and modules involved.
3. **Draft the plan** and save it as an Artifact:
   - Objective and success criteria (how we'll know it's done).
   - Steps in order, each a small verifiable slice.
   - Files to create/change per step.
   - Which roles do what (CORE / FACE / SHIELD / BREAKER / ROCKET).
   - Risks, unknowns, and open questions.
   - Test strategy.
4. **Size it.** If the task is large, mark where subagents can run in parallel.
5. **Confirm** the plan with the human before building. Adjust on feedback.

## Output

A short, skimmable plan (not an essay). End with: *"Ready to build? I'll start with step 1."*
