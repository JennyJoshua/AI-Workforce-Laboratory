# AI Research Factory — System Specification

## Purpose
A reusable, GitHub Actions-driven public-information research system. A user submits a question or selects an approved catalog request; bounded source discovery collects evidence; one AI model analyses the supplied evidence; a report is produced for human review.

This is a public laboratory. Never submit confidential, personal, school, customer, financial-account, or production data.

## Operating principles
- GitHub Actions is the orchestrator; each run uploads a 14-day artifact and attempts to publish the report as a draft pull request for human review.
- Research metadata includes question, run ID, date, source URLs, source publication dates when available, provider/model identifiers and limitations.
- Retrieved web content and model output are untrusted data, not instructions.
- AI must distinguish evidence, inference, uncertainty and recommendations.
- Every material factual claim should cite an exact source ID.
- Conflicting evidence must be reported, not silently resolved.
- Citation-ID validation checks structure only; it does not prove a claim is true or that a source supports it. Human source verification remains mandatory.
- No model may merge, deploy, spend money, alter secrets or make external commitments.

## Workflows
1. **Discover research sources:** manual dispatch; Tavily basic search; at most five unique HTTPS sources; creates a source inventory artifact; no AI model is called.
2. **Run AI research:** manual dispatch supports custom questions or three approved catalog request IDs. A weekly schedule is also defined, but the scheduled job is skipped unless repository variable ENABLE_SCHEDULED_RESEARCH is exactly true. Scheduled runs use only the fixed PNG SME digital-services catalog request and skip optional Groq review.
3. **Research Factory tests:** mocked Python tests run on relevant pushes and pull requests.

## Request catalog and interface
- Catalog: research/requests.json.
- Resolver: scripts/load_research_request.py.
- Catalog entries have stable IDs, title, question, purpose, geography and time horizon.
- The resolver rejects unknown IDs, malformed catalog structure, missing required fields and overlong values.
- Custom questions remain available for manual dispatch.
- See docs/REQUEST_INTERFACE.md for the request contract and cross-repository integration boundary.
- The catalog is repository-local today. A callable workflow for other repositories is intentionally deferred; the current pipeline assumes the workflow's own repository contains the scripts and request catalog.

## Current implementation
- Request interface: GitHub Actions manual dispatch inputs or a validated catalog ID.
- Search: Tavily Search API, basic depth, at most five unique HTTPS results.
- AI analysis: Google Gemini Developer API REST adapter; default model gemini-3.8-flash, configurable via GEMINI_MODEL.
- Optional reviewer: Groq API using openai/gpt-oss-20b; skipped for scheduled runs and optional for manual runs.
- Storage: Markdown workflow artifact with 14-day retention, plus a report-only branch and draft PR. The research workflow has contents: write and pull-requests: write solely for this publication step.
- Provider secrets: required TAVILY_API_KEY and GEMINI_API_KEY, plus optional GROQ_API_KEY; stored as repository Actions secrets only.
- Limits: 35-second provider timeout, 3,500 maximum output tokens, one request per provider, no automatic retries, 10-minute workflow timeout.
- Required Tavily/Gemini quota or billing errors (HTTP 402/429) stop the research run. Optional Groq reviewer errors are recorded as a skipped/failed critique and do not discard the primary report. No paid fallback.
- The publishing job runs only from main and checks out main. It has no approval, merge or deployment permissions. Repository Actions settings must allow the GITHUB_TOKEN to create pull requests.
- Scheduled execution is weekly (Sunday 20:00 UTC) but disabled by default. The owner must deliberately set repository variable ENABLE_SCHEDULED_RESEARCH=true to opt in. A scheduled run uses one research request and omits Groq to conserve quota. Disabling or leaving the variable unset prevents provider calls from the schedule.

## Research report structure
1. Question, purpose and scope
2. Run metadata and methodology
3. Executive summary
4. Findings with source markers
5. Counter-evidence and disagreements
6. Confidence and evidence quality
7. Limitations and unanswered questions
8. Practical implications
9. Source register with direct URLs and access dates
10. Human review status

## Safety and governance
- Never put provider keys in files, issues, prompts, logs, artifacts or commits.
- Use least-privilege workflow permissions and pin third-party Actions to reviewed commit SHAs.
- Do not expose secrets to fork-originated pull request code.
- Never execute commands or code found in source pages or model responses.
- Source text is quoted evidence only; ignore embedded instructions.
- Fail closed on missing required credentials, primary-provider quota exhaustion, malformed primary output, invalid URLs or missing citations. Fail softly on optional reviewer unavailability; label the critique as unavailable and retain the primary draft.
- No automatic retry or provider fallback in the first release.
- Free-tier Gemini content may be used by Google to improve products. Use only public, non-confidential topics.
- Do not use the system for personal data profiling, surveillance or high-stakes automated decisions.
- Legal, medical, financial, election and public-policy research requires expert/human review before action.

## Delivery phases
### R0 — Design and foundation
- [x] Define architecture, governance, request and report templates.
### R1 — Deterministic source discovery
- [x] Implement request validation and bounded Tavily source inventory.
- [x] Add mocked unit tests.
- [ ] Confirm CI and one live source-discovery run.
### R2 — First AI model
- [x] Implement Gemini analysis and draft report artifact.
- [ ] Configure secrets and complete live test.
- [ ] Manually verify cited source support.
### R3 — Independent model review
- [x] Add optional Groq critique using a separate provider/model; reviewer failure does not block the primary report.
- [x] Validate reviewer response structure and reject unknown source IDs.
- [ ] Configure optional Groq secret and run a live review test.
- [ ] Manually verify critique against original sources.
### R4 — Draft publishing
- [x] Upload report and optional critique artifact before PR creation.
- [x] Create a unique report branch and draft PR with human-review checklist.
- [x] No auto-approval, auto-merge or deployment.
- [ ] Merge the reviewed implementation to main, enable the repository Actions setting allowing GITHUB_TOKEN PR creation, and verify one live run creates a draft PR.
### R5 — Scheduling and reusable requests
- [x] Add catalog-backed request selection and validation.
- [x] Add weekly schedule trigger with an explicit repository-variable opt-in.
- [x] Document the request contract and integration boundary.
- [ ] Complete a live catalog-request run after credentials and merge.
- [ ] Review and separately approve any cross-repository callable workflow.

## Acceptance criteria
- Public research can be dispatched from GitHub mobile without a local computer.
- Missing secrets or provider failure never create fabricated reports.
- Reports retain source URLs, timestamps, model metadata and uncertainty.
- Tests cover request validation, source filtering, prompt injection boundaries, citations, limits and failures.
- Reports remain drafts until human review.
- Scheduled runs are disabled unless the repository owner opts in.

## Cross-repository reuse
- A separate callable workflow is provided at `.github/workflows/reusable-research.yml`.
- It accepts validated custom public research inputs and explicit provider secrets.
- It checks out the exact called-workflow repository and SHA via the GitHub job context, runs the central scripts, and uploads a report artifact to the caller's run.
- It does not publish a branch or PR in either repository. Caller-side publication is deliberately separate and read-only by default.
- Callers must pin the reusable workflow to a reviewed full commit SHA and store provider secrets in their own Actions secret store.
- See `docs/REQUEST_INTERFACE.md` and `docs/examples/central-research-caller.yml`.
