<!-- source: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention / last verified: 2026-12-10 -->

# API and data retention

How the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Claude in Microsoft Foundry retain data, covering legacy zero data retention (Legacy ZDR), Enterprise Frontier Safeguards ZDR (EFS ZDR, beta), and HIPAA readiness. Applies where Anthropic is the data processor; Amazon Bedrock and Google Cloud's Agent Platform have their own equivalent controls as data processor.

## Signature / Usage

HIPAA feature-restriction error (organization enabled for HIPAA, request includes a non-eligible feature):

```json
{
  "type": "error",
  "error": {
    "type": "invalid_request_error",
    "message": "The requested features are not available for HIPAA-regulated organizations without Zero Data Retention: code_execution."
  }
}
```

## Options / Props

| Arrangement | Covers | Does not cover |
| --- | --- | --- |
| Legacy ZDR | Messages/Token Counting APIs (eligible features), Claude Code (API keys from Commercial org, or Claude Enterprise w/ ZDR), Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) (both on request) | Console/Workbench, Claude Managed Agents (except self-hosted), consumer plans, Enterprise/Teams UIs (except Claude Code), Claude for Excel, Covered Models, third-party integrations, CORS, flagged content |
| Enterprise Frontier Safeguards ZDR (EFS ZDR, beta) | Covered Models for eligible organizations; Sealed Safety Data goes to your own storage, not Anthropic's | Not HIPAA-eligible (do not send PHI to an EFS workspace); Batch API and Anthropic's Claude Managed Agents service are refused/not run under EFS ZDR |
| HIPAA readiness | Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) for eligible features (Microsoft Foundry with HIPAA configuration), with signed BAA | Consumer plans, Console/Workbench usage, Bedrock and Claude Models on Google Cloud (Google managed), third-party integrations, Claude Code, EFS, most beta features, flagged content |

Feature eligibility values: **Yes** (fully eligible), **Yes (qualified)** (prompts/outputs not stored but a bounded technical artifact is retained briefly), **No** (not eligible; HIPAA blocks with 400, ZDR (Legacy and EFS) does not block but the feature's own retention policy applies). Under EFS ZDR, "not stored" means not stored by Anthropic.

## Notes

- Claude Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Fable 5, and Mythos 5 are Covered Models requiring 30-day retention; not available under Legacy ZDR unless expressly authorized by Anthropic. With Enterprise Frontier Safeguards, eligible organizations can use them under EFS ZDR. A Legacy ZDR org can enable Standard data retention (30 days) for a single non-default workspace (Console > Data retention, `platform.claude.com/data-controls/retention`) while other workspaces stay ZDR; the Default Workspace always follows the org setting. Without it, requests to Claude Fable 5 return `400 invalid_request_error` (`In order to access this model, your organization or workspace must have data retention enabled.`). The requirement also applies on Bedrock and Google Cloud's Agent Platform, where retained data stays in the cloud provider's environment.
- Beta: EFS ZDR is in beta; outside the Enterprise Frontier Safeguards guide, "ZDR" in the docs means Legacy ZDR. EFS is not a HIPAA-eligible service. See [efs-overview.md](./efs-overview.md).
- Under EFS ZDR, web fetch / web search tool versions `20260209` and later are not ZDR-eligible by default (dynamic filtering; set `"allowed_callers": ["direct"]` to turn it off), and a customer-managed key turns off structured outputs with Covered Models.
- PHI must not appear in JSON schema definitions (structured outputs / strict tool use) — property names, `enum`/`const` values, and `pattern` regexes are cached separately from message content and do not receive the same protection.
- Even under ZDR/HIPAA, Anthropic may retain flagged content up to 2 years per automated trust & safety review, or as required by law.
- Compliance API data follows its own retention model, separate from ZDR/HIPAA: Activity Feed 6 years; chat/file/project content per your claude.ai retention policy unless a user deletes it sooner; local session transcripts (sessions on users' machines, in apps such as Cowork and Claude Code) 6 years by default or your organization's custom conversation retention period when a finite one is set; remote session transcripts (Cowork in the cloud and Claude Tag) have no default retention period. The Compliance API does not capture local sessions for which ZDR is in effect; for HIPAA-readiness organizations it captures Cowork and Claude Code local sessions only and stores their transcripts for 30 days.
- HIPAA enablement via Console (standard BAA) is permanent once accepted and cannot be disabled by an admin; a negotiated/custom BAA requires contacting sales.
- Cannot mix HIPAA and non-HIPAA workloads in one organization — HIPAA is enforced org-wide.
- Source: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention (retrieved 2026-12-10)

## Related

- [data-residency.md](./data-residency.md)
- [cmek.md](./cmek.md)
- [access-transparency.md](./access-transparency.md)
- [efs-overview.md](./efs-overview.md)
