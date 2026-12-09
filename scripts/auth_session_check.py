#!/usr/bin/env python3
"""Authorized authentication/session hardening check for IronGate.

Purpose:
    Support retest of authentication controls:
    - Weak password rejection (F-004) [optional, creates test account only if explicitly enabled]
    - Login rate limiting / lockout signal (F-005) [controlled low-volume]

Safety:
    - Requires explicit --i-understand-authorization flag.
    - Rate-limit test uses small bounded attempt count (default 10, max 25).
    - No credential stuffing lists; uses a single test account.
    - Does NOT attempt bypasses or exploitation.
    - Password-policy probe is OFF by default to avoid unintended account creation.

Usage (rate-limit check only):
    python scripts/auth_session_check.py \
      --base-url https://staging-api.shop.example \
      --email customer.a@example.test \
      --valid-password "<VALID_PASSWORD>" \
      --attempts 10 \
      --i-understand-authorization
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request


def post_json(base_url: str, path: str, payload: dict, timeout: int) -> tuple[int, dict | str, dict]:
    url = f"{base_url.rstrip('/')}{path}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "IronGate-Retest/1.0 (authorized)",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            headers = dict(resp.headers.items())
            try:
                return resp.status, json.loads(body), headers
            except json.JSONDecodeError:
                return resp.status, body, headers
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        headers = dict(e.headers.items()) if e.headers else {}
        try:
            return e.code, json.loads(body), headers
        except json.JSONDecodeError:
            return e.code, body, headers


def check_rate_limit(base_url: str, email: str, valid_password: str, attempts: int, timeout: int, delay: float) -> int:
    print("[*] Rate-limit check (controlled)")
    print(f"[*] Attempts (invalid): {attempts} + 1 valid login")

    throttled = False
    for i in range(1, attempts + 1):
        status, _, headers = post_json(
            base_url,
            "/api/auth/login",
            {"email": email, "password": f"WrongPassword!{i}"},
            timeout,
        )
        retry_after = headers.get("Retry-After")
        rl = headers.get("X-RateLimit-Remaining") or headers.get("RateLimit-Remaining")
        print(f"  - attempt {i:02d}: status={status} retry_after={retry_after} rate_remaining={rl}")
        if status == 429:
            throttled = True
            break
        time.sleep(delay)

    valid_status, _, _ = post_json(base_url, "/api/auth/login", {"email": email, "password": valid_password}, timeout)
    print(f"  - valid login after attempts: status={valid_status}")

    if throttled:
        print("[PASS] Throttling observed (429). Verify policy is usable and documented.")
        return 0
    print("[WARN] No 429 observed in controlled window. Confirm server-side rate limiting/delay/lockout controls.")
    print("       (A WARN is not a pass; validate with platform logs/config.)")
    return 1


def check_password_policy(base_url: str, timeout: int) -> int:
    # Intentionally non-destructive except optional account creation; caller must opt in.
    weak_password = "Password1"
    payload = {
        "name": "Retest Weak Password",
        "email": f"retest-weak-{int(time.time())}@example.test",
        "password": weak_password,
    }
    status, body, _ = post_json(base_url, "/api/auth/register", payload, timeout)
    safe = body if isinstance(body, dict) else {"body_len": len(str(body))}
    print(f"[*] Password-policy probe status={status} response_keys={list(safe.keys()) if isinstance(safe, dict) else []}")
    if status in (400, 422):
        print("[PASS] Weak password was rejected.")
        return 0
    if status == 201:
        print("[FAIL] Weak password accepted. Policy remains weak.")
        return 1
    print("[WARN] Unexpected response; verify manually.")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Authorized auth/session hardening check (controlled).")
    parser.add_argument("--base-url", required=True, help="API base URL")
    parser.add_argument("--email", help="Test account email for rate-limit check")
    parser.add_argument("--valid-password", help="Valid password for the test account")
    parser.add_argument("--attempts", type=int, default=10, help="Invalid login attempts (default 10, max 25)")
    parser.add_argument("--delay", type=float, default=0.3, help="Delay between attempts in seconds (default 0.3)")
    parser.add_argument("--timeout", type=int, default=15, help="Request timeout seconds")
    parser.add_argument("--check-password-policy", action="store_true", help="Run password-policy probe (may create a test account)")
    parser.add_argument(
        "--i-understand-authorization",
        action="store_true",
        help="Confirm you have written authorization to test this target.",
    )
    args = parser.parse_args()

    if not args.i_understand_authorization:
        print("ERROR: --i-understand-authorization is required. Do not run against systems without written authorization.")
        return 2
    if args.attempts < 1 or args.attempts > 25:
        print("ERROR: --attempts must be between 1 and 25 to keep testing controlled.")
        return 2

    print("[*] IronGate auth/session check (authorized, controlled)")
    rc = 0

    if args.email or args.valid_password:
        if not (args.email and args.valid_password):
            print("ERROR: --email and --valid-password must be provided together.")
            return 2
        rc = max(rc, check_rate_limit(args.base_url, args.email, args.valid_password, args.attempts, args.timeout, args.delay))
    else:
        print("[*] Rate-limit check skipped (no credentials provided).")

    if args.check_password_policy:
        print("[*] Password-policy probe enabled (may create a test account).")
        rc = max(rc, check_password_policy(args.base_url, args.timeout))
    else:
        print("[*] Password-policy probe skipped (default).")

    return rc


if __name__ == "__main__":
    sys.exit(main())
