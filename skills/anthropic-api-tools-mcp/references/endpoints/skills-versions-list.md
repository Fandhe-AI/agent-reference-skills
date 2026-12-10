<!-- source: https://platform.claude.com/docs/en/api/skills/versions/list / last verified: 2026-12-10 -->

# List Skill Versions

Lists the versions of a Skill, with pagination. GA endpoint (no beta header).

## Signature / Usage

```http
GET /v1/skills/{skill_id}/versions
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills/$SKILL_ID/versions \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `skill_id` (path) | string | Unique identifier for the skill |
| `limit` (query) | optional number | Items per page. Range 1 to 1000, default 20 |
| `page` (query) | optional string | `next_page` token from the previous response |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

| Name | Type | Description |
|------|------|-------------|
| `data` | array of SkillVersion | Each has `type` (`"skill_version"`), `id`, `created_at`, `description`, `name`, `skill_id` |
| `next_page` | string or null | Token to pass as `page` in the next request; `null` when there are no more results |

## Notes

- Versions are listed newest first (default `limit` 20). Under the beta header `skills-2025-10-02` the list is oldest first, the response is `{ data, has_more, next_page }`, and versions have `directory` and an epoch `version`. Page cursors from one shape are not valid on the other.
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
- Source: https://platform.claude.com/docs/en/api/skills/versions/list (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [Create Skill Version](./skills-versions-create.md)
- [Get Skill Version](./skills-versions-retrieve.md)
