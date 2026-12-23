<!-- source: https://platform.claude.com/docs/en/api/organization/rate_limits, https://platform.claude.com/docs/en/api/organization/rate_limits/list / last verified: 2026-12-23 -->

# Rate Limits Admin API

List Messages API rate limits for an organization. For per-workspace overrides (including setting and clearing them with `POST /v1/organizations/workspaces/{workspace_id}/rate_limits/{rate_limit_id}`), see `workspaces.md`.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/rate_limits` | List Organization Rate Limits |

```bash
curl https://api.anthropic.com/v1/organizations/rate_limits \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## Options / Props

### Query Parameters

| Name | Type | Description |
|------|------|-------------|
| group_type | optional `"batch"` \| `"files"` \| `"model_group"` \| `"skills"` \| `"token_count"` \| `"web_search"` | Filter by group type |
| model | optional string | Filter to entry containing this model (name or alias). 404 if not found |
| page | optional string | `next_page` cursor from previous response |

### Returns

| Name | Type | Description |
|------|------|-------------|
| data | array of `{ type: "rate_limit", id, group, limits, models }` | One entry per rate-limit group |
| data[].id | string | Entry ID; stable within the organization, differs between organizations (the group's own ID is `group.id`) |
| data[].group | discriminated union by `type` | `ModelGroup { type: "model_group", id, display_name }`, `BatchGroup { type: "batch", id }`, `TokenCountGroup { type: "token_count", id }`, `FilesGroup { type: "files", id }`, `SkillsGroup { type: "skills", id }`, `WebSearchGroup { type: "web_search", id }`. `group.id` is an opaque ID (e.g. `rlg_...`) identical across organizations |
| data[].limits | array of `{ type, value }` | Limiter type (e.g. `requests_per_minute`, `input_tokens_per_minute`) and configured value |
| data[].models | array of string or null | Model names/aliases this entry applies to; null when `group.type` is not `model_group` |
| data[].group_type | `"batch"` \| `"files"` \| `"model_group"` \| `"skills"` \| `"token_count"` \| `"web_search"` | Deprecated (always equal to `group.type`) and not returned with `anthropic-version: 2026-10-21` |
| next_page | string or null | Token for next page |

## Notes

- Requires an Admin API key (`sk-ant-admin...`).
- With `anthropic-version: 2026-10-21`, entries no longer return `group_type`; use `group.type`. The `group_type` query parameter is not affected.
- When `limit` is omitted, every matching entry is returned in a single page (`next_page` null).
- Each entry represents the org-wide limit for a group; workspace-level overrides are listed separately via `GET /v1/organizations/workspaces/{workspace_id}/rate_limits` (see `workspaces.md`).

- The organization limits themselves cannot be changed through this API; to request higher limits see https://platform.claude.com/docs/en/api/rate-limits#requesting-higher-limits (retrieved 2026-12-10).
- The version-history entry for `2026-10-21` also covers the workspace rate-limit list and update responses.
- Source: https://platform.claude.com/docs/en/manage-claude/rate-limits-api (retrieved 2026-12-10)
- Source: https://platform.claude.com/docs/en/api/versioning (retrieved 2026-12-23)

## Related

- [workspaces.md](./workspaces.md)
- [spend-limits.md](./spend-limits.md)
