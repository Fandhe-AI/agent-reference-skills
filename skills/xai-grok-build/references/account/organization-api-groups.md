---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API: groups

Create, list, update, and delete organization groups, and list, add, and remove their members. Enterprise only; every group route requires the `members:*` scope (`admin:*` also works).

## Signature / Usage

`POST /organizations/groups` creates a manual group (returns `201 Created`):

```bash
curl -X POST https://api.cursor.com/organizations/groups \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Engineering"
  }'
```

Response:

```json
{
  "group": {
    "id": "g_PDSPmvukpYgZEDXsoNirw3CFhy",
    "publicId": "grp_01k2ja2000e0080000000000n2",
    "name": "Engineering",
    "memberCount": 0,
    "monthlySpendingLimitDollars": null,
    "createdAt": "2026-01-15T10:30:00.000Z",
    "updatedAt": "2026-01-15T10:30:00.000Z"
  }
}
```

Look up one group by name:

```bash
curl -X GET "https://api.cursor.com/organizations/groups?name=Engineering" \
  -u YOUR_ORGANIZATION_API_KEY:
```

Update a group:

```bash
curl -X PATCH https://api.cursor.com/organizations/groups/g_PDSPmvukpYgZEDXsoNirw3CFhy \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Platform Engineering",
    "monthlySpendingLimitDollars": 500
  }'
```

Add members:

```bash
curl -X POST https://api.cursor.com/organizations/groups/g_PDSPmvukpYgZEDXsoNirw3CFhy/members/bulk-add \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userIds": ["user_abc123", "user_def456"]
  }'
```

Remove members:

```bash
curl -X POST https://api.cursor.com/organizations/groups/g_PDSPmvukpYgZEDXsoNirw3CFhy/members/bulk-remove \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userIds": ["user_def456"]
  }'
```

## Options / Props

### Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/organizations/groups` | List groups; `name` looks up one by exact name |
| GET | `/organizations/groups/:groupId` | One group (response `group`) |
| POST | `/organizations/groups` | Create a manual group; `201 Created` |
| PATCH | `/organizations/groups/:groupId` | Partial update of name or monthly spending limit |
| DELETE | `/organizations/groups/:groupId` | Delete an empty group; `204 No Content` |
| GET | `/organizations/groups/:groupId/members` | List members (`userId`, `name`, `email`, `joinedAt`) |
| POST | `/organizations/groups/:groupId/members/bulk-add` | Add up to 100 `userIds`; returns `addedCount` |
| POST | `/organizations/groups/:groupId/members/bulk-remove` | Remove up to 100 `userIds`; returns `removedCount` |

### Parameters and fields

| Name | Type | Description |
| --- | --- | --- |
| `groupId` (path) | string, required | Organization group ID with the `g_` prefix. |
| `page` (query) | number | Page number; defaults to `1`. Positive integer. |
| `pageSize` (query) | number | Defaults to `50`; capped at 200 (larger values are clamped). |
| `name` (query / body) | string | List: exact group name, URL-encoded; no match returns `200` with an empty `groups` array. Create: required, unique among active groups, whitespace trimmed. Update: new name, unique. |
| `monthlySpendingLimitDollars` | number | Monthly spending limit in whole dollars per group member, between `0` and `2147483647`; `null` in responses means no limit. |
| `clearMonthlySpendingLimitDollars` | boolean | `true` removes the limit; don't combine with `monthlySpendingLimitDollars`. |
| `userIds` | string[], required | Public user IDs with the `user_` prefix; at most 100 per request. |

Group object: `id` (`g_`), `publicId` (`grp_`), `name`, `memberCount`, `monthlySpendingLimitDollars`, `createdAt`, `updatedAt`. List responses add `pagination` (`page`, `pageSize`, `totalCount`, `totalPages`, `hasNextPage`, `hasPreviousPage`).

### Errors

| Status | When |
|--------|------|
| `400` | Malformed group ID, pagination value, or request body |
| `401` | Invalid API key, or the key is missing the `members:*` (or `admin:*`) scope |
| `404` | Group does not exist in the organization |
| `429` | Rate limit exceeded. The response includes a `Retry-After: 60` header |

## Notes

- Each group has two IDs: `id` (`g_`) is the Organization API group ID used wherever a route takes `:groupId`; `publicId` (`grp_`) is the public ID that Origin access grants use. To list members of a `grp_…` grantee, find the group whose `publicId` matches in the list route, then call list members with its `g_…` `id`. No route accepts a name in place of `:groupId`.
- Team directory groups are a different resource: Team Admin API `/teams/directory-groups` with `team_group_…` ids; those routes do not accept Organization Group `id` (`g_`) values (their get and list-members routes also accept a Team directory group's own `publicId` (`grp_`); a `grp_` id that is not a directory group on the team returns `404`).
- SCIM-synced groups: manage membership in your identity provider; member add and remove requests return `400`. A group with an active SCIM mapping can't be deleted through the API: remove the mapping in the dashboard, remove every member, then delete. Delete also fails with `400` while the group still has members. To create a SCIM-synced group, sync it from your identity provider in the dashboard.
- Update requests must include at least one field; a request with no fields, an invalid value, another active group's name, or both setting and clearing the spending limit returns `400`.
- Add: users outside the organization and users already in the group are ignored and don't count toward `addedCount`; remove: users not in the group don't count toward `removedCount`.
- Rate limit: 20 requests per minute per organization.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-07)

## Related

- [Organization API overview](./organization-api-overview.md)
- [Organization API: members and sessions](./organization-api-members.md)
- [Organization groups](../enterprise/organization-groups.md)
