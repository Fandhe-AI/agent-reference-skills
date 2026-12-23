<!-- source: https://platform.claude.com/docs/en/manage-claude/rate-limits-api / last verified: 2026-12-23 -->

# Rate Limits API

Programmatically query your organization's API rate limits, and set or clear a workspace's rate limit overrides, with the Rate Limits API.

## Signature / Usage

```bash
# Returns one page, which holds every entry when `limit` is omitted.
curl "https://api.anthropic.com/v1/organizations/rate_limits" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `/v1/organizations/rate_limits` | endpoint | Organization-level limits; supports `model=` lookup and `group_type=` filter |
| `/v1/organizations/workspaces/{workspace_id}/rate_limits` | endpoint | Workspace overrides only (`include_inherited=true` also lists inherited values, each value carrying `source` `workspace` or `organization`); missing entries are inherited from the organization |
| `POST /v1/organizations/workspaces/{workspace_id}/rate_limits/{rate_limit_id}` | endpoint | Set (integer `value`) or clear (`null`) workspace overrides for one group; `rate_limit_id` is the top-level `id` of the matching organization entry (or the `rate_limit_id` of the workspace list entry), not the `rlg_` `group.id` |
| `group_type` | param | `model_group`, `batch`, `token_count`, `files`, `skills`, `web_search` (query parameter; not deprecated) |
| `group` | field | Present on every entry: `type` (one of the `group_type` values) and `id` (opaque `rlg_` ID, identical in every organization and on workspace overrides); `model_group` entries also carry `display_name` (display only, may change) |
| `group_type` | field | Deprecated (equal to `group.type`); not returned with `anthropic-version: 2026-10-21` |
| `models` | field | For `model_group` entries, every model ID/alias counting against that group; `null` for other group types |
| `limits[]` | field | List of `{type, value}` pairs, e.g. `requests_per_minute`, `input_tokens_per_minute`, `output_tokens_per_minute` |
| `org_limit` | field | On workspace responses, the organization-level value for the same limiter (or `null`) |

## Notes

- Source: https://platform.claude.com/docs/en/manage-claude/rate-limits-api (retrieved 2026-12-23)
- Organization rate limits cannot be updated through this API (see https://platform.claude.com/docs/en/api/rate-limits#requesting-higher-limits). Workspace overrides can be set or cleared with the POST endpoint or in the Claude Console Rate limits page
- Setting workspace limits: the lower of the workspace override and the organization limit applies; changes take effect within about an hour; settable types are `requests_per_minute`, `input_tokens_per_minute`, `output_tokens_per_minute`, `input_tokens_per_minute_cache_aware`, `tokens_per_minute`, `tokens_per_day`, `tool_uses_per_second`, `fast_itpmca`, `fast_otpm` (by `group.type`: `model_group` all except `tool_uses_per_second`, `web_search` only `tool_uses_per_second`, `batch` only `requests_per_minute`). Not available on Claude Platform on AWS. Other limiter types that list endpoints return (such as `enqueued_batch_requests`) cannot be set (400). The whole request is validated first, then entries are applied one at a time (earlier ones stay applied if a later one fails)
- The Default Workspace cannot have overrides and has no entry on the workspace endpoint; read its limits via the organization endpoint
- `model` query parameter is supported on the organization endpoint only, not the workspace endpoint
- Responses are currently always a single page (`next_page: null`); loop on it for forward compatibility
- The entry's own `id` differs per organization and `models` changes when Anthropic moves a model between groups; neither is a stable group key, use `group.id`
- Authenticate with an Admin API key or an OAuth token with the `org:admin` scope (a personal or service account key scoped to the organization also works; workspace-scoped keys do not). On Claude Models on Google Cloud (Anthropic managed) the read endpoints are available with that platform's base URL and credentials
- Covers Messages API and supporting resources only; does not include Claude Managed Agents limits

## Related

- [usage-cost-api](./usage-cost-api.md)
- [workspaces](../admin-api/workspaces.md)
- [admin-api](../admin-api/admin-api.md)
