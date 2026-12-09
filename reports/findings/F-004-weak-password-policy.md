# F-004 — Weak Password Policy on Account Registration

| Field | Value |
|---|---|
| Finding ID | F-004 |
| Title | Weak Password Policy on Account Registration |
| Severity | Medium |
| CVSS v3.1 | 5.4 (`AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N`) |
| Status | Open |
| OWASP | A07:2021 Identification and Authentication Failures |
| Affected Asset | `POST /api/auth/register`, `POST /api/auth/password/reset/confirm` |
| Environment | Staging (authorized) |
| Date Found | 2026-04-10 |
| Tester | Junior Penetration Tester |

## Summary

The account registration and password reset confirmation flows accepted weak passwords that do not meet modern baseline recommendations. The application allowed short and common passwords, increasing the likelihood of successful password guessing and credential-stuffing attacks.

## Affected Endpoint(s)

- `POST /api/auth/register`
- `POST /api/auth/password/reset/confirm` (same weak policy observed)

## Preconditions

- No authentication required for registration.
- Password reset flow available to any user with a valid reset token.

## Reproduction Steps

1. Submit a registration request with a weak password:

```http
POST /api/auth/register HTTP/1.1
Host: staging-api.shop.example
Content-Type: application/json
Accept: application/json

{
  "name": "Test Weak Password",
  "email": "weakpass-test@example.test",
  "password": "Password1"
}
```

2. Observe that the account is created (HTTP 201).
3. Repeat with other weak values (e.g., `12345678`, `company123`) in staging test accounts; weak values were accepted.

## Evidence (Sanitized)

### Request

```http
POST /api/auth/register HTTP/1.1
Host: staging-api.shop.example
Content-Type: application/json

{
  "name": "Test Weak Password",
  "email": "weakpass-test@example.test",
  "password": "Password1"
}
```

### Response

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 2099,
  "email": "weakpass-test@example.test",
  "message": "Account created"
}
```

### Observed policy behavior

| Password tried | Result | Expected |
|---|---|---|
| `Password1` | Accepted | Reject (common/weak) |
| `12345678` | Accepted | Reject (common/too weak) |
| `short1` | Rejected | Reject (too short) — minimum appeared to be 8 chars |

**Observation:** A minimum length existed (8 chars) but there was no meaningful complexity/breached-password check.

## Impact

- Increased likelihood of account compromise through guessing and credential stuffing.
- Higher risk for accounts reusing passwords leaked in other breaches.
- Potential unauthorized access to customer data and business orders.

## Root Cause

Password validation enforced only a minimal length check and did not evaluate password strength against common/breached password lists or stronger policy rules.

## Remediation

1. **Enforce a stronger password policy:**
   - Minimum length 12+ (or 8+ with strong compensating controls per NIST 800-63B).
   - Block common/breached passwords (e.g., Have I Been Pwned password list or local blocklist).
   - Allow long passphrases and all printable characters.
2. **Do not rely on composition rules alone** (complexity rules can harm usability without improving security).
3. **Add MFA** for privileged accounts and offer it to all users.
4. **Implement rate limiting and breach detection** on login (see F-005).
5. **Provide clear user feedback** when a password is rejected.
6. **Apply the same policy** to registration, password reset, and password change.

## Retest Criteria

- [ ] Common passwords (`Password1`, `12345678`, `qwerty123`) are rejected.
- [ ] Breached-password blocklist is enforced.
- [ ] Minimum length/strength requirements are enforced consistently.
- [ ] Policy is enforced on register, reset, and change-password flows.
- [ ] User receives clear, non-sensitive error messaging.

## References

- OWASP Top 10 2021 — A07: Identification and Authentication Failures
- OWASP ASVS 5.0 — V2 Authentication
- NIST SP 800-63B — Digital Identity Guidelines (Memorized Secrets)
- CWE-521: Weak Password Requirements
