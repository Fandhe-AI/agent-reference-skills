---
source: https://docs.grok.com/build/agents-window/account/enterprise/billing-groups
---

# Billing groups

Billing groups let Enterprise admins understand and manage spend across groups of users, for reporting, internal chargebacks, and budgeting. They are managed at https://grok.com/dashboard/members/groups/billing.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/teams/admin-api#billing-groups (List groups in the Admin API billing groups section):

```bash
curl -X GET "https://api.cursor.com/teams/groups?billingCycle=2025-01-15" \
  -u YOUR_API_KEY:
```

## Options / Props

| Task | Dashboard | API |
| --- | --- | --- |
| View | Members & Groups tab: each group, its configuration, member count, and spend for the period | Admin API billing groups |
| Create | Create Group, then assign members by SCIM, API, CSV, or manual (Add Members, selecting Unassigned members) | Admin API billing groups |
| Move members | Select the group, then Move (manual groups only) | add members / remove members endpoints |
| Rename | Gear button on the main menu, or Rename on the group page | update group endpoint |
| Delete | Gear button, or Delete on the group page | delete group endpoint |

## Notes

- Each member is in one billing group at a time. Members not assigned elsewhere are placed in the reserved `Unassigned` group.
- Usage is attributed to the user's group at the time it occurs. Historical data doesn't change when users move; it is reassigned only when a group is deleted, in which case all of its usage moves to `Unassigned`. Deleting a group is destructive and can't be undone.
- Billing groups synced with SCIM can't be edited via CSV, API, or manual UI changes; all assignment is handled via SCIM, and moves in your identity provider are followed automatically.
- Billing Group routes stay at `/teams/groups` and use `group_...` ids. Organization Groups are org-level cohorts across linked teams; Team directory groups use `/teams/directory-groups` with `team_group_...` ids.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/enterprise/billing-groups (retrieved 2026-12-07)

## Related

- [Organization groups](../enterprise/organization-groups.md)
- [SCIM provisioning](./scim.md)
- [Team Admin API](./admin-api.md)
