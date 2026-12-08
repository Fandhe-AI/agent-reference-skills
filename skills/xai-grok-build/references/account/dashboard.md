---
source: https://docs.grok.com/build/agents-window/account/teams/dashboard
---

# Team dashboard

The dashboard lets you access billing, set up usage-based pricing, and manage your Team (https://grok.com/dashboard). It covers overview, settings, members, audit log, integrations, Cloud Agents, Automations, active directory management, usage, and billing and invoices.

## Signature / Usage

Paths and file names named on the page (inline spans from the page):

```text
~/.cursor/skills/
.cursorignore
```

## Options / Props

### Teams and Enterprise settings

| Setting | What it does |
| --- | --- |
| Privacy Settings | Data sharing and training preferences; team-wide privacy enforcement |
| Usage-Based Pricing Settings | Enable usage-based pricing, monthly team spending limits, admin-only modification |
| Grok Build Router | Enable model routing for Auto, choose optimization modes, control routed model visibility, set Auto as team default |
| Team Marketplaces | Import private marketplaces from GitHub or use the Default marketplace; Marketplace Access for the whole team, selected Organization Groups, or SCIM directory-group configuration; Teams up to 1, Enterprise unlimited |
| Sync Skills for Cloud Agents | Members opt in to sync personal skills (`~/.cursor/skills/`) for their own Cloud Agents; admins can turn it off under Security & Identity |
| Bedrock IAM Role | AWS Bedrock IAM roles for cloud integration |
| Single Sign-On (SSO) | SSO authentication for enterprise teams |
| Protected Git Scopes | Lock a Git organization, group, or namespace so only your teams can use its repositories with Cloud Agents, automations, and Bugbot |
| Admin API Keys | Create and manage API keys for admin features |
| Active Sessions | Member sessions on the Security page; Revoke one or Sign out everywhere |
| Invite Code Management | Create and manage invite codes |
| API Endpoints | REST API on Team and Enterprise plans, except the AI Code Tracking API (Enterprise only) |

### Enterprise-only settings

| Setting | What it does |
| --- | --- |
| Grok Build Access | Turn off Grok Build for the team or limit to selected groups (Team settings -> Grok Build) |
| Model Access Control | Team Settings -> Models; Organization -> Groups -> Models; union (most-permissive wins) |
| Enhanced Spend Limits | Member-level overrides, group-based limits via directory sync, or default per-member caps |
| Auto Run Configuration | Automatic command execution settings and security policies |
| Repository Blocklist | Block specific repositories |
| MCP Configuration | Model Context Protocol settings |
| File Handling | How `.cursorignore` applies: whether parent folders are searched, whether symlinks are skipped |
| .cursor Directory Protection | Protect the .cursor directory from unauthorized agent access |
| AI Code Tracking API | Per-commit AI usage metrics and accepted AI changes (Enterprise) |
| Audit Log | Tamper-proof security and admin records; filter by application; CSV export; Enterprise, admins only |

## Notes

- Device-level enforcement (allowed team IDs, allowed extensions) is available through MDM in addition to dashboard settings.
- SCIM provisioning is available on Enterprise plans.
- Removing a member also ends every session on their account unless they still belong to another team in your organization. Members manage their own sessions under Active Sessions or Sessions in their settings.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/dashboard (retrieved 2026-12-07)

## Related

- [Team members and roles](./members.md)
- [SCIM provisioning](./scim.md)
- [Usage analytics](./analytics.md)
- [Model and integration management](../enterprise/model-and-integration-management.md)
- [Compliance and monitoring](../enterprise/compliance-and-monitoring.md)
