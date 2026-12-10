<!-- source: https://platform.claude.com/docs/en/api/skills/versions/create / last verified: 2026-12-10 -->

# Create Skill Version

Creates a new version of an existing Skill from an uploaded package. GA endpoint (no beta header).

## Signature / Usage

```http
POST /v1/skills/{skill_id}/versions
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills/$SKILL_ID/versions \
    -H 'Content-Type: multipart/form-data' \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY" \
    -F 'files[]=@/path/to/file'
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `skill_id` (path) | string | Unique identifier for the skill |
| `files` (form-data) | array of string | Files to upload. All files must be in the same top-level directory and must include a SKILL.md file at the root of that directory |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

SkillVersion object (no `directory` field):

| Name | Type | Description |
|------|------|-------------|
| `type` | string | Always `"skill_version"` |
| `id` | string | Unique identifier for this version; addresses the version in paths and pins it in references |
| `created_at` | string | ISO 8601 timestamp of creation |
| `description` | string | Description extracted from the SKILL.md file |
| `name` | string | The Skill's immutable kebab-case slug, set at creation from the first upload's SKILL.md frontmatter `name` (or its enclosing directory). Every later upload must resolve to the same value |
| `skill_id` | string | Identifier of the parent skill |

## Notes

- A new version is a complete snapshot, not a delta: upload the Skill's full file set each time. Files you omit are not carried over, and the `name` in the new version's `SKILL.md` must match the Skill's existing name.
- Under the beta header `skills-2025-10-02` the version object also has `directory` and `version` (a Unix epoch string such as `"1759178010641129"`), and files must sit inside a top-level directory matching the Skill `name`. In GA the version identifier is the `id` (`skver_...`).
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `cmek_key_disabled` (HTTP 400): The workspace's customer-managed encryption key is disabled or revoked. Re-enable the key, then retry.
  - `cmek_key_network_blocked` (HTTP 400): The key management service's network access controls blocked the request to the workspace's customer-managed encryption key. The key itself may be healthy.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
  - `cmek_context_unavailable` (HTTP 503): The workspace's encryption settings could not be read, so the request was refused. Retry in a few minutes.
- Source: https://platform.claude.com/docs/en/api/skills/versions/create (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [List Skill Versions](./skills-versions-list.md)
- [Get Skill Version](./skills-versions-retrieve.md)
- [Download Skill Version Content](./skills-versions-download.md)
