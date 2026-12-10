<!-- source: https://platform.claude.com/docs/en/api/skills/retrieve / last verified: 2026-12-10 -->

# Get Skill

Fetches a single Skill by ID. GA endpoint (no beta header).

## Signature / Usage

```http
GET /v1/skills/{skill_id}
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills/$SKILL_ID \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `skill_id` (path) | string | Unique identifier for the skill; format and length may change over time |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

| Name | Type | Description |
|------|------|-------------|
| `type` | string | Always `"skill"` |
| `id` | string | Unique identifier for the skill |
| `created_at` | string | ISO 8601 timestamp of creation |
| `display_name` | string | Human-readable label, maximum 255 characters, not unique |
| `latest_version_id` | string | ID of the newest Skill Version (what `latest` resolves to) |
| `source` | object | `{ "type": "custom" \| "anthropic" \| "anthropic_example" \| "plugin" }` |
| `updated_at` | string | ISO 8601 timestamp of last update |

## Notes

- A Skill whose versions were all deleted under the beta has no current version to return: this call returns a 400 error and the Skill is omitted from list responses until a version is uploaded. It can still be deleted.
- With the beta header `skills-2025-10-02` the response keeps the beta shape (`display_title`, `latest_version`, string `source`).
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
- Source: https://platform.claude.com/docs/en/api/skills/retrieve (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [List Skills](./skills-list.md)
- [Delete Skill](./skills-delete.md)
