import json
import tempfile
import unittest
from pathlib import Path

from scripts.load_research_request import RequestError, resolve_request


class RequestResolverTests(unittest.TestCase):
    def test_custom_request_normalizes_and_applies_defaults(self):
        result = resolve_request(
            "custom", "  Find PNG SME needs\n online ", " Opportunity scan "
        )
        self.assertEqual(result["RESEARCH_QUESTION"], "Find PNG SME needs online")
        self.assertEqual(result["RESEARCH_PURPOSE"], "Opportunity scan")
        self.assertEqual(result["RESEARCH_GEOGRAPHY"], "Papua New Guinea")
        self.assertEqual(result["RESEARCH_TIME_HORIZON"], "Current position")

    def test_catalog_request_resolves_known_id(self):
        result = resolve_request("catalog", request_id="png-sme-digital-services")
        self.assertIn("SME", result["RESEARCH_QUESTION"])

    def test_unknown_catalog_id_is_rejected(self):
        with self.assertRaises(RequestError):
            resolve_request("catalog", request_id="unknown-topic")

    def test_oversized_custom_question_is_rejected(self):
        with self.assertRaises(RequestError):
            resolve_request("custom", "x" * 1201, "purpose")

    def test_malformed_catalog_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "requests.json"
            path.write_text(json.dumps({"schema_version": 2, "requests": []}), encoding="utf-8")
            with self.assertRaises(RequestError):
                resolve_request("catalog", request_id="png-sme-digital-services",
                                catalog_path=str(path))

    def test_duplicate_catalog_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "requests.json"
            entry = {
                "id": "test-topic", "question": "Question", "purpose": "Purpose",
                "geography": "PNG", "time_horizon": "Current"
            }
            path.write_text(json.dumps({
                "schema_version": 1, "requests": [entry, entry]
            }), encoding="utf-8")
            with self.assertRaises(RequestError):
                resolve_request("catalog", request_id="test-topic", catalog_path=str(path))


if __name__ == "__main__":
    unittest.main()
