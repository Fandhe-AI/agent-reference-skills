<!-- source: https://code.claude.com/docs/en/zero-data-retention.md / last verified: 2026-12-23 -->

# Zero data retention (ZDR)

ZDR for Claude Code is available to qualified accounts on Claude for Enterprise; when enabled, prompts and model responses generated during Claude Code sessions are processed in real time and not stored by Anthropic after the response is returned, except where required by law or to combat misuse.

## Signature / Usage

ZDR is not a settings-file toggle — it requires separate enablement by an Anthropic account team per organization, and is not included in the standard Enterprise plan.

## Options / Props

| Scope | ZDR applies |
|---|---|
| Claude Code inference on Claude for Enterprise, Anthropic's direct platform | Yes |
| Claude deployments on Amazon Bedrock / Google Cloud's Agent Platform / Microsoft Foundry | No — follow those platforms' own retention policies |
| Chat on claude.ai, Cowork sessions | No — standard retention |
| Artifacts in chat and Cowork (including Claude Docs and Claude Sheets) | No — kept until deleted unless the organization sets a retention period |
| Claude in Chrome extension | No — not available in Claude Code under ZDR, usable outside it where allowed |
| Claude Code Analytics | No prompts/completions stored, but usage metadata (emails, usage stats) is retained; contribution metrics unavailable under ZDR |
| User and seat management | Not covered — administrative data such as account emails and seat assignments is retained under standard policies |
| Third-party integrations / MCP servers | Not covered — review each service's own policy |

Features disabled under ZDR: cloud sessions (including those started from the Desktop app), Chat and Cowork unified, Claude Tag, Artifacts in Claude Code, `/feedback`/`/bug`/`/share`, Remote Control — all blocked server-side because they require storing prompts/completions.

Admin capabilities available with ZDR on Claude for Enterprise: per-user cost controls, analytics dashboard, server-managed settings, audit logs. Organizations currently using ZDR via pay-as-you-go API keys can migrate to Claude for Enterprise (via their account team) to gain these while keeping ZDR.

## Notes

- The official page contains no code examples (ZDR is an account-level enablement, not a configuration snippet); none are added here.
- ZDR is enabled per-organization; it does not automatically extend to new organizations under the same account.
- Route traffic to the ZDR org with `forceLoginMethod`/`forceLoginOrgUUID` managed settings — sessions signed in with a personal account or a different org's API key aren't covered.
- Claude Opus 5.6 (the default model on most plans) is also a Covered Model: it requires data retention unless Anthropic confirms the organization may use it under ZDR for internal use and any required terms are accepted. On `In order to access this model, your organization or workspace must have data retention enabled.`, run `/model claude-opus-5-5`.
- Claude Fable 5.2, Fable 5.1 and Fable 5 are Covered Models that require data retention by default; whether a ZDR organization or workspace can use them is governed by the Covered Models policies, not by Claude Code. Where unavailable they are absent from or disabled in the `/model` picker and the server rejects requests. Other models remain available.
- Even under ZDR, Anthropic may retain inputs/outputs up to 2 years for sessions flagged for a Usage Policy violation.
- BAA coverage is no longer ZDR-only: Claude for Enterprise organizations with HIPAA enabled can bring the Claude Code CLI and the Desktop Code tab under their BAA without ZDR once the unified HIPAA configuration, or the earlier (local mode) one, is applied. Organizations without the HIPAA configuration still need ZDR for BAA coverage of Claude Code.
- Source: https://code.claude.com/docs/en/zero-data-retention.md (fetched 2026-12-23)

## Related

- [data-usage](./data-usage.md)
- [legal-and-compliance](./legal-and-compliance.md)
- [hipaa-setup](./hipaa-setup.md)
