# F-003 — Excessive Data Exposure in Order/User API Responses

| Field | Value |
|---|---|
| Finding ID | F-003 |
| Title | Excessive Data Exposure in Order/User API Responses |
| Severity | Medium |
| CVSS v3.1 | 5.3 (`AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N`) |
| Status | Open |
| OWASP | API3:2023 Broken Object Property Level Authorization (Excessive Data Exposure); A01:2021 Broken Access Control |
| Affected Asset | `GET /api/orders/{orderId}`, `GET /api/users/me` |
| Environment | Staging (authorized) |
| Date Found | 2026-04-09 |
| Tester | Junior Penetration Tester |

## Summary

API responses included internal fields not required by the client application, such as internal role flags, account status metadata, and internal identifiers. While not directly exploitable for privilege escalation by itself, the exposed data increases attacker knowledge and can facilitate targeted attacks.

## Affected Endpoint(s)

- `GET /api/orders/{orderId}`
- `GET /api/users/me`
- Similar pattern observed on other JSON responses (spot-checked)

## Preconditions

- Authenticated user session (any role).

## Reproduction Steps

1. Authenticate as a normal customer.
2. Request the current user profile:

```http
GET /api/users/me HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer <CUSTOMER_TOKEN>
Accept: application/json
```

3. Observe that the response contains fields not displayed or needed by the UI.
4. Request an order detail and observe similar internal fields.

## Evidence (Sanitized)

### Request

```http
GET /api/users/me HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer <REDACTED>
Accept: application/json
```

### Response (sanitized, excerpt)

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 2001,
  "email": "customer.a@example.test",
  "name": "Test User A",
  "role": "customer",
  "isAdmin": false,
  "isSupport": false,
  "accountStatus": "active",
  "internalNotes": null,
  "authProvider": "local",
  "passwordHashAlgo": "bcrypt",
  "lastLoginIp": "10.0.0.25",
  "failedLoginCount": 1,
  "createdAt": "2025-11-10T08:30:00Z",
  "updatedAt": "2026-04-05T10:11:02Z"
}
```

### Observed unnecessary/internal fields

| Field | Risk |
|---|---|
| `isAdmin`, `isSupport`, `role` internals | Reveals authorization model/role structure |
| `authProvider` | Reveals auth implementation details |
| `passwordHashAlgo` | Reveals credential storage implementation detail |
| `lastLoginIp` | Sensitive metadata; unnecessary to expose to client |
| `failedLoginCount` | Reveals account security state |
| `internalNotes` | Internal operational field |

## Impact

- Increases attack surface by exposing internal implementation details.
- Helps attackers map roles and authorization logic.
- May expose sensitive metadata (IP, security state).
- Can enable mass assignment if same schemas are reused for updates.

## Root Cause

API serialization returned full internal objects rather than explicit client-facing DTOs. No response schema allowlist was enforced.

## Remediation

1. **Return minimal DTOs** with only fields required by the client use case.
2. **Define explicit response schemas** (OpenAPI) and enforce them in tests.
3. **Use allowlist serialization** (never serialize raw ORM entities directly).
4. **Separate internal/admin models** from public/client models.
5. **Review endpoints for mass assignment** on corresponding write operations.
6. **Add API contract tests** that fail when undocumented fields appear.

## Retest Criteria

- [ ] `/api/users/me` returns only documented, necessary fields.
- [ ] `/api/orders/{id}` returns only documented, necessary fields.
- [ ] Internal metadata fields are removed or restricted to authorized roles.
- [ ] OpenAPI response schema matches actual responses.
- [ ] Automated contract test prevents regression.

## References

- OWASP API Security Top 10 2023 — API3: Broken Object Property Level Authorization
- OWASP WSTG — WSTG-INFO-05 Review Webpage Content for Information Leakage
- CWE-213: Exposure of Sensitive Information Due to Incompatible Policies
- CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
