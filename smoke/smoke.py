"""Live smoke test: one /birth-chart call. Needs GANAKIX_API_KEY;
GANAKIX_BASE_URL is optional. Never prints the key.

    python smoke/smoke.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from ganakix import Client, GanakixError  # noqa: E402

# A made-up chart, not a real person's birth details.
CHART = {
    "datetime_utc": "1992-08-14T09:30:00Z",
    "latitude": 40.7128,
    "longitude": -74.006,
    "timezone": "America/New_York",
}


def main() -> int:
    key = os.environ.get("GANAKIX_API_KEY", "")
    if not key:
        print("Set GANAKIX_API_KEY (and GANAKIX_BASE_URL for another server).", file=sys.stderr)
        return 2
    base = os.environ.get("GANAKIX_BASE_URL", "")
    client = Client(key, base_url=base) if base else Client(key)
    try:
        reply = client.birth_chart(CHART)
    except GanakixError as e:
        print(f"failed: status={e.status} code={e.code} request_id={e.request_id}")
        return 1
    except Exception as e:  # network, timeout, bad reply
        print(f"failed: {type(e).__name__}: {e}")
        return 1
    data = reply.get("data")
    if reply.get("success") is not True or data is None:
        print("failed: the reply has no data")
        return 1
    fields = len(data) if isinstance(data, dict) else 0
    print(f"ok: request_id={reply.get('request_id')} version={reply.get('version')} data fields={fields}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
