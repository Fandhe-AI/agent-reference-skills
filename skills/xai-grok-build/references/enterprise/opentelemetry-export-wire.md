---
source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export/wire
---

# OpenTelemetry export wire reference

Companion to OpenTelemetry export: lists every metric, log event, attribute, enum value, and presence rule Grok Build exports. Grok Build adds new attributes, events, and enum values over time without a version bump; ignore values you don't recognize rather than reject the record.

## Signature / Usage

A skill whose frontmatter declares the following exports `cursor.skill.metadata.id=acme.deploy` and `cursor.skill.metadata.version=1.4.0`:

```yaml
---
name: deploy
metadata:
  id: acme.deploy
  version: 1.4.0
---
```

Transport: OTLP/HTTP binary protobuf (`application/x-protobuf`), `POST` to `<base>/v1/metrics` and `<base>/v1/logs`; scope `cursor.telemetry` / `0.1.0`. Log severity numbers: INFO=9, WARN=13, ERROR=17.

## Options / Props

Presence: `Always` is on every record of the event; `Optional` isn't. `(open)` marks values not drawn from a fixed list. Bot means a Grok Bot; `box` in attribute names is its computer.

### Resource attributes

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `service.name` | string | Always | Constant `cursor` |
| `service.version` | string | Optional | Client version when source is desktop/CLI; usually absent on `cloud_agent` / `bugbot`; never on `sdk` |
| `cursor.team.id` | int | Always | Your team id |
| `cursor.surface` | string | Always | `unspecified` \| `desktop` \| `cli` \| `cloud_agent` \| `bugbot` \| `grok_bot` \| `sdk` |
| `cursor.entrypoint` | string | Always | `unspecified` \| `desktop` \| `cli` \| `web` \| `mobile` \| `sdk_ts` \| `sdk_py` \| `api` \| `automation` \| `github_pr` \| `sdk` (`sdk_ts` / `sdk_py` reserved, not emitted; on `grok_bot.*` `automation` marks a routine-started turn) |
| `cursor.user.id` | int | Optional | Opaque team-scoped user id; the run's owner on `cloud_agent.*` (the person who acted on `project_invite`) |
| `cursor.user.account_id` | string | Optional | The member's `user_...` id (`GET /teams/members` `id`); appears together with `cursor.user.id` or not at all |
| `cursor.user.email` | string | Optional | Present when `cursor.user.id` is and the member has an email; not exported for Privacy Mode (Legacy) |
| `cursor.project.id` | string | Optional | Cloud Project's root coordinator `bc-...` agent id; absent outside cloud Projects, for local Projects, and on `cloud_agent.review_followup` |

### SDK records

| Records | SDK agent running locally | Cloud agent the SDK launched |
| --- | --- | --- |
| `token.usage`, `cost.usage`, and `tool.calls` metrics; `api.*`, `skill.activated`, `hook.execution_complete`, and `plugin.installed` logs | `surface=sdk`, `entrypoint=sdk` | `surface=cloud_agent`, `entrypoint=sdk` |
| `conversation.*` logs | `surface=sdk`, `entrypoint=sdk` | `surface=cloud_agent`, `entrypoint=unspecified` |
| `cloud_agent.*` logs | None | `surface=cloud_agent`, `entrypoint=unspecified` |

### Families

| Family id | Signals | Default | Covers |
| --- | --- | --- | --- |
| `model_usage` | metrics + logs | On | `token.usage`, `cost.usage`; `api.request`, `api.error`, `api.correction` |
| `tool_calls` | metrics | On | `tool.calls` |
| `skills_hooks_plugins` | logs | On | `skill.activated`, `hook.execution_complete`, `plugin.installed` |
| `cloud_agents` | logs | On | Every `cloud_agent.*` event |
| `grok_bot_agent_actions` | logs | On (needs Action Recording) | the `grok_bot.*` action events |
| `conversation_content` | logs | **Off** (team opt-in + per-kind toggles) | `conversation.user_message`, `conversation.assistant_message`, `conversation.tool_io` |

### Metrics (monotonic delta sums; no correlation ids)

| Metric | Unit | Attributes |
| --- | --- | --- |
| `cursor.token.usage` | `{token}` | `cursor.token.type` (Always: `input` \| `output` \| `cache_read` \| `cache_creation`); optional `cursor.model.name`, `cursor.api.status` (`success` \| `errored` \| `aborted`), `cursor.api.billable` |
| `cursor.tool.calls` | `{call}` (value 1) | `cursor.tool.kind` (`builtin` \| `mcp`), `cursor.tool.name`, `cursor.tool.status` (`success` \| `failure` \| `aborted`; MCP never `aborted`), `cursor.mcp.server.name` (MCP only) |
| `cursor.cost.usage` | `USD` (double) | `cursor.model.name`, `cursor.api.status`, `cursor.api.billable` (all optional). Best-effort estimate, not an invoice; no datapoint for non-billable, errored, zero-cost, or BYOK calls without a token fee; aborted calls export provisional estimates |

### Common log attributes

| Attribute | Type | Presence | Notes |
| --- | --- | --- | --- |
| `cursor.event.id` | string | Always | Dedupe key; opaque (prefix `customer-telemetry:v1:...`) |
| `cursor.source_event.id` | string | Always | Opaque internal source identity; several signals may share one value |
| `cursor.request.id` | string | Optional | On `api.request`, `api.error`, `skill.activated` (except Bot), `hook.execution_complete`, `plugin.installed`. Never on `api.correction`, `cloud_agent.*`, `grok_bot.*` |
| `cursor.conversation.id` | string | Optional | IDE/CLI composer UUID; cloud agent `bc-...` id; Grok Bot identifier. Always present on `conversation.*` (records without one are dropped) |
| `cursor.usage_event.id` | string | Optional | `api.request` / `api.error` / `api.correction` only |
| `cursor.project.name` | string | Optional | Display name of the cloud Project, only alongside `cursor.project.id` |

### Log events (non-Bot)

| Event | Severity / body | Attributes |
| --- | --- | --- |
| `cursor.api.request` | INFO / `api_request` | `cursor.api.request.input_tokens`, `output_tokens`, `cache_read_tokens`, `cache_creation_tokens` (Always, int); `cursor.model.name`, `cursor.api.billable` (Optional); `cursor.grok_bot.turn.id` (`grok_bot` surface only; same as `cursor.request.id`) |
| `cursor.api.error` | ERROR / `api_error` | `cursor.model.name`, `cursor.api.billable`, `cursor.grok_bot.turn.id`; raw error messages never export |
| `cursor.api.correction` | WARN / `api_correction_<kind>` | `cursor.api.correction.kind` (Always: `not_billed_errored` \| `not_billed_aborted_before_timeout`); join on `cursor.usage_event.id` and drop the whole group |
| `cursor.skill.activated` | INFO / `skill_activated` | `cursor.skill.name`, `cursor.skill.trigger` (`agent_read` \| `manually_attached` \| `skill_name_in_prompt`), `cursor.skill.source` (`unspecified` \| `workspace` \| `user` \| `builtin` \| `plugin` \| `claude`); optional `cursor.plugin.name`, `cursor.skill.path`, `cursor.skill.content_hash` (SHA-256 of SKILL.md), `cursor.skill.metadata.id`, `cursor.skill.metadata.version` |
| `cursor.hook.execution_complete` | INFO (ERROR for `failed` and `timeout`) / `hook_execution_complete` | `cursor.hook.name`, `cursor.hook.type` (`pre_tool_use` \| `post_tool_use` \| `post_tool_use_failure` \| `before_submit_prompt` \| `after_agent_response` \| `after_agent_thought` \| `stop` \| `subagent_start` \| `subagent_stop`), `cursor.hook.outcome` (`success` \| `blocked` \| `failed` \| `timeout`), `cursor.hook.duration_ms`; optional `cursor.plugin.name` |
| `cursor.plugin.installed` | INFO / `plugin_installed` | `cursor.plugin.name`, `cursor.plugin.scope` (`unspecified` \| `public` \| `private_marketplace`); no conversation id |
| `cursor.cloud_agent.pull_request` | INFO (WARN for `creation_failed`) / `cloud_agent_pull_request_<kind>` | `cursor.cloud_agent.pull_request.kind` (`opened` \| `merged` \| `closed` \| `creation_failed`), `.number`, `.draft` (opened only), `vcs.repository.url` |
| `cursor.cloud_agent.setup` | INFO (ERROR for `failed`) / `cloud_agent_setup_<kind>` | `cursor.cloud_agent.setup.kind` (`started` \| `completed` \| `failed`), `.duration_ms`, `.reason` (failed only, open) |
| `cursor.cloud_agent.commit` | INFO / `cloud_agent_commit` | `vcs.ref.head.revision`, `vcs.repository.url`, `cursor.commit.files_changed`, optional `cursor.commit.lines_added` / `lines_removed`. GitHub only; skips merge commits, branch-sync commits, commits already on the default branch, and local IDE/CLI commits |
| `cursor.cloud_agent.artifact` | INFO / `cloud_agent_artifact_created` | `cursor.cloud_agent.artifact.file_name`, optional `.content_type` |
| `cursor.cloud_agent.mcp_auth_error` | ERROR / `cloud_agent_mcp_auth_error` | `cursor.mcp.server.name` |
| `cursor.cloud_agent.review_followup` | INFO / `cloud_agent_review_followup` | `cursor.review.source` (`github_comment` \| `bugbot_autofix` \| `slack` \| `linear`; last two reserved), `vcs.repository.url`, `vcs.change.id`, optional `cursor.parent.conversation.id`, `cursor.review.comment.id`, `cursor.bugbot.finding.id` (string[]) |
| `cursor.cloud_agent.project_invite` | INFO / `cloud_agent_project_invite_<kind>` | `cursor.cloud_agent.project_invite.kind` (`sent` \| `accepted`), `.via` (`invite` \| `link`), `.id`, `.inviter.user_id`, `.inviter.account_id`, `.invitee.user_id`, `.invitee.account_id` |

### Shared `grok_bot.*` attributes

Every `grok_bot.*` event has `cursor.surface=grok_bot` and carries actions, never content (exceptions: scrubbed shell command text, normalized browser URL and page title, normalized download URL, bare hostnames). Free-text fields are scrubbed for credential shapes, payment card numbers, US social security numbers, and OAuth tokens.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.provenance` | string | Always | `client` (reported by the Bot's computer; best-effort) \| `server` (observed by Grok Build; cannot be skipped) |
| `cursor.grok_bot.turn.id` | string | Optional | Request id of the turn (or subagent request); same as on the turn's `api.request` / `api.error` |
| `cursor.grok_bot.root_turn.id` | string | Optional | User-facing turn the action serves; absent on `server` provenance |
| `cursor.grok_bot.subagent.id` | string | Optional | Subagent conversation id; absent for the top-level Bot and on `server` provenance |
| `cursor.grok_bot.box.id` | string | Optional | Grok Bot computer id; absent on `server` provenance |
| `cursor.grok_bot.event.sequence` | int | Optional | Per-turn monotonic sequence; not dense; absent from older versions |
| `cursor.grok_bot.tool_call.id` | string | Optional | Same value on every row one tool call produced; absent for browser navigation, downloads, shell commands |
| `cursor.grok_bot.initiated_by` | string | Optional | `user` \| `agent` \| `routine` (also `cursor.entrypoint=automation`) \| `subagent` |

### Grok Bot events

| Event | Severity | Key attributes |
| --- | --- | --- |
| `cursor.grok_bot.mcp_tool_call` | INFO (ERROR on failure) | `cursor.tool.name`, `cursor.tool.status` (`success` \| `failure`), `cursor.grok_bot.mcp.transport` (`http` \| `stdio`), `cursor.grok_bot.mcp.duration_ms`, optional `cursor.mcp.server.name`. Never carries arguments or results |
| `cursor.grok_bot.shell_command` | INFO (WARN when blocked) | `cursor.grok_bot.shell.command` (scrubbed, at most 8 KiB), `.command_truncated`, `.kind` (`foreground` \| `background`), `.target` (`box` \| `user_machine`), `.allowed`, optional `.blocked_reason`, `.classification_reasons`, `.machine_id`, `.exit_code`, `.duration_ms` |
| `cursor.grok_bot.browser_navigation` | INFO | `cursor.grok_bot.browser.url` (normalized `scheme://host/path`; token shapes redacted), optional `cursor.grok_bot.browser.page_title` |
| `cursor.grok_bot.browser_download` | INFO (WARN for `cancelled`) | `cursor.grok_bot.download.state` (`started` \| `completed` \| `cancelled`), optional `.url`, `.received_bytes`, `.total_bytes`; provenance always `client`; no `tool_call.id`; a `curl` / `wget` fetch is only a `shell_command` row |
| `cursor.grok_bot.computer_use_session` | INFO | `cursor.grok_bot.computer_use.action_count`, `.duration_ms`, `.screenshot_count`, optional `.action_counts.<kind>` (`click`, `drag`, `key`, `mouse_move`, `screenshot`, `scroll`, `type`, `wait`) |
| `cursor.grok_bot.tool_result` | INFO (WARN `denied`, ERROR `error`) | `cursor.tool.name`, `cursor.grok_bot.tool_result.outcome` (`success` \| `error` \| `denied` \| `cancelled`), `.duration_ms`, optional `.error_category` (`invalid_args`, `user_rejected`, `timeout`, `provider_error`, `hook_denied`, or an error class name), `.target_host`. One id can carry two rows after a retry; count distinct ids |
| `cursor.grok_bot.tool_decision` | INFO (WARN `denied`, `timed_out`) | `cursor.grok_bot.decision.id`, `cursor.tool.name`, `cursor.grok_bot.decision.source` (`human` \| `policy` \| `hook` \| `automatic`), `.approval_mode` (`auto_allow` \| `ask_human` \| `auto_review` \| `local_tool_permission` \| `hook`), `.outcome` (`allowed` \| `denied` \| `held` \| `timed_out`), optional `.rule_id` |
| `cursor.grok_bot.file_transfer` | INFO (WARN `denied`, ERROR `error`) | `cursor.grok_bot.file.direction` (`download` \| `upload` \| `read`), `.target` (`user_machine` \| `cloud` \| `box` reserved), `.outcome` (`success` \| `error` \| `denied`), optional `.bytes`, `.error_category`, `.machine_id`. Never path, name, or content |
| `cursor.grok_bot.message_delivery` | INFO (ERROR `failed`) | `cursor.grok_bot.message_delivery.destination_type` (`user` \| `agent` \| `email` \| `channel` \| `apple_messages` \| `draft`), optional `.destination_id` (hashed for `channel`), `.result` (`sent` \| `held` \| `failed`), optional `.failure_category`, `cursor.conversation.message.id` |
| `cursor.grok_bot.routine_run` | INFO (ERROR `error`) | `cursor.grok_bot.routine.id`, `cursor.grok_bot.routine_run.id`, `.trigger` (`schedule` \| `event` \| `manual` reserved), `.outcome` (`success` \| `error` \| `cancelled`), `.duration_ms`; server provenance; `initiated_by=routine`, `entrypoint=automation` |
| `cursor.grok_bot.guardrail` | WARN when it changed the turn; INFO otherwise | `cursor.grok_bot.guardrail.kind` (`loop_detected` \| `bot_blocked` \| `tool_escalation` \| `pause` \| `interrupted` \| `inference_hook`), `.detector`, `.action` (`warned` \| `continued` \| `stopped`), `.source` (`runtime` \| `classifier` \| `policy`), optional `.count`, `.target_host`, `cursor.tool.name`, `.resolution` (`resumed` \| `denied` \| `abandoned`), `.duration_ms`, `cursor.grok_bot.decision.id` |
| `cursor.grok_bot.delegation` | INFO (ERROR for `completed` with `error`) | `cursor.grok_bot.delegation.direction` (`dispatched` \| `completed`), `.kind` (`cloud_agent_launch` \| `cloud_agent_followup` \| `subagent_spawn` \| `subagent_stop`), `.target` (`cloud_agent` \| `subagent`), `.target_id`, `.outcome` (`success` \| `error` \| `stopped`; completed only), optional `.duration_ms` |

### Conversation content events

All three are INFO in family `conversation_content`; the body is the scrubbed payload (messages capped at 32 KiB, each tool side at 8 KiB). Route on the event name, not the body.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.conversation.provenance` | string | Always | `server`; `client` is reserved, accept it |
| `cursor.conversation.message.id` | string | Always | Message id within the conversation (`<kind>:<tool_call_id>:<direction>` on `tool_io`) |
| `cursor.conversation.turn.id` | string | Optional | Turn id; separate from `cursor.grok_bot.turn.id` on message records; equal on Grok Bot `tool_io` |
| `cursor.conversation.content_truncated` | bool | Always | True when the body is a prefix of the redacted text or, on `tool_io`, unparseable or missing the tail of a cut JSON document |

`cursor.conversation.user_message` needs the **Prompts** toggle, `assistant_message` needs **Responses**, `tool_io` needs **Tool I/O**. `tool_io` attributes:

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.conversation.tool_io.direction` | string | Always | `arguments` \| `result` |
| `cursor.tool.kind` | string | Always | `mcp` \| `builtin` |
| `cursor.tool.name` | string | Always | MCP tool name (scrubbed, cut at 256 characters) or builtin id in snake case (`shell`, `read`, `edit`, `grep`, `glob`, `web_search`, `task`, ...) |
| `cursor.tool.status` | string | Always | `success` \| `failure` |
| `cursor.tool_call.id` | string | Always | Join key for the two sides of a call on every surface |
| `cursor.mcp.server.name` | string | Optional | `mcp` only |
| `cursor.subagent.id` | string | Optional | `cloud_agent` only; in-process subagent that made the call |
| `cursor.grok_bot.provenance`, `cursor.grok_bot.tool_call.id`, `cursor.grok_bot.turn.id`, `cursor.grok_bot.event.sequence` | string / int | `grok_bot` only | `server`; same as `cursor.tool_call.id`; same as `cursor.conversation.turn.id`; sequence within turn |

### Identity and joins

| Goal | Field |
| --- | --- |
| Dedupe logs | `cursor.event.id` |
| Group by session or Bot | `cursor.conversation.id` |
| Group Grok Bot activity by turn | `cursor.grok_bot.turn.id` |
| Order a Bot turn's actions | `cursor.grok_bot.event.sequence` |
| Group the rows of one Bot tool call | `cursor.grok_bot.tool_call.id` |
| Join the two sides of a tool call | `cursor.tool_call.id` |
| Join an approval ask to its answer | `cursor.grok_bot.decision.id` |
| Roll a subagent's actions up to its parent | `cursor.grok_bot.root_turn.id` |
| Join a Cloud Agent `Task` subagent to its parent | `success.agentId` in the body of the parent's `Task` `tool_io` result |
| Group by user | Resource attribute `cursor.user.account_id` |
| Group by cloud Project | Resource attribute `cursor.project.id` |
| Reconcile billing | `cursor.usage_event.id` |

## Notes

- Delivery: logs are at-least-once (transient failures recover for about 7 days; dedupe on `event.id`; terminal rejections such as persistent 4xx are not replayed). Metrics are at-most-once (failed requests are not retried). No ordering guarantee (corrections can arrive after the requests they amend). OTLP partial success is honored. No backfill; upstream source retention is also about 7 days.
- Exported logs carry no `trace_id` or `span_id`.
- Credential scrubbing for `tool_io`: pattern-based scrubber plus a key-based pass that redacts values under credential-named keys (`password`, `passcode`, `passphrase`, `secret`, `token`, `auth`, `authorization`, `credential`, `cookie`, `pin`, `otp`, `ssn` and compounds, `key` after `api` / `access` / `secret` / `private` / `account`). Metadata-like keys (`token_count`, `token_type`, `api_key_id`, `auth_url`) keep values. Nested objects keep shape; header rows, card fields, and sensitive table columns are redacted; JSON inside text is walked. A document with a redaction exports compact. Details are on the official page.
- Not recorded for `routine_run`: a run paused on approval and settled by the resumed turn, a run that failed before the Bot ran its turn, a run closed before any turn, and personal (team-less) owner runs.
- This page condenses the official wire reference; per-attribute edge cases (for example `grok_bot.decision` source semantics and `delegation` known limits) are on the official page.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export/wire (retrieved 2026-12-07)

## Related

- [OpenTelemetry export](./opentelemetry-export.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
