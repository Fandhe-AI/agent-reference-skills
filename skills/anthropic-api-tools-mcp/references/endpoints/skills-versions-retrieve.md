<!-- source: https://platform.claude.com/docs/en/api/skills/versions/retrieve / last verified: 2026-12-10 -->

# Get Skill Version

Fetches a single Skill version by skill ID and version identifier. GA endpoint (no beta header).

## Signature / Usage

```http
GET /v1/skills/{skill_id}/versions/{version}
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills/$SKILL_ID/versions/$VERSION \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `skill_id` (path) | string | Unique identifier for the skill |
| `version` (path) | string | A version ID (`skver_...`), or the literal `latest` for the Skill's most recent version |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

SkillVersion object: `type` (`"skill_version"`), `id` (addresses the version in paths and pins it in references), `created_at`, `description` (extracted from SKILL.md), `name` (the Skill's immutable kebab-case slug), `skill_id`. There is no `directory` field.

## Notes

- `GET /v1/skills/{skill_id}/versions/latest` resolves the newest version in one call.
- IDs captured under the beta with the `skill_version_` prefix are accepted as input. Requests carrying the `skills-2025-10-02` beta header address versions by their Unix epoch timestamp instead (e.g. `"1759178010641129"`).
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
- Source: https://platform.claude.com/docs/en/api/skills/versions/retrieve (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [List Skill Versions](./skills-versions-list.md)
- [Download Skill Version Content](./skills-versions-download.md)
- [Delete Skill Version](./skills-versions-delete.md)
