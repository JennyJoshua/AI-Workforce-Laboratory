# Research Factory — Provider Setup and Cost Controls

## Current Phase 2 providers
The live pipeline uses:
- **Search:** Tavily Search API, basic depth, maximum five unique HTTPS results per run.
- **Primary model:** Google Gemini Developer API, default model `gemini-3.8-flash`.
- **Orchestration:** GitHub Actions manual dispatch.
- **Output:** Markdown report and optional critique uploaded as a 14-day artifact; workflow then creates a unique report branch and draft PR for human review.

Provider selection is replaceable. Free quotas, model availability, terms and privacy can change; check the official pages before use.

## Free-tier and privacy checks (2 December 2026)
### Tavily
The official pricing page advertises 1,000 API credits per month on the Researcher free plan and says no credit card is required. Credits stop when exhausted unless the account is upgraded. This system makes one basic search request with at most five results per run and does not retry quota errors.

Official references:
- Pricing: https://www.tavily.com/pricing
- API credits: https://docs.tavily.com/documentation/api-credits
- Search API: https://docs.tavily.com/documentation/api-reference/endpoint/search

### Google Gemini API
Google's official pricing page currently lists selected models with free input/output token access. The current documentation lists `gemini-3.8-flash` as a free-tier candidate. Google states that content submitted on the free tier may be used to improve its products. Use only public, non-confidential research. Never send private business plans, customer data, school records, personal information, credentials or production data.

Do not enable billing or upgrade. The workflow makes one model call per report. For Google Gemini HTTP 503 only, it allows at most two additional attempts with exponential backoff and small jitter. Other errors stop immediately; there is no provider fallback or paid model.

Official references:
- Pricing and data-use terms: https://ai.google.dev/gemini-api/docs/pricing
- REST API quickstart: https://ai.google.dev/gemini-api/docs/get-started
- Models: https://ai.google.dev/gemini-api/docs/models

## Required repository secrets
The repository owner must add these separately to JennyJoshua/AI-Workforce-Laboratory:
1. `TAVILY_API_KEY`
2. `GEMINI_API_KEY`

GitHub mobile/web: repository → Settings → Secrets and variables → Actions → New repository secret.

## Optional independent reviewer
To enable the second-model critique, add `GROQ_API_KEY` as an optional repository Actions secret. The workflow uses `openai/gpt-oss-20b` by default. If the secret is absent, the primary report still completes and the workflow summary records that review was skipped. If Groq returns a quota, billing, connection or response error, the primary report is retained and the reviewer is marked as failed softly.

Groq publishes a Free plan with finite model-specific limits. Check the Limits page in your account because exact limits can vary. Do not upgrade to the paid Developer tier or add a payment method for this project. The reviewer uses the same evidence set as Gemini and does not independently browse; it is a challenge pass, not a second fact-finding run.

Official references:
- Rate limits: https://console.groq.com/docs/rate-limits
- Billing FAQs: https://console.groq.com/docs/billing-faqs
- API reference: https://console.groq.com/docs/openai



Do not paste any provider key into an issue, chat, source file, workflow input, commit, log, or report. Secrets configured in another repository are not automatically available here. Do not reuse a key from another project unless you intentionally decide to share its provider account and understand the quota implications.

## Running a research job
Before the first publishing run, check GitHub repository Settings → Actions → General and enable **Allow GitHub Actions to create and approve pull requests** under Workflow permissions. The workflow uses this capability only to open a draft PR; it does not approve one. The publishing job runs only from the protected `main` branch and checks out `main`, not an arbitrary dispatch branch. Scheduled runs are weekly but disabled unless the owner sets `ENABLE_SCHEDULED_RESEARCH=true`; they use one catalog request and skip Groq. Merge the reviewed implementation PR to `main` before attempting a live publishing run.

Open Actions → Run AI research → Run workflow. Supply a public research question, purpose, geography and time horizon. The run uploads a Markdown artifact first, then creates a draft PR against the branch from which the workflow was dispatched. If PR creation is blocked by repository token policy, the uploaded artifact remains available and the workflow reports the publishing failure.

## Provider error diagnostics
Runtime errors identify the provider role (Tavily Search API, Google Gemini API, or Groq Reviewer API) and HTTP status or generic connection/response failure. Error messages deliberately omit request URLs, response bodies, authorization headers and secret values. The pipeline retries Google Gemini HTTP 503 at most twice (three total attempts), and retries a detected Gemini network timeout at most once (two total timeout attempts). Invalid JSON, malformed responses, non-timeout connection errors, Tavily and Groq failures are not retried. Quota/billing errors and all other HTTP statuses stop immediately. No provider fallback is configured.

## Cost and safety limits
- Basic Tavily search; maximum five unique HTTPS sources.
- One successful Gemini generation per report; maximum 3,500 output tokens.
- Gemini HTTP 503: at most two retries (three total attempts), with approximately 2s then 4s backoff plus up to 0.5s jitter.
- No retries for Tavily, Groq, malformed/invalid responses, non-timeout connection failures, HTTP 402/429, or other non-transient failures; no provider fallback.
- HTTP 402/429 is a hard stop.
- 35-second per-request timeout; one additional Gemini network-timeout attempt can extend a generation call by up to roughly 37.5 seconds; 10-minute workflow timeout.
- Report is a draft and must be independently checked.
- The source-discovery and test workflows remain read-only. The research workflow has narrowly scoped `contents: write` and `pull-requests: write` permissions to publish the report branch and open a draft PR only. It cannot approve, merge or deploy.
- Artifact retention is 14 days.
- This is not a fully independent fact-check: citation markers are checked for known source IDs, but humans must open the sources and verify claim accuracy and context.
