<!-- source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api / last verified: 2026-12-23 -->

# Claude Tag API (Claude Enterprise, beta)

Read and change, from your own systems, the Claude Tag settings (Claude working as a teammate in Slack) that an organization owner otherwise sets in claude.ai > Organization settings > Claude Tag: Slack channels and workspaces, which settings apply and why, and Claude Tag Bundles (named sets of access; previously called Access bundles). 30 endpoints: Slack channels, Slack workspaces, Bundles, Bundle targets, and a Bundle's repositories, plugins, credentials, and domains.

## Signature / Usage

Every request needs `x-api-key` (Enterprise Admin API key), `anthropic-version: 2026-10-21`, and `anthropic-beta: experimental-claude-tag-2026-10-21`. List the organization's Slack workspaces:

```bash
curl "https://api.anthropic.com/v1/organizations/claude_tag/slack_workspaces" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21"
```

Set a channel up (idempotent; returns `200` whether or not it already existed):

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/slack_channels" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d '{
    "slack": {"workspace_id": "T01ABCD2EFG", "channel_id": "C05HJKL6MNP"},
    "settings": {"instructions": "Answer in the language of the question."}
  }'
```

CLI equivalent: `ant beta:organization:claude-tag:slack-workspaces list`. SDKs: `client.beta.organization.claude_tag` (TypeScript / PHP `claudeTag`; C# / Go `client.Beta.Organization.ClaudeTag`). The SDK and CLI send the `anthropic-version` and `anthropic-beta` headers for you.

## Options / Props

Endpoints (per-endpoint detail in `claude-tag.md`):

| Resource | Endpoints |
|----------|-----------|
| Slack channels | `POST` / `GET` `/v1/organizations/claude_tag/slack_channels`; `GET` / `POST` / `DELETE` `.../slack_channels/{id}` |
| Slack workspaces | `GET /v1/organizations/claude_tag/slack_workspaces`; `GET` / `POST` `.../slack_workspaces/{id}` |
| Bundles | `GET` / `POST` `/v1/organizations/claude_tag/bundles`; `GET` / `POST` `.../bundles/{bundle_id}` (deleting a Bundle is claude.ai only) |
| Bundle targets | `GET` / `POST` `.../bundles/{bundle_id}/targets`; `GET` / `DELETE` `.../bundles/{bundle_id}/targets/{target_id}` |
| Bundle repositories / plugins | `GET` / `POST` `.../bundles/{bundle_id}/repositories`, `.../bundles/{bundle_id}/plugins` |
| Bundle credentials / domains | `GET` / `POST` `.../bundles/{bundle_id}/credentials`, `.../domains`; `GET` / `POST` / `DELETE` `.../credentials/{credential_id}`, `.../domains/{domain_id}` |

Scopes: `read:claude_tag` grants every `GET`; `write:claude_tag` grants every `POST` and `DELETE` (no reads). A key can carry both.

Settings (six; each optional in a request, a response always holds all six):

| Setting | Type | Description |
|---------|------|-------------|
| `enabled` | boolean | Whether Claude is on |
| `instructions` | string | At most 8,192 characters after trimming; blank text clears it |
| `model` | string | Model ID or model line (such as `opus`) for new and running sessions; at most 128 characters |
| `environment_id` | string | Active environment (`env_`) or self-hosted runner pool usable by every member (`ccpool_`) |
| `guest_policy` | object | `{"type": "allow"}`, `{"type": "restrict"}`, or `{"type": "channel_only"}` (`400` if `channel_only` is unavailable to the org) |
| `reply_mode` | object | Channels only: `{"type": "automatic"}`, `mention_only`, `always_awake`, or `thread`. A stored mode can be changed but not cleared |

Resolution when no level sets a value: `enabled` `true`, `instructions` `null`, `model` `null` (product default), `environment_id` `null`, `guest_policy` `restrict`, `reply_mode` `null`. `enabled` / `model` / `environment_id` / `guest_policy`: nearest level wins (channel, workspace, then the organization's Slack defaults; code channels and Enterprise Grid sharing can add a level). `instructions`: additive, broadest first, joined by a blank line. `reply_mode`: only the channel's own. A Bundle's instructions never appear in these settings.

ID prefixes:

| Prefix | Resource |
|--------|----------|
| `slch_` | Slack channel resource |
| `slws_` | Slack workspace resource |
| `capp_` | Bundle |
| `apc_` | Bundle credential |
| `apr_` | Bundle domain entry |
| `btgt_` | Bundle target |
| `T` (or `E` for a Grid) | Slack's own workspace ID |
| `C` or `G` | Slack's own channel ID |

Source `type` values: `slack_channel`, `slack_workspace`, `slack_parent_channel`, `slack_grid_channel`, `slack_default`, `default`.

Rate limits (per organization, shared by all keys, separate from other Admin API limits):

| Budget | Requests | Burst | Refill |
|--------|----------|-------|--------|
| Reads | Every `GET` | 120 | 2 per second |
| Changes | Every `POST` and `DELETE` | 60 | 1 per second |

Pagination: opaque `next_page` cursor passed as `page`; `limit` default 20, min 1, max 100; newest first by `created_at`, no other order.

Activity Feed events: `ccr_agent_created`, `ccr_agent_slack_binding_created`, `ccr_agent_updated`, `ccr_agent_deleted`, `ccr_agent_proxy_profile_bound` / `unbound` (Bundle attached / detached), `ccr_agent_proxy_profile_updated` (instructions, repositories, plugins), `ccr_agent_proxy_credential_created` / `updated` / `rotated` / `deleted`, `ccr_agent_proxy_rule_created` / `updated` / `deleted`.

## Notes

- Beta, Claude Enterprise organizations only; not available to Claude Platform (Claude Console) organizations (a Console key does not work). Requests without the beta header return `404`, as if the endpoint did not exist. An organization with a restricted compliance configuration (such as zero data retention) can send only `GET` and `DELETE` requests.
- Claude Tag is Claude in Slack (a claude.ai product). It is distinct from Claude Code and has nothing to do with Claude Platform workspaces or API usage. The `anthropic-workspace-id` header is ignored.
- `slack_channel_id` / `slack_workspace_id` mean Slack's own ID in a query parameter, but the `slch_` / `slws_` ID issued by this API in a request body or response; Slack's own IDs in bodies and responses sit under `slack`.
- `settings` holds what the level stores (`null` = not set). Add `include_inherited=true` to any `GET` that returns a channel or workspace to get what applies; `sources` names the origin of each setting. A `503` is returned if a level cannot be read. Update requests reject the parameter with `400`.
- Changing settings: an omitted setting is unchanged, `null` clears it, requests are all-or-nothing, safe to repeat (no `Idempotency-Key`), last write wins; `409` only when another change overlaps the request.
- A channel can be removed only while Claude is off in it (`400` `slack_channel_enabled`; organizations with a restricted compliance configuration can remove it while on). Removal is irreversible and deletes settings, Bundle targets, sessions and transcripts, memory, routines, and published artifacts; nothing in Slack changes.
- Only set-up channels and workspaces have an `id` and are listed; key your own records by Slack's IDs, because an ID changes when a channel is removed and set up again (or replaced in claude.ai). Group direct messages cannot be set up or removed (`400`).
- Stays in claude.ai: connecting or disconnecting Slack, Slack defaults, deleting a Bundle, spend limits, and every setting other than the six above. Claude Tag read-only mode (set in claude.ai) stops most manual changes but not the API; when two changes collide the later one wins.
- Keys belong to the organization and keep working after their creator leaves. No endpoint takes an `Idempotency-Key`: repeating a create-Bundle request makes a second Bundle (list Bundles before resending after a timeout or `5xx`).
- Errors: `400`, `401`, `403`, `404`, `409`, `429`, `500`, `503`. `error.details.error_code` values include `organization_level_scoped_api_key_required`, `api_key_scope_missing`, `claude_tag_writes_not_enabled`, `claude_tag_credentials_not_enabled`, `compliance_configuration_restricted`, `remote_sessions_not_enabled`, `environment_not_found`, `environment_archived`, `runner_pool_restricted`, `slack_channel_enabled`, `slack_channel_set_up_settings_refused`, `slack_channel_set_up_environment_not_found`, `slack_channel_set_up_settings_conflict`, `bundle_on_call`, `bundle_attachment_not_supported`, and the repository / plugin / credential / domain codes in `claude-tag-bundles.md`. Treat unknown values and new codes like unknown strings.
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api/rules-and-limits, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/setting-values, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/channel-rules, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/activity-feed-events, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/troubleshooting (retrieved 2026-12-23)

## Related

- [claude-tag-bundles.md](./claude-tag-bundles.md)
- [claude-tag.md](../endpoints-admin/claude-tag.md)
- [admin-api-keys.md](./admin-api-keys.md)
- [plugins-api.md](./plugins-api.md)
