<!-- source: https://platform.claude.com/docs/en/api/skills/versions/delete / last verified: 2026-12-10 -->

# Delete Skill Version

Deletes a specific version of a Skill. GA endpoint (no beta header).

## Signature / Usage

```http
DELETE /v1/skills/{skill_id}/versions/{version}
```

Adapted (not in the official docs): the official example sends `-H "Authorization: Bearer $ANTHROPIC_API_KEY"`; this page keeps `X-Api-Key`.

```bash
curl https://api.anthropic.com/v1/skills/$SKILL_ID/versions/$VERSION \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `skill_id` (path) | string | Unique identifier for the skill |
| `version` (path) | string | The version ID (`skver_...`) |
| `anthropic-version` (header) | optional string | API version |
| `anthropic-workspace-id` (header) | optional string | Selects the Workspace; only needed for credentials that can act on more than one Workspace |

### Returns

| Name | Type | Description |
|------|------|-------------|
| `id` | string | Identifier of the deleted skill version |
| `type` | string | Always `"skill_version_deleted"` |

## Notes

- Behavior change from the beta: in GA, deleting a Skill's only version returns a 400 error. Upload a replacement version first, or delete the Skill. Under `skills-2025-10-02` this was allowed and left a Skill with no versions (such a Skill returns 400 on retrieve and is omitted from list responses until a version is uploaded).
- Requests carrying the `skills-2025-10-02` beta header address versions by their Unix epoch timestamp instead of the version ID.
- Adapted from the official docs: the example authenticates with `X-Api-Key: $ANTHROPIC_API_KEY` instead of the official `Authorization: Bearer $ANTHROPIC_API_KEY` header.
- Errors: any method can also return the general HTTP errors. Each code below is the value of `error.details.error_code` in the response body:
  - `claude_code_key_creator_not_member` (HTTP 400): The API key belongs to the Claude Code workspace, and the user who created it is no longer a member of the organization or of that workspace.
  - `organization_on_hold` (HTTP 400): Anthropic has disabled the organization for trust and safety reasons. An organization disabled for any other reason, such as billing, does not get this code. `appeal_url`, when present, is where the organization can appeal.
- Source: https://platform.claude.com/docs/en/api/skills/versions/delete (fetched 2026-11-14; Errors section added 2026-12-10)
- This is the Claude API Skills API (management of SKILL.md packages), distinct from this repository's own skills concept and from Claude Code Skills.

## Related

- [Get Skill Version](./skills-versions-retrieve.md)
- [Delete Skill](./skills-delete.md)
