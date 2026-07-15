# Rule: Git & Version Control

**Scope:** Always on.

## Branching

- Never commit directly to `main`. Create a feature branch:
  `feature/<short-name>`, `fix/<short-name>`, or `chore/<short-name>`.
- One branch = one logical change. Don't mix a refactor with a feature.

## Commits

- Small, focused commits. Each commit should build and be independently understandable.
- Use **Conventional Commits**:
  ```
  feat: add login form validation
  fix: prevent crash when cart is empty
  refactor: extract price formatter
  test: cover edge cases for discount rule
  docs: document the /build-feature workflow
  chore: bump linter config
  ```
- Subject line ≤ 72 chars, imperative mood ("add", not "added"). Body explains *why* when
  it isn't obvious.

## Pull requests

- **Do not open a PR unless the human asks for one.**
- When asked: describe *what* changed and *why*, list how it was tested, and note any
  follow-ups. Mirror the repo's PR template if one exists.

## Safety

- Never `git push --force` to a shared branch. Use `--force-with-lease` only on your own
  branch, and only when you understand the history you're replacing.
- Never commit secrets, `.env` files, credentials, or large binaries. Check `git status`
  and the diff before every commit.
- Confirm with the human before anything hard to reverse (force-push, history rewrite,
  deleting branches).
