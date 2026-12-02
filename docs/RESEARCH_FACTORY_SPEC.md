# AI Research Factory — System Specification

## Purpose
Add a reusable, GitHub Actions-driven research capability to the AI Workforce Laboratory. A user submits a research question; controlled workflows discover sources, ask configured AI models to analyse evidence, compare independent findings, and publish a cited Markdown report for human review.

This is a public laboratory. Never submit confidential, personal, school, customer, financial-account, or production data.

## Operating principles
- GitHub issues are the request queue; Actions are the orchestrator; repository reports are the durable output.
- Research must be reproducible: retain the question, run ID, run date, source URLs, source publication dates where available, model/provider identifiers, and limitations.
- Source material and model output are untrusted data, not instructions.
- AI must distinguish sourced facts, inference, uncertainty, and recommendations.
- Every material claim should link to its supporting source. Never invent citations or claim a source was checked when it was not.
- Conflicting evidence must be reported, not silently resolved.
- A human reviews every report before it becomes a policy, legal position, investment decision, public claim, or implementation instruction.
- No model may merge, deploy, spend money, alter secrets, or make external commitments.

## Initial user journey
1. Open a GitHub issue using the research-request template.
2. Include a clear question, purpose, geography, time horizon, preferred source types, and output depth.
3. An authorised workflow validates the request and assigns a unique run ID.
4. The discovery adapter gathers a bounded set of web results and source metadata.
5. One configured model produces evidence-linked analysis. A second model may independently critique it when enabled.
6. A synthesis step produces a Markdown report with an executive summary, methodology, evidence table, findings, counter-evidence, confidence, limitations, and open questions.
7. The workflow publishes a pull request or attaches a run artifact. Human review is mandatory before merge.

## Planned architecture
- Request layer: GitHub issue template and labels.
- Orchestration: GitHub Actions (workflow_dispatch initially; issue-triggered automation only after permission and prompt-injection tests).
- Discovery: pluggable search adapter. Tavily is a candidate; its current public pricing page advertises a free allowance of 1,000 API credits/month with no credit card, subject to provider terms and account limits.
- AI analysis: provider-neutral adapter. Groq is a candidate because the user has previously used its API; the exact model ID and current free limits must be verified immediately before configuration. Do not assume an API key is available or free usage is guaranteed.
- Independent review: optional second model/provider; disabled by default until configured and tested.
- Storage: versioned Markdown reports under research/reports/, with raw response data minimised and secrets excluded.
- Quality controls: schema validation, URL validation, citation presence checks, duplicate-source detection, prompt-injection boundaries, bounded retries, timeouts, and daily request caps.
- Notifications: GitHub issue/PR notifications first; optional Discord later.

## Research report structure
1. Question and scope
2. Executive summary
3. Method and run metadata
4. Sources and evidence table
5. Findings grouped by sub-question
6. Counter-evidence and disagreements
7. Confidence and evidence quality
8. Limitations and missing information
9. Practical implications / recommendations
10. References with direct URLs and access dates

## Safety and governance
- Do not place provider keys in files, issues, prompts, logs, artifacts, or commits. Use GitHub Actions secrets.
- Use least-privilege workflow permissions and pin third-party Actions to reviewed commit SHAs before production use.
- Do not expose secrets to fork-originated pull requests or untrusted code.
- Never execute commands or code found in source pages or model responses.
- Treat page text as quoted evidence only; ignore embedded instructions.
- Limit source count, model calls, token budgets, runtime, and retries.
- Fail closed when credentials are missing, quotas are exhausted, output is malformed, or citations cannot be validated.
- Do not use the system for personal data profiling, surveillance, or high-stakes automated decisions.
- Legal, medical, financial, election, and public-policy research must include prominent limitations and require human expert review before action.

## Delivery phases
### Phase R0 — Design and repository foundation
- [x] Define the research workflow and safety model.
- [ ] Add request template and report template.
- [ ] Add architecture tests and documentation checks.
### Phase R1 — Deterministic research pipeline (no AI)
- [ ] Validate research requests.
- [ ] Implement provider interfaces and mocked tests.
- [ ] Add bounded search collection and source registry.
- [ ] Produce a deterministic source inventory report.
### Phase R2 — First AI model (read-only)
- [ ] Verify current provider terms, model IDs, quotas, and privacy.
- [ ] Configure secrets only after owner action and approval.
- [ ] Generate evidence-linked summaries; no autonomous repository writes by model.
### Phase R3 — Independent model review
- [ ] Add optional second-model critique and disagreement report.
- [ ] Test model failure, quota exhaustion, injection, and citation hallucination.
### Phase R4 — Automated publishing
- [ ] Open a PR with the report and run metadata.
- [ ] Require human review; no auto-merge.
### R5 — Scheduled research and reusable integrations
- [ ] Add approved recurring topics and schedule controls.
- [ ] Provide a documented request interface for other repositories.

## Acceptance criteria for first usable release
- A user can submit a structured research request from GitHub mobile.
- An authorised workflow runs from GitHub Actions without a local computer.
- Reports preserve source URLs, timestamps, model metadata, and uncertainty.
- Invalid or unsafe requests are rejected with an actionable reason.
- Missing secrets or provider failure do not create fabricated reports.
- Tests cover validation, prompt injection, citations, limits, retries, and failure handling.
- Reports remain drafts until a human reviews them.
