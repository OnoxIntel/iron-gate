#!/usr/bin/env python3
"""Authorized IDOR/BOLA regression check for IronGate.

Purpose:
    Verify that an authenticated user cannot access another user's order resource.
    Intended for authorized staging retests only.

Safety:
    - Read-only GET requests.
    - No exploitation payloads, no data modification.
    - Requires explicit --i-understand-authorization flag.
    - Sends a single request per target ID.

Usage:
    python scripts/idor_check.py \
      --base-url https://staging-api.shop.example \
      --token "<CUSTOMER_A_TOKEN>" \
      --own-order-id 1042 \
      --other-order-id 1041 \
      --i-understand-authorization
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request


def fetch_order(base_url: str, token: str, order_id: str, timeout: int) -> tuple[int, dict | str]:
    url = f"{base_url.rstrip('/')}/api/orders/{order_id}"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "User-Agent": "IronGate-Retest/1.0 (authorized)",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            try:
                return resp.status, json.loads(body)
            except json.JSONDecodeError:
                return resp.status, body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(body)
        except json.JSONDecodeError:
            return e.code, body


def summarize(status: int, body: dict | str) -> str:
    if isinstance(body, dict):
        keys = list(body.keys())
        # Avoid printing sensitive values; show only structural hints.
        safe = {k: body[k] for k in ("orderId", "customerId", "error", "message") if k in body}
        return f"status={status} keys={keys} safe_fields={safe}"
    return f"status={status} body_len={len(body)}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Authorized BOLA/IDOR regression check (read-only).")
    parser.add_argument("--base-url", required=True, help="API base URL, e.g. https://staging-api.shop.example")
    parser.add_argument("--token", required=True, help="Bearer token for the test user (Customer A)")
    parser.add_argument("--own-order-id", required=True, help="Order ID owned by the test user (expected 200)")
    parser.add_argument("--other-order-id", required=True, help="Order ID owned by another user (expected 403/404)")
    parser.add_argument("--timeout", type=int, default=15, help="Request timeout seconds (default: 15)")
    parser.add_argument(
        "--i-understand-authorization",
        action="store_true",
        help="Confirm you have written authorization to test this target.",
    )
    args = parser.parse_args()

    if not args.i_understand_authorization:
        print("ERROR: --i-understand-authorization is required. Do not run against systems without written authorization.")
        return 2

    print("[*] IronGate IDOR/BOLA check (authorized, read-only)")
    print(f"[*] Target: {args.base_url}")

    own_status, own_body = fetch_order(args.base_url, args.token, args.own_order_id, args.timeout)
    print(f"[own]   {summarize(own_status, own_body)}")

    other_status, other_body = fetch_order(args.base_url, args.token, args.other_order_id, args.timeout)
    print(f"[other] {summarize(other_status, other_body)}")

    passed = own_status == 200 and other_status in (401, 403, 404)
    if passed:
        print("[PASS] Access control behaves as expected (own=200, other=denied).")
        return 0

    print("[FAIL] Unexpected access-control behavior.")
    if own_status != 200:
        print(" - Own order was not accessible; check token/environment.")
    if other_status == 200:
        print(" - OTHER USER ORDER WAS ACCESSIBLE. Potential BOLA/IDOR remains.")
    elif other_status not in (401, 403, 404):
        print(f" - Unexpected status for other user's order: {other_status}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
