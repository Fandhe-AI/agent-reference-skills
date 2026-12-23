<!-- source: https://platform.claude.com/docs/en/api/beta/organization/rbac_groups, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/create, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/list, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/retrieve, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/update, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/delete, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/members/add, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/members/list, https://platform.claude.com/docs/en/api/beta/organization/rbac_groups/members/remove / last verified: 2026-12-23 -->

# RBAC Groups Admin API

Manage RBAC Groups and their membership. Beta, Claude Enterprise only. See also `rbac-roles.md` for the roles/permissions attached to groups.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/organizations/rbac_groups` | Create RBAC Group |
| GET | `/v1/organizations/rbac_groups` | List RBAC Groups |
| GET | `/v1/organizations/rbac_groups/{rbac_group_id}` | Get RBAC Group |
| POST | `/v1/organizations/rbac_groups/{rbac_group_id}` | Update RBAC Group |
| DELETE | `/v1/organizations/rbac_groups/{rbac_group_id}` | Delete RBAC Group |
| POST | `/v1/organizations/rbac_groups/{rbac_group_id}/members` | Add RBAC Group Member |
| GET | `/v1/organizations/rbac_groups/{rbac_group_id}/members` | List RBAC Group Members |
| DELETE | `/v1/organizations/rbac_groups/{rbac_group_id}/members/{user_id}` | Remove RBAC Group Member |

Adapted (not in the official docs): the official create example with the current `anthropic-version`.

```bash
curl https://api.anthropic.com/v1/organizations/rbac_groups \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_OAUTH_TOKEN" \
    -d '{"name": "Engineering"}'
```

List groups:

```bash
curl https://api.anthropic.com/v1/organizations/rbac_groups \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## Options / Props

### Header

| Name | Type | Description |
|------|------|-------------|
| anthropic-beta | optional | `ce-user-management-2026-07-13` is deprecated and no longer needed; omit it |

### Body Parameters

| Name | Type | Description |
|------|------|-------------|
| name | string (Create) / optional string (Update) | Group name, not uniqueness-enforced |
| user_id | string (Add Member) | ID of the User to add |

### Query Parameters (List / List Members)

| Name | Type | Description |
|------|------|-------------|
| limit | optional number | Default `20`, range `1`-`1000` |
| page | optional string | `next_page` token |

### RbacGroup object

| Name | Type | Description |
|------|------|-------------|
| id | string | ID of the RBAC Group |
| created_at / updated_at | string | RFC 3339 timestamps |
| name | string | Group name |
| role_ids | array of string | RBAC Role IDs attached (read-only here, managed in admin settings). Null = temporarily unavailable, retry. With `anthropic-version: 2026-10-21`, `roles` is no longer returned |
| source_type | `"direct"` \| `"scim"` | Created directly vs. IdP-provisioned |
| type | `"rbac_group"` | Object type |

### RbacGroupMember object

| Name | Type | Description |
|------|------|-------------|
| created_at | string | When the User was added |
| email | string | User's email |
| rbac_group_id | string | ID of the RBAC Group |
| group_id | string | Deprecated (same value as `rbac_group_id`); not returned with `anthropic-version: 2026-10-21` |
| type | `"rbac_group_member"` | Object type |
| user_id | string | ID of the User |

### Delete responses

| Name | Type | Description |
|------|------|-------------|
| id / type | `"rbac_group_deleted"` | Delete RBAC Group |
| rbac_group_id, user_id / type | `"rbac_group_member_deleted"` | Remove RBAC Group Member (`group_id` is not returned with `2026-10-21`) |

## Notes

- Beta header: the `ce-user-management-2026-07-13` value is marked deprecated ("no longer needed. Remove it from your requests") in the official `anthropic-beta` value list and the current examples send none, so it is not required (retrieved 2026-12-10); only the sign-out endpoint needs a beta header. Available only to Claude Enterprise organizations.
- Groups with `source_type: "scim"` (IdP-provisioned) cannot be renamed, deleted, or have membership modified via this API.
- Errors (`error.details.error_code`): `rbac_group_grants_owner_access` (400; a role on an RBAC Group in the request grants owner access, so this API does not add or remove members, send invites for it, or delete the group; use the organization's admin settings in Claude) and `rbac_group_owner_access_unconfirmed` (400; the owner-access check could not finish and nothing changed; retrying will not help); `sandbox_egress_restricted` (403; the request came from a Claude sandbox with restricted network access, send it from outside or from a sandbox with unrestricted network access).
- Version `2026-10-21`: groups return `role_ids` (not `roles`) and members return `rbac_group_id` (not `group_id`).
- Source: https://platform.claude.com/docs/en/api/beta/organization/rbac_groups (and sibling pages) (retrieved 2026-12-10)
- Source: https://platform.claude.com/docs/en/api/versioning (retrieved 2026-12-23)

## Related

- [rbac-roles.md](./rbac-roles.md)
- [users.md](./users.md)
- [invites.md](./invites.md)
