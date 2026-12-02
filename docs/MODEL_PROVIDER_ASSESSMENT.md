# Model Provider Assessment — 2 December 2026

## Recommended initial configuration
For the first public-data-only prototype:
- Search: Tavily Researcher free tier, advertised at 1,000 credits/month and no credit card.
- Primary model: Google Gemini API free tier, using a currently eligible Flash model selected from the account's live model list.
- Optional independent reviewer: a second provider/model adapter, disabled until its own free-tier terms and quotas are verified.

## Important privacy limitation
Google's official Gemini Developer API pricing page states that free-tier content is used to improve Google's products. Therefore the free tier is suitable only for public, non-confidential research. Do not submit private business plans, customer information, school records, personal data, credentials, or unpublished sensitive material.

## Current provider notes
### Google Gemini API
- Official pricing page lists free input and output tokens for selected models.
- Model availability and quotas vary by model and account.
- Free-tier content may be used to improve Google's products.
- Paid tier changes data-use terms but is outside this project's zero-budget policy unless separately approved.

Official source: https://ai.google.dev/gemini-api/docs/pricing

### Tavily
- Official pricing advertises 1,000 free API credits per month on the Researcher plan, no credit card required.
- Basic search is documented at 1 credit per request; advanced search costs more.
- Usage must be capped in the application and checked against the live account dashboard.

Official sources:
- https://www.tavily.com/pricing
- https://docs.tavily.com/documentation/api-credits

### Groq
- Groq offers an OpenAI-compatible API and publishes model availability and rate-limit documentation.
- The exact account-specific free-tier availability and model eligibility must be checked before use.
- Developer tier is a paid tier requiring a payment method; do not upgrade.

Official sources:
- https://console.groq.com/docs/models
- https://console.groq.com/docs/rate-limits
- https://console.groq.com/docs/billing-faqs

## Decision
Implement provider-neutral adapters. Do not hard-code a provider or model as permanently free. At runtime, fail closed on quota/billing errors. Before enabling live calls, the owner must add the required repository secrets and confirm the selected account remains on a free tier.
