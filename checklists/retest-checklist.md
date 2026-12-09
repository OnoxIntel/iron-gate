# Retest Checklist

**Project:** IronGate  
**Purpose:** Verify remediation of reported findings after fixes are deployed to staging.  
**Rule:** A finding is closed only when the original exploit fails, expected behavior is confirmed, and a regression control exists.

## Retest Status Legend

- `NOT STARTED`
- `IN PROGRESS`
- `FIX VERIFIED`
- `NOT FIXED`
- `PARTIALLY FIXED`

## Summary

| ID | Finding | Severity | Owner | Retest Status | Date | Tester | Notes |
|---|---|---:|---|---|---|---|---|
| F-001 | BOLA/IDOR on Order Endpoint | High | Backend | NOT STARTED |  |  |  |
| F-002 | SQL Injection in Search Parameter | High | Backend | NOT STARTED |  |  |  |
| F-003 | Excessive Data Exposure in API Responses | Medium | Backend/API | NOT STARTED |  |  |  |
| F-004 | Weak Password Policy | Medium | Backend/Product | NOT STARTED |  |  |  |
| F-005 | Missing Rate Limiting on Auth Endpoint | Low | Platform/Backend | NOT STARTED |  |  |  |

## F-001 — BOLA/IDOR on Order Endpoint (High)

**Original issue:** Customer A could access Customer B order by changing `orderId`.

- [ ] Reproduce original test: `GET /api/orders/{customerBOrderId}` as Customer A.
- [ ] Expected: `403 Forbidden` or `404 Not Found` (per API standard), no order data leaked.
- [ ] Verify Customer A can still access own order (`200 OK`).
- [ ] Verify unauthenticated request returns `401`.
- [ ] Verify support/admin access is explicitly defined and tested.
- [ ] Verify fix applied to similar endpoints (`/api/users/{id}`, invoices, addresses, etc.).
- [ ] Confirm automated regression test added in CI.
- [ ] Confirm logging/alerting for repeated unauthorized object access.

**Evidence to capture:** sanitized request/response for pass/fail case, test run ID/screenshot.

## F-002 — SQL Injection in Search Parameter (High)

**Original issue:** Boolean-based SQL injection in `search` parameter.

- [ ] Reproduce original boolean-true payload.
- [ ] Reproduce original boolean-false payload.
- [ ] Expected: payload treated as literal input; no query-logic change.
- [ ] Verify normal search still works (`search=chair`).
- [ ] Verify no SQL errors/stack traces leaked.
- [ ] Review code confirms parameterized query/prepared statement.
- [ ] Confirm DB account uses least privilege.
- [ ] Confirm regression test added for search/filter inputs.

**Evidence to capture:** before/after responses, code review note/PR reference.

## F-003 — Excessive Data Exposure in API Responses (Medium)

**Original issue:** API responses included internal/sensitive metadata.

- [ ] Request `GET /api/users/me` as customer.
- [ ] Request `GET /api/orders/{id}` as owner.
- [ ] Expected: only documented client-required fields returned.
- [ ] Confirm removed fields: `isAdmin`, `isSupport`, `passwordHashAlgo`, `lastLoginIp`, `failedLoginCount`, `internalNotes` (or justify restricted access).
- [ ] Verify OpenAPI schema matches response.
- [ ] Confirm DTO/serializer allowlist used.
- [ ] Confirm contract test prevents undocumented fields.

**Evidence to capture:** sanitized JSON response, OpenAPI diff/test result.

## F-004 — Weak Password Policy (Medium)

**Original issue:** Weak/common passwords accepted.

- [ ] Attempt registration with `Password1` (expect reject).
- [ ] Attempt registration with `12345678` (expect reject).
- [ ] Attempt known-breached/common password (expect reject).
- [ ] Attempt strong passphrase (expect accept).
- [ ] Verify same policy on password reset and change flows.
- [ ] Verify user-facing error is clear and non-sensitive.
- [ ] Confirm breached-password check/blocklist configured.

**Evidence to capture:** sanitized requests/responses for reject/accept cases.

## F-005 — Missing Rate Limiting on Authentication Endpoint (Low)

**Original issue:** Repeated failed logins had no throttling/lockout.

- [ ] Perform controlled failed-login attempts against test account.
- [ ] Expected: throttling (`429`), progressive delay, or temporary lockout after threshold.
- [ ] Verify rate limit applies per account and per IP/device.
- [ ] Verify legitimate login still possible after cooldown (usable policy).
- [ ] Verify password reset endpoint has equivalent protection.
- [ ] Confirm monitoring/alerting for brute-force/spray patterns.
- [ ] Confirm rate-limit response headers/policy documented.

**Evidence to capture:** timestamps/response codes, rate-limit headers, alert screenshot/log reference.

## Sign-off

| Role | Name | Signature/Approval | Date |
|---|---|---|---|
| Tester |  |  |  |
| Engineering Owner |  |  |  |
| Security Owner |  |  |  |
