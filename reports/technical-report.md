# Technical Penetration Test Report

## 1. Document Control

| Field | Value |
|---|---|
| Project | IronGate — Web & API Penetration Test |
| Client | B2B E-commerce Platform (anonymized) |
| Version | 1.0 |
| Date | 2026-04-20 |
| Author | Penetration Tester (Junior) |
| Reviewed by | Engagement Lead (peer review) |
| Classification | Confidential |

## 2. Executive Overview

An authorized web application and API penetration test was performed against the client's B2B e-commerce staging environment. The assessment identified 5 validated findings (2 High, 2 Medium, 1 Low). The primary risks are broken object-level authorization on order data and SQL injection in a search parameter. See [executive-summary.md](executive-summary.md) for the non-technical summary.

## 3. Objectives

- Assess authentication, session management, and access control across user roles.
- Test critical business flows (sign-in, account management, cart, checkout, orders).
- Identify and manually validate OWASP Top 10 / API Top 10 vulnerabilities.
- Provide risk-prioritized remediation guidance and retest criteria.

## 4. Scope

### In Scope

| Asset | Description |
|---|---|
| `https://staging.shop.example` | Web application |
| `https://staging-api.shop.example/api` | REST API |
| `/api/auth/*` | Login, logout, refresh, password reset |
| `/api/users/*` | User profile/account |
| `/api/orders/*` | Order creation/list/detail |
| `/api/products/*` | Product listing/search/detail |
| `/api/cart/*` | Cart and checkout support |

Roles tested: `customer`, `support`, `admin`.

### Out of Scope

DoS/DDoS, social engineering, third-party payment processors, cloud console, source code review, mobile apps.

### Rules of Engagement

Testing followed the approved [Rules of Engagement](../docs/rules-of-engagement.md). All tests were authorized, non-destructive, and rate-limited.

## 5. Methodology

Testing followed OWASP WSTG v4.2, OWASP API Security Top 10 (2023), and OWASP Top 10 (2021). Full methodology: [methodology.md](../docs/methodology.md).

Phases: pre-engagement → reconnaissance/mapping → threat modeling → manual testing → validation → reporting.

## 6. Environment & Access

| Item | Details |
|---|---|
| Environment | Staging (production-like), anonymized |
| Access | VPN + test accounts provided by client |
| Accounts | 2 customer accounts, 1 support, 1 admin |
| Test window | 2026-04-06 to 2026-04-17 |
| Data handling | Test data only; evidence sanitized |

## 7. Tools Used

- Burp Suite Professional (Proxy, Repeater, Intruder, Autorize)
- Postman / curl
- ffuf (controlled content discovery)
- Nmap (scoped service discovery)
- Browser DevTools
- Python 3 / Bash (repeatable checks)

## 8. Findings Summary

| ID | Title | Severity | CVSS v3.1 | OWASP | Status |
|---|---|---:|---:|---|---|
| F-001 | Broken Object Level Authorization (BOLA/IDOR) on Order Endpoint | High | 8.1 | API1:2023 / A01:2021 | Open |
| F-002 | SQL Injection in Product Search Parameter | High | 8.6 | A03:2021 | Open |
| F-003 | Excessive Data Exposure in Order/User API Responses | Medium | 5.3 | API3:2023 / A01:2021 | Open |
| F-004 | Weak Password Policy on Account Registration | Medium | 5.4 | A07:2021 | Open |
| F-005 | Missing Rate Limiting on Authentication Endpoint | Low | 3.7 | API4:2023 / A07:2021 | Open |

## 9. Detailed Findings

Detailed per-finding reports are in [`reports/findings/`](findings/):

- [F-001 — BOLA/IDOR on Order Endpoint](findings/F-001-bola-order-access.md)
- [F-002 — SQL Injection in Search Parameter](findings/F-002-sqli-search.md)
- [F-003 — Excessive Data Exposure in API Responses](findings/F-003-excessive-data-exposure.md)
- [F-004 — Weak Password Policy](findings/F-004-weak-password-policy.md)
- [F-005 — Missing Rate Limiting on Authentication Endpoint](findings/F-005-missing-rate-limiting.md)

## 10. Positive Observations

- Logout invalidated the active session in sampled tests.
- Password reset tokens were single-use and time-limited in sampled tests.
- Server-side price validation prevented basic cart price tampering in sampled tests.
- HTTPS was enforced; HTTP redirected to HTTPS.
- Admin endpoints rejected unauthenticated and customer-role requests in sampled tests.

## 11. Risk Prioritization

### Fix Now
- **F-001 BOLA/IDOR:** direct unauthorized access to customer data.
- **F-002 SQL Injection:** unsafe query handling with high impact.

### Fix Next
- **F-003 Excessive Data Exposure:** reduces attacker reconnaissance capability.
- **F-004 Weak Password Policy:** lowers account takeover likelihood.

### Hardening
- **F-005 Missing Rate Limiting:** defense-in-depth against credential attacks.

## 12. Remediation Roadmap

| Priority | Action | Owner | Target |
|---|---|---|---:|
| P0 | Implement object-level authorization middleware/checks for all ID-based resources | Backend | 7 days |
| P0 | Parameterize all SQL queries; add query linting; restrict DB user privileges | Backend | 7 days |
| P1 | Define response DTOs/schemas; remove internal fields | Backend/API | 30 days |
| P1 | Enforce password policy + breached-password checks; plan MFA | Backend/Product | 30 days |
| P2 | Add rate limiting/throttling and auth anomaly monitoring | Platform/Backend | 45 days |
| P1 | Add automated access-control and injection regression tests | QA/Engineering | 30 days |
| P1 | Retest all findings | Security | After fixes |

## 13. Retest Plan

Retesting should be performed in staging after fixes are deployed. Use [../checklists/retest-checklist.md](../checklists/retest-checklist.md). Each finding is considered closed only when:

- The original reproduction no longer works.
- A negative/abuse-case test is added.
- No regression is observed in adjacent endpoints.

## 14. Limitations

- Point-in-time assessment (2026-04-06 to 2026-04-17).
- Staging environment only; production configuration may differ.
- No source code review, DoS, or third-party testing.
- Limited to provided roles and functionality available during the test window.

## 15. Conclusion

The application contains meaningful security controls but has two high-risk weaknesses in access control and input handling. Addressing F-001 and F-002 should be the immediate priority. The included retest checklist should be used to verify closure and prevent regression.
