# Evidence (Sanitized)

This folder contains sanitized evidence supporting the IronGate findings. All customer data, tokens, internal hostnames, and secrets have been redacted or replaced with test values.

## Structure

- `http/` — sanitized HTTP request/response captures.
- `screenshots/` — screenshot notes/placeholders (no sensitive live data).

## Handling Rules

- Evidence was collected only from authorized staging systems.
- Only minimum necessary proof was captured.
- PII, credentials, session tokens, and internal infrastructure details are redacted.
- Raw/unredacted evidence must not be committed to version control.

## Evidence Index

| Finding | Evidence | Description |
|---|---|---|
| F-001 | `http/f-001-bola-order-access.http` | IDOR/BOLA order access request/response pair |
| F-002 | `http/f-002-sqli-search.http` | Boolean-based SQLi probe requests/responses |
| F-003 | `http/f-003-excessive-data-exposure.http` | Overexposed user/order API response fields |
| F-004 | `http/f-004-weak-password-policy.http` | Weak password acceptance evidence |
| F-005 | `http/f-005-auth-rate-limit.http` | Repeated failed login attempts without throttling |
| F-001 | `screenshots/f-001-bola-order-access.md` | Screenshot capture note |
| F-002 | `screenshots/f-002-sqli-search.md` | Screenshot capture note |
| F-003 | `screenshots/f-003-excessive-data-exposure.md` | Screenshot capture note |
| F-004 | `screenshots/f-004-weak-password-policy.md` | Screenshot capture note |
| F-005 | `screenshots/f-005-auth-rate-limit.md` | Screenshot capture note |
