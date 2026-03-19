#!/usr/bin/env python3
import argparse
import json
from urllib import error, request


def fetch_json(url: str, api_key: str):
    req = request.Request(url)
    if api_key:
        req.add_header("X-API-Key", api_key)
    with request.urlopen(req, timeout=10) as resp:
        return resp.getcode(), json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Query a local runtime's health, worker, and queue endpoints."
    )
    parser.add_argument(
        "--base-url",
        default="http://127.0.0.1:8001",
        help="Runtime base URL, for example http://127.0.0.1:8001",
    )
    parser.add_argument(
        "--api-key",
        default="",
        help="Optional API key sent as X-API-Key.",
    )
    parser.add_argument(
        "--health-path",
        default="/health",
        help="Health endpoint path.",
    )
    parser.add_argument(
        "--workers-path",
        default="/local/workers/status",
        help="Worker status endpoint path.",
    )
    parser.add_argument(
        "--queue-path",
        default="/runs/queue/local",
        help="Local queue endpoint path.",
    )
    args = parser.parse_args()
    base_url = args.base_url.rstrip("/")
    targets = [
        ("health", f"{base_url}{args.health_path}"),
        ("workers", f"{base_url}{args.workers_path}"),
        ("queue", f"{base_url}{args.queue_path}"),
    ]
    failed = False
    for label, url in targets:
        print(f"--- {label.upper()} ---")
        try:
            status, payload = fetch_json(url, args.api_key)
            print(json.dumps({"status": status, "payload": payload}, indent=2, ensure_ascii=False))
        except error.HTTPError as exc:
            failed = True
            body = exc.read().decode("utf-8", errors="replace")
            print(json.dumps({"status": exc.code, "error": body}, indent=2, ensure_ascii=False))
        except Exception as exc:
            failed = True
            print(json.dumps({"error": str(exc)}, indent=2, ensure_ascii=False))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
