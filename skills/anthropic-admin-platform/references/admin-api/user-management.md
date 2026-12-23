<!-- source: https://platform.claude.com/docs/en/manage-claude/user-management / last verified: 2026-12-23 -->

# User management

Manage the people in your Claude Enterprise organization with the Admin API: list members and change roles, send and withdraw invites, manage groups, and read custom roles.

## Signature / Usage

```bash
curl "https://api.anthropic.com/v1/organizations/users?limit=20" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21"
```

```json
{
  "data": [
    {
      "type": "user",
      "id": "user_01AbCdEfGhIjKlMnOpQrSt",
      "email": "jane@example.com",
      "name": "Jane Smith",
      "role": "user",
      "added_at": "2026-06-12T09:14:03Z"
    }
  ],
  "has_more": false,
  "first_id": "user_01AbCdEfGhIjKlMnOpQrSt",
  "last_id": "user_01AbCdEfGhIjKlMnOpQrSt"
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `GET /v1/organizations/users` | endpoint | List members; filter by `email` |
| `POST /v1/organizations/users/{user_id}` | endpoint | Change a member's role to `user` or `managed` |
| `DELETE /v1/organizations/users/{user_id}` | endpoint | Remove a member |
| `POST /v1/organizations/users/{user_id}/sign_out` | endpoint | Sign a member out of Claude everywhere without removing them (beta, requires `anthropic-beta: admin-user-sign-out-2026-10-08`, scope `write:members`) |
| `POST /v1/organizations/invites` | endpoint | Create an invite (`role`: `user` or `managed`) |
| `GET /v1/organizations/invites` | endpoint | List invites |
| `DELETE /v1/organizations/invites/{invite_id}` | endpoint | Withdraw a `pending` invite |
| `GET/POST/DELETE /v1/organizations/rbac_groups` | endpoint | List/create/rename/delete groups (scopes `read:rbac_groups` / `write:rbac_groups`) |
| `GET/POST/DELETE /v1/organizations/rbac_groups/{group_id}/members` | endpoint | List/add/remove group members |
| `GET /v1/organizations/rbac_roles` | endpoint | List custom roles (read-only) |
| `GET /v1/organizations/rbac_roles/{role_id}/permissions` | endpoint | List a role's permissions |

## Notes

- The `anthropic-beta: ce-user-management-2026-07-13` header for groups and custom roles is deprecated (the official `anthropic-beta` value list says it is no longer needed, retrieved 2026-12-10); the examples send only an API credential and `anthropic-version` (the SDK and CLI use the `beta` namespace, e.g. `client.beta.organization.rbac_groups`). Only the sign-out endpoint requires a beta header
- Sign out everywhere: the request has no body and ends the person's sessions, trusted devices, and OAuth tokens across their whole Claude account (other organizations and individual plans included); the member keeps their seat and role and can sign in again at once. The primary owner cannot be signed out (400 `cannot_sign_out_primary_owner`); other 400s: `organization_not_enrolled_in_beta`, missing beta header. Retrying is safe (200). It has no separate rate limit and works under any SSO mode. To keep someone out, remove them or disable them in the identity provider
- Scopes: member/invite `GET` need `read:members`, `POST`/`DELETE` need `write:members`; assigning `managed` additionally needs `write:rbac_groups`; a `read:org_audit` key can call every `GET`
- Plugins, Claude Tag (beta), project tags (beta), and Claude Academy enrollments are Enterprise-only (Claude Academy enrollments are not available to organizations with HIPAA readiness enabled); the IP allowlist is beta for both organization types
- Keys under Centralized Management (out of beta): admin.claude.com keys can work across all organizations of an enrolled parent organization, while a `write:members` key from claude.ai or the Console is bound to one organization (see admin-api-keys)
- Source: https://platform.claude.com/docs/en/manage-claude/user-management (retrieved 2026-12-23)
- Five organization roles on reads: `user`, `managed`, `owner`, `membership_admin`, `primary_owner`; the API can assign only `user` and `managed`
- Groups are enterprise-wide (owned by the parent organization together with all sub-organizations); `source_type: "scim"` groups are read-only through the API
- Pagination: members/invites use ID-based (`limit`, `before_id`/`after_id`, `first_id`/`last_id`, `has_more`); groups/custom-roles use an opaque cursor (`next_page`)
- Rate limit: 100 requests/minute per organization; invite creation has its own limit of 1,200/hour
- A pending invite on a finite seat-pool plan consumes a seat automatically from the lowest available tier

## Related

- [admin-api](./admin-api.md)
- [admin-api-keys](./admin-api-keys.md)
- [workspaces](./workspaces.md)
