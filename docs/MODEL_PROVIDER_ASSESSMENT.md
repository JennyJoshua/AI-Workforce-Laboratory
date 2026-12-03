# Model Provider Assessment — 2 December 2026

## Implemented Phase 2 configuration
- **Search:** Tavily Search API, basic depth, at most five unique HTTPS results per run.
- **Primary model:** Google Gemini Developer API, default model ID `gemini-3.8-flash`.
- **Independent reviewer:** optional Groq API, default `openai/gpt-oss-20b`; requires optional `GROQ_API_KEY`.
- **Orchestration:** GitHub Actions manual dispatch; outputs are draft artifacts.

## Tavily
The official pricing page advertises 1,000 API credits per month on the Researcher free plan and no credit card required. Credits stop when exhausted unless the account is upgraded. The pipeline makes one basic search request per run and does not retry quota errors.

Official references:
- https://www.tavily.com/pricing
- https://docs.tavily.com/documentation/api-credits
- https://docs.tavily.com/documentation/api-reference/endpoint/search

## Google Gemini API
Google's official pricing documentation currently lists `gemini-3.8-flash` with free input/output token access. Free-tier content may be used to improve Google's products. Therefore this implementation is restricted to public, non-confidential research. Do not submit private business plans, customer information, school records, personal data, credentials or unpublished sensitive material.

Do not enable billing or upgrade. The workflow makes one model request per report and stops on provider errors; it does not automatically retry or fall back to a paid model.

Official references:
- Pricing and data-use terms: https://ai.google.dev/gemini-api/docs/pricing
- REST API quickstart: https://ai.google.dev/gemini-api/docs/get-started
- Models: https://ai.google.dev/gemini-api/docs/models

## Optional independent reviewer — Groq
Groq documents a Free plan with finite, model-specific rate limits. Published sample limits may vary by organisation; check the Limits page in your account before relying on them. The Developer tier is usage-billed and requires a payment method, so do not upgrade or add billing. The reviewer is optional and does not affect baseline Tavily + Gemini research.

The reviewer receives the primary draft and the same capped source excerpts. It does not browse independently, rewrite the report or approve it. A second-model critique is a challenge pass, not proof of correctness.

Official references:
- Rate limits: https://console.groq.com/docs/rate-limits
- Billing FAQs: https://console.groq.com/docs/billing-faqs
- OpenAI-compatible API: https://console.groq.com/docs/openai

## Decision
The baseline remains Tavily + Gemini. Groq runs only when the owner separately configures `GROQ_API_KEY`. Provider adapters remain replaceable. Free quotas, model availability and terms must be checked again before use. The owner must add repository secrets and confirm the accounts remain on free tiers. No provider secret is assumed to exist in this repository.
