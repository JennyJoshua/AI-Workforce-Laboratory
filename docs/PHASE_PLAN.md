# Implementation Phases

## Phase 0 — Integration verification
- [x] Verify connected GitHub account and repository metadata access.
- [x] Verify README file retrieval.
- [x] Verify safe file writes and issue creation.
- [ ] Confirm mobile notification and ChatGPT review handover.

## Phase 1 — GitHub workforce foundation
- [x] Create public laboratory repository.
- [x] Establish architecture and human approval rules.
- [x] Add issue templates and research request template.
- [ ] Establish labels and task state conventions.
- [ ] Review branch protection/ruleset options and configure a safe main-branch gate.
- [ ] Verify phone notifications.

## AI Research Factory delivery
### R0 — Design and repository foundation
- [x] Research architecture, request template and report template.
- [x] Provider setup and privacy documentation.
- [x] Manual GitHub Actions workflow entry points.

### R1 — Deterministic request and source pipeline
- [x] Validate request inputs with bounded lengths.
- [x] Add Tavily basic-search adapter (maximum five unique HTTPS sources).
- [x] Add no-AI source inventory workflow.
- [x] Add mocked unit tests for source filtering, truncation and failure handling.
- [x] Confirm GitHub Actions test workflow passes.
- [ ] Run one live source-discovery test after Tavily secret is configured.

### R2 — First AI model (read-only)
- [x] Add Gemini REST adapter (default gemini-3.8-flash).
- [x] Add evidence prompt with explicit untrusted-source boundaries.
- [x] Require known source IDs in citations and reject uncited output.
- [x] Add bounded output tokens, timeouts and no automatic retries.
- [x] Produce a draft Markdown report as a 14-day workflow artifact.
- [ ] Configure Tavily and Gemini repository secrets.
- [ ] Run one live public-information research test.
- [ ] Inspect output and verify source citations manually.

### R3 — Independent model review
- [x] Add optional Groq critique using separate provider/model (openai/gpt-oss-20b).
- [x] Reviewer failures are fail-soft; primary Gemini report remains available.
- [x] Add tests for response parsing and unknown reviewer citations.
- [ ] Configure optional GROQ_API_KEY and run a live review test.
- [ ] Verify critique against original sources.

### R4 — Automated draft publishing
- [x] Upload the report and optional critique artifact before publishing.
- [x] Create a unique research branch and open a draft PR with run metadata and review instructions.
- [x] Scope write permissions to the research workflow only; scheduled execution is separately opt-in.
- [x] No auto-approval, auto-merge or deployment.
- [ ] Verify a live run creates the expected draft PR.

### R5 — Scheduled research and reusable requests
- [x] Add a validated catalog of three reusable public research requests.
- [x] Add a request resolver for catalog and custom requests with bounded inputs.
- [x] Add a weekly schedule trigger guarded by the opt-in repository variable ENABLE_SCHEDULED_RESEARCH=true.
- [x] Scheduled runs use one fixed catalog topic, skip the optional Groq reviewer and retain artifact + draft-PR human review.
- [x] Document the request contract and current cross-repository integration boundary.
- [ ] Configure provider secrets and complete a live catalog-request test.
- [ ] Owner may opt in to weekly scheduled runs after reviewing quota and privacy implications.
- [x] Add a callable cross-repository workflow with explicit inputs/secrets, read-only permissions, exact called-workflow checkout and caller-owned report artifact.
- [x] Add a copy-ready caller example and document SHA pinning, quota ownership and permission boundaries.
- [ ] Run CI against the reusable workflow and request-resolver tests; validate YAML/workflow semantics.
- [ ] After merge, publish a reviewed immutable commit reference and test from a separate repository.
- [ ] Configure provider secrets in each caller repository; central repository secrets are not inherited.

## Workforce automation phases
### Phase 2 — Event automation without AI
Build and test event routing, run IDs, idempotency, state transitions and recovery.

### Phase 3 — Controlled AI workers
Read-only research and analysis workers with explicit provider, quota and privacy gates.

### Phase 4 — Controlled implementation worker
Task branch, bounded edits, tests and PR creation. No merge or deployment authority.

### Phase 5 — Coordinator and batches
Coordinator consumes worker results, creates bounded batches and produces evidence-based summaries.

### Phase 6 — Human approval gate
Validate owner identity and exact target batch; pause dependent work until an explicit decision.

### Phase 7 — Four-worker integration
Test concurrency, provider failures, quotas, duplicate events, recovery and notification behaviour.

## Release rule
No phase advances merely because a workflow ran. Advance only after documented acceptance tests pass and the owner approves the next gated phase.
