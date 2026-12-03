import json
import tempfile
import unittest
from pathlib import Path

from scripts.load_research_request import RequestError, catalog_request, resolve_request


class ResearchRequestTests(unittest.TestCase):
    def test_catalog_resolves_known_request(self):
        result = resolve_request("catalog", request_id="png-sme-digital-services")
        self.assertEqual(result["RESEARCH_GEOGRAPHY"], "Papua New Guinea")
        self.assertIn("digital-service needs", result["RESEARCH_QUESTION"])

    def test_duplicate_catalog_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "requests.json"
            entry = {
                "id": "sample-request", "question": "Question", "purpose": "Purpose",
                "geography": "PNG", "time_horizon": "Current"
            }
            path.write_text(json.dumps({
                "schema_version": 1, "requests": [entry, entry]
            }), encoding="utf-8")
            with self.assertRaisesRegex(RequestError, "not found exactly once"):
                catalog_request("sample-request", str(path))

    def test_custom_request_resolves_defaults(self):
        result = resolve_request("custom", question="Question", purpose="Purpose")
        self.assertEqual(result["RESEARCH_GEOGRAPHY"], "Papua New Guinea")
        self.assertEqual(result["RESEARCH_TIME_HORIZON"], "Current position")

    def test_unknown_request_is_rejected(self):
        with self.assertRaisesRegex(RequestError, "not found"):
            catalog_request("not-a-real-request")

    def test_invalid_catalog_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "requests.json"
            path.write_text(json.dumps({"schema_version": 99, "requests": []}))
            with self.assertRaisesRegex(RequestError, "unsupported structure"):
                catalog_request("sample-request", str(path))

    def test_overlong_input_is_rejected(self):
        with self.assertRaisesRegex(RequestError, "exceeds"):
            resolve_request("custom", question="q" * 1201, purpose="Purpose")

    def test_custom_request_requires_question_and_purpose(self):
        with self.assertRaisesRegex(RequestError, "Missing required"):
            resolve_request("custom", question="Question")


if __name__ == "__main__":
    unittest.main()
