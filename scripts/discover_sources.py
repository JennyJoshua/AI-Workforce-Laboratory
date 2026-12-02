#!/usr/bin/env python3
"""Create a source inventory without calling an AI model."""
from __future__ import annotations
import os, re, sys
from pathlib import Path
from datetime import datetime, timezone
from scripts.run_research import ResearchError, discover_sources, required_env

def main() -> int:
    try:
        question = required_env("RESEARCH_QUESTION", 1200)
        geography = re.sub(r"\s+", " ", os.getenv("RESEARCH_GEOGRAPHY", "Not specified")).strip()[:300]
        key = os.getenv("TAVILY_API_KEY", "").strip()
        if not key:
            raise ResearchError("TAVILY_API_KEY repository secret is required. No provider was called.")
        sources = discover_sources(key, question + " " + geography)
        now = datetime.now(timezone.utc).isoformat()
        lines = [
            f"# Source discovery: {question}", "",
            "> SOURCE INVENTORY ONLY — no AI analysis has been performed.", "",
            f"- **Geography:** {geography}", f"- **Generated (UTC):** {now}",
            "- **Provider:** Tavily basic search", f"- **Unique HTTPS sources:** {len(sources)}", "",
        ]
        for source in sources:
            lines.extend([
                f"## [{source['id']}] {source['title']}",
                f"- **URL:** {source['url']}", f"- **Domain:** {source['domain']}",
                f"- **Published:** {source['published_date']}", "",
                source["content"], "",
            ])
        lines.extend(["## Review note", "Open and assess each source before using it. Search ranking is not proof of authority or accuracy.", ""])
        output = Path("research/reports")
        output.mkdir(parents=True, exist_ok=True)
        run_id = re.sub(r"[^A-Za-z0-9_-]", "", os.getenv("GITHUB_RUN_ID", "local"))[:40] or "local"
        path = output / f"sources-{run_id}.md"
        path.write_text("\n".join(lines), encoding="utf-8")
        print(f"Source inventory generated: {path}")
        return 0
    except ResearchError as error:
        print(f"::error::{error}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
