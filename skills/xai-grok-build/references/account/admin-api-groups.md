---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Team Admin API: directory groups and billing groups

Two distinct group APIs on the Team Admin API. Team directory groups (`/teams/directory-groups`, `team_group_...` ids) set spend and policy within one team. Billing groups (`/teams/groups`, `group_...` ids) attribute spend for reporting. The two APIs don't accept each other's ids, and neither accepts Organization Group `g_` ids.

## Signature / Usage

Create a Team directory group (`201 Created`):

```bash
curl -X POST https://api.cursor.com/teams/directory-groups \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Engineering"
  }'
```

Update (partial):

```bash
curl -X PATCH https://api.cursor.com/teams/directory-groups/team_group_01k2ja2000e0080000000000n2 \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Platform Engineering",
    "monthlySpendingLimitDollars": 500
  }'
```

Add members:

```bash
curl -X POST https://api.cursor.com/teams/directory-groups/team_group_01k2ja2000e0080000000000n2/members/bulk-add \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userIds": ["user_abc123", "user_def456"]
  }'
```

Billing groups:

```bash
curl -X GET "https://api.cursor.com/teams/groups?billingCycle=2025-01-15" \
  -u YOUR_API_KEY:
```

```bash
curl -X POST https://api.cursor.com/teams/groups/group_PDSPmvukpYgZEDXsoNirw3CFhy/members \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userIds": ["user_abc123", "user_def456"]
  }'
```

## Options / Props

### Team directory group routes

| Method | Path | Description |
| --- | --- | --- |
| GET | `/teams/directory-groups` | List (`page`, `pageSize` default 50, capped at 200); a fine-grained key gets hidden groups only with Manage directory groups |
| GET | `/teams/directory-groups/:groupId` | Get one (accepts `team_group_...` id or `grp_...` publicId) |
| POST | `/teams/directory-groups` | Create a manual group (`name` unique among active groups; `visibility`: `team_admin` default = hidden, only team admins see it, or `team`) |
| PATCH | `/teams/directory-groups/:groupId` | Update `name`, `monthlySpendingLimitDollars` (0 to 2147483647), or `clearMonthlySpendingLimitDollars: true` (not together), or `visibility` |
| DELETE | `/teams/directory-groups/:groupId` | Delete an empty group (`204`); `400` if members remain or an active SCIM mapping exists |
| GET | `/teams/directory-groups/:groupId/members` | List members (`userId`, `name`, `email`, `joinedAt`; `page`, `pageSize`) |
| POST | `/teams/directory-groups/:groupId/members/bulk-add` | Add up to 100 `userIds`; returns `addedCount` |
| POST | `/teams/directory-groups/:groupId/members/bulk-remove` | Remove up to 100 `userIds`; returns `removedCount` |

Group object: `id`, `publicId`, `name`, `memberCount`, `monthlySpendingLimitDollars` (null = no limit), `visibility`, `createdAt`, `updatedAt`. List responses add `pagination` (`page`, `pageSize`, `totalCount`, `totalPages`, `hasNextPage`, `hasPreviousPage`).

### Billing group routes

| Method | Path | Description |
| --- | --- | --- |
| GET | `/teams/groups` | List billing groups with spend for a cycle (`billingCycle` ISO date); returns `groups`, `unassignedGroup`, `billingCycle` |
| GET | `/teams/groups/:groupId` | One group with current and former members and daily spend |
| POST | `/teams/groups` | Create (`name`; `type` only `BILLING`) |
| PATCH | `/teams/groups/:groupId` | Update `name` or `directoryGroupId` (one field per request; `null` detaches directory sync) |
| DELETE | `/teams/groups/:groupId` | Delete (`204`); history moves to `Unassigned` |
| POST | `/teams/groups/:groupId/members` | Add `userIds` (must be team members not in another group) |
| DELETE | `/teams/groups/:groupId/members` | Remove `userIds` (moved to `Unassigned`) |

### Path and id selection

| Groups | Path | ID |
| --- | --- | --- |
| Organization Groups | `/organizations/groups` | `g_` prefix; responses also return `publicId` with `grp_` |
| Team directory groups | `/teams/directory-groups` | `team_group_...`; responses also return `publicId` with `grp_` |
| Billing Groups | `/teams/groups` | `group_...` |

### Shared errors (directory groups)

| Status | When |
| --- | --- |
| `400` | Malformed group ID, pagination value, or request body |
| `401` | Invalid key |
| `401` / `403` | Missing View directory groups or `read:*` (reads), Manage directory groups or `admin:*` (writes); treat both as a key that can't make the call |
| `404` | Group doesn't exist on this team |
| `429` | Rate limit exceeded (`Retry-After: 60`) |

## Notes

- Directory group routes: reads need View directory groups or `read:*`; writes need Manage directory groups or `admin:*`. Rate limit 20 requests per minute per team per route. Write routes take only the `team_group_...` id; `grp_...` is what Origin access grants use. Member add and remove return `400` for SCIM-synced groups (manage in your identity provider); a group with an active SCIM mapping can't be deleted via the API (remove the mapping in the dashboard, remove every member, then delete). A SCIM-synced group is created by syncing, not through the create route.
- Billing groups: Enterprise; each member is in one group; unassigned members are in the reserved `Unassigned` group; billing groups synced with SCIM can't be modified via the API; create, update, delete, and member routes are limited to 20 requests per minute per team. Deleting is destructive.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-24)

## Related

- [Admin API: members, audit logs, usage, spend, and billing items](./admin-api.md)
- [Billing groups](./billing-groups.md)
- [SCIM provisioning](./scim.md)
- [Organization API: groups](./organization-api-groups.md)
- [Organization groups](../enterprise/organization-groups.md)
