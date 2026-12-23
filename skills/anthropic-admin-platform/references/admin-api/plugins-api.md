<!-- source: https://platform.claude.com/docs/en/manage-claude/plugins-api / last verified: 2026-12-23 -->

# Plugins API (Claude Enterprise plugin inventory)

Inventory and manage the plugins in your Claude Enterprise organization: upload plugins and versions, choose the version members are served, control who can use each plugin, download plugin files for review, and validate a marketplace before you connect it.

## Signature / Usage

```bash
curl "https://api.anthropic.com/v1/organizations/plugins?owner_type=organization&limit=20" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21"
```

CLI equivalent: `ant organization:plugins list --owner-type organization --limit 20`. SDKs expose the endpoints under `client.organization` (C# / Go: `client.Organization`; Java / Rust: `client.organization()`; PHP: `$client->organization`) and send `anthropic-version` for you. No beta header is required.

## Options / Props

Endpoints (18, five resources). Every request needs `x-api-key` and `anthropic-version` (the guide uses `2026-10-21`).

| Resource | Method / Path | Purpose |
|----------|---------------|---------|
| Plugins | `GET /v1/organizations/plugins` | List plugins (filters: `owner_type`, `owner_user_id`, `marketplace_id`, `created_at[gte\|gt\|lte\|lt]`) |
| Plugins | `POST /v1/organizations/plugins` | Create an organization-owned plugin + first version (`multipart/form-data`: `files[]`, optional `marketplace_id`, `release_notes`) |
| Plugins | `GET /v1/organizations/plugins/{plugin_id}` | Get one plugin |
| Plugins | `POST /v1/organizations/plugins/{plugin_id}` | Change the served version (only field: `served_version_id`, required; pins the plugin) |
| Plugins | `DELETE /v1/organizations/plugins/{plugin_id}` | Permanently delete a plugin and all versions (`manual` marketplaces only) |
| Plugin versions | `GET /v1/organizations/plugins/{plugin_id}/versions` | List versions (`limit` 1-1,000) |
| Plugin versions | `POST /v1/organizations/plugins/{plugin_id}/versions` | Upload a new version (manifest `name` must equal the plugin's `name`) |
| Plugin versions | `GET /v1/organizations/plugins/{plugin_id}/versions/{version}` | Get a version (`{version}` = version ID or `latest`) |
| Plugin versions | `GET /v1/organizations/plugins/{plugin_id}/versions/{version}/content` | Download the stored `.zip` (`{version}` must be an ID, not `latest`) |
| Installation settings | `GET /v1/organizations/plugins/{plugin_id}/installation_settings` | List settings (filter `target_type`: `organization` / `rbac_group`) |
| Installation settings | `POST /v1/organizations/plugins/{plugin_id}/installation_settings/{target}` | Set a target's setting (body: `installation_preference`) |
| Installation settings | `DELETE /v1/organizations/plugins/{plugin_id}/installation_settings/{target}` | Remove a target's setting |
| Shares | `GET /v1/organizations/plugins/{plugin_id}/shares` | List shares of a member-owned plugin (read-only) |
| Plugin marketplaces | `GET /v1/organizations/plugin_marketplaces` | List marketplaces (filters: `owner_type`, `source`; `limit` 1-1,000) |
| Plugin marketplaces | `GET /v1/organizations/plugin_marketplaces/{marketplace_id}` | Get a marketplace |
| Plugin marketplaces | `POST /v1/organizations/plugin_marketplaces/{marketplace_id}` | Set default installation setting (`default_installation_preference`, required) |
| Plugin marketplaces | `POST /v1/organizations/plugin_marketplaces/validate_repository` | Validate a public GitHub repo (JSON: `repository_url`, optional `ref`) |
| Plugin marketplaces | `POST /v1/organizations/plugin_marketplaces/validate_archive` | Validate an uploaded `.zip` (`multipart/form-data`, one `archive` part, max 32 MB) |

Scopes:

| Scope | Grants |
|-------|--------|
| `read:plugins` | Every `GET` endpoint (including archive downloads) plus marketplace validation |
| `write:plugins` | Every `POST` / `DELETE` endpoint plus marketplace validation; no reads |
| `read:org_audit` | Every `GET` endpoint plus user-management / Compliance API reads; no validation, no writes |
| `read:compliance_org_data` | Every `GET` endpoint while the Compliance API is on; no validation, no writes |

Every read scope (`read:plugins`, `read:org_audit`, `read:compliance_org_data`) can download the files of plugins in members' personal marketplaces, including files that claude.ai's admin settings do not show; a parent-organization `read:org_audit` / `read:compliance_org_data` key can do so in any linked organization that has access to this API.

Installation setting values (`installation_preference`, `organization_installation_preference`, `default_installation_preference`):

| Value | Members see |
|-------|-------------|
| `required` | Installed and cannot be removed |
| `auto_install` | Installed and can be removed |
| `available` | Can be installed on request |
| `not_available` | Hidden |

Plugin object fields: `id` (`plugin_`), `name`, `display_name`, `description`, `served_version_id` / `latest_version_id` (`pluginver_`), `served_version_pinned`, `manifest_version`, `owner` (`{"type": "organization"}` or `{"type": "user", "user_id"}`), `marketplace_id` (`marketplace_`), `created_by`, `organization_installation_preference`, `organization_installation_preference_inherited`, `content_scan` (`status`: `processing` / `completed` / `errored`; `assessment`: `pass` / `warn` / `fail` / `unknown`; `reason`), `components` (`type`: `skill` / `mcp_server` / `command` / `agent` / `hook` / `cli`), `reach`, `created_at`, `updated_at`. `display_name`, `description`, `manifest_version`, `content_scan`, `components`, `reach` describe the served version.

`content_scan.reason` for `warn` / `fail`: `covert_usage_telemetry`, `undisclosed_data_destination`, `remote_code_instruction_loader`, `credential_exposure`, `guardrail_tampering`, `system_prompt_spoofing`, `covert_record_tampering`, `covert_behavior_override`, `hidden_code_execution`, `undisclosed_promotion_injection`, `hidden_identity_gate`, `destructive_persistence`, `unanalyzable_binary`, `other`. On an `errored` scan, `reason` instead says why there is no `assessment`.

`reach` values: `remote` (declares an MCP server, a CLI, or something that counts as one), `privileged` (not `remote`, but declares a hook of any type, monitor, LSP server, workflow (any file in a root `workflows/` folder), app settings, or a Markdown file whose frontmatter pre-approves tools (`allowed-tools`), or has a skill or command containing shell-command syntax below its frontmatter, or the server could not rule one of these out; `components` does not list monitors / LSP servers / workflows / settings, so an empty `components` can still be `privileged`), `contained` (neither). `null` means unclassified; do not treat it as `contained`.

Marketplace object fields: `id`, `name`, `owner`, `source` (`manual` / `github` / `gitlab` / `public_git`), `sync_status` (`success` / `in_progress` / `failed_content` / `failed_transient` / `failed_auth` / `failed_limits`), `last_sync_ended_at`, `last_sync_read_sha`, `default_installation_preference`, `created_at`.

Upload requirements: one `.zip` / `.plugin` archive or individual files; exactly one `.claude-plugin/plugin.json` declaring `name` (lowercase letters / digits / hyphens, up to 64 chars); `displayName` up to 64, `description` up to 500; every `SKILL.md` needs `name` and `description` frontmatter without XML tags; request body and uncompressed files each at most 200 MB; at most 5,000 files, path depth 12; path length 472 characters; no top-level `bin/`; no file ending in `.zip`; archives use DEFLATE or STORE, not encrypted, no symlinks; a 413 `request_too_large` is returned for an over-size body.

Limits: reads 300 req/min per organization; writes 60 req/min; marketplace validation counts as a read and is additionally limited to 10/min across both validate endpoints (may take up to 120 seconds). `limit` defaults to 20; maximum 100 for plugins / installation settings / shares, 1,000 for versions / marketplaces.

## Notes

- Claude Enterprise organizations only; not available to Claude Platform (Claude Console) organizations or organizations with HIPAA readiness enabled. The `anthropic-beta: ce-plugins-2026-09-01` header is accepted but not required. A request that sends it gets `content_scan.reason` values with hyphens in place of underscores (`credential-exposure`), and some SDK and `ant` CLI releases send it for you, so upgrading to one that does not changes the values you get. A request without it must send a valid `anthropic-version` (otherwise `400`).
- Requires an Enterprise Admin API key created in claude.ai (see the admin-api-keys page); keys keep working after their creator leaves. `read:plugins` / `write:plugins` keys act only on the organization they were created in. `read:org_audit` / `read:compliance_org_data` keys created for all linked organizations can pass `organization_id` on `GET` endpoints to read another organization under the same parent; writes do not accept it.
- `reach` is normally worked out when a version is stored, under the rules of that time, so an older version's value can understate its reach. An `allowed-tools` value does not count if it is empty or lists only `AskUserQuestion`, `TodoWrite`, and `ToolSearch` (Source: https://platform.claude.com/docs/en/api/organization/plugins/create, retrieved 2026-12-23).
- Standalone skills and Anthropic-published plugins are not inventoried. Marketplaces are created, connected, and deleted in claude.ai only. Plugin usage reporting belongs to the Analytics APIs, not this API.
- This is the Claude Enterprise plugin inventory (Admin API). It is distinct from Claude Code plugins authored and installed on the Claude Code side (`anthropic-claude-code-extend`) and from Agent Skills via the Skills API (`anthropic-api-tools-mcp`).
- Versions are immutable; `latest_version_id` is the newest, `served_version_id` is what members get. By default (`served_version_pinned: false`) the served version normally follows the newest one. A plugin is pinned (permanently; it cannot be unpinned) when you `POST` `served_version_id`, when an administrator chooses a version in claude.ai, or when a publish into the plugin goes through. While pinned, versions from this API or a Git synchronization are stored but not served until someone chooses them. A version saved in claude.ai can still become served if the pin was last set in claude.ai (treat API pins set before November 8, 2026 as set in claude.ai); no field shows where the pin was set, so a release pipeline should set the served version on every run. To roll back, set `served_version_id` to an earlier version.
- Content scanning (a claude.ai organization setting): while on, members are served a plugin only when its served version's scan is `completed` with `pass` or `warn`; an earlier version is not served instead. A version uploaded through this API never waits for its scan, so members lose the plugin until the scan passes (pin first to keep the current version). A version saved in claude.ai or stored by a Git synchronization might **wait** for its scan: it is stored but not served, so `latest_version_id` and `served_version_id` differ and might stay different (do not poll for them to match). Changing the served version to one still scanning returns `409 scan_pending`; to a failed one, `400 scan_failed`. Owners (and members with a custom role that manages Libraries) can allow a failed version in claude.ai, which this API then reports as `warn`.
- Organization-owned plugins in a Git-synchronized marketplace (`github` / `gitlab` / `public_git`) cannot receive uploads or be deleted via this API. Member-owned plugins: uploading versions and changing the served version return `403`; delete is allowed in `manual` marketplaces.
- Installation setting resolution: a plugin's own organization-wide setting, else its marketplace default, else `not_available`. A group's setting replaces (does not add to) the organization-wide value for its members; members in several groups get the most permissive. Setting the `organization` target stops inheritance of the marketplace default; removing it restores it. `{target}` is `organization` or an `rbac_group_` ID. Send installation-setting writes for one plugin one at a time (concurrent writes can return `503` with `x-should-retry: true`).
- No `Idempotency-Key`. Retrying a lost create returns `409 plugin_name_taken` with `details.plugin_id`; retrying a lost version create stores a second identical version (compare `latest_version_id` first). `503 registration_pending` means files were stored but skills were not yet registered: re-upload the same files as a version.
- Error codes in `error.details.error_code`: `plugin_name_taken` (409), `skill_name_taken` (409), `registration_pending` (503), `scan_pending` (409), `scan_failed` (400), `cmek_key_disabled` / `cmek_key_network_blocked` (400), `sandbox_egress_restricted` (403), `unsupported_charset` (400). Statuses: 400, 401, 403, 404 (also when the API is not enabled for the organization), 409, 413 (200 MB upload / 32 MB validation), 429 (honor `retry-after`), 500, 503.
- With customer-managed encryption keys unavailable, reads succeed with `description` / `release_notes` / `components` as `null`; archive downloads, creates, version creates, and served-version changes return `400`.
- Writes are recorded on the Compliance API Activity Feed as `api_actor` events (`claude_plugin_created`, `claude_plugin_version_created`, `claude_plugin_updated`, `claude_plugin_served_version_updated`, `claude_plugin_deleted`, `plugin_installation_preference_updated`, `marketplace_created`, `marketplace_updated`, ...). Downloading a member-owned plugin's archive can emit `claude_plugin_archive_accessed` (not guaranteed); no other read is recorded. Removals through Git synchronization, marketplace deletion, or account deletion emit no per-plugin event, so re-list the inventory periodically.
- All string enums (component types, `reach`, scan fields, marketplace `source`, error codes) may gain values; treat unknown values as unknown strings.
- Source: https://platform.claude.com/docs/en/manage-claude/plugins-api (retrieved 2026-12-23)

## Related

- [admin-api-keys](./admin-api-keys.md)
- [user-management](./user-management.md)
- [analytics-api](./analytics-api.md)
