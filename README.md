<p align="center">
  <img src="assets/irongate-banner.svg" alt="IronGate - Web and API Penetration Test" width="100%">
</p>

Professional, sanitized deliverable package for an authorized Web and API penetration test of a B2B e-commerce platform.

![Methodology](https://img.shields.io/badge/Methodology-OWASP%20WSTG%20v4.2-0A66C2)
![API](https://img.shields.io/badge/API-OWASP%20API%20Top%2010%20%282023%29-0A66C2)
![Status](https://img.shields.io/badge/Status-Completed-2ea44f)
![Findings](https://img.shields.io/badge/Findings-2%20High%20%7C%202%20Medium%20%7C%201%20Low-f39c12)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
[![CI](https://github.com/OnoxIntel/iron-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/OnoxIntel/iron-gate/actions/workflows/ci.yml)

[Executive summary](reports/executive-summary.md) | [Technical report](reports/technical-report.md) | [Findings](reports/findings/) | [Retest checklist](checklists/retest-checklist.md) | [Methodology](docs/methodology.md)

## Overview

This repository documents the IronGate engagement: an authorized black/grey-box penetration test focused on web and REST API security for a B2B e-commerce workflow. The package is structured the way a real client delivery is structured: rules of engagement, methodology, evidence, findings, executive and technical reporting, and a retest plan.

| Field | Value |
|---|---|
| Project | IronGate |
| Service | Web Application and API Penetration Test |
| Target | B2B e-commerce platform (web app + REST API), anonymized |
| Role | Junior Penetration Tester |
| Test window | 2026-04-06 to 2026-04-17 (10 business days) |
| Environment | Authorized staging environment mirroring production |
| Methodology | OWASP WSTG v4.2, OWASP API Security Top 10 (2023), OWASP Top 10 (2021), CVSS v3.1 |
| Result | 5 validated findings: 2 High, 2 Medium, 1 Low |

## Scope

**In scope**
- Web flows: sign-in, account/profile, catalog, cart, checkout.
- REST API: `/api/auth/*`, `/api/users/*`, `/api/orders/*`, `/api/products/*`, `/api/cart/*`.
- Roles: customer, support, admin (test accounts provided by client).

**Out of scope**
- Denial of service, social engineering, physical security.
- Third-party payment processors and external SaaS integrations.
- Source code review and cloud console review.

## Process

The engagement followed a defined process from authorization to retest support. Each phase produced an artifact that feeds the next one.

```mermaid
flowchart LR
    A[Authorization\nand RoE] --> B[Recon and\nsurface mapping]
    B --> C[Threat model\nand priorities]
    C --> D[Manual testing\nOWASP WSTG/API]
    D --> E[Validation and\nevidence capture]
    E --> F[Risk rating\nCVSS v3.1]
    F --> G[Reporting and\nreadout]
    G --> H[Retest plan\nand verification]
```

### Phase details

1. **Authorization and RoE.** Confirmed written authorization, test window, contacts, stop conditions, and allowed techniques. Defined what would never be tested (DoS, social engineering, third parties).  
   Output: [`docs/rules-of-engagement.md`](docs/rules-of-engagement.md)

2. **Reconnaissance and attack surface mapping.** Mapped routes, parameters, roles, and object identifiers from browser traffic and API behavior. Built a role matrix (customer/support/admin) and an endpoint inventory.  
   Output: scope map in [`reports/technical-report.md`](reports/technical-report.md)

3. **Threat modeling.** Prioritized abuse cases for B2B commerce: unauthorized order access, privilege escalation, injection, credential abuse, excessive data exposure, and business-logic tampering.  
   Output: [`docs/threat-model.md`](docs/threat-model.md)

4. **Manual testing.** Tested authentication, session management, access control (BOLA/BFLA/IDOR), input validation, business logic, and API response exposure. Automated scanner output was used only as a lead source.  
   Output: [`checklists/owasp-wstg-coverage.md`](checklists/owasp-wstg-coverage.md)

5. **Validation and evidence capture.** Reproduced each candidate finding manually with minimal, non-destructive proof. Removed false positives. Sanitized requests, responses, and screenshots before storing them.  
   Output: [`evidence/`](evidence/) and per-finding write-ups

6. **Risk rating and reporting.** Scored findings with CVSS v3.1 and adjusted for business context (data sensitivity, exposure, exploitability). Wrote an executive summary for stakeholders and a technical report for engineers.  
   Output: [`reports/executive-summary.md`](reports/executive-summary.md), [`reports/technical-report.md`](reports/technical-report.md)

7. **Retest support.** Delivered a retest checklist and small authorized helper scripts so fixes can be verified consistently after remediation.  
   Output: [`checklists/retest-checklist.md`](checklists/retest-checklist.md), [`scripts/`](scripts/)

## Problems and solutions

These are the main challenges handled during the engagement and delivery, with the response used in this project.

| Problem | Risk | Solution |
|---|---|---|
| Evidence needed to prove impact without exposing real customer data | Privacy/compliance exposure in the report itself | Used test accounts and synthetic data, captured minimum necessary proof, redacted tokens/PII/internal hostnames, and stored only sanitized evidence in the repository |
| Scanner noise can look like real vulnerabilities | False positives waste engineering time and damage report credibility | Treated scanner output as leads only; every reported issue was manually reproduced in Burp Repeater with a clear request/response proof |
| IDOR validation can accidentally expose many records | Unnecessary data access during testing | Confirmed access with a single controlled object ID pair (own order vs. other user's order), then stopped; no bulk enumeration or data dumping |
| SQL injection testing can damage data if payloads are aggressive | Data integrity/service impact | Used boolean-based, non-destructive probes (`OR 1=1` / `AND 1=2`) to confirm query behavior; no UNION extraction, no destructive statements |
| Authentication testing can lock accounts or degrade service | Availability impact and violation of RoE | Kept attempts low-volume and controlled, added delays, bounded script attempts (max 25), and documented the stop condition in the RoE |
| The same report had to serve executives and engineers | Stakeholders miss the point or engineers lack reproducible detail | Split delivery into an executive summary (business risk/priorities) and a technical report plus per-finding pages (reproduction, evidence, root cause, fix, retest) |
| Findings can be reported as symptoms without a fix path | Issues reappear after patching | Each finding includes root cause, concrete remediation, retest criteria, and mapped OWASP/CWE references; a retest checklist tracks closure |
| Retest scripts could be misused against unauthorized targets | Ethical/legal risk | Scripts are read-only/controlled, require `--i-understand-authorization`, and print safety errors when the flag is missing |

## Findings

| ID | Finding | Severity | CVSS v3.1 | Status |
|---|---|---:|---:|---|
| [F-001](reports/findings/F-001-bola-order-access.md) | Broken Object Level Authorization (BOLA/IDOR) on Order Endpoint | High | 8.1 | Open |
| [F-002](reports/findings/F-002-sqli-search.md) | SQL Injection in Product Search Parameter | High | 8.6 | Open |
| [F-003](reports/findings/F-003-excessive-data-exposure.md) | Excessive Data Exposure in Order/User API Responses | Medium | 5.3 | Open |
| [F-004](reports/findings/F-004-weak-password-policy.md) | Weak Password Policy on Account Registration | Medium | 5.4 | Open |
| [F-005](reports/findings/F-005-missing-rate-limiting.md) | Missing Rate Limiting on Authentication Endpoint | Low | 3.7 | Open |

## Repository structure

```text
.
├── README.md
├── .gitignore
├── docs/
│   ├── rules-of-engagement.md
│   ├── methodology.md
│   └── threat-model.md
├── reports/
│   ├── executive-summary.md
│   ├── technical-report.md
│   └── findings/
│       ├── F-001-bola-order-access.md
│       ├── F-002-sqli-search.md
│       ├── F-003-excessive-data-exposure.md
│       ├── F-004-weak-password-policy.md
│       └── F-005-missing-rate-limiting.md
├── checklists/
│   ├── owasp-wstg-coverage.md
│   └── retest-checklist.md
├── evidence/
│   ├── README.md
│   ├── http/                   # Sanitized request/response captures
│   └── screenshots/            # Sanitized capture notes (no raw images committed)
├── scripts/
│   ├── idor_check.py           # Authorized BOLA/IDOR regression check
│   └── auth_session_check.py   # Authorized auth/rate-limit check helper
└── templates/
    └── finding-template.md
```

## How to use this package

- **Read the business view:** start with [`reports/executive-summary.md`](reports/executive-summary.md).
- **Read the technical view:** use [`reports/technical-report.md`](reports/technical-report.md) and the individual files in [`reports/findings/`](reports/findings/).
- **Review test coverage:** see [`checklists/owasp-wstg-coverage.md`](checklists/owasp-wstg-coverage.md).
- **Plan remediation closure:** use [`checklists/retest-checklist.md`](checklists/retest-checklist.md).
- **Reuse the format:** copy [`templates/finding-template.md`](templates/finding-template.md) for new findings.

## Retest scripts

The scripts support authorized retest only. They are not exploitation tools.

Requirements: Python 3.10+.

```bash
# BOLA/IDOR regression check (read-only)
python scripts/idor_check.py \
  --base-url https://staging-api.shop.example \
  --token "<CUSTOMER_A_TOKEN>" \
  --own-order-id 1042 \
  --other-order-id 1041 \
  --i-understand-authorization

# Auth rate-limit check (controlled, low-volume)
python scripts/auth_session_check.py \
  --base-url https://staging-api.shop.example \
  --email customer.a@example.test \
  --valid-password "<VALID_PASSWORD>" \
  --attempts 10 \
  --i-understand-authorization
```

Both scripts exit with a non-zero code when the expected control is not observed or when authorization is not explicitly confirmed.

## Deliverables

- Executive summary for management.
- Technical report for engineering.
- Five validated finding reports with reproduction, impact, CVSS, remediation, and retest criteria.
- OWASP WSTG coverage checklist.
- Retest checklist.
- Sanitized evidence package.
- Authorized retest helper scripts.

## Ethical notice

All activities described in this repository assume explicit written authorization, an agreed scope, and non-destructive validation techniques. The evidence is sanitized/anonymized. Do not run the scripts or reproduce test techniques against systems you do not own or do not have permission to test.

---

<sub>IronGate | Web and API Penetration Test | Sanitized professional deliverable</sub>
