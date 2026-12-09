# Rules of Engagement (RoE)

## 1. Document Control

| Field | Value |
|---|---|
| Project | IronGate — Web & API Penetration Test |
| Version | 1.0 |
| Date | 2026-04-03 |
| Prepared by | Penetration Tester (Junior) |
| Approved by | Client Security Owner / Product Owner (sanitized) |
| Classification | Confidential — Client Authorized Personnel Only |

## 2. Authorization

Testing was authorized in writing by the client prior to the assessment. The tester was permitted to perform security testing only against the assets listed in this document during the approved test window.

- **Authorization type:** Written authorization / signed RoE.
- **Test window:** 2026-04-06 09:00 to 2026-04-17 18:00 (local time).
- **Emergency stop contact:** Client Security Owner (contact details stored in private engagement record).
- **Tester contact:** Engagement lead/tester (contact details stored in private engagement record).

## 3. Scope

### In-scope assets

| Asset | Description |
|---|---|
| `https://staging.shop.example` | Web application (staging, production-like) |
| `https://staging-api.shop.example/api` | REST API base URL |
| `/api/auth/*` | Authentication endpoints |
| `/api/users/*` | User/profile endpoints |
| `/api/orders/*` | Order endpoints |
| `/api/products/*` | Product/catalog endpoints |
| `/api/cart/*` | Cart/checkout-support endpoints |

### Roles/accounts provided

| Role | Purpose |
|---|---|
| Customer A / Customer B | Object-level authorization testing |
| Support | Privilege boundary testing |
| Admin | Privilege boundary testing |

Credentials were issued by the client through a secure channel and rotated after the engagement.

## 4. Out of Scope

- Denial-of-service (DoS/DDoS), load/stress testing, or any activity intended to degrade availability.
- Social engineering, phishing, vishing, physical intrusion.
- Third-party services (payment gateway, shipping providers, email/SMS providers, CDN management plane).
- Production data destruction/modification.
- Mobile apps, internal corporate network, cloud management console.
- Source code review.

## 5. Allowed Test Activities

- Passive and active reconnaissance within scope.
- Manual web and API testing (OWASP WSTG / API Security Top 10).
- Authenticated and unauthenticated testing.
- Role-based access control testing (IDOR/BOLA/BFLA).
- Input validation and injection testing using non-destructive payloads.
- Business-logic testing for critical flows.
- Controlled proof-of-concept validation with minimal data exposure.
- Use of approved tooling (Burp Suite, Postman, ffuf, Nmap service discovery).

## 6. Prohibited Activities

- DoS/DDoS, brute-force at volumes that may impact availability.
- Mass automated scanning without rate limits.
- Exfiltration of real customer data.
- Persistence mechanisms (web shells, backdoors, malware).
- Modification/deletion of production or business-critical data.
- Pivoting to out-of-scope systems.
- Public disclosure of findings or evidence.

## 7. Data Handling

- Use synthetic/test data whenever possible.
- Do not download bulk customer records.
- Minimize data exposure in proofs (redact PII, tokens, secrets, internal hostnames).
- Store evidence in an access-controlled location.
- Delete temporary testing artifacts after report delivery per client agreement.
- Report any accidental access to sensitive real data immediately.

## 8. Stop Conditions

Testing will pause and the client will be notified immediately if:

- A service outage or degradation is suspected.
- A destructive condition is discovered.
- Real customer sensitive data is unexpectedly exposed.
- Out-of-scope systems are encountered.
- The client requests pause/stop.

## 9. Communication Plan

| Event | Channel | Timing |
|---|---|---|
| Kickoff | Video call + written summary | Before test start |
| Daily status | Email/Slack summary | End of each test day |
| Critical finding | Immediate notification | Within 2 hours of validation |
| End-of-test readout | Video call | 2026-04-17 |
| Report delivery | Encrypted delivery / secure portal | 2026-04-20 (planned) |

## 10. Evidence Standards

Every reported finding must include:

- Affected asset/endpoint.
- Preconditions and role used.
- Reproduction steps.
- Sanitized request/response evidence.
- Impact statement.
- Severity rating (CVSS v3.1 + context).
- Remediation recommendation.
- Retest criteria.

## 11. Acceptance

This RoE defines the boundaries for the IronGate engagement. Any change to scope, schedule, or allowed techniques requires written approval.
