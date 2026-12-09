# F-005 — Missing Rate Limiting on Authentication Endpoint

| Field | Value |
|---|---|
| Finding ID | F-005 |
| Title | Missing Rate Limiting on Authentication Endpoint |
| Severity | Low |
| CVSS v3.1 | 3.7 (`AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:N/A:N`) |
| Status | Open |
| OWASP | API4:2023 Unrestricted Resource Consumption; A07:2021 Identification and Authentication Failures |
| Affected Asset | `POST /api/auth/login` |
| Environment | Staging (authorized) |
| Date Found | 2026-04-10 |
| Tester | Junior Penetration Tester |

## Summary

The login endpoint accepted a high number of failed authentication attempts without effective rate limiting, lockout, or progressive delay. A controlled low-volume test demonstrated that repeated failed attempts were processed without throttling controls.

## Affected Endpoint(s)

- `POST /api/auth/login`
- Related endpoints recommended for review: `/api/auth/password/reset`, `/api/auth/refresh`

## Preconditions

- No authentication required.
- Knowledge of a target username/email (or ability to enumerate).

## Reproduction Steps

1. Send a valid login request to confirm baseline behavior.
2. Send a series of failed login attempts for the same account using invalid passwords at a controlled rate.
3. Observe that responses continue to return `401 Unauthorized` with no delay, CAPTCHA, lockout, or `429 Too Many Requests`.
4. Confirm the legitimate account can still log in immediately after the attempts (no lockout/alert observed in UI).

> Note: Testing was rate-limited and kept to a small number of attempts to avoid service impact, per RoE.

## Evidence (Sanitized)

### Failed attempt request

```http
POST /api/auth/login HTTP/1.1
Host: staging-api.shop.example
Content-Type: application/json
Accept: application/json

{
  "email": "customer.a@example.test",
  "password": "WrongPassword123!"
}
```

### Failed attempt response

```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json

{
  "error": "Invalid credentials"
}
```

### Controlled test observation

| Attempt | Password | HTTP Status | Response time (approx.) | Throttling observed |
|---:|---|---:|---:|---|
| 1 | invalid | 401 | 210 ms | No |
| 5 | invalid | 401 | 205 ms | No |
| 10 | invalid | 401 | 198 ms | No |
| 20 | invalid | 401 | 215 ms | No |
| 21 | valid | 200 | 220 ms | No lockout |

**Observation:** No rate-limit headers (`Retry-After`, `X-RateLimit-*`), no progressive delays, and no account lockout were observed during the controlled test.

## Impact

- Increases feasibility of password spraying and credential stuffing.
- Combined with weak passwords (F-004), increases account takeover risk.
- Enables noisy abuse without immediate defensive response.

## Root Cause

Authentication endpoints lacked effective anti-automation controls (rate limiting, throttling, lockout/cooldown, anomaly detection).

## Remediation

1. **Rate limit login attempts** per IP, per account, and per device/fingerprint.
2. **Add progressive delays** or temporary lockouts after repeated failures.
3. **Return generic auth errors** (already present) and avoid user enumeration.
4. **Add CAPTCHA/step-up** after risk thresholds.
5. **Monitor and alert** on failed-login spikes and distributed spray patterns.
6. **Protect password reset and token endpoints** with similar controls.
7. **Support MFA** for high-risk and privileged accounts.

## Retest Criteria

- [ ] Repeated failed logins trigger throttling (429) or progressive delay.
- [ ] Rate limits apply per account and per IP.
- [ ] Legitimate user is not permanently locked out by a small typo burst (usable lockout policy).
- [ ] Monitoring/alerting exists for brute-force patterns.
- [ ] Password reset endpoint has equivalent protections.

## References

- OWASP API Security Top 10 2023 — API4: Unrestricted Resource Consumption
- OWASP WSTG — WSTG-ATHN-03 Testing for Weak Lock Out Mechanism
- OWASP Authentication Cheat Sheet
- CWE-307: Improper Restriction of Excessive Authentication Attempts
