---
source: https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance
---

# Privacy and data governance

How data flows through Grok Build: what leaves your environment, which guarantees apply, where data is stored, plus encryption, data residency, and HIPAA BAA support (merged from the separate `baa` page).

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management (the MDM enforcement step links there):

```text
cursorAuth.allowedTeamId
AllowedTeamId
```

### Two data flows

1. **LLM requests**: prompts and code context go to language model providers like Anthropic and Google. With Grok Build's custom models (e.g. Composer), data may also be processed by Grok Build's inference providers (sub-processors: https://trust.cursor.com/subprocessors). With Privacy Mode enabled your code is never used for training by Grok Build or other AI model providers. Privacy Mode is on by default for Enterprise teams.
2. **Cloud Agents**: the only feature that requires Grok Build to store code. Agents run in isolated virtual machines with a dedicated environment; encrypted copies of repositories are stored. Cloud Agents are optional; if your security policy prohibits code storage, do not enable them.

### Privacy mode enforcement

1. Go to your team dashboard (https://grok.com/dashboard)
2. Navigate to Settings
3. Enable Privacy Mode for the team
4. Optionally enforce it so members can't disable it

For additional assurance, use the Allowed Team IDs MDM policy to prevent logging into personal accounts on corporate devices.

### Data encryption

- TLS 1.2+ in transit
- AES-256 at rest

Enterprise customers can use Customer Managed Encryption Keys (CMEK): Cloud Agent data is encrypted with your key, you control key rotation and access. Contact sales (https://cursor.com/contact-sales?source=docs-cmek) to enable.

### Data residency

When enabled for a team, model inference, data processing, and data storage for in-scope features stay in the selected region.

| Layer | Scope |
| :---- | :---- |
| **Inference** | Model inference runs entirely in the selected region. |
| **Data processing** | Data pipelines that touch your content run only in the selected region. |
| **Data storage** | Customer Data is stored only in the selected region, including backups. |

- Data residency is US-only. Contact your account executive to enroll, or to ask about other regions.
- In-region with US-only: inference for supported models, data processing pipelines, storage of Customer Data, Cloud Agents, Grok Bot, Tab / editing / autocomplete.
- Traveling users still route to US-only infrastructure (may add latency).
- Pricing: 10% uplift on Model pricing for eligible Models.
- Enabled per team, Enterprise customers only; account team handles enablement, plan for up to two weeks.
- Only models marked eligible in the US Data Residency column on Models & Pricing are supported; an unsupported model returns an error and Auto only selects eligible models.
- May leave the region: SSO / authentication (routes through Grok Build's identity provider), bring your own key (BYOK, not supported), custom models via OpenAI-compatible base URL override or third-party gateway, MCPs and external integrations (`@Web`, user-configured MCPs or connectors), Bugbot / code review (follows your repository infrastructure), shared links outside a US-only team, Slack- or web-triggered Cloud Agents.

### HIPAA Business Associate Agreements (BAA)

BAAs are available on the Enterprise plan; request via contact sales (https://cursor.com/contact-sales?source=docs-baa), say you need a HIPAA BAA, and share whether you are evaluating, moving from Teams, or already Enterprise. A signed BAA is required before submitting protected health information (PHI). The HIPAA Implementation and Configuration Guide (part of the BAA; request access in the Trust Center) has current Eligible Services, Eligible Models, required controls, and customer responsibilities.

Before using Grok Build with PHI: sign an Enterprise agreement and BAA, review the HIPAA Guide, enable and lock Privacy Mode organization-wide, and train users to submit PHI only through Eligible Services and approved workflows.

Eligible Services (Enterprise with Privacy Mode enabled and locked organization-wide): Desktop IDE (Agent, Tab, Edit, local agent mode), Cloud Agents, Grok Build for iOS, CLI, Tab, BugBot, Automations.

## Notes

- Models with data retention: most models run under ZDR agreements. A few require data retention with the provider and, for Enterprise customers and teams/individuals with Privacy Mode enabled, need admin approval before use. Claude Fable 5.2, Claude Fable 5.1, and Claude Fable 5: Anthropic stores inputs and outputs for harm-prevention reviews (not used for training); requests fail until the data retention policy is approved from the dashboard. Opting in applies to the whole team; Enterprise admins can still limit which groups can select the model with model access control. A request that trips a Fable guardrail is routed to Claude Opus automatically.
- Voice chat runs on Grok Voice with SpaceXAI as an authorized subprocessor under Grok Build's ZDR agreement. Admins control it with the **Enable voice chat** setting in Team Settings (https://grok.com/dashboard/workspace-settings). It is unavailable when the organization uses a custom LLM Gateway, enforces Private Inference, or restricts access to first-party models only.
- The DPA (https://cursor.com/terms/dpa) includes data protection commitments; all sub-processors are covered by data processing agreements.
- A BAA does not automatically make every product, configuration, or workflow appropriate for PHI, and does not automatically cover third-party services, model providers, or integrations. Do not submit PHI before the Enterprise agreement and BAA are signed and implementation steps are complete. BAA support is Enterprise only (Teams customers: contact sales).
- The Grok Build TUI's guarantee is Zero Data Retention, enforced at the team level (https://docs.grok.com/build/enterprise#zero-data-retention).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance and https://docs.grok.com/build/agents-window/enterprise/baa (retrieved 2026-12-07)

## Related

- [Identity and access management](./identity-and-access-management.md)
- [Security and privacy hardening](./security-hardening.md)
- [Model and integration management](./model-and-integration-management.md)
- [Enterprise overview](./overview.md)
