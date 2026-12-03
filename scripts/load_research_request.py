#!/usr/bin/env python3
"""Resolve a manual or catalog research request into safe GitHub Actions env values."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path


class RequestError(Exception):
    pass


LIMITS = {
    "RESEARCH_QUESTION": 1200,
    "RESEARCH_PURPOSE": 1000,
    "RESEARCH_GEOGRAPHY": 300,
    "RESEARCH_TIME_HORIZON": 300,
}


def clean(value: str, name: str, limit: int, required: bool = True) -> str:
    value = re.sub(r"\s+", " ", str(value or "")).strip()
    if required and not value:
        raise RequestError(f"Missing required request field: {name}.")
    if len(value) > limit:
        raise RequestError(f"Request field {name} exceeds {limit} characters.")
    if any(ord(char) < 32 for char in value):
        raise RequestError(f"Request field {name} contains unsupported control characters.")
    return value


def catalog_request(request_id: str, catalog_path: str = "research/requests.json") -> dict:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,79}", request_id or ""):
        raise RequestError("Invalid catalog request ID.")
    try:
        data = json.loads(Path(catalog_path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise RequestError("Research request catalog is missing or invalid.") from None
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("requests"), list):
        raise RequestError("Research request catalog has an unsupported structure.")
    matches = [item for item in data["requests"] if isinstance(item, dict) and item.get("id") == request_id]
    if len(matches) != 1:
        raise RequestError("Catalog request ID was not found exactly once.")
    return matches[0]


def resolve_request(mode: str, question: str = "", purpose: str = "",
                    geography: str = "", time_horizon: str = "",
                    request_id: str = "", catalog_path: str = "research/requests.json") -> dict:
    if mode == "custom":
        source = {
            "question": question, "purpose": purpose,
            "geography": geography or "Papua New Guinea",
            "time_horizon": time_horizon or "Current position",
        }
    elif mode == "catalog":
        source = catalog_request(request_id, catalog_path)
    else:
        raise RequestError("Request mode must be custom or catalog.")
    return {
        "RESEARCH_QUESTION": clean(source.get("question", ""), "question", LIMITS["RESEARCH_QUESTION"]),
        "RESEARCH_PURPOSE": clean(source.get("purpose", ""), "purpose", LIMITS["RESEARCH_PURPOSE"]),
        "RESEARCH_GEOGRAPHY": clean(source.get("geography", ""), "geography", LIMITS["RESEARCH_GEOGRAPHY"]),
        "RESEARCH_TIME_HORIZON": clean(source.get("time_horizon", ""), "time_horizon", LIMITS["RESEARCH_TIME_HORIZON"]),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("custom", "catalog"), required=True)
    parser.add_argument("--question", default="")
    parser.add_argument("--purpose", default="")
    parser.add_argument("--geography", default="")
    parser.add_argument("--time-horizon", default="")
    parser.add_argument("--request-id", default="")
    args = parser.parse_args()
    try:
        values = resolve_request(args.mode, args.question, args.purpose, args.geography,
                                 args.time_horizon, args.request_id)
        env_path = os.getenv("GITHUB_ENV")
        if not env_path:
            raise RequestError("GITHUB_ENV is unavailable; request values were not exported.")
        with open(env_path, "a", encoding="utf-8") as output:
            for key, value in values.items():
                output.write(f"{key}={value}\n")
        print("Research request validated and loaded.")
        return 0
    except RequestError as error:
        print(f"::error::{error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
