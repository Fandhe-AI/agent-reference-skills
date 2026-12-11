<!-- source: https://platform.claude.com/docs/en/api/organization/api_keys, https://platform.claude.com/docs/en/api/organization/api_keys/list, https://platform.claude.com/docs/en/api/organization/api_keys/retrieve, https://platform.claude.com/docs/en/api/organization/api_keys/update / last verified: 2026-12-10 -->

# API Keys Admin API

Manage regular API keys within an organization (list, view, update status). Never returns a key's secret value.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/api_keys` | List API Keys |
| GET | `/v1/organizations/api_keys/{api_key_id}` | Retrieve API Key |
| POST | `/v1/organizations/api_keys/{api_key_id}` | Update API Key |

```http
curl https://api.anthropic.com/v1/organizations/api_keys \
    -H 'anthropic-version: 2023-06-01' \
    -H "Authorization: Bearer $ANTHROPIC_OAUTH_TOKEN"
```

## Options / Props

### Query Parameters (List API Keys)

| Name | Type | Description |
|------|------|-------------|
| after_id / before_id | optional string | Pagination cursors |
| created_by_user_id | optional string | Filter by creator User ID |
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
| principal | object `{ id, type: "service_account" \| "user" }` | Principal the key acts as, or null if unbound |
| status | `"active"` \| `"archived"` \| `"expired"` \| `"inactive"` | Status of the API key |
| type | `"api_key"` | Object type |
| workspace_id | string | Associated Workspace ID, or null for default Workspace |

## Notes

- Requires an Admin API key (`sk-ant-admin...`); intended for programmatic key management, never returns the secret value. To view/create your own keys use the Console (`platform.claude.com/settings/keys`).
- Errors (`error.details.error_code`): `org_api_key_limit_exceeded` (400) and `workspace_api_key_limit_exceeded` (400) when the organization or workspace has reached its limit of active API keys; `api_key_requester_unconfirmed` (403; the API could not confirm the request came from your organization and refused an API-key change, so it is safe to resend the same request; if it persists, contact Anthropic support with the `request_id`); `sandbox_egress_restricted` (403; the request came from a Claude sandbox with restricted network access, send it from outside or from a sandbox with unrestricted network access).
- Source: https://platform.claude.com/docs/en/api/organization/api_keys/update (and sibling pages) (retrieved 2026-12-10)

## Related

- [external-keys.md](./external-keys.md)
- [workspaces.md](./workspaces.md)
