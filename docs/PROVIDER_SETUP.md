# Research Factory — Provider Setup and Cost Controls

## Provider strategy
The system uses replaceable adapters. Provider selection is not permanent and must be rechecked before use.

### Search: Tavily candidate
Tavily's official pricing page currently advertises 1,000 API credits/month on its Researcher free plan, with no credit card required. Basic search is documented as 1 credit per request; advanced search costs more. This allowance is subject to account eligibility, provider terms, and future changes.

Official references:
- Pricing: https://www.tavily.com/pricing
- Credits and pricing: https://docs.tavily.com/documentation/api-credits
- Search API: https://docs.tavily.com/documentation/api-reference/endpoint/search

### Model: Groq candidate
Groq exposes an OpenAI-compatible chat-completions API and a models endpoint. The current Free tier and model availability must be checked in the user's own console before configuring the system. Do not assume Developer-tier limits are free: Groq documents that upgrading to Developer tier requires a valid payment method and usage is billed.

Official references:
- Models: https://console.groq.com/docs/models
- Rate limits: https://console.groq.com/docs/rate-limits
- API reference: https://console.groq.com/docs/api-reference
- Billing FAQ: https://console.groq.com/docs/billing-faqs

## GitHub Actions secrets (configure only when ready)
- TAVILY_API_KEY — search provider key.
- GROQ_API_KEY — model provider key.

Add them under repository Settings → Secrets and variables → Actions → New repository secret. Never put values in issues, source files, workflow inputs, or chat messages.

## Cost and safety policy
- Use only provider tiers that remain free under the user's current account terms.
- Do not add a payment method, upgrade a plan, or enable paid usage.
- Configure hard request caps and short output limits in the application.
- Treat HTTP 402/429, quota errors, or billing warnings as a hard stop; never automatically retry into paid usage.
- Do not reuse secrets from other repositories. Repository secrets are configured separately.
- Before enabling the live AI workflow, verify the exact model ID, free-tier limits, retention/privacy terms, and account billing state.
