---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API overview

The Organization API performs actions across teams linked to an organization: moving users between teams, reporting on pooled usage, managing organization groups, reading or updating model access, and managing members' Grok Build computers. It uses an Organization API key and the same HTTP patterns as the team Admin API, with Basic Authentication (API key as username).

## Signature / Usage

Pass the key as Basic authentication with the key as the username and an empty password:

```bash
curl -X POST https://api.cursor.com/organizations/team-memberships/sync \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "users": [
      { "userId": 12345, "destinationTeamId": 7 }
    ]
  }'
```

## Options / Props

### Key scopes

Every legacy Organization API key carries exactly one scope. A fine-grained key carries the permissions selected when it's created (such as `organization.teams.read`). A route runs only when the key's scope or permissions cover it; broader scopes include narrower ones.

| Scope | Access | Example routes |
|-------|--------|----------------|
| `members:read` | Read-only access to organization membership and the organization's teams. | `GET /organizations/members`, `GET /organizations/teams` |
| `members:*` | Read and write access to membership, groups, and member sessions. Includes everything `members:read` allows. | `GET /organizations/members`, `GET /organizations/teams`, `POST /organizations/team-memberships/sync`, all `/organizations/groups` routes, all `/organizations/members/:userId/sessions` routes |
| `organization.teams.read` | Read-only access to the organization's teams; fine-grained permission shown as **View teams**. Legacy `members:read`, `members:*`, and `admin:*` keys also reach the route. | `GET /organizations/teams` |
| `usage:*` | Read access to pooled usage and reporting. | `POST /organizations/pooled-usage`, `POST /organizations/filtered-usage-events`, `POST /organizations/daily-usage-data`, `POST /organizations/spend` |
| `models:read` | Read-only access to model-access configuration and provider inventories. | `GET /organizations/teams/model-access/configuration`, `GET /organizations/teams/{teamId}/model-access/configuration`, `GET /organizations/teams/{teamId}/model-access/providers` |
| `models:*` | Read and write access to model access. Includes everything `models:read` allows. | All model-access routes, including bulk provider/model toggles and bulk configuration |
| `auditlogs:read` | Read-only access to the organization audit log feed. | `GET /organizations/audit-logs` |
| `admin:*` | Full access to every organization route. The only scope that can run Grok Bot computer operations. | All of the above, plus every `/organizations/teams/{teamId}/grok-bot/operations` route |

## Notes

- Organization API keys are organization-scoped; Team API keys are team-scoped. Use an Organization API key for organization-level endpoints like `/organizations/team-memberships/sync`, `/organizations/pooled-usage`, and `/organizations/groups`; use a Team API key for `/teams/*` endpoints (for example `/teams/members` and `/teams/spend`).
- Organization keys can act across teams linked to the same organization; Team keys only within one team. If the key scope does not match the endpoint scope, requests fail with authentication or authorization errors (typically `401` or `403`).
- Pick the narrowest scope for the job; scopes can be selected when creating an Organization API key in the dashboard.
- The pages split from the single official Organization API page: members and sessions, usage, model access, groups, audit logs and Grok Bot computers (see Related).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-24)

## Related

- [Organization API: members and sessions](./organization-api-members.md)
- [Organization API: usage](./organization-api-usage.md)
- [Organization API: model access](./organization-api-model-access.md)
- [Organization API: groups](./organization-api-groups.md)
- [Organization API: audit logs and Grok Bot computers](./organization-api-audit-bot.md)
- [Team Admin API](./admin-api.md)
