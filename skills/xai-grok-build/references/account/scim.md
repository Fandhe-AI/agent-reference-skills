---
source: https://docs.grok.com/build/agents-window/account/teams/scim
---

# SCIM

SCIM 2.0 provisioning automatically manages your team members and directory groups through your identity provider. Available on Enterprise plans with SSO enabled. This page covers SCIM for a single team; organization-level directory sync and Organization Groups are covered under Organizations.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/teams/admin-api#team-directory-groups (List team directory groups in the Admin API; the Admin API links back to this page's directory groups section):

```bash
curl -X GET "https://api.cursor.com/teams/directory-groups?page=1&pageSize=50" \
  -u YOUR_API_KEY:
```

Setup: (1) configure SSO first (SCIM requires an active SSO connection); (2) open https://grok.com/dashboard/members/groups (Members & Groups -> Directory Groups); (3) follow the SCIM setup link once SSO is verified; (4) in your IdP create or configure the SCIM application with the SCIM endpoint and token from Grok Build, enable user and push group provisioning, and test; (5) optionally set per-user spend limits per directory group.

## Options / Props

| Behavior | Detail |
| --- | --- |
| User provisioning | Users are added when assigned to the SCIM application and removed when unassigned; changes sync in real time (brief delay for large bulk operations) |
| Directory groups | Sync from the IdP and are read-only in Grok Build; within a team they control spend limits and policy |
| Spend management | Per-user limits per directory group; group limits override the team-wide default; users in several groups get the highest applicable limit |
| Roles | Configured in Grok Build, not synced from the IdP; use an Organization Group mapped to a team with a role |

## Notes

- Prerequisites: Enterprise plan, SSO configured first, admin access to the IdP (Okta, Azure AD, etc.) and to the team. Provider guides: https://workos.com/docs/integrations.
- SCIM-provisioned users and groups are managed in your IdP and shown read-only; users already on the team before SCIM can still be removed from the Members dashboard (existing users are not removed automatically). Provisioned users appear in the Members dashboard only after first sign-in.
- Troubleshooting: no SCIM management in the dashboard means SSO isn't working; users not syncing means they aren't assigned to the SCIM application; groups missing means push group provisioning isn't enabled (group sync is configured separately from user sync); spend limits not applying means group membership in the IdP doesn't match.
- When a group is connected to a team with a role through an Organization Group mapping, sync manages roles on that team and admins can no longer change them in the dashboard.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/scim (retrieved 2026-12-07)

## Related

- [SSO](./sso.md)
- [Organization groups](../enterprise/organization-groups.md)
- [Organizations](../enterprise/organizations.md)
- [Billing groups](./billing-groups.md)
