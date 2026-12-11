<!-- source: https://platform.claude.com/docs/en/api/skills/list / last verified: 2026-12-10 -->

# List Skills

Lists Skills, optionally filtered by source, with pagination. GA endpoint (no beta header).

## Signature / Usage

```http
GET /v1/skills
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `limit` (query) | optional number | Results per page. Range 1 to 1000, default 20 |
| `page` (query) | optional string | Pagination token from a previous response's `next_page` |
| `source` (query) | optional string | `"custom"` returns only user-created skills; `"anthropic"` returns only Anthropic-created skills |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

| Name | Type | Description |
|------|------|-------------|
| `data` | array of Skill | Each Skill has `type` (`"skill"`), `id`, `created_at`, `display_name`, `latest_version_id`, `source` (object with `type`: `custom` / `anthropic` / `anthropic_example` / `plugin`), `updated_at` |
| `next_page` | string or null | Token for the next page; `null` when there are no more results. Pass it as `page` |

## Notes

- There is no `has_more` field in the GA shape. With the beta header `skills-2025-10-02` the response is `{ data, has_more, next_page }` and Skills use the beta fields (`display_title`, `latest_version`, string `source`). Page cursors are not interchangeable between the two shapes.
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
- Source: https://platform.claude.com/docs/en/api/skills/list (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [Create Skill](./skills-create.md)
- [Get Skill](./skills-retrieve.md)
