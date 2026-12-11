---
source: https://docs.grok.com/build/agents-window/enterprise/teams-vs-enterprise
---

# Teams vs Enterprise

Grok Build has two business plans. Teams is self-serve and priced per seat. Enterprise adds pooled usage, invoicing, priority support, SCIM, and the advanced security controls marked below.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management (the MDM team-ID setting behind the Enterprise identity controls):

```text
cursorAuth.allowedTeamId
AllowedTeamId
```

## Options / Props

### Price, usage, and support

| | Teams | Enterprise |
| --- | --- | --- |
| Price | Per seat on The X Subscription: Premium ($30/user/mo), Super ($100/user/mo), or Ultra ($200/user/mo), plus free seats | Custom |
| Included usage | A weekly pool for first-party models on each paid seat; seats don't share pools | Pooled usage: one committed pool the whole team shares across the contract term |
| Spend controls | Team limits; usage past each seat's pool draws on a prepaid team balance, capped by a monthly limit | Pooled usage and admin-only controls |
| Billing | Centralized team billing | Centralized billing with invoicing, and billing groups for chargebacks |
| Technical support | Community and standard support | First human response in 8 hours (critical) or 24 hours (standard) |

### Identity and access

| Control | Teams | Enterprise |
| --- | --- | --- |
| SSO (SAML or OIDC) | Yes | Yes |
| SCIM provisioning | - | Yes |
| Organizations and organization groups | - | Yes |
| Service accounts | - | Yes |
| Restrict who can create Cloud Agents | - | Yes |
| Restrict who can run the legacy CLI (`cursor-agent`) | - | Yes |
| Disable personal API keys (BYOK) | - | Yes |

### Agent, model, and data controls

| Control | Teams | Enterprise |
| --- | --- | --- |
| Privacy Mode | Enforce org-wide | Enforce org-wide |
| Team rules | Enforceable or optional | Enforceable or optional |
| Hooks for logging, auditing, and more | MDM distribution | MDM and server-side distribution |
| Agent sandbox mode | Yes | Enforce org-wide |
| Model access restrictions | - | Yes |
| MCP allowlist | - | Yes |
| Repository blocklist and allowlist | - | Yes |
| Auto-run, browser, and network controls | - | Yes |
| `.cursor` directory protection | - | Yes |
| IP allowlist and team network access lists | - | Yes |
| Cyber safeguards | - | Yes |
| US-only data residency | - | Yes |
| HIPAA BAA | - | Yes |

### Visibility and audit

| Control | Teams | Enterprise |
| --- | --- | --- |
| Usage analytics dashboard | Yes | Yes |
| Restrict the analytics dashboard to admins | - | Yes |
| Conversation Insights | - | Yes |
| AI Code Tracking API | - | Yes |
| Analytics API | - | Yes |
| Grok Build Blame | - | Yes |
| Audit logs | - | Yes |
| OpenTelemetry export | - | Yes |

### Team marketplace

| Control | Teams | Enterprise |
| --- | --- | --- |
| Team marketplaces | 1 | Unlimited |
| Community plugin import | On by default | Off by default |
| Marketplace edits | All teams can edit | Admins only |
| Distribution and access gating | No SCIM access gating | Scope distribution and gate access by identity provider group through SCIM |

## Notes

- Source: https://docs.grok.com/build/agents-window/enterprise/teams-vs-enterprise (retrieved 2026-12-10)
- Each row links to its own page in the source; here the matching pages are in this skill (identity-and-access-management.md, privacy-and-data-governance.md, model-and-integration-management.md, llm-safety-and-controls.md, compliance-and-monitoring.md, organizations.md, organization-groups.md). Seat tiers, usage pools, and top-ups are on the Team pricing page (`../account/pricing.md`); pooled usage is described in organizations.md.
- The check marks in the source are rendered as Yes and the em dash as `-`. Prices and support times are transcribed as in the source. To move to Enterprise, contact sales (the source link points at cursor.com).
- The snippet is borrowed from a sibling page because this page is a comparison table with no code. No row names the setting directly; it corresponds to the "Identity and access" table above: `cursorAuth.allowedTeamId` (setting) and `AllowedTeamId` (MDM policy) restrict which team IDs may log into Grok Build, as described in `identity-and-access-management.md` (see its options table). The "Hooks for logging, auditing, and more" row ("MDM distribution") is covered in `../agents-window/hooks.md`.
- Distinct from Claude Code, OpenAI Codex, and OpenCode plans; this page describes Grok Build only.

## Related

- [overview.md](./overview.md)
- [organizations.md](./organizations.md)
- [per-repository-controls.md](./per-repository-controls.md)
- [privacy-and-data-governance.md](./privacy-and-data-governance.md)
