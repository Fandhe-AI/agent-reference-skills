<!-- source: https://platform.claude.com/docs/en/api/beta/organization/analytics, https://platform.claude.com/docs/en/api/beta/organization/analytics/artifacts/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/apps/chat/projects/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/connectors/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/cost_report/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/user_cost_report/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/plugins/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/summaries/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/skills/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/usage_report/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/user_usage_report/list, https://platform.claude.com/docs/en/api/beta/organization/analytics/users/list, https://platform.claude.com/docs/en/manage-claude/analytics-api / last verified: 2026-12-23 -->

# Analytics Admin API

Organization-wide activity, cost, and usage analytics across claude.ai, Claude Code, Cowork, Office Agent, and Claude Design. Most endpoints available only to organizations on a Claude Enterprise plan and require an API key with the `read:analytics` scope. Data is typically available with a ~1-day lag and no earlier than 2026-01-01; late-arriving events mean values may be revised by a few percent for several days. Cost/usage freshness is typically within 4 hours (up to 24 hours), and there is no fixed date after which a month's values are final (see Notes).

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/analytics/artifacts` | Get Artifact Activity (by day, artifact_type × is_shared cube) |
| GET | `/v1/organizations/analytics/apps/chat/projects` | Get Chat Project Usage |
| GET | `/v1/organizations/analytics/projects` | Get project usage for the new projects experience (beta; `chan_` IDs) |
| GET | `/v1/organizations/analytics/connectors` | Get Connector Usage |
| GET | `/v1/organizations/analytics/cost_report` | Get Cost Over Time (bucketed) |
| GET | `/v1/organizations/analytics/user_cost_report` | Get Per-User Cost |
| GET | `/v1/organizations/analytics/plugins` | Get Plugin Usage |
| GET | `/v1/organizations/analytics/summaries` | Get Activity Summaries (org-wide DAU/WAU/MAU) |
| GET | `/v1/organizations/analytics/skills` | Get Skill Usage |
| GET | `/v1/organizations/analytics/usage_report` | Get Token Usage Over Time (bucketed) |
| GET | `/v1/organizations/analytics/user_usage_report` | Get Per-User Token Usage |
| GET | `/v1/organizations/analytics/users` | List User Activity |

```bash
curl -G https://api.anthropic.com/v1/organizations/analytics/usage_report \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d 'starting_at=2026-09-01T00:00:00Z'
```

## Options / Props

### Common query parameter patterns

Two families of endpoints:

- **Day-cube endpoints** (`artifacts`, `apps/chat/projects`, `connectors`, `plugins`, `skills`, `users`): `date` (single UTC day, `YYYY-MM-DD`) OR `starting_date`/`ending_date` (range-rollup mode, ≤366 days, one row per entity over the window). `group_by[]` breaks rows out by dimensions (`user_id`, `rbac_group_id`, `product`, ...; each endpoint supports a subset). `filter[]` scopes as `dimension:value` (repeat for OR within a dimension, across dimensions for AND; unsupported dimension → 400; ≤100 entries). `order`/`order_by`, `limit` (1-1000, default 100), `page` cursor.
- **Time-bucket endpoints** (`cost_report`, `user_cost_report`, `usage_report`, `user_usage_report`): `starting_at`/`ending_at` (RFC 3339, ≤31 day span, ≤365 days back, no earlier than 2026-01-01T00:00:00Z), `bucket_width` (`"1d"`\|`"1h"`\|`"1m"`, limit caps vary), `group_by[]` (`product`, `model`, `context_window`, `inference_geo`, `speed`, `rbac_group_id`, `slack_channel_id`, plus `cost_type`/`token_type` on cost endpoints), `models`/`products`/`rbac_group_ids`/`slack_channel_ids`/`speeds`/`user_ids`/`inference_geos`/`context_windows` filters, `page`.

`rbac_group_id` uses any-membership, time-of-usage attribution: a user counts toward every group they held during the covered UTC day, so grouped rows can overlap and sum above org totals; a null/unassigned row represents users in no group.

### Per-endpoint response shape (abbreviated)

| Endpoint | Key response fields |
|----------|---------------------|
| artifacts | `data[]`: `artifact_type`, `artifacts_created_count`, `distinct_user_count`, `is_shared`, `published_artifacts_created_count` + optional `product`/`rbac_group_id`/`user_id` when grouped. `next_page` null unless grouped |
| projects | Same query parameters as `apps/chat/projects`. `data[]`: `project_id` (`chan_...`), `project_name` (null for private / deleted / unnamed), `project_status` (`active`\|`archived`\|null), `distinct_session_count` (replaces `distinct_conversation_count`), `distinct_user_count`, `message_count`, `created_at`, `created_by`, `estimated_overage_spend`, `attributed_list_price`, `currency` |
| apps/chat/projects | `data[]`: `project_id`, `project_name`, `distinct_user_count`, `message_count`, `created_at`, `created_by`, `distinct_conversation_count` + optional group dims |
| connectors | `data[]`: `connector_name`, `distinct_user_count`, `chat_metrics`/`claude_code_metrics`/`cowork_metrics`/`office_metrics` (per-surface session/conversation counts), `read_call_count`/`write_call_count`/`unclassified_call_count` (MCP tool-call read/write classification, forward-only per surface from 2026-05/06) |
| cost_report | `data[]`: `{ starting_at, ending_at, results[] }`; `results[]`: `amount`/`list_amount` (fractional cents), `currency`, `cost_type`, `context_window`, `inference_geo`, `model`, `product`, `rbac_group_id`, `requests`, `slack_channel_id`, `speed`, `token_type`. Plus `data_refreshed_at`, `organization_id` |
| user_cost_report | Same result shape as `cost_report` but per-`actor` (`AnalyticsUserActor`: `deleted`, `email`, `name`, `user_id`); `order_by` = `"amount"`\|`"list_amount"` |
| plugins | `data[]`: `plugin_name`, `plugin_id`, `install_count`, `invocation_count`, `distinct_user_count`, `claude_code_metrics`/`cowork_metrics`. `plugin_name: "third-party"` is an aggregate bucket for unnamed activity |
| summaries | `data[]` (with `anthropic-version: 2026-10-21`, `summaries` is no longer returned): `starting_at`/`ending_at`, `assigned_seat_count`, `pending_invite_count`, `daily`/`weekly`/`monthly_active_user_count` + `*_adoption_rate`, plus optional per-product breakdowns (`chat_*`, `claude_code_*`, `cowork_*`, `claude_design_*`, `office_agent_*`, `science_*`) omitted when not enabled for the org |
| skills | `data[]`: `skill_name`, `skill_display_name`, `invocation_count`, `enable_count`, `distinct_user_count`, `share_status`, `estimated_overage_spend`, `attributed_list_price`, `chat_metrics`/`claude_code_metrics`/`cowork_metrics`/`office_metrics`. A skill counts as "used" only on explicit activation (slash command or model invocation), not mere install |
| usage_report | `data[]`: `{ starting_at, ending_at, results[] }`; `results[]`: `cache_creation`, `cache_read_input_tokens`, `uncached_input_tokens`, `output_tokens`, `context_window`, `inference_geo`, `model`, `product`, `rbac_group_id`, `requests`, `server_tool_use`, `slack_channel_id`, `speed`. Plus `data_refreshed_at`, `organization_id` |
| user_usage_report | Same result shape as `usage_report` but per-`actor` (with `2026-10-21`, `actor.email` is replaced by `actor.email_address`, also in `user_cost_report`); adds `total_tokens`; `order_by` defaults to `"total_tokens"` |
| users | `data[]`: per-user `chat_metrics`/`claude_code_metrics`/`cowork_metrics`/`design_metrics`/`office_metrics`/`science_metrics`, `web_search_count`, `last_activity_date`, `user` (`AnalyticsUser`), optional `distinct_user_count`/`rbac_group_id` when grouped |

## Notes

- Requires an API key with the `read:analytics` scope (not necessarily the full Admin API key).
- Most endpoints (all except `artifacts`) require a Claude Enterprise plan.
- `product` values include `"chat"`, `"claude_code"`, `"cowork"`, `"office_agent"`, `"claude_in_chrome"`, `"claude_design"`, `"claude-in-slack"` (Claude Tag; a legacy underscore-spelled value identifies the retiring v1 Slack bot).
- Per the Analytics APIs guide (retrieved 2026-11-14), the `usage_report`, `cost_report`, `user_usage_report` and `user_cost_report` endpoints under `/v1/organizations/analytics/` are legacy and remain supported; for new integrations use `GET /v1/organizations/analytics/usage` and `/cost` (see the Usage and Cost Analytics API page). Other analytics endpoints are not legacy. Freshness for cost/usage per the same guide: typically within 4 hours (up to 24 hours), values can change later and there is no fixed date after which a month's values are final (Analytics APIs guide, retrieved 2026-12-10), which replaces the earlier "~30 days until final" figure. Most activity of Chat and Cowork unified uses the `chat_cowork_unified` product value. The response fields in the table above were re-checked against each per-endpoint reference page (`/docs/en/api/beta/organization/analytics/<endpoint>/list`, retrieved 2026-12-10).
- `cost_report`/`user_cost_report` report post-discount, pre-credit `amount` plus pre-discount `list_amount`; `data_refreshed_at` marks the export watermark; there is no fixed finality date (see the freshness note above).
- This is distinct from `cost-report.md` (`/v1/organizations/cost_report`) and `usage-report.md` (`/v1/organizations/usage_report/*`), which are the plain Admin API cost/usage endpoints without the per-day/per-entity analytics cube, group_by/filter dimensions, or Enterprise gating.
- `/v1/organizations/analytics/projects` reports the new projects experience (a project is one ongoing conversation that starts a thread per task). The classic `apps/chat/projects` endpoint reports classic projects only; no project ID appears on both, so call both for full coverage. Filtering `users` by `project_id` takes classic project IDs only (a `chan_` ID returns 400); on `/projects` the `project_id` filter takes `chan_` IDs only. An upgraded classic project can appear on both under two IDs with no linking field.
- Chat and Cowork unified: a chat counts as a session starting the first time on a UTC day that Claude successfully runs a Bash command, creates a file, or edits a file in it (new rule, rolled out gradually from 2026-11-20; the API does not show which rule a chat follows). This shifts `chat_cowork_unified_metrics` `chat` / `sessions` counts and can leave out names of third-party skills (`distinct_skills_used_count`; `plugin_name: "third-party"`) and lower `individual_auth_distinct_user_count` / `managed_auth_distinct_user_count` on `connectors`.
- Fixes (counts can rise, not restated for earlier days): `users` `web_search_count` now includes all search tools (data from 2026-11-17 UTC); `connectors` distinct-user counts fixed (data from 2026-11-19 UTC); a 2026-11-24 fix for undercounted project messages (`apps/chat/projects`, and `users` filtered by `project_id`; data from 2026-11-20 UTC). `connectors_used_count` for Cowork cloud sessions rose on 2026-11-09 and earlier dates are not comparable.
- Before 2026-12-14, `connectors` `distinct_user_count` / `unclassified_call_count` leave out most connector use in cloud sessions (not restated); `read_call_count` / `write_call_count` can fall from that date.
- Rows with no model or product (both Analytics APIs): grouped by `model`, usage or cost not attributed to a model has `model: null` (`context_window` can be `null` too); before 2026-11-01 (UTC) some of these rows have `model: "no-model"`, so treat both the same. Grouped by `product`, rows not attributed to a known product have `product: null`; some recent hours can be in them, without a user (so `user_usage_report` / `user_cost_report` leave it out) until a later data refresh. When you request recent days again, replace your stored rows instead of merging.
- With customer-managed encryption keys, `claude_code_metrics.core_metrics` `lines_of_code` and `commit_count` can be zero, `pull_request_count` can be low, and skills started by slash command are not counted.
- Source: https://platform.claude.com/docs/en/manage-claude/analytics-api, https://platform.claude.com/docs/en/api/versioning, https://platform.claude.com/docs/en/api/beta/organization/analytics/usage_report/list (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/api/beta/organization/analytics/cost_report/list and sibling per-endpoint pages (retrieved 2026-12-10)
- Source: https://platform.claude.com/docs/en/release-notes/overview (2026-11-20, 2026-11-23, 2026-11-30 entries; retrieved 2026-12-10)

## Related

- [cost-report.md](./cost-report.md)
- [usage-report.md](./usage-report.md)
- [rbac-groups.md](./rbac-groups.md)
- [workspaces.md](./workspaces.md)
