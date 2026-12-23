<!-- source: https://platform.claude.com/docs/en/manage-claude/project-tags / last verified: 2026-12-23 -->

# Project tags (Claude Enterprise, beta)

Project tags are labels on claude.ai projects (for example `cost_code` = `CC-4410`) used to break down Claude Enterprise usage and cost by your own codes. Six endpoints under `/v1/organizations/apps`.

## Signature / Usage

Send `anthropic-beta: ce-project-tags-2026-10-09` with every request (the SDK and `ant` CLI send it). List tag keys:

```bash
curl "https://api.anthropic.com/v1/organizations/apps/project_tag_keys" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09"
```

Add a value to a tag key's list:

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/apps/project_tag_keys/tkey_011CApj74oBi3YEPAowfXi4W/values" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09" \
  -d '{"value": "CC-4410"}'
```

Set a project's tags (a key set to `null` removes that tag):

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/apps/projects/claude_proj_01KGp4eZNug9ri4kE35RSppq/tags" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09" \
  -d '{"tags": {"cost_code": "CC-4410", "team": "research"}}'
```

## Options / Props

| Endpoint | Request (under `/v1/organizations/apps`) |
|----------|---------|
| List Project Tag Keys | `GET /project_tag_keys` |
| Get Project Tag Key | `GET /project_tag_keys/{project_tag_key_id}` |
| List Project Tag Values | `GET /project_tag_keys/{project_tag_key_id}/values` |
| Add Project Tag Value | `POST /project_tag_keys/{project_tag_key_id}/values` |
| Get Project Tags | `GET /projects/{claude_project_id}/tags` |
| Update Project Tags | `POST /projects/{claude_project_id}/tags` |

| Scope | Grants |
|-------|--------|
| `read:project_tags` | `GET` requests |
| `write:project_tags` | `POST` requests (responses to set / remove still show all of a project's tags) |

| Limit | Value |
|-------|-------|
| Active tag keys per organization | 64 |
| Tags on a project (including archived tag keys) | 16 |
| Tag keys in one request, removals included | 64 |
| Active values on a tag key's list | 250,000 |

Error codes (`400` unless noted): `unknown_tag_key`, `invalid_tag_value`, `tag_value_not_on_list`, `tag_value_archived`, `tag_key_archived`, `tag_key_not_list`, `too_many_listed_tag_values`, `ip_not_in_allowed_range` (403).

## Notes

- Beta, for eligible Claude Enterprise organizations. Requires an Enterprise Admin API key created in the organization that holds the projects; scopes cannot be added to an existing key. A tag key is created by an owner in claude.ai, not through this API.
- Everyone in the organization can see tag key names and values, so keep sensitive information out of them.
- The key reaches further than a person: it reads and sets tags on private projects too, and can remove the value of a tag key that new projects require.
- Project IDs: new projects experience projects start with `chan_` (from the claude.ai URL); classic projects start with `claude_proj_` (not the URL ID; get it from a claude.ai CSV export, the Analytics API, or the Compliance API). Send `chan_` IDs where samples show `claude_proj_`. Projects protected with trusted devices, deleted or other organizations' projects, and claude.ai feature projects return `404`.
- Values are 1-256 characters, compared exactly (case and Unicode form), cannot start or end with whitespace or start with `anthropic:`, and cannot contain control or invisible characters.
- A tag counts in reports only from when you set it; changes can take 1 or 2 days to settle. Usage while a project has no value for a key stays untagged even after you set it again.
- Activity Feed: `claude_project_tag_key_values_updated`, `claude_project_tags_updated` (a `503` that did apply the change might record nothing).
- Source: https://platform.claude.com/docs/en/manage-claude/project-tags, https://platform.claude.com/docs/en/manage-claude/project-tags/rules-and-limits (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/project-tags/project-ids, https://platform.claude.com/docs/en/manage-claude/project-tags/troubleshooting (retrieved 2026-12-23)

## Related

- [usage-cost-by-project](../usage-cost/usage-cost-by-project.md)
- [enterprise-admin-api-key-scopes](./enterprise-admin-api-key-scopes.md)
