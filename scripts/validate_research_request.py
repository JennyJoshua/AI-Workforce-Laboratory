#!/usr/bin/env python3
"""Validate a manual research request without calling external services."""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone

MAX_QUESTION = 1200
MAX_PURPOSE = 1200
MAX_CONTEXT = 500


def clean(value: str, limit: int, field: str) -> str:
    value = re.sub(r"\s+", " ", value or "").strip()
    if not value:
        raise ValueError(f"{field} is required.")
    if len(value) > limit:
        raise ValueError(f"{field} exceeds the {limit}-character limit.")
    return value


def main() -> int:
    try:
        request = {
            "question": clean(os.getenv("RESEARCH_QUESTION", ""), MAX_QUESTION, "Research question"),
            "purpose": clean(os.getenv("RESEARCH_PURPOSE", ""), MAX_PURPOSE, "Research purpose"),
            "geography": clean(os.getenv("RESEARCH_GEOGRAPHY", "Not specified"), MAX_CONTEXT, "Geography"),
            "time_horizon": clean(os.getenv("RESEARCH_TIME_HORIZON", "Not specified"), MAX_CONTEXT, "Time horizon"),
            "requested_by": os.getenv("GITHUB_ACTOR", "unknown"),
            "run_id": os.getenv("GITHUB_RUN_ID", "local-validation"),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "stage": "validated-request-only",
            "ai_calls_made": False,
        }
        encoded = json.dumps(request, ensure_ascii=False, indent=2)
        with open("research-request.json", "w", encoding="utf-8") as handle:
            handle.write(encoded + "\n")
        summary_path = os.getenv("GITHUB_STEP_SUMMARY")
        if summary_path:
            with open(summary_path, "a", encoding="utf-8") as summary:
                summary.write("# Research request validated\n\n")
                summary.write(f"- **Question:** {request['question']}\n")
                summary.write(f"- **Purpose:** {request['purpose']}\n")
                summary.write(f"- **Geography:** {request['geography']}\n")
                summary.write(f"- **Time horizon:** {request['time_horizon']}\n")
                summary.write("- **Stage:** validation only; no search or AI provider was called.\n")
        print("Research request validated. No external service was called.")
        return 0
    except ValueError as error:
        print(f"::error::{error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
