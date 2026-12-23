<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-sessions / last verified: 2026-12-23 -->

# Retrieve session transcripts

List the sessions users run in Claude apps and agents (Cowork, Claude Code, Claude Science, Claude for Microsoft 365, Claude in Chrome, Google Docs/Sheets/Slides add-ins, Claude Tag, new projects experience) and retrieve their transcripts through the Compliance API. Claude Enterprise organizations only. Required scope: `read:compliance_user_data` on the Compliance Access Key (same key as the chat/file/project endpoints); Admin API keys (`sk-ant-admin01-...`) get 403.

## Signature / Usage

```bash
# List local sessions created since a date
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/apps/sessions/local" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21" \
  --data-urlencode "created_at.gte=2026-07-01T00:00:00Z" \
  --data-urlencode "limit=100"

# Get a local session transcript
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/sessions/local/$session_id/messages" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21"
```

## Options / Props

Endpoints:

| Endpoint | Description |
| --- | --- |
| `GET /v1/compliance/apps/sessions/local` | List local session metadata (sessions on users' machines) |
| `GET /v1/compliance/apps/sessions/local/{session_id}` | One local session's metadata (no envelope, no transcript) |
| `GET /v1/compliance/apps/sessions/local/{session_id}/messages` | One local session's transcript |
| `GET /v1/compliance/apps/sessions/remote` | List remote (cloud) session metadata |
| `GET /v1/compliance/apps/sessions/remote/{session_id}/messages` | One remote session's transcript |

Product to endpoint family:

| Product | Family | `product_surface` |
| --- | --- | --- |
| Cowork in Claude Desktop | local | `cowork` |
| Claude Code (terminal, Desktop, IDE extension) | local | `claude_code` |
| Claude Science desktop app | local | `claude_science` |
| Claude for Microsoft 365 | local | `office_agents/excel`, `office_agents/powerpoint`, `office_agents/word`, `office_agents/outlook` |
| Claude in Chrome | local | `claude_in_chrome` |
| Claude add-ins for Google Docs / Sheets / Slides | local | `office_agents/google_docs`, `office_agents/google_sheets`, `office_agents/google_slides` |
| Cowork started on claude.ai web or mobile (cloud) | remote | `cowork_remote` |
| Claude Tag sessions started in Slack (Anthropic-managed or self-hosted runner pool) | remote | `claude_tag` |
| Sessions in the new projects experience (a project's conversation and threads) | remote | `claude_projects` |

Query parameters:

| Name | Applies to | Description |
| --- | --- | --- |
| `created_at.gte` / `.gt` / `.lt` / `.lte` | local list, remote list | RFC 3339 timestamp (local requires a UTC offset); upper bound must be after the lower bound |
| `updated_at.gte` | local list | Sessions whose last inference call is at or after the time |
| `order_by=updated_at` with `updated_at.gte` / `.gt` | remote list | Sessions with activity since a time, least recently active first; first-page bound within the last 30 days; only `organization_ids[]` may be combined; no upper bounds |
| `project_ids[]` | remote list | 1-10 IDs of new-experience (`chan_`) projects only; exactly one `organization_ids[]` value; not combinable with `user_ids[]`; projects together up to 5,000 sessions |
| `organization_ids[]` | remote list | Up to 500 values; omit for every readable organization |
| `user_ids[]` | remote list | 1-10 user IDs; excludes agent-owned sessions |
| `limit` | lists | Default 100, max 500 |
| `limit` | messages | Default 100, max 1,000 |
| `page` | all | Pass the previous response's `next_page`; stop when `next_page` is `null` |
| `order` | messages | `desc` reverses the default oldest-first order |
| `tool_use_input_max_bytes`, `tool_result_max_bytes` | messages | Default 10,000 bytes; `-1` = server max (about 1 MiB); `0` returns 400 |

## Notes

- Local and remote families are read-only; sessions cannot be deleted through the Compliance API. Both use the same key and scope; no new setting or client update is needed.
- Local sessions are recorded server-side as requests reach the Claude API (ID prefix `clls_`); nothing is installed on the device. Transcripts show what Claude was asked and returned, not device activity. Remote sessions use ID prefix `cse_`.
- Not returned: Claude Code sessions authenticated with a Console API key or run via Bedrock / Google Cloud / Microsoft Foundry; Claude Code cloud sessions (including cloud routines) unless they belong to a new-experience project (remote endpoints return only Cowork, Claude Tag, and new-experience project sessions); local sessions of non-Cowork/Claude Code products when HIPAA readiness is enabled; local sessions under zero data retention (excluded from lists, 404 on retrieve/messages).
- Retention: local 6 years by default, or the organization's finite custom conversation retention period (shortest applies if several); 30 days (or a shorter custom period) with HIPAA readiness. Remote: no default retention period (see the Compliance API retention notes in `api-and-data-retention.md`). A retention setting change stops endpoints returning older activity immediately, but lengthening it does not restore expired content.
- Local list is newest-first by `created_at`, forward-only pagination, no `has_more` field; complete a list walk within 24 hours (cursors are re-evaluated against the retention boundary). `created_at` can advance as old calls age out, so deduplicate on `id`.
- To poll for new activity, set `updated_at.gte` a few minutes before the previous run's start (overlapping windows), deduplicate sessions on `id` and messages on `id`. An exact previous-time bound can permanently drop a session whose final call was still indexing.
- New sessions and messages appear after a short processing delay (typically minutes).
- `product_surface` may be `null`, or `office_agents` alone (app not recorded; do not assume Microsoft 365). The Google values have been recorded since October 5, 2026; older Google add-in sessions can show `office_agents` until used again. Pass through unrecognized `product_surface` / `status` values and ignore unexpected fields.
- Local session objects have `updated_at` but no `status` or `deleted_at` (deleting a conversation in an Office/Google add-in happens client-side only). `user.email_address` is `null` if the account was deleted or the user left; on the messages endpoint it is always `null` (join `user.id` against the list/retrieve endpoint).
- Local transcript content: thinking blocks never included; system prompt replaced by a `[system prompt content not shown]` marker; tool definitions and MCP configuration not included; images/PDFs/binary appear as `[<block type> content not shown]` with `truncated: true`; citation metadata omitted. Nothing masks URLs, credentials, or personal data, so treat transcripts as sensitive. `tool_use.input` is a JSON-encoded string; a truncated input is no longer valid JSON.
- `provenance` is `null` for verified content; otherwise `content_unavailable` (reasons `not_captured`, `client_aborted`, `cmek_key_revoked` (reserved, not currently returned), `retention_elapsed`, `oversize`), `client_asserted`, or `synthetic_marker`. Tolerate unrecognized types and reasons. Preserve returned message order; do not re-sort by `created_at`.
- With customer-managed encryption keys, an unusable key makes the messages endpoint return 503 for affected pages (never reported as `not_captured`); listing and metadata are unaffected.
- A very large session can return 400 (page too large; do not retry, read oldest first with a client timeout of at least 5 minutes) or 429 with `error.details.error_code` of `transcript_read_server_busy` (retry unchanged after `retry-after`). See the errors page.
- Local endpoints count only against the shared Compliance API rate limit; remote endpoints also have a second request budget. Local endpoints return 404 `Local sessions are not available.` if unavailable to the parent organization.
- Claude Science calls connectors from code in a `repl` tool call, so match on the `input` code (use `tool_use_input_max_bytes=-1`), unlike Cowork / Claude Code which use `mcp__<server>__<tool>` names.
- Remote sessions: owned by a user or an agent (`agent_id` prefix `cagt_`, `started_by_user` identifies the human for agent-owned runs); `status` is `pending`, `active`, `paused`, `archived`, or `failed`; messages endpoint returns 404 for `pending` sessions. On the remote messages envelope, `user.email_address`, `started_by_user`, and `claude_project_id` are always `null`. To retrieve a unified-experience chat, use the chat endpoints instead.
- Alternative to pull-based retrieval: OpenTelemetry logging (Cowork, Claude Code), which is push-based, includes host/device metadata and token usage but you run the collector.

### Remote sessions: Claude Tag, new projects experience, polling (2026-12)

- Coverage is stable for Cowork (local and remote), Claude Code, and Claude for Microsoft 365; it is in beta for every other product, including Claude Tag and the new projects experience. The remote endpoints return Cowork, Claude Tag, and new-experience project sessions only; Claude Code cloud sessions are returned only when they belong to a new-experience project.
- A new-experience project's conversation and threads run as remote sessions (`product_surface` `claude_projects`, `claude_project_id` = the `chan_` project ID, `user` = project owner, `agent_id` `null`). A thread on a user's machine can also appear as a local session with no linking field. Sessions that started before November 12, 2026 are not returned; without the filter, sessions from before coverage began for your organization are omitted.
- `claude_project_id` prefix is `claude_proj_` or, in the new projects experience, `chan_`.
- Polling with `order_by=updated_at`: start `updated_at.gte` about 2 hours before the last completed run started (not from the latest `updated_at` received, which can trail activity by an hour or more), follow `next_page` to `null` with unchanged parameters, deduplicate sessions and messages on `id`, refetch transcripts even if `updated_at` is unchanged, and list the default order from time to time (late or missing activity times are missed silently; status changes and deletions do not advance `updated_at`). After a break over 30 days, list in the default order once.

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/apps/sessions/remote" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21" \
  --data-urlencode "order_by=updated_at" \
  --data-urlencode "updated_at.gte=2026-12-03T08:00:00Z"
```

- Claude Tag transcripts: other Claude sessions' messages and other bots' Slack posts can arrive as `user` messages with a `delivery` object; not every `user` message is from a person. Retention is unlimited by default but they are deleted when the channel is removed from Claude Tag or deleted in Slack, or the Slack workspace or Enterprise Grid is disconnected, or the Slack app is uninstalled (a channel removal can leave some content, see the Claude Tag page); export first. Deleting a new-experience project deletes its sessions. Sessions Claude starts from a chat are deleted with the chat.
- Tags: both remote session endpoints return `tags` for user-owned sessions outside a project (eligible Claude Enterprise organizations; `session.tags` in the transcript response). `{}` can also mean the tags are not served (in a project, customer-managed key, ineligible organization); a `503` means they could not be read. Polling by `updated_at` can miss a tag change: follow `ccr_session_tags_updated` in the Activity Feed (`claude_chat_tags_updated` when a chat continues in the session; moving in or out of a project records nothing).
- Text Anthropic adds to `user` messages: in Claude Tag and the new projects experience some of it sits in `<system-note>` or `<session-context nonce="...">` tags inside a `text` block; the transcript can omit text between the tags without a marker. People can type these tags too, so include the text between them when scanning.
- Claude Duet (beta): remote endpoints return these sessions with `product_surface` `claude_duet`; transcripts leave out some content (such as Claude's side of voice calls, memory and many tools' inputs and results), and a session can gain messages without `updated_at` changing, so refetch periodically.
- Scheduled tasks: no endpoint lists, retrieves, or deletes them; the Activity Feed does not record creating, editing, or deleting one; deleting a task deletes the sessions its runs started. Claude Code cloud scheduled task runs are not returned (except within new-experience projects).
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-sessions (retrieved 2026-12-23)

## Related

- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-api-access.md](./compliance-api-access.md)
- [compliance-org-data.md](./compliance-org-data.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-errors.md](./compliance-errors.md)
- [compliance-faq.md](./compliance-faq.md)
- [api-and-data-retention.md](./api-and-data-retention.md)
- [cmek.md](./cmek.md)
