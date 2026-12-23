<!-- source: https://platform.claude.com/docs/en/api/beta/organization/rbac_roles, https://platform.claude.com/docs/en/api/beta/organization/rbac_roles/list, https://platform.claude.com/docs/en/api/beta/organization/rbac_roles/retrieve, https://platform.claude.com/docs/en/api/beta/organization/rbac_roles/permissions/list / last verified: 2026-12-23 -->

# RBAC Roles Admin API

Read-only listing of RBAC Roles and the permissions each grants. Beta, Claude Enterprise only. Roles are attached to `rbac-groups.md` via the admin settings (not this API).

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/rbac_roles` | List RBAC Roles |
| GET | `/v1/organizations/rbac_roles/{rbac_role_id}` | Get RBAC Role |
| GET | `/v1/organizations/rbac_roles/{rbac_role_id}/permissions` | List RBAC Role Permissions |

```bash
curl https://api.anthropic.com/v1/organizations/rbac_roles \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## Options / Props

### Header

| Name | Type | Description |
|------|------|-------------|
| anthropic-beta | optional | `ce-user-management-2026-07-13` is deprecated and no longer needed; omit it |

### Query Parameters (List / List Permissions)

| Name | Type | Description |
|------|------|-------------|
| limit | optional number | Default `20`, range `1`-`1000` |
| page | optional string | `next_page` token |

### RbacRole object

| Name | Type | Description |
|------|------|-------------|
| id | string | ID of the RBAC Role |
| created_at / updated_at | string | RFC 3339 timestamps |
| display_name | string | Role name. For an Anthropic-created role it can differ from the label claude.ai shows and may change; store `id` for a lasting reference |
| name | string | Deprecated (same value as `display_name`); not returned with `anthropic-version: 2026-10-21` |
| type | `"rbac_role"` | Object type |

### RbacRolePermission object

| Name | Type | Description |
|------|------|-------------|
| action | string | Permission action; vocabulary depends on `resource.type` — feature entitlement / `permission_*` / blanket `capability_access_all` / `capability_access_all_ga` for `organization`; `use`/`always_allow` for `connector_tool`; `grant` for `connector_scope`; tool-access/scope/`interactive`/`managed` for `connector`/`all_connectors` |
| resource | discriminated union by `type` | `Organization { organization_id, type: "organization" }`, `ConnectorTool { connector_id, tool_name, type: "connector_tool" }`, `ConnectorScope { connector_id, scope, type: "connector_scope" }`, `Connector { connector_id, type: "connector" }`, `AllConnectors { type: "all_connectors" }` |
| type | `"rbac_role_permission"` | Object type |

## Notes

- Beta header: the `ce-user-management-2026-07-13` value is marked deprecated ("no longer needed. Remove it from your requests") in the official `anthropic-beta` value list and the current examples send none, so it is not required (retrieved 2026-12-10); only the sign-out endpoint needs a beta header. Available only to Claude Enterprise organizations.
- With `anthropic-version: 2026-10-21`, roles no longer return `name`; read `display_name`.
- A blanket `capability_access_all` / `capability_access_all_ga` action row grants every covered product-feature entitlement; consumers must expand it rather than treat it as a single entitlement, or under-report effective access. Neither blanket mode grants model-access entitlements.
- `tool_name` and `scope` values containing characters outside `[a-zA-Z0-9_-]` are server-encoded into a stable `{prefix}_{32-hex}` form; the original value is not recoverable from it.
- Errors (`error.details.error_code`): `organization_type_not_supported` (400; each endpoint's description says which organization types it supports), `parent_organization_required` (400; the endpoint serves only organizations that belong to a parent organization), `rbac_role_not_found` (404).
- Version `2026-10-21` removes `name` from role objects.
- Source: https://platform.claude.com/docs/en/api/beta/organization/rbac_roles (and sibling pages) (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/api/versioning (retrieved 2026-12-23)

## Related

- [rbac-groups.md](./rbac-groups.md)
