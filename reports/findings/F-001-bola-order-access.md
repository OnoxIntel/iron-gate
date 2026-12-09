# F-001 — Broken Object Level Authorization (BOLA/IDOR) on Order Endpoint

| Field | Value |
|---|---|
| Finding ID | F-001 |
| Title | Broken Object Level Authorization (BOLA/IDOR) on Order Endpoint |
| Severity | High |
| CVSS v3.1 | 8.1 (`AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N`) |
| Status | Open |
| OWASP | API1:2023 Broken Object Level Authorization; A01:2021 Broken Access Control |
| Affected Asset | `GET https://staging-api.shop.example/api/orders/{orderId}` |
| Environment | Staging (authorized) |
| Date Found | 2026-04-07 |
| Tester | Junior Penetration Tester |

## Summary

The order detail endpoint returned order records for any authenticated customer when a valid order identifier was supplied, without verifying that the requested order belonged to the authenticated user. This allowed horizontal privilege escalation and unauthorized access to other customers' order data.

## Affected Endpoint(s)

- `GET /api/orders/{orderId}` (vulnerable)
- `GET /api/orders` (not vulnerable in sampled tests; returned only current user's orders)

## Preconditions

- Attacker has a valid authenticated customer account (low privilege).
- Attacker knows or guesses another valid order identifier.
- Order IDs were sequential numeric values, making enumeration feasible.

## Reproduction Steps

1. Authenticate as **Customer A** and capture the session token.
2. Request Customer A's own order to confirm baseline access:

```http
GET /api/orders/1042 HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer <CUSTOMER_A_TOKEN>
Accept: application/json
```

3. Observe a `200 OK` response containing Customer A's order.
4. Change the order ID to an order belonging to **Customer B** (e.g., `1041`):

```http
GET /api/orders/1041 HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer <CUSTOMER_A_TOKEN>
Accept: application/json
```

5. Observe a `200 OK` response containing Customer B's order details.

## Evidence (Sanitized)

### Baseline request (own order)

```http
GET /api/orders/1042 HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.<REDACTED>
Accept: application/json
```

### Baseline response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "orderId": 1042,
  "customerId": 2001,
  "customerEmail": "customer.a@example.test",
  "status": "processing",
  "total": 249.90,
  "currency": "USD",
  "shippingAddress": {
    "name": "Test User A",
    "city": "Redacted City",
    "country": "US"
  },
  "items": [
    {"sku": "SKU-1001", "name": "Office Chair", "qty": 1, "price": 249.90}
  ],
  "createdAt": "2026-04-05T10:14:22Z"
}
```

### Unauthorized object access (other user's order)

```http
GET /api/orders/1041 HTTP/1.1
Host: staging-api.shop.example
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.<REDACTED_CUSTOMER_A>
Accept: application/json
```

### Unauthorized response (sanitized)

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "orderId": 1041,
  "customerId": 2002,
  "customerEmail": "customer.b@example.test",
  "status": "shipped",
  "total": 1299.00,
  "currency": "USD",
  "shippingAddress": {
    "name": "Test User B",
    "city": "Redacted City",
    "country": "US"
  },
  "items": [
    {"sku": "SKU-2044", "name": "Standing Desk", "qty": 1, "price": 1299.00}
  ],
  "createdAt": "2026-04-04T16:02:09Z"
}
```

**Observation:** The API returned a different customer's order (different `customerId`, email, address, and items) while authenticated as Customer A.

## Impact

- Unauthorized disclosure of other customers' PII and order details.
- Enumeration of orders due to predictable identifiers.
- Potential regulatory/privacy exposure and loss of customer trust.
- In a B2B context, order data may reveal pricing, purchasing behavior, and business relationships.

## Root Cause

The endpoint performed authentication (valid token required) but did not enforce object-level authorization (ownership/tenant/role check) for the requested `orderId`.

## Remediation

1. **Enforce object-level authorization server-side** for every request that references an object ID. Verify the requested order belongs to the authenticated user (or that the role is explicitly permitted).
2. **Deny by default.** If ownership cannot be proven, return `403 Forbidden` or `404 Not Found`.
3. **Use non-enumerable identifiers** (UUID/ULID) as defense-in-depth (not as the primary control).
4. **Centralize authorization** in middleware/policy layer to avoid missing checks on new endpoints.
5. **Add automated tests:**
   - Customer A requesting Customer B's order => 403/404.
   - Support/admin access only where explicitly intended.
6. **Log and alert** on repeated object-access failures and ID enumeration patterns.

## Retest Criteria

- [ ] Customer A cannot access Customer B's order by ID (expects 403/404).
- [ ] Customer A can still access their own order (expects 200).
- [ ] Support/admin access behavior matches business requirements and is documented.
- [ ] Automated authorization regression test added for `/api/orders/{orderId}`.
- [ ] Similar ID-based endpoints (`/api/users/{id}`, invoices, addresses) reviewed.

## References

- OWASP API Security Top 10 2023 — API1: Broken Object Level Authorization
- OWASP WSTG — WSTG-ATHZ-04 Testing for Insecure Direct Object References
- CWE-639: Authorization Bypass Through User-Controlled Key
- CWE-284: Improper Access Control
