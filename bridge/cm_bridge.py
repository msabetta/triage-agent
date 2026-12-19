import hashlib
import hmac
import json
import os
import pathlib
import sys
import time

import requests

AGENT_URL = os.environ["AGENT_URL"]   # es. https://triage.internal:8000/webhook/cloudera
SECRET = os.environ["WEBHOOK_SECRET"].encode()
RAW_DIR = pathlib.Path(os.environ.get("RAW_DIR", "/var/log/triage/raw"))
RAW_DIR.mkdir(parents=True, exist_ok=True)


def main() -> int:
    body = sys.stdin.read()
    # Salva il payload grezzo prima di qualunque elaborazione
    (RAW_DIR / f"{time.strftime('%Y%m%dT%H%M%S')}.json").write_text(body)

    payload = json.loads(body)
    raw = json.dumps(payload, separators=(",", ":")).encode()
    sig = hmac.new(SECRET, raw, hashlib.sha256).hexdigest()
    r = requests.post(
        AGENT_URL, data=raw, timeout=30,
        headers={"Content-Type": "application/json", "X-Signature": f"sha256={sig}"},
    )
    r.raise_for_status()
    return 0


if __name__ == "__main__":
    sys.exit(main())
