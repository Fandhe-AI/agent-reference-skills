<!-- source: https://platform.claude.com/docs/en/api/organization/api_keys, https://platform.claude.com/docs/en/api/organization/api_keys/list, https://platform.claude.com/docs/en/api/organization/api_keys/retrieve, https://platform.claude.com/docs/en/api/organization/api_keys/update / last verified: 2026-12-23 -->

# API Keys Admin API

Manage regular API keys within an organization (list, view, update status). Never returns a key's secret value.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/api_keys` | List API Keys |
| GET | `/v1/organizations/api_keys/{api_key_id}` | Retrieve API Key |
| POST | `/v1/organizations/api_keys/{api_key_id}` | Update API Key |

```bash
curl https://api.anthropic.com/v1/organizations/api_keys \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## Options / Props

### Query Parameters (List API Keys)

| Name | Type | Description |
|------|------|-------------|
| after_id / before_id | optional string | Pagination cursors |
| created_by_user_id | optional string | Filter by creator User ID |
| key_types[] | optional array of `"legacy_admin"` \| `"legacy_workspace"` \| `"service_account"` \| `"user"` | Filter by key type; Admin API keys are listed only if you ask for them |
| principal_ids[] | optional array of string | Filter by the user or service account the key acts as; an empty value matches keys that act as neither |
| limit | optional number | Default `20`, range `1`-`1000` |
| status | optional `"active"` \| `"archived"` \| `"expired"` \| `"inactive"` | Filter by status |
| workspace_id | optional string | Filter by Workspace ID |

### Body Parameters (Update API Key)

| Name | Type | Description |
|------|------|-------------|
| name | optional string | Name of the API key |
| status | optional `"active"` \| `"archived"` \| `"inactive"` | Status of the API key |

### APIKey object

| Name | Type | Description |
|------|------|-------------|
| id | string | ID of the API key |
| created_at | string | RFC 3339 datetime created |
| created_by | object `{ id, type }` | Actor that created the key |
| expires_at | string | RFC 3339 expiry datetime, or null if never |
| name | string | Name of the API key |
| partial_key_hint | string | Partially redacted key hint |
| key_type | `"legacy_admin"` \| `"legacy_workspace"` \| `"service_account"` \| `"user"` | `user` / `service_account` keys act as the `principal`; `legacy_workspace` has a Workspace and no `principal`; `legacy_admin` is an Admin API key with neither |
| principal | object or null | Principal the key acts as: `{ type: "user_actor", user_id }` or `{ type: "service_account_actor", service_account_id }`; null if unbound |
| status | `"active"` \| `"archived"` \| `"expired"` \| `"inactive"` | Status of the API key |
| type | `"api_key"` | Object type |
| scope | object | `APIKeyOrganizationScope` (`type: "organization"`, no workspace) or `APIKeyWorkspaceScope` (`workspace_id` of the key's workspace, default workspace included) |
| workspace_id | string | Deprecated (null for the default workspace); not returned with `anthropic-version: 2026-10-21`, use `scope.workspace_id` |

## Notes

- Requires an Admin API key (`sk-ant-admin...`); intended for programmatic key management, never returns the secret value. To view/create your own keys use the Console (`platform.claude.com/settings/keys`).
- Errors (`error.details.error_code`): `org_api_key_limit_exceeded` (400) and `workspace_api_key_limit_exceeded` (400) when the organization or workspace has reached its limit of active API keys; `api_key_requester_unconfirmed` (403; the API could not confirm the request came from your organization and refused an API-key change, so it is safe to resend the same request; if it persists, contact Anthropic support with the `request_id`); `sandbox_egress_restricted` (403; the request came from a Claude sandbox with restricted network access, send it from outside or from a sandbox with unrestricted network access).
- Version `2026-10-21`: API keys no longer return `workspace_id`; use `scope.workspace_id`. The `workspace_id` list filter remains.
- Source: https://platform.claude.com/docs/en/api/organization/api_keys/update (and sibling pages) (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/api/versioning (retrieved 2026-12-23)

## Related

- [external-keys.md](./external-keys.md)
- [workspaces.md](./workspaces.md)
