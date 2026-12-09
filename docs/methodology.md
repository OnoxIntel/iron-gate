# Methodology

## Standards Used

- **OWASP Web Security Testing Guide (WSTG) v4.2** — primary web testing reference.
- **OWASP API Security Top 10 (2023)** — API-specific risk coverage.
- **OWASP Top 10 (2021)** — common web application risk categories.
- **CVSS v3.1** — base severity scoring, adjusted with business context.

## Testing Phases

### 1. Pre-engagement
- Confirmed written authorization and RoE.
- Validated scope, test accounts, access, and emergency contacts.
- Defined severity model, evidence handling, and communication plan.

### 2. Reconnaissance & Attack Surface Mapping
- Mapped visible application routes and user flows.
- Enumerated API endpoints from documentation and observed traffic.
- Identified roles, object identifiers, parameters, and state-changing actions.
- Captured baseline requests/responses in Burp Suite.

**Outputs:** endpoint inventory, role matrix, high-risk workflow list.

### 3. Threat Modeling
- Identified critical assets: customer PII, order data, authentication tokens, admin functions.
- Defined abuse cases: account takeover, unauthorized order access, privilege escalation, data extraction.
- Prioritized tests based on business impact and exposure.

See: [threat-model.md](threat-model.md)

### 4. Manual Testing

#### Authentication & Session Management
- Login/logout behavior, password reset flow, token handling.
- Session expiration, cookie flags, session invalidation.
- Brute-force/rate-limit resilience (controlled, low-volume).
- MFA/password policy checks.

#### Access Control
- Horizontal access control (BOLA/IDOR) across customer-owned objects.
- Vertical access control (BFLA/privilege escalation) across roles.
- Forced browsing to admin/support endpoints.
- Parameter tampering for role/ownership identifiers.

#### Input Validation & Injection
- SQL/NoSQL injection, reflected/stored XSS, template injection indicators.
- Validation on query, path, JSON body, and header inputs.
- Error handling and verbose messages.

#### Business Logic
- Cart/checkout integrity (price/quantity/ownership manipulation).
- Order state manipulation.
- Duplicate/refund/cancel workflow abuse cases (non-destructive).

#### API Security
- Object-level and function-level authorization.
- Excessive data exposure / mass assignment.
- Security misconfiguration, CORS, content types.
- Resource enumeration and pagination behavior.

#### Configuration & Transport
- TLS/HTTPS enforcement, HSTS, security headers.
- CORS policy, cookie attributes, cache controls.
- Error pages and information leakage.

### 5. Validation & Evidence
- Reproduced findings manually to confirm exploitability.
- Used minimal, non-destructive proofs.
- Removed false positives (e.g., scanner-only signals).
- Sanitized evidence before storing/reporting.

### 6. Risk Rating
Each finding rated using:

- **CVSS v3.1 base score** for technical severity.
- **Business context** (data sensitivity, exposed role, exploitability, detectability).
- **Likelihood/impact rationale** documented in the finding.

### 7. Reporting & Readout
- Executive summary for management.
- Technical report for engineering/remediation.
- Per-finding reproduction and fix guidance.
- Retest checklist for closure verification.

## Test Coverage

Coverage is tracked in [../checklists/owasp-wstg-coverage.md](../checklists/owasp-wstg-coverage.md).

## Limitations

- Point-in-time assessment: results reflect the environment during 2026-04-06 to 2026-04-17.
- No source code review or white-box testing.
- No DoS/stress testing.
- Third-party integrations were excluded.
- Staging environment may differ slightly from production configuration.

## Quality Controls

- All findings manually validated.
- No automated finding reported without confirmation.
- Evidence sanitized.
- Reproduction steps tested for clarity.
- Remediation guidance mapped to root cause, not only symptom.
