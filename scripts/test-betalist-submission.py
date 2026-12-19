"""Offline contract tests for BetaList draft creation: never send a submission."""
import io
import json
import re
import runpy
import stat
import unittest
import uuid
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "agents/founder/skills/betalist-submission"
create = runpy.run_path(str(SKILL / "scripts/create_draft.py"))["create"]
PAYLOAD = dict(website_url="https://example.org", name="Example", pitch="a" * 75, description="b" * 700)
CLAIM = "https://betalist.com/claim/test-only"


class DraftTests(unittest.TestCase):
    def test_private_handoff_and_single_request(self):
        key = uuid.uuid4()
        opener = Mock()
        opener.open.return_value = io.BytesIO(json.dumps(dict(status="unclaimed", claim_url=CLAIM)).encode())
        with patch.dict(create.__globals__, build_opener=Mock(return_value=opener)):
            receipt = Path(create(PAYLOAD, key))
        try:
            opener.open.assert_called_once()
            request = opener.open.call_args.args[0]
            self.assertEqual((request.method, request.full_url), ("POST", "https://betalist.com/agent/submissions"))
            self.assertEqual(request.headers["Idempotency-key"], str(key))
            self.assertEqual(json.loads(request.data), PAYLOAD)
            self.assertEqual(receipt.read_text().strip(), CLAIM)
            self.assertEqual(stat.S_IMODE(receipt.stat().st_mode), 0o600)
        finally:
            receipt.unlink(missing_ok=True)

    def test_invalid_fields_rejected_offline(self):
        network = Mock(side_effect=AssertionError("unexpected request"))
        with patch.dict(create.__globals__, build_opener=network):
            for field, val in [("pitch", None), ("name", " "), ("website_url", "http://example.org"),
                               ("pitch", "a" * 76), ("description", "b" * 701)]:
                with self.subTest(field=field), self.assertRaises(ValueError):
                    create(dict(PAYLOAD, **{field: val}), uuid.uuid4())
            with self.assertRaises(ValueError):
                create({}, uuid.uuid4())

    def test_response_must_be_a_private_unclaimed_link(self):
        for state, link in [("claimed", CLAIM), ("unclaimed", "https://example.org/claim/x"),
                            ("unclaimed", "https://betalist.com/claim/"), ("unclaimed", None)]:
            opener = Mock()
            opener.open.return_value = io.BytesIO(json.dumps(dict(status=state, claim_url=link)).encode())
            with self.subTest(state=state, link=link), patch.dict(create.__globals__, build_opener=Mock(return_value=opener)):
                with self.assertRaises(ValueError):
                    create(PAYLOAD, uuid.uuid4())

    def test_activation(self):
        patterns = [re.compile(line[10:-1]) for line in (SKILL / "SKILL.md").read_text().splitlines()
                    if line.startswith("  - match(")]
        for phrase, want in [("prepare a BetaList submission", True), ("Submit my startup to BetaList", True),
                             ("draft a listing for Beta List", True), ("research BetaList startups", False),
                             ("BetaList", False), ("Submit to BetaLister", False), ("", False)]:
            with self.subTest(phrase=phrase):
                self.assertEqual(any(rx.search(phrase) for rx in patterns), want)


if __name__ == "__main__":
    unittest.main()
