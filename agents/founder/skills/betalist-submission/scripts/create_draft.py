#!/usr/bin/env python3
"""Create a founder-approved BetaList draft and return the private receipt path."""
import argparse
import json
import sys
import tempfile
import uuid
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def create(payload, key):
    if not isinstance(payload, dict):
        raise ValueError("Approved JSON must be an object")
    for field, limit in (("website_url", 255), ("name", 255), ("pitch", 75), ("description", 700)):
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f"Missing or invalid {field} (maximum {limit} characters)")
    url = urlsplit(payload["website_url"])
    if url.scheme != "https" or not url.hostname or url.username or url.password:
        raise ValueError("Use the product's public HTTPS URL")
    request = Request("https://betalist.com/agent/submissions", method="POST",
                      data=json.dumps(payload).encode(), headers={
                          "Content-Type": "application/json", "Idempotency-Key": str(key)})
    with build_opener(NoRedirect).open(request, timeout=20) as response:
        result = json.load(response)
    link = result.get("claim_url")
    if (result.get("status") != "unclaimed" or not isinstance(link, str)
            or not link.startswith("https://betalist.com/claim/") or not urlsplit(link).path[7:]):
        raise ValueError("No unclaimed BetaList link returned; do not create a second draft")
    with tempfile.NamedTemporaryFile(mode="w", prefix="betalist-claim-", delete=False) as receipt:
        receipt.write(link + "\n")
    return receipt.name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved_json", type=Path)
    parser.add_argument("idempotency_key", type=uuid.UUID)
    args = parser.parse_args()
    try:
        print(create(json.loads(args.approved_json.read_text()), args.idempotency_key))
    except HTTPError as exc:
        sys.exit(f"BetaList HTTP {exc.code}; check the API guidance before retrying")
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
