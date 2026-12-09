# OWASP WSTG Coverage Checklist

**Project:** IronGate  
**Tester:** Junior Penetration Tester  
**Date:** 2026-04-06 to 2026-04-17  
**Legend:** ✅ Tested / 🟡 Partial / ⛔ Not tested (out of scope / not applicable) / 🔎 Finding

## Information Gathering

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-INFO-01 | Conduct Search Engine Discovery | ✅ | No sensitive indexed staging pages observed. |
| WSTG-INFO-02 | Fingerprint Web Server | ✅ | Server headers revealed minimal info; version leakage low. |
| WSTG-INFO-03 | Review Webserver Metafiles | ✅ | `robots.txt` reviewed; no sensitive paths exposed. |
| WSTG-INFO-05 | Review Webpage Content for Information Leakage | 🔎 | Internal fields exposed in API responses (F-003). |
| WSTG-INFO-06 | Identify Application Entry Points | ✅ | Routes/endpoints mapped via proxy + docs. |
| WSTG-INFO-07 | Map Execution Paths | ✅ | Critical flows mapped (auth/cart/checkout/orders). |
| WSTG-INFO-08 | Fingerprint Web Application Framework | 🟡 | Limited fingerprinting; not a primary objective. |
| WSTG-INFO-10 | Map Application Architecture | ✅ | Web/API/data boundary mapped. |

## Configuration & Deployment

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-CONF-02 | Test Application Platform Configuration | ✅ | No debug endpoints found in scope. |
| WSTG-CONF-03 | Test File Extensions Handling | 🟡 | Spot-checked common extensions. |
| WSTG-CONF-06 | Test HTTP Methods | ✅ | Unsupported methods rejected on sampled endpoints. |
| WSTG-CONF-07 | Test HTTP Strict Transport Security | ✅ | HTTPS enforced; HSTS present. |
| WSTG-CONF-12 | Test for Content Security Policy | 🟡 | CSP present but could be tightened (informational, not reported). |

## Identity Management

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-IDNT-01 | Test Role Definitions | ✅ | Customer/support/admin roles tested. |
| WSTG-IDNT-02 | Test User Registration Process | 🔎 | Weak password policy observed (F-004). |
| WSTG-IDNT-04 | Test for Account Enumeration | ✅ | Generic login errors; reset flow did not clearly enumerate (sampled). |

## Authentication

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-ATHN-01 | Test for Credentials Transported over Encrypted Channel | ✅ | HTTPS enforced. |
| WSTG-ATHN-02 | Test for Default Credentials | ✅ | No default credentials identified. |
| WSTG-ATHN-03 | Test for Weak Lock Out Mechanism | 🔎 | Missing effective rate limiting/lockout (F-005). |
| WSTG-ATHN-04 | Test for Bypassing Authentication Schema | ✅ | No auth bypass found in sampled flows. |
| WSTG-ATHN-06 | Test for Browser Cache Weaknesses | 🟡 | Basic cache checks on auth pages. |
| WSTG-ATHN-07 | Test for Weak Password Policy | 🔎 | Weak passwords accepted (F-004). |

## Authorization

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-ATHZ-01 | Test Directory Traversal/File Include | ✅ | No traversal found in sampled parameters. |
| WSTG-ATHZ-02 | Test for Bypassing Authorization Schema | ✅ | Admin endpoints rejected customer role in sampled tests. |
| WSTG-ATHZ-03 | Test for Privilege Escalation | ✅ | No vertical escalation confirmed. |
| WSTG-ATHZ-04 | Test for Insecure Direct Object References (IDOR) | 🔎 | Order object IDOR/BOLA confirmed (F-001). |

## Session Management

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-SESS-01 | Test for Session Management Schema | ✅ | Tokens issued on login; invalidated on logout (sampled). |
| WSTG-SESS-02 | Test for Cookies Attributes | ✅ | `HttpOnly`, `Secure`, `SameSite` observed on session cookie. |
| WSTG-SESS-04 | Test for Session Expiration | ✅ | Token expiration enforced. |
| WSTG-SESS-06 | Test for Logout Functionality | ✅ | Session invalidated after logout (sampled). |
| WSTG-SESS-08 | Test for Session Puzzling | 🟡 | No obvious issues; limited coverage. |

## Input Validation

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-INPV-01 | Test for Reflected Cross Site Scripting | ✅ | No reflected XSS confirmed. |
| WSTG-INPV-02 | Test for Stored Cross Site Scripting | 🟡 | Limited to profile/cart text fields; no stored XSS confirmed. |
| WSTG-INPV-05 | Test for SQL Injection | 🔎 | SQL injection confirmed in search parameter (F-002). |
| WSTG-INPV-12 | Test for Command Injection | ✅ | No command injection indicators found. |
| WSTG-INPV-18 | Test for Server-side Template Injection | ✅ | No SSTI indicators found. |

## Error Handling

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-ERRH-01 | Test for Improper Error Handling | ✅ | Generic errors on auth; no stack traces in sampled responses. |
| WSTG-ERRH-02 | Test for Stack Traces | ✅ | No stack traces exposed. |

## Business Logic

| WSTG ID | Test | Status | Notes |
|---|---|---:|---|
| WSTG-BUSL-01 | Test Business Logic Data Validation | ✅ | Server-side price validation enforced (sampled). |
| WSTG-BUSL-02 | Test Ability to Forge Requests | ✅ | CSRF/token protections observed on state-changing flows (sampled). |
| WSTG-BUSL-09 | Test Upload of Malicious Files | ⛔ | No file upload feature in scope. |

## API / Client-side (Supplemental)

| Test | Status | Notes |
|---|---:|---|
| API object-level authorization (BOLA) | 🔎 | Confirmed (F-001). |
| API response schema / excessive data exposure | 🔎 | Confirmed (F-003). |
| Rate limiting / resource consumption | 🔎 | Confirmed missing on login (F-005). |
| Mass assignment | ✅ | No mass assignment confirmed in sampled endpoints. |
| CORS misconfiguration | ✅ | No overly permissive CORS observed. |

## Out of Scope / Not Performed

- Denial-of-service / stress testing.
- Social engineering / phishing.
- Third-party payment processor testing.
- Cloud infrastructure / console review.
- Source code review.
- Mobile application testing.
