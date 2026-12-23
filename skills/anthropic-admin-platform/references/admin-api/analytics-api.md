<!-- source: https://platform.claude.com/docs/en/manage-claude/analytics-api / last verified: 2026-12-23 -->

# Analytics APIs

Two product analytics APIs exist; which one you use depends on which Claude product your organization manages. The Claude Code Analytics API reports daily Claude Code productivity metrics for Claude Platform organizations (part of the Admin API, Admin API key). The Claude Enterprise Analytics API reports organization-wide engagement, adoption and cost data for Claude Enterprise organizations (Analytics API key created in claude.ai; an Enterprise Admin API key with the `read:analytics` scope).

## Signature / Usage

```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/claude_code?starting_at=2025-09-08" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Options / Props

| API | Key type | Created in | Who can create it | What it covers |
|-----|----------|------------|-------------------|----------------|
| Claude Code Analytics API | Admin API key | Admin keys page in the Claude Console | Organization admin | Daily Claude Code metrics for each user: sessions, lines of code, commits, pull requests, tool acceptance, estimated cost by model |
| Claude Enterprise Analytics API | Analytics API key (Enterprise Admin API key with scope `read:analytics`) | claude.ai > Organization settings > API | Primary owner | Organization-wide engagement and adoption (user activity, active-user summaries, classic and new-experience project, skill and connector usage), plus cost and usage reports |

Claude Enterprise Analytics API provides: user activity (per-user daily metrics across chat, Claude Code, Chat and Cowork unified and other products), activity summaries (daily / weekly / monthly active users, seat counts, pending invites), project / skill / connector usage, and cost and usage reports (usage-based Enterprise plans).

Request conventions: list parameters use bracket notation (`products[]=chat&products[]=claude_code`); include the `anthropic-version` header on every request; Enterprise endpoints live under `https://api.anthropic.com/v1/organizations/analytics/`; pass the key in `x-api-key`.

## Notes

- The key types are not interchangeable: an Admin API key cannot call the Claude Enterprise Analytics API and an Analytics API key cannot call the Admin API. The one exception is the Usage and Cost Analytics API, which Claude Enterprise organizations call with their Analytics API key.
- The Claude Code Analytics API is available to every organization with Admin API access and is free to use.
- The Claude Enterprise Analytics API: engagement and adoption data is available on all Enterprise plans; cost and usage endpoints apply to usage-based Enterprise plans (seat-based plans reflect usage credits only). Only the primary owner can enable API access and create keys. Data is available for dates on or after January 1, 2026.

### Legacy

- "The cost and usage report endpoints under `/v1/organizations/analytics/` (`usage_report`, `cost_report`, `user_usage_report`, and `user_cost_report`) are legacy and remain supported. For new integrations, use the Usage and Cost Analytics API." The other Claude Enterprise Analytics API endpoints are not legacy.

### Data freshness

- Engagement and adoption endpoints (user activity, summaries, projects, skills, connectors): per-day snapshot, typically available about 13:00-13:30 UTC the following day (1-day lag); until then the most recent available day is usually 2 days before the current UTC date. Requesting an unavailable date returns a 400 naming the most recent available day.
- Cost and usage endpoints: typically within 4 hours, up to 24 hours. Values can change later and there is no fixed date after which a month's values are final (see Data freshness on the usage-cost-analytics-api page).
- Some costs now show in cost and usage reports during the month instead of after it closes (release note of December 22, 2026). They aren't new charges. November and December 2026 totals can be higher than in reports you saved earlier: request both months again and replace your saved rows.
- Cost and usage responses include `data_refreshed_at`. If `ending_at` is omitted it defaults to 31 days after `starting_at` or the current time, whichever is earlier, which can run past `data_refreshed_at`; for stable repeated calls set `ending_at` at or before a previously returned `data_refreshed_at`.

### Metric definitions

- Active user for a day: sent at least one chat message; or had at least one Claude Code session (local or remote) tied to the organization with tool use or git activity; or had at least one Cowork session with tool use or message activity.
- Chat and Cowork unified: most activity is reported under the `chat_cowork_unified` product value, not `chat` or `cowork`. It appears in the `chat_cowork_unified_metrics` object (user activity, skill / connector / plugin usage) and in `chat_cowork_unified_daily_active_user_count`, `chat_cowork_unified_weekly_active_user_count`, `chat_cowork_unified_monthly_active_user_count` (summaries). Cost and usage reports filtered by product leave it out unless `products[]` includes `chat_cowork_unified`. Some activity (such as voice mode) can still be reported under chat or Cowork, and a user can appear in both counts.
- Filtering user activity by project: a day's project activity is counted in `chat_cowork_unified_metrics.chat` if the user sent a chat message in Chat and Cowork unified that day, otherwise in `chat_metrics`.
- Per-product metric blocks are always present (zero counts, not `null`), except Chat and Cowork unified, whose fields are left out on deployments that don't offer it. Individual fields can be `null` (for example `distinct_skills_used_count` in `chat_metrics` when filtering by project).
- New projects experience (beta, Claude Enterprise): `GET /v1/organizations/analytics/projects` reports daily usage of these projects; `project_id` starts with `chan_` (classic: `claude_proj_`), `distinct_session_count` replaces `distinct_conversation_count`, each row has `project_status` (`active` / `archived`, `null` if deleted), and `project_name` is `null` for private or deleted or unnamed projects. The classic endpoint `/v1/organizations/analytics/apps/chat/projects` reports classic projects only; call both for full coverage. The `project_id` filter on the user activity endpoint takes classic IDs only (a `chan_` ID returns 400). Upgrading a classic project archives it and creates a new `chan_` project, so one project can appear on both endpoints under two IDs
- Connector names are normalized across sources (for example `Atlassian MCP server`, `mcp-atlassian`, `atlassian_MCP` all appear as `atlassian`).

### Working with the API

- Pagination cursors are bound to the issuing query: changing `products[]`, `group_by[]`, `order_by`, the date range or any filter with an old cursor returns 400 on cost and usage endpoints; restart without a cursor.
- Amount fields are decimal strings in cents (for example `"41280.000000"` is $412.80 USD); parse as a decimal and divide by 100; avoid binary floating point.
- Rate limit: organization-level, default 60 requests per minute across all endpoints in this API; contact your Anthropic account team to adjust.

### Session counting and undercount fixes (release notes)

- 2026-11-20 session rule for Chat and Cowork unified: a session starts the first time on a UTC day that Claude successfully runs a Bash command, creates a file, or edits a file in the chat, and ends when that UTC day ends. The previous rule counted a chat as a session from the moment it moved into a Cowork cloud session, including on later days. The rollout is gradual per chat, past activity is not recounted, and the API does not show which rule a chat follows
- Effects in List User Activity (`chat_cowork_unified_metrics.chat` / `.sessions`): `sessions.distinct_session_count` can be higher or lower; messages count in `chat` before the session starts and in `sessions` after; `chat.distinct_conversation_count` can be higher; tool actions and file edits count in `sessions`; skill and plugin use counts in `sessions` even on a day with no session; artifact counts can move between the two objects
- For chats the change reached, names of some non-Anthropic skills and plugins (such as your own) are not available: `distinct_skills_used_count` can be lower, Get Skill Usage `estimated_overage_spend` can be lower and `attributed_list_price` lower or `null`, and Get Plugin Usage can show them under `plugin_name` `third-party`. Connector `individual_auth_distinct_user_count` / `managed_auth_distinct_user_count` can be lower
- 2026-11-23 fixes: List User Activity top-level `web_search_count` now includes searches from more search tools in chats (can be higher); Get Connector Usage `individual_auth_distinct_user_count` / `managed_auth_distinct_user_count` now include more connector users (can be higher, and can show a number where `null` appeared)
- 2026-11-24 fix (announced as going live that day): Get Chat Project Usage now counts most messages that were left out (for example after a chat moves into a Cowork cloud session), so `message_count`, `distinct_conversation_count`, `distinct_user_count` can be higher and more projects can appear; List User Activity filtered by `project_id` changes the same way (`last_activity_date` can be later, more users can appear)
- Source: https://platform.claude.com/docs/en/release-notes/overview (entries for November 20, 23 and 30, 2026; retrieved 2026-12-10)

### Known limitations

- Claude Code through Amazon Bedrock: the Claude Enterprise Analytics API does not return that Claude Code activity.
- With customer-managed encryption keys, `claude_code_metrics.core_metrics` `lines_of_code` and `commit_count` can be zero, `pull_request_count` can be lower than real, and skills started by slash command (such as `/skill-name`) are not counted; skills Claude invokes without a slash command are still counted.
- Cowork connector calls in cloud sessions: `connectors_used_count` (in `cowork_metrics` and `chat_cowork_unified_metrics.sessions`) left out most calls before 2026-11-09. Before 2026-12-14, `distinct_connectors_used_count` (same two objects) and Get Connector Usage `distinct_user_count` / `unclassified_call_count` left out most cloud-session connector use. Earlier dates are not restated (from 2026-12-14 `read_call_count` / `write_call_count` can fall as calls move to `unclassified_call_count`), so do not compare totals across those dates. Get Connector Usage `distinct_session_connector_used_count` can still leave out many cloud sessions, and these numbers can be low with customer-managed encryption keys or some other data-handling restrictions
- Rows with no model or product (both Analytics APIs): grouped by `model`, usage or cost not attributed to a model has `model: null` (`context_window` can be `null` too); before 2026-11-01 (UTC) some of these rows have `model: "no-model"`, so treat both the same. Grouped by `product`, rows not attributed to a known product have `product: null`; some recent hours can be in them, without a user (so `user_usage_report` / `user_cost_report` leave it out) until a later data refresh. When you request recent days again, replace your stored rows instead of merging.
- For product analytics in the product rather than programmatically, use the Analytics dashboard in claude.ai; for governance and auditing, see the Compliance API.
- Source: https://platform.claude.com/docs/en/manage-claude/analytics-api (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/release-notes/overview (entry for December 22, 2026; retrieved 2026-12-23)

## Related

- [claude-code-analytics-api](./claude-code-analytics-api.md)
- [usage-cost-api](../usage-cost/usage-cost-api.md)
- [usage-cost-analytics-api](../usage-cost/usage-cost-analytics-api.md)
- [admin-api-keys](./admin-api-keys.md)
