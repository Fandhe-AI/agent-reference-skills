---
source: https://docs.grok.com/build/agents-window/security/api-keys
---

# API keys and service tokens

A Grok Build API key authenticates a script, service, or integration to the Grok Build API. Each key has an owner, a set of permissions, and an expiry date; it can do only what its permissions allow, never more than its owner can.

## Signature / Usage

Send the key as the username in Basic authentication, with an empty password:

```bash
curl https://api.cursor.com/teams/members \
  -u YOUR_API_KEY:
```

The Cloud Agents API also accepts the key as a Bearer token:

```bash
curl https://api.cursor.com/v1/me \
  -H "Authorization: Bearer YOUR_API_KEY"
```

A missing, expired, or revoked key returns `401`. A valid key without the permission a route needs returns `401` on the Admin API and the Organization API, and `403` on the Cloud Agents API.

## Options / Props

### Key owners

| Owner | Who creates it | Acts as | Use it for |
| --- | --- | --- | --- |
| Personal | Any member, for themselves | The member | Your own scripts, the legacy Cursor CLI (`cursor-agent`), and the SDK |
| Team | Team admins | The team | Admin API automation, reporting, and team-owned Cloud Agents |
| Organization | Organization admins | The organization | Automation that spans every team in the organization |
| Service account | Team admins, on Enterprise | A service account | CI pipelines and shared automation that shouldn't depend on one person |

### Permission areas

| Owner | Permission areas |
| --- | --- |
| Personal | Run agents. Sign in to the Cursor CLI and SDK. |
| Team | Members, member sign-ins, usage and spend, groups, analytics, audit logs, settings, repositories, Bugbot, security findings, automations, Cloud Agents, and Grok Bot. |
| Organization | Members, member sign-ins, groups, usage, audit logs, and models. |
| Service account | Team permission areas, except automations. Run Cloud Agents is selected by default; repositories can be limited. |

### Fine-grained vs legacy keys

| | Fine-grained key | Legacy key |
| --- | --- | --- |
| Access | Only the permissions selected | A personal key isn't limited to selected permissions; a team or organization key carries a broad scope such as `read:*` or `admin:*` |
| Rotate | Rotate key replaces the secret | Can't be rotated; create a new key |
| Revoke | Delete key | Delete API Key or Revoke key |

### Expiry

30 days, 90 days, 180 days, 1 year, or never. The dashboard recommends 180 days. An expired key fails authentication.

### Service tokens

| Issued through | Acts as | Lifetime |
| --- | --- | --- |
| OAuth applications | The user who approved the application, with the scopes they approved | 1 hour; refresh token gets the next |
| Trusted issuers | A member of the owning team or organization (or one of its teams or service accounts) after a backend you run exchanges a signed JWT | 1 hour at most, set by an admin on the issuer |
| Delegated tokens | One active team member, when a service account key calls `POST /v1/sub-tokens` | 1 hour |

## Notes

- Most permission areas split into a view and a manage permission; a manage permission doesn't include view.
- Special permissions: Run Cloud Agents (launch and manage as the team; usage billed to the team); Sign in to the Cursor CLI and SDK (for the legacy `cursor-agent` and SDK only; it does not authenticate the Grok Build Terminal UI `grok`, which uses `grok login` or `XAI_API_KEY`); Sign members out (ends a member's session).
- Keys are created in the dashboard API Keys page (https://grok.com/dashboard/api-keys); there is no API for creating a team or personal key. The secret is shown once. Grok Build asks you to sign in again if your sign-in is too old.
- Rotating replaces the secret and keeps name and permissions; the old secret stops working immediately. To run old and new side by side, create a second key and revoke the first. Service account keys rotate from the service account's row (Rotate API key).
- Revoking: Delete key on the key's menu. Admins can revoke keys they didn't create: Enterprise admins can list and revoke personal keys of members on verified domains; the page also lists keys and service accounts created by former members. Turning off Allow personal API key creation blocks creating or rotating personal keys; existing keys keep working until revoked.
- Review activity: Last used appears on every plan; View audit logs on a key row (Enterprise, for admins who can view the audit log) opens the audit log filtered to that key. Sessions have no such link.
- Service tokens follow the same permission rules as keys and are covered by an enforced IP allowlist. While Allow personal API key creation is off, OAuth applications and trusted issuers can't get tokens for that team. Tokens aren't listed on the API Keys page, so they have no Last used date; revoke what issued them (disable or delete the OAuth application; Disable issuer, Revoke grants, Revoke key, or Revoke issuer for trusted issuers). A delegated token stops working when its service account key is deleted or expires, the service account is archived, or the member leaves. Signing out everywhere doesn't revoke service tokens.
- Least privilege: one key per job; only needed permissions (start with view); set an expiry; use a service account for shared automation; store secrets in a secret manager; review Last used on a schedule; watch the audit log.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/api-keys (retrieved 2026-12-07)

## Related

- [Security overview](./overview.md)
- Service accounts (https://docs.grok.com/build/agents-window/account/enterprise/service-accounts; added to this skill in a later split PR)
- [Session management](./sessions.md)
- [OAuth applications](./oauth-applications.md)
- [Trusted issuers](./trusted-issuers.md)
- Team Admin API (https://docs.grok.com/build/agents-window/account/teams/admin-api; added to this skill in a later split PR)
- Organization API overview (https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api; added to this skill in a later split PR)
