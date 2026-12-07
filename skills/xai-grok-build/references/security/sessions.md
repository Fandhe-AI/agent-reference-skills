---
source: https://docs.grok.com/build/agents-window/security/sessions
---

# Session management

A session is one sign-in to Grok Build on one client (browser, desktop app, TUI, or mobile app). You can see and end every session on your account; team and organization admins can do the same for their members.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/teams/admin-api#list-member-sessions (List member sessions in the Admin API):

```bash
curl -X GET "https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions?limit=50" \
  -u YOUR_API_KEY:
```

Own sessions: open your settings (https://grok.com/dashboard/my-settings?section=sessions), find Active Sessions or Sessions, and select Revoke on a row. Sign out everywhere ends every session; options are Keep this browser signed in and Also revoke my personal API keys.

## Options / Props

Member session fields (Security page, Member sessions):

| Field | Meaning |
| --- | --- |
| Client | The client that last used the session: Web, Desktop IDE, Desktop app, TUI, Mobile app, or Grok Bot |
| Created | When the member signed in |
| Last active | When the session was last used; Not tracked or a dash for sessions that predate activity recording |
| IP / location | The address and country the session was last used from |
| Expires | When the session ends if nothing revokes it first |

## Notes

- Keys held by authorized applications and service accounts stay active after signing out everywhere, and so do trusted identities; revoke those from their own pages.
- Member sessions belong to the account, not the team: the list and Sign out everywhere cover every team, organization, and personal use. Revoking doesn't remove the member or change roles; deactivate the user in the identity provider (SCIM removes them) or remove them from the team to end access. Removing a member from a team also ends every session on their account unless they still belong to another team in the organization; the audit log records `credentials_revoked`.
- Automation: team and organization API keys can carry View member sign-ins and Sign members out permissions (List Member Sessions and Revoke Member Sessions in the Admin API and Organization API). Grant them only to keys that run offboarding or incident response.
- Revoking a session doesn't revoke API keys, doesn't end OAuth applications' or trusted issuers' access, and doesn't block the next sign-in.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/sessions (retrieved 2026-12-07)

## Related

- [API keys and service tokens](./api-keys.md)
- [SSO](https://docs.grok.com/build/agents-window/account/teams/sso) and [SCIM](https://docs.grok.com/build/agents-window/account/teams/scim)
- [Network controls](./network-controls.md)
- [Security overview](./overview.md)
