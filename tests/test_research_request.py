import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_research_request.py"


class RequestValidationTests(unittest.TestCase):
    def run_script(self, **overrides):
        env = os.environ.copy()
        env.update({
            "RESEARCH_QUESTION": "What are the main barriers to SME growth in PNG?",
            "RESEARCH_PURPOSE": "Prepare a market opportunity briefing.",
            "RESEARCH_GEOGRAPHY": "Papua New Guinea",
            "RESEARCH_TIME_HORIZON": "2024-2026",
        })
        env.update(overrides)
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT)],
                cwd=directory,
                env=env,
                text=True,
                capture_output=True,
                check=False,
            )
            output = Path(directory) / "research-request.json"
            payload = output.read_text(encoding="utf-8") if output.exists() else None
        return result, payload

    def test_valid_request_writes_metadata_without_ai_calls(self):
        result, payload = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(payload)
        self.assertIn('"ai_calls_made": false', payload)
        self.assertIn('"stage": "validated-request-only"', payload)

    def test_missing_question_fails_closed(self):
        result, payload = self.run_script(RESEARCH_QUESTION=" ")
        self.assertEqual(result.returncode, 2)
        self.assertIsNone(payload)
        self.assertIn("Research question is required", result.stderr)

    def test_question_length_is_bounded(self):
        result, payload = self.run_script(RESEARCH_QUESTION="x" * 1201)
        self.assertEqual(result.returncode, 2)
        self.assertIsNone(payload)
        self.assertIn("character limit", result.stderr)


if __name__ == "__main__":
    unittest.main()
