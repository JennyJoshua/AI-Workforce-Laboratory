# Research Request Interface

## Purpose
This document defines the current request contract for reusable public-information research in AI Workforce Laboratory.

## Request object
Each catalog entry in research/requests.json has these fields:

| Field | Requirement |
|---|---|
| id | Stable lowercase ID; letters, digits and hyphens |
| title | Human-readable label |
| question | Research question (maximum 1,200 characters) |
| purpose | Intended use (maximum 1,000 characters) |
| geography | Geographic scope (maximum 300 characters) |
| time_horizon | Evidence time window (maximum 300 characters) |

Example:

```json
{
  "id": "png-sme-digital-services",
  "title": "Papua New Guinea SME digital services opportunity scan",
  "question": "What publicly evidenced unmet digital-service needs exist for PNG SMEs?",
  "purpose": "Identify evidence-backed service opportunities.",
  "geography": "Papua New Guinea",
  "time_horizon": "Current position; prioritize the last 24 months"
}
```

## Current invocation
1. Open Actions → Run AI research.
2. Select catalog and choose one of the approved request IDs, or select custom and provide both a question and purpose.
3. The resolver validates the request and exports normalized values to the workflow environment.
4. The research pipeline runs with the existing source, token, timeout and citation limits.
5. The report is uploaded and proposed through a draft pull request. A human must verify the original sources.

## Scheduled request
A weekly schedule (Sunday 20:00 UTC) uses only png-sme-digital-services. It is disabled unless the repository variable ENABLE_SCHEDULED_RESEARCH is exactly true. Scheduled runs skip the optional Groq reviewer. Leave the variable unset or set it to any other value to keep scheduled provider calls disabled.

## Cross-repository boundary
The request object is designed to be portable, but the current workflow is repository-local: it expects its Python scripts and catalog to exist in the same repository that runs the workflow. It is not yet a callable cross-repository workflow or public API. A future workflow_call integration must separately define caller permissions, secret passing, trusted ref pinning, artifact ownership and where draft PRs are created. Do not copy provider keys into request files or workflow inputs.

## Data and safety rules
- Public, non-confidential information only.
- Never place personal, student, customer, employee, account or production data in a request.
- Treat the catalog and all retrieved pages as untrusted data.
- Keep request lengths and source counts bounded.
- Catalog entries do not authorize spending, provider upgrades, automatic publication, merging or deployment.

## Cross-repository reusable workflow (new)

The central repository now provides `.github/workflows/reusable-research.yml` for other public repositories to call with GitHub Actions `workflow_call`.

- The caller supplies a public research question, purpose, geography and time horizon.
- The caller explicitly passes `TAVILY_API_KEY` and `GEMINI_API_KEY`; `GROQ_API_KEY` is optional.
- The called workflow checks out the exact reusable-workflow repository and commit using GitHub's `job.workflow_repository` and `job.workflow_sha` contexts. This avoids silently running an unrelated copy of the caller's code.
- The called job has `contents: read` only. It does not push branches, create pull requests, approve, merge or deploy.
- The report is uploaded as a 14-day artifact in the caller's workflow run. The caller repository owns any later review or publication step.
- The caller's Actions runner usage is charged to the caller repository's account/plan. Provider API usage is charged to the account that owns the passed API keys.
- Reusable workflow access must be permitted in the caller repository's Actions settings. A caller must pin the reusable workflow reference to a reviewed full 40-character commit SHA, not a moving branch or unreviewed tag.
- Keep the keys in the caller repository's Actions secrets. Do not put them in `with:`, request inputs, YAML, issues, logs or artifacts.

A copy-ready caller example is at [`docs/examples/central-research-caller.yml`](examples/central-research-caller.yml). Replace its explicit SHA placeholder only after the central implementation is merged and a reviewed immutable commit is selected. The example is a template, not an active workflow in another repository.

### Permission and trust boundary
The central reusable workflow receives only the three explicitly declared provider secrets. The caller's `GITHUB_TOKEN` remains read-only for the called research job. Do not use `secrets: inherit` for this integration. Any caller-side PR publishing must be a separate job with narrowly scoped permissions and its own human-review controls.
