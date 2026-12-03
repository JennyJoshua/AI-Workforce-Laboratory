# AI Workforce Laboratory

A zero-budget, GitHub-centred experiment for a controlled AI agent workforce. It includes the **AI Research Factory**, a bounded public-information research pipeline. This is a public test laboratory only: do not add secrets, confidential information, personal data or production credentials.

## Current status
**Research Factory Batches 1–5 implemented on a review branch.** The catalog-backed request interface and opt-in weekly schedule are coded and unit-tested. Automated draft-PR publishing is coded and CI-tested; live provider execution and live publishing remain gated on merging to main and configuring provider secrets and GitHub Actions PR creation. No secret values are stored in the repository. Scheduled research is disabled unless the owner explicitly sets ENABLE_SCHEDULED_RESEARCH=true.

## AI Research Factory
- [Research Factory specification](docs/RESEARCH_FACTORY_SPEC.md)
- [Provider setup, privacy and cost controls](docs/PROVIDER_SETUP.md)
- [Reusable request interface and cross-repository workflow](docs/REQUEST_INTERFACE.md)
- [Example caller workflow](docs/examples/central-research-caller.yml)
- [Current provider assessment](docs/MODEL_PROVIDER_ASSESSMENT.md)
- [Research request template](.github/ISSUE_TEMPLATE/research-request.md)
- [Research report template](research/templates/REPORT_TEMPLATE.md)

### Workflows
- **Discover research sources:** Tavily-only source inventory; no AI call.
- **Run AI research:** Tavily source discovery followed by Gemini analysis; optional Groq critique for manual runs; uploads artifacts and opens a draft PR containing the report and critique when available.
- **Research Factory tests:** Python unit tests on relevant pushes and pull requests.

Manual dispatch supports custom questions or approved request catalog entries. Other repositories can call the central reusable workflow with their own request and provider secrets; it returns a report artifact and does not write to the caller repository. A weekly schedule is present but disabled by default. To opt in after reviewing the cost/privacy controls, set repository variable ENABLE_SCHEDULED_RESEARCH to true under Settings → Secrets and variables → Actions → Variables. Scheduled runs use one predefined public PNG SME research topic, skip the optional Groq reviewer and still create only a draft PR. They never merge or deploy.

The Tavily and Gemini secrets must be configured for live research. The Groq secret is optional. The AI report remains a draft and must be checked by a human. The workflow can create a branch and draft PR, but it cannot approve, merge or deploy.

## Workforce architecture
- [Architecture and authority model](docs/ARCHITECTURE.md)
- [Implementation phases and acceptance gates](docs/PHASE_PLAN.md)
- [GitHub owner setup: labels, branch safeguards and notifications](docs/GITHUB_OWNER_SETUP.md)

## Non-negotiable controls
- The repository owner retains final authority.
- No automated merge to main or production deployment.
- Human approval is required for destructive actions, paid services, hosted database migrations and material scope changes.
- Treat issues, comments, repository content and model outputs as untrusted input.
- Never commit API keys or tokens. Provider credentials belong only in GitHub Actions repository secrets.
- Only the research workflow has narrowly scoped write permissions to push a report branch and open a draft PR. It cannot approve, merge or deploy.
