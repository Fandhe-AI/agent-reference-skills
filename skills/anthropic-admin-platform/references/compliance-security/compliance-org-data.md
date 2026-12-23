<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-org-data / last verified: 2026-12-23 -->

# List organizations, users, roles, groups, and settings

Enumerate linked organizations, users, roles, RBAC/SCIM groups, and each organization's effective settings through the Compliance API. Required scope: `read:compliance_org_data` (user and group-member endpoints require `read:compliance_user_data` instead); Compliance Access Key only.

## Signature / Usage

```bash
# List organizations under the parent
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21"

# Get effective settings for one organization
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/$org_uuid/settings" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| Endpoint | Scope | Notes |
| --- | --- | --- |
| List organizations | `read:compliance_org_data` | Sorted by `created_at` ascending |
| List organization users | `read:compliance_user_data` | Sorted by org join date ascending |
| List roles / Get role | `read:compliance_org_data` | RBAC role records |
| List groups / Get group | `read:compliance_org_data` | `source_type`: `direct` (manual) or `scim` (synced) |
| List group members | `read:compliance_user_data` | Members of one group |
| Get effective organization settings | `read:compliance_org_data` | Enforced state after regulatory/feature rules applied |
| List user preferences (beta) | `read:compliance_user_data` | `conversation_preferences` ("Instructions for Claude") and `cowork_global_instructions`; `include_unset=true`, `user_ids[]` (max 10), `limit` (default 20, max 100) |

## Notes

- `uuid` (organization) is the canonical identifier; it differs in prefix form from `organization_id` seen on Activity Feed/chat/project records (`org_`-prefixed there, bare UUID in the settings response).
- Directory endpoints paginate with `page`/`next_page` token, not `after_id`/`before_id`.
- The `read:compliance_org_settings` scope was retired June 30, 2026; use `read:compliance_org_data` for the effective-settings endpoint instead.
- Settings response omits rows the organization's admins cannot control (Anthropic policy or unavailable); a missing row means "not controllable", not "off". `api_keys` array lists every Compliance Access Key for the parent, including deactivated ones.
- A removed user disappears from the users list immediately, but historical activity remains queryable via the Activity Feed for the full retention window.
- Plugins and plugin marketplaces belong to the Admin API (Plugins API, see `plugins-api.md`), not the Compliance API, but a Compliance Access Key with `read:compliance_org_data` can call its read endpoints directly: list/retrieve plugins, list/retrieve versions and download a version's files, list installation settings and shares, list/retrieve plugin marketplaces. No beta header is required; send `anthropic-version` on every request (see `plugins-api.md`). Each call reads one organization (pass the `organization_id` query parameter, a linked organization's UUID or `org_`-prefixed ID, to read a different one under the same parent). These calls count against the Admin API's rate limits, not the Compliance API's. Creating or changing plugins or marketplace settings needs an Admin API key with `write:plugins`. Of the read calls, only downloading the files of a plugin in a member's personal marketplace records an Activity Feed event (`claude_plugin_archive_accessed`).

### Read connectors and connector requests

A Compliance Access Key with `read:compliance_org_data` can call the Admin API's Connectors API read endpoints (beta for Claude Enterprise; not available with HIPAA readiness enabled). Send `anthropic-beta: ce-connectors-2026-09-16` on every request (otherwise 404); `organization_id` works as for plugins. Entries naming a member carry user ID, name, and email address.

| Endpoint (under `/v1/organizations`) | Returns |
| --- | --- |
| `GET /connectors`, `GET /connectors/{connector_id}` | Organization connectors (including Anthropic-added): on/off, restricted tools, who added it |
| `GET /connectors/{connector_id}/rbac_roles` | What each custom role allows on one connector |
| `GET /connector_requests`, `GET /connector_requests/{directory_connector_id}` | One entry per requested connector with status (`pending`, `approved`, `denied`) and decider |
| `GET /connector_requests/{directory_connector_id}/requesters` | One entry per member request |
| `GET /connector_request_blocks`, `GET /connector_request_blocks/{directory_connector_id}` | Connectors blocked from requests |

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/organizations/connectors" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-connectors-2026-09-16"
```

Adapted (not in the official docs): the preceding command is assembled from the official table and header; the official page shows no example.

Writes (approve or deny requests, set or remove blocks) need an Enterprise Admin API key with the connector-requests write scope and are recorded in the Activity Feed as `api_actor`: `admin_request_created` (member asks; `request_type` `enable_connector`), `admin_connector_request_resolved` (`decision` `approved` or `dismissed`, `resolved_count`; setting a block records `dismissed`, removing one alone records `approved` with count 0; `mcp_server_id` is the directory connector, not a connector `id`), and `mcp_server_created`. Reads record no activity.

- Compliance Access Keys created at admin.claude.com (Centralized Management) are also accepted. Source: https://platform.claude.com/docs/en/manage-claude/compliance-org-data (retrieved 2026-12-10)
- Plugins API read calls need no beta header, and a request without one must send a valid `anthropic-version`. Source: https://platform.claude.com/docs/en/manage-claude/plugins-api (retrieved 2026-12-23)

## Related

- [compliance-api.md](./compliance-api.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-errors.md](./compliance-errors.md)
- [plugins-api.md](../admin-api/plugins-api.md)
