# Threat Model (Lightweight)

## Purpose

This lightweight threat model guided test prioritization for the IronGate engagement. It focuses on business-critical B2B e-commerce workflows and the most plausible attacker paths.

## Assets

| Asset | Sensitivity | Notes |
|---|---|---|
| Customer PII (name, email, address, phone) | High | Exposed through account/order flows |
| Order records and invoices | High | Business-sensitive; linked to customer identity |
| Authentication credentials/tokens | Critical | Account takeover risk |
| Session tokens / JWTs | Critical | Session hijacking/abuse |
| Admin/support functions | High | Privilege escalation impact |
| Pricing/cart/checkout state | Medium | Business-logic abuse potential |
| Internal IDs and operational metadata | Medium | Enables enumeration and targeted attacks |

## Actors

| Actor | Capability | Motivation |
|---|---|---|
| Unauthenticated attacker | Internet access to login/public endpoints | Account takeover, data scraping |
| Authenticated customer (malicious) | Valid low-privilege account | Access other users' data, manipulate orders |
| Support user (abused account) | Elevated support privileges | Excessive data access, privilege misuse |
| Automated bot | Credential stuffing/enumeration scripts | Account takeover at scale |

## Trust Boundaries

- Public internet -> web frontend
- Web frontend -> REST API
- API -> authentication/session layer
- API -> authorization layer (role/object checks)
- API -> database/service layer
- User role boundary: customer < support < admin

## High-Risk Abuse Cases

| ID | Abuse Case | Primary Controls to Test |
|---|---|---|
| AC-01 | Customer accesses another customer's order by changing ID | Object-level authorization (BOLA/IDOR) |
| AC-02 | Customer accesses admin/support endpoints or actions | Function-level authorization (BFLA) |
| AC-03 | Attacker injects SQL through search/filter parameters | Parameterized queries, input validation |
| AC-04 | Attacker brute-forces/stuffs credentials on login | Rate limiting, lockout, monitoring, MFA |
| AC-05 | API returns more data than UI needs | DTO minimization, response schema |
| AC-06 | Password reset/token flow abused for takeover | Token randomness/expiry/single-use |
| AC-07 | Cart/checkout manipulated to alter prices or ownership | Server-side business-rule enforcement |
| AC-08 | Session remains valid after logout/password change | Session invalidation/rotation |

## Prioritized Test Focus

1. **Access control on object IDs** — highest business impact for B2B orders/PII.
2. **Authentication/session robustness** — account takeover risk.
3. **Injection on search and filter parameters** — common high-impact flaw.
4. **Business logic in cart/checkout/orders** — fraud/integrity risk.
5. **API response minimization and schema enforcement** — data exposure reduction.

## Result Mapping

| Abuse Case | Result |
|---|---|
| AC-01 | Confirmed — F-001 (High) |
| AC-02 | No exploitable BFLA confirmed; admin endpoints enforced role checks in sampled tests |
| AC-03 | Confirmed — F-002 (High) |
| AC-04 | Partially confirmed — F-005 (Low, missing effective rate limiting) |
| AC-05 | Confirmed — F-003 (Medium) |
| AC-06 | No exploit confirmed; tokens expired and were single-use in sampled tests |
| AC-07 | No exploit confirmed; server-side price validation enforced in sampled tests |
| AC-08 | No exploit confirmed; logout invalidated session in sampled tests |
