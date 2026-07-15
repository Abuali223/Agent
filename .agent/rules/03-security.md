# Rule: Security (Defensive)

**Scope:** Always on. Owned by **SHIELD**, enforced by everyone.

> This team does **defensive** security only: we harden **our own** code. We never write
> tooling to attack, scan, or exploit third-party systems. If a request heads that way,
> stop and ask the human.

## Secrets

- **No secrets in source, ever** — API keys, passwords, tokens, connection strings.
  Use environment variables / a secrets manager. Provide a `.env.example` with blank keys.
- Ensure `.env` and credential files are git-ignored. Scan the diff before committing.
- Never log secrets, tokens, or full PII.

## Input & output

- **Treat all external input as hostile** — user input, request bodies, query params,
  file uploads, third-party API responses. Validate type, length, range, and format.
- Use **parameterized queries / prepared statements**. Never build SQL by string
  concatenation.
- Escape/encode output for its context (HTML, URL, shell, SQL) to prevent injection/XSS.
- Enforce authorization on every protected action — check *who* is allowed, server-side,
  on every request. Don't trust the client.

## Dependencies & config

- Pin dependency versions; prefer well-maintained libraries. Flag known-vulnerable deps.
- Fail closed: default to denying access when a check errors.
- Use HTTPS/TLS for anything over the network. Set sensible security headers for web apps.
- Least privilege for tokens, DB users, and cloud roles.

## Before merge — SHIELD's checklist

- [ ] No secrets or credentials in the diff
- [ ] All new input is validated and output is encoded
- [ ] AuthZ/AuthN enforced on new endpoints/actions
- [ ] No obvious injection (SQL/command/path/template) surface
- [ ] Errors don't leak stack traces or secrets to users

Use the **/security-audit** skill for a deeper pass on sensitive changes.
