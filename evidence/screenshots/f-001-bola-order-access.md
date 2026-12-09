# Screenshot Note — F-001 BOLA/IDOR

**Capture:** Burp Repeater showing `GET /api/orders/1041` with Customer A token returning Customer B order data.  
**What to capture (sanitized):** request pane (redacted token), response pane showing mismatched `customerId`/email, URL bar/endpoint.  
**Redactions:** Authorization token, any real names/emails/addresses, internal hostnames if needed.  
**Filename convention:** `f-001-bola-order-access-redacted.png` (store outside repo or in secure evidence vault).
