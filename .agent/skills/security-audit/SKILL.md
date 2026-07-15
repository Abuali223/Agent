---
name: security-audit
description: >
  Defensive security review of our own code changes — secrets, input validation,
  authorization, and injection surface. Use before merging anything that touches
  input, auth, data, or external I/O.
---

# Skill: Security Audit (Defensive)

Owned by **SHIELD**. A focused defensive pass over **our own** code. This skill never
targets, scans, or exploits third-party systems — if a request heads that way, stop and
ask the human.

## What to review

1. **Secrets** — grep the diff for keys, tokens, passwords, connection strings. Confirm
   `.env` is ignored and `.env.example` documents the keys. Nothing secret in logs.
2. **Input validation** — every external input (request bodies, params, uploads, third-party
   responses) is validated for type, length, range, and format. Reject, don't sanitize-and-hope.
3. **Injection** — SQL uses parameterized queries; no string-built shell/OS commands; no
   unsafe template/`eval`; path inputs are constrained (no traversal).
4. **Output encoding** — user-controlled data is escaped for its sink (HTML → XSS, URL, etc.).
5. **AuthN/AuthZ** — every protected action checks identity *and* permission, server-side,
   on every request. No trusting the client. Fail closed on errors.
6. **Transport & config** — HTTPS/TLS in transit; least-privilege tokens and DB users;
   sensible security headers for web apps.
7. **Error handling** — no stack traces, secrets, or internal details leaked to users.

## Output

A findings report, most severe first:

- **Severity** (critical / high / medium / low)
- **Location** (file:line)
- **Issue** — what's exploitable and how it could go wrong
- **Fix** — a concrete, minimal remediation

If nothing is found, say so plainly and list what you checked. Then hand back to GATE/LEAD.
