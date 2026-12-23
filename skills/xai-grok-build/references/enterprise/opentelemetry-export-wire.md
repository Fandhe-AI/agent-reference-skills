---
source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export/wire
---

# OpenTelemetry export wire reference

Companion to [OpenTelemetry Export](./opentelemetry-export.md). This page lists every metric, log event, attribute, enum value, and presence rule Grok Build exports.

Grok Build adds new attributes, events, and enum values over time without a version bump. Build your pipeline to ignore values it doesn't recognize rather than reject the record. Grok Build gives explicit notice before it renames or removes anything.

How to read the tables:

- **Presence** says when an attribute appears. `Always` is on every record of the event. `Optional` isn't on every record, so your pipeline shouldn't require it. The notes say when it appears, where that's defined.
- **(open)** marks a value that isn't drawn from a fixed list, such as a customer-defined name.
- **Bot** means a Grok Bot. Its **computer** (`box` in attribute names) is the Grok Bot computer the Bot works on. A **card** is the approval card a person answers.

## Signature / Usage

### Transport and scope

- OTLP/HTTP binary protobuf (`application/x-protobuf`), `POST`
- Endpoints: `<base>/v1/metrics` and `<base>/v1/logs`
- Scope: `cursor.telemetry` / `0.1.0`

### Resource attributes

One resource per (team, user, surface, entrypoint, surface version, Project) grouping.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `service.name` | string | Always | Constant `cursor` |
| `service.version` | string | Optional | Client version when source is desktop/CLI; usually absent on `cloud_agent` / `bugbot`; never on `sdk` |
| `cursor.team.id` | int | Always | Your team id |
| `cursor.organization.id` | int | Optional | Your organization's id. Only on [`security_events`](#cursorsecurityingress_ip_allowlistdeny) records, and only when an organization IP allowlist your team inherits made the decision. Delivered only to the team destination named by `cursor.team.id` |
| `cursor.surface` | string | Always | `unspecified` \| `desktop` \| `cli` \| `cloud_agent` \| `bugbot` \| `grok_bot` \| `sdk`<br>`sdk` is the [Grok Build SDK](#sdk-records) running an agent locally. An agent the SDK launched in the cloud exports `cloud_agent` |
| `cursor.entrypoint` | string | Always | `unspecified` \| `desktop` \| `cli` \| `web` \| `mobile` \| `sdk_ts` \| `sdk_py` \| `api` \| `automation` \| `github_pr` \| `sdk`<br>On `grok_bot.*` records, `automation` marks a turn a routine started (`cursor.grok_bot.initiated_by=routine`). SDK traffic exports `sdk`; `sdk_ts` and `sdk_py` are reserved and not emitted today, because the SDK doesn't report its language. See [SDK records](#sdk-records) |
| `cursor.user.id` | int | Optional | Opaque team-scoped user id when the source has one. On `cloud_agent.*` logs it is the run's owner, except on `cloud_agent.project_invite`, where it is the person who acted, and on `cloud_agent.environment_build`, where it is the person who started, cancelled, or activated the build. A run started with a team API key or a service account has no owner and carries no user attributes. Your pipeline shouldn't require it. |
| `cursor.user.account_id` | string | Optional | The member's `user_...` id, the value `GET /teams/members` on the [Admin API](https://docs.grok.com/build/agents-window/account/teams/admin-api#get-team-members) returns as `id`. A record carries both this and `cursor.user.id` or neither. |
| `cursor.user.email` | string | Optional | The member's email. Present when `cursor.user.id` is present and the member has an email. Not exported for teams on Privacy Mode (Legacy). Your pipeline shouldn't require it. |
| `cursor.project.id` | string | Optional | Present when the emitting agent belongs to a cloud Project: the root coordinator's `bc-...` agent id, the value the Agents API returns as that agent's `id`. The same for the coordinator and every agent in its tree (workers, subagents, side chats), and stable across renames. Absent for agents outside a cloud Project, for local Projects, and on `cloud_agent.review_followup`. Delivered only to the team that owns the Project. Which agents count as in a cloud Project may widen, so don't rely on absence. A resource attribute, so metrics carry it as a dimension |

#### SDK records

Which `cursor.surface` and `cursor.entrypoint` a record from the Grok Build SDK carries depends on where the agent ran and which family the record is in:

| Records | SDK agent running locally | Cloud agent the SDK launched |
| --- | --- | --- |
| `token.usage`, `cost.usage`, and `tool.calls` metrics; `api.*`, `skill.activated`, `hook.execution_complete`, and `plugin.installed` logs | `surface=sdk`, `entrypoint=sdk` | `surface=cloud_agent`, `entrypoint=sdk` |
| `conversation.*` logs | `surface=sdk`, `entrypoint=sdk` | `surface=cloud_agent`, `entrypoint=unspecified` |
| `cloud_agent.*` logs | None | `surface=cloud_agent`, `entrypoint=unspecified` |

### Families

Family ids match the toggles in Team Settings. The families below are on by default for a new destination, except `conversation_content` and `security_events`. `conversation_content` stays off until the team opts in and the destination turns on the toggle for each kind; see [Conversation content](#conversation-content). `security_events` stays off until you turn on **Security events** for the destination. `auto_enable_new_families` never turns it on, because its records can carry the caller's IP address and your organization id.

| Family id | Signals | Default | Covers |
| --- | --- | --- | --- |
| `model_usage` | metrics + logs | On | `token.usage`, `cost.usage`; `api.request`, `api.error`, `api.correction` |
| `tool_calls` | metrics | On | `tool.calls` |
| `skills_hooks_plugins` | logs | On | `skill.activated` (every surface, Grok Bot included), `hook.execution_complete`, `plugin.installed` |
| `cloud_agents` | logs | On | Every `cloud_agent.*` event |
| `grok_bot_agent_actions` | logs | On (needs Action Recording) | `grok_bot.mcp_tool_call`, `grok_bot.shell_command`, `grok_bot.browser_navigation`, `grok_bot.browser_download`, `grok_bot.computer_use_session`, `grok_bot.tool_result`, `grok_bot.tool_decision`, `grok_bot.file_transfer`, `grok_bot.message_delivery`, `grok_bot.routine_run`, `grok_bot.voice_call`, `grok_bot.guardrail`, `grok_bot.delegation` |
| `conversation_content` | logs | **Off** (team opt-in + per-kind destination toggles) | `conversation.user_message`, `conversation.assistant_message`, `conversation.tool_io` |
| `security_events` | logs | **Off** (explicit enable only) | `security.ingress_ip_allowlist.deny` |

The `grok_bot_agent_actions` family, and `skill.activated` when a Bot emits it, carry Action Recording data. They flow only after a team admin turns on **Action Recording** on the [Grok Bot page](https://grok.com/dashboard/grok-bot) of the dashboard. Privacy Mode (Legacy) forces recording off.

### Metrics

All metrics are monotonic sums. Each destination's **Metrics temporality** setting picks how they're sent: **Delta**, the default, or **Cumulative**. Datadog's OTLP intake requires delta. Grafana Cloud, Prometheus, and Mimir reject delta sums, so choose cumulative for them. Correlation ids are on logs only, never on metric datapoints.

A series is the resource, the metric name, and the exact set of datapoint attributes. Both temporalities send the same names, units, and series.

- **Delta:** each datapoint is a change. To get totals, sum the deltas per series. Windows for one series can overlap across flushes.
- **Cumulative:** each datapoint is the series' running total since its `startTimeUnixNano`. A point is sent only for a series that changed since the last export, and `timeUnixNano` increases strictly per series. When an export fails, a later export of the series still carries its increments. A restart or deploy of the export worker, the series moving to another export worker, a change to the destination's delivery settings, or the destination's series budget dropping an idle series starts the series again from zero with a new `startTimeUnixNano`: a counter reset in OTLP terms. Increments not yet sent at a reset are lost.

#### `cursor.token.usage`

- **Unit:** `{token}`
- **Family:** `model_usage`

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.token.type` | string | Always | `input` \| `output` \| `cache_read` \| `cache_creation` |
| `cursor.model.name` | string | Optional | Requested public model after routed-intent collapse (`auto:` to `Auto`, `thinking:` to `Thinking`, `pro:` to `Pro`, `premium:` to `Premium`; else pass-through). Absent on bugbot or when the source had no model. |
| `cursor.api.status` | string | Optional | `success` \| `errored` \| `aborted` |
| `cursor.api.billable` | bool | Optional | |

#### `cursor.tool.calls`

- **Unit:** `{call}`
- **Family:** `tool_calls`
- **Value:** `1` per completed tool call

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.tool.kind` | string | Always | `builtin` \| `mcp` |
| `cursor.tool.name` | string | Always | Builtin id (e.g. `read`, `shell`) or customer MCP tool name (open) |
| `cursor.tool.status` | string | Always | `success` \| `failure` \| `aborted` (MCP never reports `aborted`) |
| `cursor.mcp.server.name` | string | MCP only | Customer-defined server display name (open) |

#### `cursor.cost.usage`

- **Unit:** `USD` (double)
- **Family:** `model_usage`

A best-effort cost estimate at event time, **not an invoice**. `cursor.api.correction` can amend it. For BYOK (bring your own key), it's the Grok Build Token Rate only, not provider spend.

Calls with no Grok Build-billed cost emit no datapoint rather than a zero: non-billable calls, errored calls (never charged), zero-cost calls, and BYOK or request-priced calls with no Grok Build token fee. Aborted calls do export their provisional estimate, with `cursor.api.status=aborted`; those are the points most likely to be corrected later.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.model.name` | string | Optional | Same collapse rules as `token.usage` |
| `cursor.api.status` | string | Optional | `success` \| `errored` \| `aborted` |
| `cursor.api.billable` | bool | Optional | |

### Log events

Severity numbers: INFO=9, WARN=13, ERROR=17.

Each event lists its severity, its body, and its family. The body is a constant event name on every event except `conversation.*`.

#### Common log attributes

| Attribute | Type | Presence | Notes |
| --- | --- | --- | --- |
| `cursor.event.id` | string | Always | **Dedupe key.** Opaque. Deterministic across retries, worker restarts, and Grok Build Kafka replay. Prefix `customer-telemetry:v1:...` is stable; treat the whole string as opaque. |
| `cursor.source_event.id` | string | Always | Opaque internal source identity. Several signals may share one value. |
| `cursor.request.id` | string | Optional | On `api.request`, `api.error`, `skill.activated` (except Bot activations), `hook.execution_complete`, `plugin.installed`, and `security.ingress_ip_allowlist.deny` when the request had one. Never on `api.correction`, `cloud_agent.*`, or `grok_bot.*`. Not reliably present on `conversation.*`, so don't join on it there. |
| `cursor.conversation.id` | string | Optional | IDE/CLI: composer UUID. Cloud agent: customer-visible `bc-...` agent id. Grok Bot (`grok_bot.*`, and any log with `cursor.surface=grok_bot`): the identifier for the Bot. That value is the Bot's conversation id. Join key for session reconstruction across api, skill/hook, cloud\_agent, grok\_bot, and conversation logs. Always present on `conversation.*`: a content record without one is dropped rather than exported. |
| `cursor.usage_event.id` | string | Optional | `api.request` / `api.error` / `api.correction` only. Request-grain key against Grok Build usage and billing exports. |
| `cursor.project.name` | string | Optional | The cloud Project's display name, only alongside a resource `cursor.project.id`. On `api.*`, `skill.activated`, `hook.execution_complete`, `plugin.installed`, `cloud_agent.*`, and `conversation.*` records from cloud Project runs. Never on `grok_bot.*`, Bot `skill.activated`, or `cloud_agent.review_followup`. The root coordinator's name, never a worker's own. A rename shows from the next turn or event on; earlier records keep the earlier name. Customer-authored or model-generated free text, secret-scrubbed (open). A log attribute so that a rename doesn't split metric series |

#### `cursor.api.request`

- **Severity:** `INFO`
- **Body:** `api_request`
- **Family:** `model_usage`

| Attribute | Type | Presence | Notes |
| --- | --- | --- | --- |
| `cursor.api.request.input_tokens` | int | Always | |
| `cursor.api.request.output_tokens` | int | Always | |
| `cursor.api.request.cache_read_tokens` | int | Always | |
| `cursor.api.request.cache_creation_tokens` | int | Always | |
| `cursor.model.name` | string | Optional | |
| `cursor.api.billable` | bool | Optional | |
| `cursor.api.request.duration_ms` | int | `grok_bot` surface only, optional | The model call's wall time to the end of its response stream, when Grok Build timed the call. A call exported as several records carries it on the first only. Absent from older records. Never on other surfaces |
| `cursor.grok_bot.turn.id` | string | `grok_bot` surface only | Same value as `cursor.request.id`: the Bot turn that made the model call. Join on it to link the model call to the turn's `grok_bot.*` action records. A Grok Bot model call made outside a turn (avatar generation) carries an id here that joins to no action record. Never on other surfaces |

#### `cursor.api.error`

- **Severity:** `ERROR`
- **Body:** `api_error`
- **Family:** `model_usage`

Raw error messages never export. Grok Build plans to add low-cardinality kind and status attributes. Don't build on them until this page documents them.

| Attribute | Type | Presence | Notes |
| --- | --- | --- | --- |
| `cursor.model.name` | string | Optional | |
| `cursor.api.billable` | bool | Optional | |
| `cursor.grok_bot.turn.id` | string | `grok_bot` surface only | Same value as `cursor.request.id`; see `api.request` |

#### `cursor.api.correction`

- **Severity:** `WARN`
- **Body:** `api_correction_<kind>`
- **Family:** `model_usage`

A billing finalization: Grok Build retroactively did **not** bill the usage event. To correct your billing data, join on `cursor.usage_event.id` and drop the whole group. The record carries no `cursor.model.name` on purpose.

| Attribute | Type | Presence | Values |
| --- | --- | --- | --- |
| `cursor.api.correction.kind` | string | Always | `not_billed_errored` \| `not_billed_aborted_before_timeout` |

#### `cursor.skill.activated`

- **Severity:** `INFO`
- **Body:** `skill_activated`
- **Family:** `skills_hooks_plugins`

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.skill.name` | string | Always | Customer-authored (open) |
| `cursor.skill.trigger` | string | Always | `agent_read` \| `manually_attached` \| `skill_name_in_prompt` |
| `cursor.skill.source` | string | Always | `unspecified` \| `workspace` \| `user` \| `builtin` \| `plugin` \| `claude` |
| `cursor.plugin.name` | string | Optional | When the skill came from a plugin. Not exported for Grok Bot activations today |
| `cursor.skill.path` | string | Optional | Path to the skill's `SKILL.md`, never an absolute local path. Relative to the workspace root for a workspace skill (`.cursor/skills/deploy/SKILL.md`). For a skill outside every workspace root, a key `builtin:`, `user:`, `claude:`, `plugin:<plugin>/`, or `unknown:` followed by the path below the skills folder (`user:deploy/SKILL.md`). Omitted when the path can't be made portable |
| `cursor.skill.content_hash` | string | Optional | Lowercase hex SHA-256 of the full `SKILL.md` file, frontmatter included. Omitted when the whole file was not available at activation |
| `cursor.skill.metadata.id` | string | Optional | `metadata.id` from the `SKILL.md` frontmatter, when present. Customer-authored (open), up to 256 characters |
| `cursor.skill.metadata.version` | string | Optional | `metadata.version` from the `SKILL.md` frontmatter, when present. Customer-authored (open), up to 256 characters; a numeric version is exported as a string |

`cursor.skill.path`, `cursor.skill.content_hash`, and the `cursor.skill.metadata.*` pair identify which revision of a skill ran. They're attached in the IDE, CLI, and Cloud Agents for every trigger. Group by `cursor.skill.path` to follow one skill across edits, and by `cursor.skill.content_hash` or `cursor.skill.metadata.version` to compare revisions. For example, a skill whose frontmatter declares:

```yaml
---
name: deploy
metadata:
  id: acme.deploy
  version: 1.4.0
---
```

exports `cursor.skill.metadata.id=acme.deploy` and `cursor.skill.metadata.version=1.4.0`. The hash and the metadata come from the same copy of the file, so a record without `cursor.skill.content_hash` carries no `cursor.skill.metadata.*` either. Bot activations don't carry these attributes yet.

**Grok Bot activations:** a Bot reading a `SKILL.md` exports this same event with `cursor.surface=grok_bot`. Bot activations flow only when Action Recording is on.

- The record carries the [shared `grok_bot.*` attributes](#shared-grok_bot-attributes), so it joins the turn's other actions.
- `cursor.skill.name` is the skill's folder slug.
- `cursor.skill.trigger` is `agent_read` or `skill_name_in_prompt`. A skill invoked with `/` or `@` isn't recorded yet.
- `cursor.skill.source` is `builtin` for Grok Build-managed skills, `plugin` for installed plugin skills, and `user` for the Bot's own. Other skills classify as on every other surface.
- `cursor.grok_bot.tool_call.id` is the id of the Read that activated the skill. It joins that call's `tool_result` row.
- Bot activations carry `cursor.conversation.id` and never `cursor.request.id`.

#### `cursor.hook.execution_complete`

- **Severity:** `INFO`; `ERROR` for `failed` and `timeout`
- **Body:** `hook_execution_complete`
- **Family:** `skills_hooks_plugins`

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.hook.name` | string | Always | Customer-configured (open) |
| `cursor.hook.type` | string | Always | `pre_tool_use` \| `post_tool_use` \| `post_tool_use_failure` \| `before_submit_prompt` \| `after_agent_response` \| `after_agent_thought` \| `stop` \| `subagent_start` \| `subagent_stop` |
| `cursor.hook.outcome` | string | Always | `success` \| `blocked` \| `failed` \| `timeout` |
| `cursor.hook.duration_ms` | int | Always | |
| `cursor.plugin.name` | string | Optional | When the hook came from a plugin |

#### `cursor.plugin.installed`

- **Severity:** `INFO`
- **Body:** `plugin_installed`
- **Family:** `skills_hooks_plugins`
- **Conversation id:** none; an install isn't scoped to a conversation

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.plugin.name` | string | Always | Open |
| `cursor.plugin.scope` | string | Always | `unspecified` \| `public` \| `private_marketplace` |

#### `cursor.cloud_agent.pull_request`

- **Severity:** `INFO` for `opened`, `merged`, and `closed`; `WARN` for `creation_failed`
- **Body:** `cloud_agent_pull_request_<kind>`
- **Family:** `cloud_agents`
- **Conversation id:** the agent's `bc-...` id

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.cloud_agent.pull_request.kind` | string | Always | `opened` \| `merged` \| `closed` \| `creation_failed`; see the kinds below |
| `cursor.cloud_agent.pull_request.number` | int | `opened`, `merged`, `closed` | |
| `cursor.cloud_agent.pull_request.draft` | bool | `opened` only | Draft state at creation |
| `vcs.repository.url` | string | Optional on `opened`, `merged`, `closed`; never on `creation_failed` | The repository the pull request lives in, as `https://<host>[:port]/<path>`. For a multi-repo agent, it isn't necessarily the agent's primary repository. Credentials, query, fragment, and a trailing `.git` are stripped, the host and path are lowercased, and SSH forms (`git@host:path`, `ssh://`) are rewritten to `https`. Absent when the run has no repository URL or it does not normalize. An OpenTelemetry VCS semantic-convention name, outside the `cursor.` namespace (open) |

Kinds:

- `opened`: the agent created a pull request, including through an automation's open-PR action. Linking a pull request that already existed exports nothing.
- `merged`: the pull request merged.
- `closed`: the pull request closed without merging.
- `creation_failed`: the agent tried to open a pull request and creation failed.

`merged` and `closed` come from the forge's webhook for a pull request linked to the agent's run.

- **Dedupe:** `cursor.event.id` on `opened`, `merged`, and `closed` is deterministic per agent, repository, pull request number, and kind. A redelivered webhook or a retried creation dedupes. A pull request closed, reopened, and closed again carries the same `closed` id both times.
- **Not exported:** branch names, the pull request URL, and the head SHA.

#### `cursor.cloud_agent.setup`

- **Severity:** `INFO` for `started` and `completed`; `ERROR` for `failed`
- **Body:** `cloud_agent_setup_<kind>`
- **Family:** `cloud_agents`
- **Conversation id:** the agent's `bc-...` id

`setup` covers only a cloud agent's own install step. Environment builds never export it, even a build an agent started; a team environment's build exports [`cursor.cloud_agent.environment_build`](#cursorcloud_agentenvironment_build) instead.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.cloud_agent.setup.kind` | string | Always | `started` \| `completed` \| `failed` |
| `cursor.cloud_agent.setup.duration_ms` | int | Terminal kinds when present | `completed` / `failed` |
| `cursor.cloud_agent.setup.reason` | string | `failed` only | Open vocabulary (e.g. `install_command_failed`) |

#### `cursor.cloud_agent.commit`

- **Severity:** `INFO`
- **Body:** `cloud_agent_commit`
- **Family:** `cloud_agents`
- **Conversation id:** the agent's `bc-...` id

One record per commit a cloud agent pushes to its branch. Grok Build exports it when GitHub's push webhook first records the commit for the agent.

- **Hosts:** GitHub only, on github.com and GitHub Enterprise. Agents working in GitLab, Bitbucket, or other hosted repositories produce no commit records.
- **Skipped:** merge commits, branch-sync commits, commits already on the repository's default branch, and commits made locally in the IDE or CLI.
- **Dedupe:** `cursor.event.id` derives from the repository and the SHA, so a redelivered push of the same commit carries the same id.
- **Not exported:** branch names and commit messages.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `vcs.ref.head.revision` | string | Always | The full commit SHA. An OpenTelemetry VCS semantic-convention name, outside the `cursor.` namespace |
| `vcs.repository.url` | string | Always | The agent's repository as `https://<host>[:port]/<owner>/<repo>`. Credentials, query, fragment, and a trailing `.git` are stripped, the host and path are lowercased, and SSH forms are rewritten to `https`. An OpenTelemetry VCS semantic-convention name (open) |
| `cursor.commit.files_changed` | int | Always | Files the commit touched |
| `cursor.commit.lines_added` | int | Optional | Present exactly when `lines_removed` is. Counts come from GitHub's per-file diff stats for the commit. Both are absent when that lookup fails or returns no files, because the push payload's file lists carry no line counts |
| `cursor.commit.lines_removed` | int | Optional | Present exactly when `lines_added` is |

#### `cursor.cloud_agent.artifact`

- **Severity:** `INFO`
- **Body:** `cloud_agent_artifact_created`
- **Family:** `cloud_agents`
- **Conversation id:** the agent's `bc-...` id

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.cloud_agent.artifact.file_name` | string | Always | Open |
| `cursor.cloud_agent.artifact.content_type` | string | Optional | MIME |

#### `cursor.cloud_agent.mcp_auth_error`

- **Severity:** `ERROR`
- **Body:** `cloud_agent_mcp_auth_error`
- **Family:** `cloud_agents`
- **Conversation id:** the agent's `bc-...` id

An MCP server you connected rejected the run's credentials. That server's tool calls failed, and the run continued. It's an ERROR because only you can fix the integration. Alert on it to catch Automations and Cloud Agents silently losing an MCP server.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.mcp.server.name` | string | Always | Customer-defined server display name (open), e.g. `github`. Same value space as the `cursor.tool.calls` datapoint attribute. |

#### `cursor.cloud_agent.review_followup`

- **Severity:** `INFO`
- **Body:** `cloud_agent_review_followup`
- **Family:** `cloud_agents`
- **Conversation id:** the `bc-...` id of the agent that runs the follow-up

A review signal started a cloud agent run on an existing pull request. One record per started run. Two signals produce it today:

- A pull request comment, review, or review comment that mentions Grok Build. It follows up on the pull request's active agent, or starts a new agent when none can take it.
- [Bugbot Autofix](https://docs.grok.com/build/agents-window/bugbot#autofix), which starts an agent to fix Bugbot findings.

No comment, review, or finding text is exported.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.review.source` | string | Always | `github_comment` \| `bugbot_autofix` \| `slack` \| `linear` (`slack` and `linear` are reserved, not emitted today) |
| `vcs.repository.url` | string | Always | The http(s) repository URL with no credentials, query, fragment, trailing slash, or `.git` suffix, and with the host and path lowercased. An OpenTelemetry VCS semantic-convention name, outside the `cursor.` namespace (open) |
| `vcs.change.id` | string | Always | The pull request number, in decimal. An OpenTelemetry VCS semantic-convention name |
| `cursor.parent.conversation.id` | string | Optional | The `bc-...` id of the same team's cloud agent that opened the pull request (the earliest agent recorded against it). Absent when none is recorded, or when it is the agent in `cursor.conversation.id` |
| `cursor.review.comment.id` | string | `github_comment` only | The forge's id for the triggering comment, or for the review when a review submission triggered the run (open) |
| `cursor.bugbot.finding.id` | string\[] | `bugbot_autofix` only | One entry per Bugbot finding the run was started to fix (open) |

The resource carries `cursor.entrypoint=github_pr` for `github_comment` and `unspecified` otherwise.

#### `cursor.cloud_agent.project_invite`

- **Severity:** `INFO`
- **Body:** `cloud_agent_project_invite_<kind>` (`cloud_agent_project_invite_sent`, `cloud_agent_project_invite_accepted`)
- **Family:** `cloud_agents`
- **Conversation id:** `accepted` only, the `bc-...` id of the agent the join started for the person who joined

A member of a shared cloud Project invited a teammate (`sent`), or a teammate joined the Project by accepting an invite or opening the Project's share link (`accepted`). Projects can be shared only with members of the team that owns them, so both people are always members of your team.

- `sent`: one record per new invite. Inviting someone who already has a pending invite exports nothing.
- `accepted`: one record when a person clicks **Accept** on an invite, or joins through the share link, and their agent in the Project starts. A failed join exports nothing, and a retry that succeeds exports the record then. A member who joins without an invite or the link exports nothing. When the person has a pending invite and also opens the link, the record reads `via=invite`.

The resource `cursor.user.*` attributes name the person who acted: the inviter on `sent`, the person who joined on `accepted`. The resource carries `cursor.project.id` and the record carries `cursor.project.name`. No invite message, Project content, link, or email text is exported.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.cloud_agent.project_invite.kind` | string | Always | `sent` \| `accepted` |
| `cursor.cloud_agent.project_invite.via` | string | Always | `invite` \| `link`. `link` means the Project's share link let the person in, with no invite of theirs. `link` appears only on `accepted` |
| `cursor.cloud_agent.project_invite.id` | string | `via=invite` only | The invite's id, the same on its `sent` and `accepted` records. Join on it to pair them. A new invite after the person left the Project gets a new id (open) |
| `cursor.cloud_agent.project_invite.inviter.user_id` | int | `via=invite` only | The inviting member's user id, the same value space as `cursor.user.id`. Present whenever the record carries `cursor.user.id`. The share link doesn't record who shared it, so a link join has no inviter |
| `cursor.cloud_agent.project_invite.inviter.account_id` | string | `via=invite` only | The inviter's `user_...` Admin API id. Present exactly when `inviter.user_id` is |
| `cursor.cloud_agent.project_invite.invitee.user_id` | int | Optional | The invited member on `sent`, the person who joined on `accepted`. Present whenever the record carries `cursor.user.id` |
| `cursor.cloud_agent.project_invite.invitee.account_id` | string | Optional | That person's `user_...` Admin API id. Present exactly when `invitee.user_id` is |

A link join has no invite id, so its `cursor.event.id` is unique per join rather than per invite.

The resource carries `cursor.entrypoint=unspecified`.

#### `cursor.cloud_agent.environment_build`

- **Severity:** `INFO`; `ERROR` for `failed`, and for `install` with `step.outcome=failed`
- **Body:** `cloud_agent_environment_build_<kind>`
- **Family:** `cloud_agents`
- **Conversation id:** the `bc-...` id of the cloud agent that started the build, when one did

The lifecycle of a team environment's [Cloud Agent build](../cloud-agents/builds.md), the snapshot agents boot from. One record per lifecycle step, and every record of one build carries the same `cursor.cloud_agent.environment_build.id`. Builds of personal environments export nothing. Neither does a build that was never recorded: a recurring build skipped or denied before it started, a paused environment, or a refused trigger.

Kinds:

- `started`: the build started.
- `repo_clone`: one per repository the build checked out, after setup succeeds. A failed checkout fails the whole build, so it shows up as the `failed` record (`git_clone_failed` or `infra_error`), not as `repo_clone`.
- `install`: one per install command that exited.
- `succeeded`, `failed`, `cancelled`: the build finished. Each build records exactly one of the three.
- `activated`: a succeeded build was promoted to, or demoted from, the build new agents boot from. A build can be activated more than once. Promoting a build that is still in progress exports no `activated` record; its `succeeded` record reads `active=true` instead.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.cloud_agent.environment_build.kind` | string | Always | `started` \| `repo_clone` \| `install` \| `succeeded` \| `failed` \| `cancelled` \| `activated` |
| `cursor.environment.id` | string | Always | The environment's public id (open) |
| `cursor.cloud_agent.environment_build.id` | string | Always | The build id (open) |
| `cursor.cloud_agent.environment_build.trigger_type` | string | Always | `manual` \| `recurring` \| `config_change` |
| `cursor.cloud_agent.environment_build.trigger_source` | string | Always | `website` \| `api` \| `agent` \| `system` |
| `cursor.cloud_agent.environment_build.trigger_reasons` | string\[] | `config_change` only | What changed: `environment_version` \| `secret` \| `egress` |
| `cursor.cloud_agent.environment_build.initiator` | string | Always | `user` \| `service_account` \| `system`. On `cancelled` and `activated`, who cancelled or activated the build, not who started it. A cancel with no recorded requester, or an actor that is neither a user nor a service account, reads `system` |
| `cursor.service_account.id` | string | `initiator=service_account` only | The service account that acted (open) |
| `cursor.cloud_agent.environment_build.draft` | bool | Always | The build was a draft when the record was emitted, so `activated` with `activation=promoted` reads `false` |
| `cursor.cloud_agent.environment_build.ref_override` | bool | Always | The build was started with per-repository ref overrides |
| `cursor.cloud_agent.environment_build.duration_ms` | int | `succeeded`, `failed`, `cancelled` | From the build's creation to its terminal state |
| `cursor.cloud_agent.environment_build.active` | bool | `succeeded` only | The build became the environment's active build |
| `cursor.cloud_agent.environment_build.failure_code` | string | `failed` only | A user-actionable code passes through, such as `install_failed`, `timed_out_install`, `git_clone_failed`, `environment_json_invalid`, `scm_auth_failed`, `privacy_mode_no_storage`, `environment_deleted`, `environment_config_empty`, `private_workers_required`, `privacy_mode_changed`, or `team_membership_revoked`. `build_timed_out` means the build ran past the in-progress limit. Every infrastructure-caused failure is `infra_error`, with no step detail. The set can grow |
| `cursor.cloud_agent.environment_build.cancelled_by` | string | `cancelled` only | `user` (an explicit cancel request, by a person or an API key) \| `system` |
| `cursor.cloud_agent.environment_build.activation` | string | `activated` only | `promoted` \| `demoted` |
| `vcs.repository.url` | string | Optional on `repo_clone` | The checked-out repository, normalized as on `cloud_agent.pull_request`. Absent when the team is on Privacy Mode or Privacy Mode (Legacy), or its privacy mode couldn't be read. An OpenTelemetry VCS semantic-convention name, outside the `cursor.` namespace (open) |
| `vcs.ref.head.revision` | string | Optional on `repo_clone` | The full commit SHA checked out. Absent under the same privacy rule as `vcs.repository.url` |
| `cursor.cloud_agent.environment_build.step.command_index` | int | `install` only | The 0-based position of the command in the environment's install commands. The command's name and text never export |
| `cursor.cloud_agent.environment_build.step.outcome` | string | `install` only | `success` \| `tolerable_error` (a command marked failure-tolerant exited non-zero) \| `failed`. A timed-out install shows up as the build's `failed` record with `failure_code=timed_out_install` |
| `cursor.cloud_agent.environment_build.step.exit_code` | int | `install` only, when the command reported one | |
| `cursor.cloud_agent.environment_build.step.duration_ms` | int | `install` only | |

- **Who acted:** when a person acted, the resource `cursor.user.*` attributes name them: who started the build, or on `cancelled` and `activated`, who cancelled or activated it.
- **Dedupe:** `cursor.event.id` is deterministic per build and kind (per repository for `repo_clone`, per command for `install`, per activation for `activated`), so a retried step dedupes.
- **Not exported:** logs, command text, environment variables, secret names, branch names, and snapshot ids. The record carries no `cursor.project.*` attributes.

The resource carries `cursor.entrypoint=web` for `trigger_source=website`, `api` for `trigger_source=api`, and `unspecified` otherwise.

#### Shared `grok_bot.*` attributes

The `grok_bot.*` events record Bot actions from Action Recording.

- **Family:** `grok_bot_agent_actions`
- **Surface:** every record has `cursor.surface=grok_bot`.
- **Bot identity:** [`cursor.conversation.id`](#common-log-attributes) on every record is the Bot's conversation id, which identifies the Bot. `cursor.grok_bot.subagent.id` names a subagent when one acted.

Every event describes an action, never its content. These events never export tool arguments or results, file paths or names, message bodies or recipients, credentials, card details, or the Auto-review classifier's reasoning. MCP arguments and results ship only as the opt-in [`cursor.conversation.tool_io`](#cursorconversationtool_io) record. Four exceptions are named on their events:

- the shell command text, secret-scrubbed and capped at 8 KiB
- the normalized browser URL and page title
- the normalized download URL, whose path can name the downloaded file
- bare hostnames

Every free-text field is scrubbed for credential shapes, payment card numbers, US social security numbers, and OAuth tokens before it reaches your collector.

Every `grok_bot.*` event also carries these attributes:

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.provenance` | string | Always | `client` (reported by the Bot's computer; best-effort) \| `server` (observed by Grok Build; cannot be skipped). On a `server` row the correlation fields (`turn.id`, `tool_call.id`, `parent_tool_call.id`, `event.sequence`) still come from the Bot's computer and carry `client` trust |
| `cursor.grok_bot.turn.id` | string | Optional | Request id of the Bot turn (or subagent request) that performed the action. The same value appears as `cursor.grok_bot.turn.id` on the turn's `api.request` and `api.error` records |
| `cursor.grok_bot.root_turn.id` | string | Optional | Request id of the user-facing turn the action serves. Equal to `turn.id` outside subagents; for a subagent's action, the turn that spawned it. Absent on `server` provenance |
| `cursor.grok_bot.subagent.id` | string | Optional | Conversation id of the subagent that performed the action. Absent when the top-level Bot did, and on `server` provenance |
| `cursor.grok_bot.box.id` | string | Optional | Grok Bot computer id. Absent on `server` provenance |
| `cursor.grok_bot.event.sequence` | int | Optional | Per-turn monotonic sequence number, keyed by `turn.id`. Sort a turn's actions by it to order them without trusting client clocks. Not dense: a turn resumed after an approval wait continues above its last number, and a retry continues from its own block, so retried rows still sort after the first run. Absent from older Grok Bot versions |
| `cursor.grok_bot.tool_call.id` | string | Optional | Tool-call id of the action. Every row one tool call produced carries the same value (its `tool_result`, its `tool_decision` rows, and its tool-specific row such as `mcp_tool_call`), so they join on it. Absent when the action is not attributed to a tool call (a browser navigation, a browser download, a shell command) |
| `cursor.grok_bot.parent_tool_call.id` | string | Optional | When the action ran nested inside a `TS` code cell, the cell's own `cursor.grok_bot.tool_call.id`. Join on it to tie nested calls to their cell. Also on `server` provenance `mcp_tool_call` and `conversation.tool_io` rows when the MCP call ran inside a cell. Absent for top-level calls, when it would equal `tool_call.id`, and from older Grok Bot versions |
| `cursor.grok_bot.initiated_by` | string | Optional | Who started the turn the action belongs to: `user` (a typed message or voice call) \| `agent` (a peer Bot's wake, or a seat's turn in a group room) \| `routine` (a routine fire; such records also carry `cursor.entrypoint=automation`) \| `subagent` (a subagent's own actions inside its parent's turn). Absent on `server` provenance other than `routine_run` (always `routine`) and `voice_call` (always `user`), on system-started turns (an inbound Slack or Teams wake, onboarding), and from older Grok Bot versions |
| `cursor.grok_bot.voice_call.id` | string | Optional | The voice call the action belongs to (opaque). Always on [`voice_call`](#cursorgrok_botvoice_call) rows. Also on the rows of a top-level turn whose user messages all came from one voice call, including after an approval resume. Absent on a subagent's rows, on `server` provenance `mcp_tool_call` rows, on rows of a turn that continues after a cloud agent or subagent finishes, and on some turns that don't record it, so don't rely on it to find every row of a call |

#### `cursor.grok_bot.mcp_tool_call`

- **Severity:** `INFO`; `ERROR` for `failure` status
- **Body:** `grok_bot_mcp_tool_call`
- **Family:** `grok_bot_agent_actions`

One MCP tool call made by a Bot. This row never carries tool arguments or results. For `http` calls, a team with tool I/O enabled receives them as two [`cursor.conversation.tool_io`](#cursorconversationtool_io) records, joined to this row on `cursor.grok_bot.tool_call.id`.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.tool.name` | string | Always | Customer-defined MCP tool name, secret-scrubbed and cut at 256 characters (open) |
| `cursor.tool.status` | string | Always | `success` \| `failure` |
| `cursor.grok_bot.mcp.transport` | string | Always | `http` (server-observed) \| `stdio` (on the computer) |
| `cursor.grok_bot.mcp.duration_ms` | int | Always | |
| `cursor.grok_bot.mcp.server_duration_ms` | int | Optional | `http` rows only: the part of `duration_ms` during which Grok Build's `tools/call` requests to the server were in flight, retries summed. Leaves out Grok Build's own work (connecting, OAuth, listing tools, queueing) and time an elicitation card waited for a person's answer. Absent when Grok Build sent the server no `tools/call` request, on `stdio` rows, and from older records |
| `cursor.mcp.server.name` | string | Optional | Customer-defined server display name, secret-scrubbed and cut at 256 characters (open) |

- `cursor.grok_bot.tool_call.id` is on every MCP call.
- Connector (MCP) calls, including the browser tools on the Bot's computer, record here and never as `tool_result`. Each tool call records once.

#### `cursor.grok_bot.shell_command`

- **Severity:** `INFO`; `WARN` when blocked
- **Body:** `grok_bot_shell_command`
- **Family:** `grok_bot_agent_actions`

A shell command a Bot ran or was blocked from running.

- **Timing:** the record is written when the command settles, and its timestamp is the issue time. A long command's record arrives well after its timestamp.

- **Password flags:** Grok Build redacts the password after a common client's password flag (`mysql -pSecret`, `sshpass -p Secret`, `docker login -p Secret`, `redis-cli -a Secret`). A bare `mysql -p` prompts for the password, so a lowercase identifier after it stays as the database name (`mysql -u root -p inventory`). Anything else after it is redacted.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.shell.command` | string | Always | Secret-scrubbed command text, at most 8 KiB (open) |
| `cursor.grok_bot.shell.command_truncated` | bool | Always | True when the source command exceeded the cap |
| `cursor.grok_bot.shell.kind` | string | Always | `foreground` \| `background` |
| `cursor.grok_bot.shell.target` | string | Always | `box` (the Grok Bot computer) \| `user_machine` |
| `cursor.grok_bot.shell.allowed` | bool | Always | Shell policy decision |
| `cursor.grok_bot.shell.blocked_reason` | string | Optional | Policy reason when blocked; secret-scrubbed (open) |
| `cursor.grok_bot.shell.classification_reasons` | string\[] | Optional | At most 10 policy classification reasons; secret-scrubbed (open) |
| `cursor.grok_bot.shell.machine_id` | string | Optional | `user_machine` target only: the registered user machine the command ran on (open). Only a machine registered at turn start is named |
| `cursor.grok_bot.shell.exit_code` | int | Optional | Process exit code; `-1` when killed by a signal or aborted. Absent for `background` commands and when the command never produced an exit (connection lost, rejected before it ran) |
| `cursor.grok_bot.shell.duration_ms` | int | Optional | Wall time from issue to settle, including the connection to the computer and any wait before the process started. Present on every `foreground` record, absent on `background` |

#### `cursor.grok_bot.browser_navigation`

- **Severity:** `INFO`
- **Body:** `grok_bot_browser_navigation`
- **Family:** `grok_bot_agent_actions`

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.browser.url` | string | Always | Normalized `scheme://host/path` (open). A card number, an OAuth token, a webhook token (Slack, Discord, Teams, Zapier, PagerDuty, Telegram), or a share-link capability token in a path segment becomes a `[REDACTED: ...]` marker. Non-hierarchical schemes never export |
| `cursor.grok_bot.browser.page_title` | string | Optional | Secret-scrubbed (open) |

#### `cursor.grok_bot.browser_download`

- **Severity:** `INFO` for `started` and `completed`; `WARN` for `cancelled`
- **Body:** `grok_bot_browser_download`
- **Family:** `grok_bot_agent_actions`

A file download in the Bot's browser: one record when Chrome starts the download, and one when it ends. The record carries only the URL, the state, and the byte counts. The URL's path can name the file, but the name Chrome saved it under, its path on the Bot's computer, and its content never export.

- **Provenance:** always `client`. The Bot's computer reports each download, and the Bot's own shell commands can add or withhold those reports, so a record says what the computer reported, not what Chrome provably did.
- **Joins:** no `cursor.grok_bot.tool_call.id`, because a download isn't tied to one tool call. The record carries the other [shared `grok_bot.*` attributes](#shared-grok_bot-attributes), so `turn.id` and `event.sequence` place the download in its turn.
- **Timing:** Grok Build reads the computer's download reports after browser actions and once more as the turn ends, and skips reports from before the turn began. A download that ends after that last read gets no end record, and one that starts and ends between two turns gets none.
- **Dedupe:** a download's start and its end each keep one `cursor.event.id`, however many times the computer reports them.
- **Not this event:** a file fetched with `curl`, `wget`, or another shell command, which is recorded only as that command's `shell_command` row. Only Chrome on the Bot's computer reports downloads.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.download.state` | string | Always | `started` (Chrome began the download) \| `completed` (the file landed on the Bot's computer) \| `cancelled` (the download ended without the file; Chrome reports a failed download as `cancelled` too) |
| `cursor.grok_bot.download.url` | string | Optional | Normalized like [`cursor.grok_bot.browser.url`](#cursorgrok_botbrowser_navigation): `scheme://host/path`, with the query string, fragment, and userinfo stripped and token shapes in the path redacted. Repeated on the end record. Absent when the download had no http(s) URL, such as a `blob:` or `data:` link; the record still exports (open) |
| `cursor.grok_bot.download.received_bytes` | int | Optional | Bytes Chrome wrote. On `completed` and `cancelled` records only; `0` when none arrived |
| `cursor.grok_bot.download.total_bytes` | int | Optional | The size the server announced for the file. Absent when it announced none |

#### `cursor.grok_bot.computer_use_session`

- **Severity:** `INFO`
- **Body:** `grok_bot_computer_use_session`
- **Family:** `grok_bot_agent_actions`

A summary of one computer-use subagent session: counts and wall time only. No coordinates, typed text, or screenshots.

- `cursor.grok_bot.turn.id`: the parent turn that invoked the subagent
- `cursor.grok_bot.subagent.id`: the subagent itself
- `cursor.grok_bot.tool_call.id`: the invocation
- `cursor.grok_bot.initiated_by`: always `subagent`

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.computer_use.action_count` | int | Always | |
| `cursor.grok_bot.computer_use.duration_ms` | int | Always | |
| `cursor.grok_bot.computer_use.screenshot_count` | int | Always | |
| `cursor.grok_bot.computer_use.action_counts.<kind>` | int | Optional | One attribute per action kind with a positive count. `<kind>` is one of `click`, `drag`, `key`, `mouse_move`, `screenshot`, `scroll`, `type`, `wait` |

#### `cursor.grok_bot.tool_result`

- **Severity:** `INFO` for `success` and `cancelled`; `WARN` for `denied`; `ERROR` for `error`
- **Body:** `grok_bot_tool_result`
- **Family:** `grok_bot_agent_actions`

One settled builtin tool call made by a Bot (`read`, `web_search`, `send_to_user`, `task`, `shell`, ...). Every builtin tool produces this row, so no tool a Bot can call goes unrecorded. Connector (MCP) calls are `mcp_tool_call` rows and never appear here.

- **Joins:** `cursor.grok_bot.tool_call.id` joins the row to the same call's `tool_decision` rows.
- **Counting calls:** one id can carry two `tool_result` rows when a call re-runs after a transient model-stream failure. To count calls, count distinct ids.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.tool.name` | string | Always | Builtin tool id, lowercased; the same value space as the `cursor.tool.calls` builtin `tool.name` dimension (`read`, `shell`, `web_search`, ...) |
| `cursor.grok_bot.tool_result.outcome` | string | Always | `success` (the tool returned, including a tool that handed a refusal to the model as text; the call's `tool_decision` rows say whether the action happened) \| `error` \| `denied` (a policy or permission gate refused the call before it ran) \| `cancelled` (the turn was interrupted or the call timed out) |
| `cursor.grok_bot.tool_result.duration_ms` | int | Always | |
| `cursor.grok_bot.tool_result.error_category` | string | Optional | Coded reason when `outcome` is not `success`: `invalid_args`, `user_rejected`, `timeout`, `provider_error`, `hook_denied`, or an error class name such as `TimeoutError` (open) |
| `cursor.grok_bot.tool_result.target_host` | string | Optional | The bare host a tool acted on, for tools that target a site: `list_credentials` reports the site a credential lookup was scoped to, `request_virtual_card` the merchant. Lowercased, without `www.`, port, path, query, or userinfo. Absent for every other tool, when the call named no site, and when the call never ran (open) |

**Reading `outcome`:** it says how the call returned, not whether the action happened.

- The shells, browser and computer actions, and local-tool asks the person declined report a refusal as `denied`, with `error_category` `user_rejected`.
- Mail, routine writes, connector file transfers, subagent launches, and cloud agent actions hand a refusal back to the model as text. Their `tool_result` reads `success`, and the `tool_decision` row records the refusal.

#### `cursor.grok_bot.tool_decision`

- **Severity:** `INFO` for `allowed` and `held`; `WARN` for `denied` and `timed_out`
- **Body:** `grok_bot_tool_decision`
- **Family:** `grok_bot_agent_actions`

One decision about whether a Bot's tool call may run: who made it, through which approval mode, and what it was.

- A call can carry several decisions, each its own record. For example, Auto-review refuses to auto-allow, then a person answers the card.
- Decisions join the call's `tool_result`, `mcp_tool_call`, or `computer_use_session` row on `cursor.grok_bot.tool_call.id`.
- The classifier's rationale, the card copy, and the arguments never appear here.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.decision.id` | string | Always | Id minted when the decision is made, before any person sees a card. For a `human` decision it is the id of the card or permission ask the person answered, and the value a `guardrail` escalation row of the same call carries (open) |
| `cursor.tool.name` | string | Always | Builtin tool id, lowercased; the same value as the call's `tool_result`. A connector call's decision carries `mcp` while its `mcp_tool_call` row carries the server's tool name |
| `cursor.grok_bot.decision.source` | string | Always | `human` \| `policy` (Auto-review classifier or rule) \| `hook` (pre-tool hook) \| `automatic` (no gate consulted) |
| `cursor.grok_bot.decision.approval_mode` | string | Always | `auto_allow` \| `ask_human` \| `auto_review` \| `local_tool_permission` \| `hook` |
| `cursor.grok_bot.decision.outcome` | string | Always | `allowed` \| `denied` \| `held` (the call waited on a person and the card was withdrawn before they answered) \| `timed_out` (the wait expired unanswered) |
| `cursor.grok_bot.decision.rule_id` | string | Optional | Opaque id of the Auto-review rule that decided; absent until the classifier attributes its verdict to a rule (open) |

What the sources mean:

- `policy`: every enforced Auto-review classification, `allowed` or `denied`, on any surface: the shells, connector calls, mail, routine writes, and cloud agent and subagent launches. A classifier that fails or misses its deadline records a `policy` `denied`. So does a review rule that sends a call to a person without classifying.
- `human`: how an Auto-review card ended, or a local-tool permission ask answered on the person's own computer (`local_tool_permission`). On a card, `approval_mode` is `auto_review` when the classifier escalated, and `ask_human` when the surface always asks (product feedback, claiming a mail inbox, placing a phone call, or a Chrome cookie import). "Always" and "never" answers record as `allowed` and `denied`, like a one-time answer.
- `hook`: a pre-tool hook's refusal.
- `automatic`: no gate spoke about the call. Every other builtin call that settled carries at least one decision.

**Calls with no decision:**

- A call the tool itself refused before any gate ran. Its `tool_result` reads `denied`.

- A card the person answers after the turn has ended (a credential fill request, a secret request, or a virtual card request). The answer arrives in a later turn. A virtual card request also ends the turn from inside its own call, so its `tool_result` reads `cancelled`.

- A call cancelled before any gate spoke. A `cancelled` call carries only the allowances and holds recorded before it was cut off.

- **Refused, then answered:** a call Auto-review refused and a person then answered carries both rows, `policy` `denied` then `human`, in `event.sequence` order.

- **Approver:** there's no approver attribute. Only a Bot's owner answers its cards, and the owner is the record's `cursor.user.id`.

#### `cursor.grok_bot.file_transfer`

- **Severity:** `INFO` for `success`; `WARN` for `denied`; `ERROR` for `error`
- **Body:** `grok_bot_file_transfer`
- **Family:** `grok_bot_agent_actions`

One file move a Bot tried between its computer and another endpoint:

- the user's machine
- a connected Google Drive, OneDrive, or Gmail account
- the Bot's context, for a file on the user's machine read straight into it

Details:

- **Metadata only:** which way, the far end, how many bytes moved, and how it settled. The path, the file name, and the content never export.
- **Not this event:** a read of a file on the Bot's own computer is a `tool_result` row.
- **Joins:** `cursor.grok_bot.tool_call.id` joins the row to the call's `tool_result` and, for a refused move, to its `tool_decision`.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.file.direction` | string | Always | Seen from the Bot's computer: `download` (bytes landed on it) \| `upload` (bytes left it) \| `read` (bytes reached the Bot's context from the user's machine without landing on it; always with `target` `user_machine`) |
| `cursor.grok_bot.file.target` | string | Always | `user_machine` (the user's computer) \| `cloud` (a connected cloud service account) \| `box` (another Bot computer; reserved, not produced today) |
| `cursor.grok_bot.file.outcome` | string | Always | `success` \| `error` (the move failed) \| `denied` (a local-tool permission, a connector review, or the machine's own filesystem refused it before any bytes left) |
| `cursor.grok_bot.file.bytes` | int | Optional | Bytes moved; present when the move completed (an empty file exports `0`). On a `read`, the bytes handed to the Bot, so a ranged read counts its output, not the file's size |
| `cursor.grok_bot.file.error_category` | string | Optional | Coded reason when `outcome` is `error`: `source_missing`, `too_large`, `read_failed`, `write_failed`, `invalid_file`, a connector outcome such as `needs_auth` or `not_found`, an errno such as `ECONNRESET`, or an error class name. One token, never a message (open) |
| `cursor.grok_bot.file.machine_id` | string | Optional | The user machine at the far end when `target` is `user_machine`: the opaque id the Bot's machine list reports (open). Only a machine registered at turn start is named |

#### `cursor.grok_bot.message_delivery`

- **Severity:** `INFO` for `sent` and `held`; `ERROR` for `failed`
- **Body:** `grok_bot_message_delivery`
- **Family:** `grok_bot_agent_actions`

One outbound message from a Bot, to one of:

- its user, in the Grok Bot chat
- another of the user's Bots
- a Slack or Discord conversation the Bot was reached through
- outside email recipients
- the user's Mac Messages app
- a draft card the user sends or discards themselves

The row says where the message went and whether it got there. It never says what the message said or names who got it: no body, subject, recipient, attachment name, or length. `cursor.grok_bot.tool_call.id` joins the row to the `tool_result` of the same send call.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.message_delivery.destination_type` | string | Always | `user` (the Bot's own user, in the chat or on a voice call) \| `agent` (another of the user's Bots, or a group of them) \| `email` (outside recipients, from one of the user's Bot addresses) \| `channel` (a Slack or Discord channel, thread, or DM reached through a connector) \| `apple_messages` (the user's Mac Messages app) \| `draft` (an email or Slack message drafted onto a card for the user's approval) |
| `cursor.grok_bot.message_delivery.destination_id` | string | Optional | `agent`: the opaque id of the destination Bot; absent when the Bot could not resolve one. `channel`: the first 32 hex characters of the SHA-256 of `<platform>:<chat>[:<thread>]` (for example `slack:C0123ABC:1699999999.000100`), so every row to one conversation carries one value you can compute from an address you hold, while the address itself never leaves. Absent for `user`, `draft`, `email`, and `apple_messages`, so an email address, phone number, or chat id is never exported, hashed or not (open) |
| `cursor.grok_bot.message_delivery.result` | string | Always | `sent` \| `held` (accepted but not delivered yet: a low-priority peer message parked in the recipient's inbox, or a draft card awaiting the user's send) \| `failed` |
| `cursor.grok_bot.message_delivery.failure_category` | string | Optional | Coded reason when `result` is not `sent`, such as `awaiting_user`, `blocked`, `target_not_found`, `forbidden`, `no_inbox`, `sender_not_owned`, `not_approved`, `route_unverified`, `declined`, `permission_denied`, or an error class name (open) |
| `cursor.conversation.message.id` | string | Optional | When present, the sent message's id on `user`, `channel`, and `draft` rows, in the shape the family's message records use: `[<sessionId>/]g<generation>/<entryId>`. The `<sessionId>/` prefix is absent for the default session (`g0/t3s1`) and present for any other (`dm:abc/g2/t3s1`). An id in any other shape is dropped. The shared shape means the delivery row joins that family's `assistant_message` record on one key. Never on `agent`, `email`, or `apple_messages` rows |

#### `cursor.grok_bot.routine_run`

- **Severity:** `INFO` for `success` and `cancelled`; `ERROR` for `error`
- **Body:** `grok_bot_routine_run`
- **Family:** `grok_bot_agent_actions`

One finished routine run by a Bot: which routine fired, why, how it ended, and how long it took. The record never carries the routine's prompt, its name, or the turn's text.

- **Provenance:** Grok Build records the row when it closes the run (`server` provenance). A run is recorded whether or not the Bot's computer was watching. The row carries no `box.id`, `event.sequence`, or `tool_call.id`.

- **Fixed values:** always `cursor.grok_bot.initiated_by=routine` and `cursor.entrypoint=automation`.

- **Joins:** `cursor.grok_bot.turn.id` is the turn the run executed in, so the run's own `tool_result`, `shell_command`, and `mcp_tool_call` rows join on it. A run that executed as a routine subagent carries no `turn.id`. Neither does a run that failed after its team was known but before its turn was planned; that run is recorded with `outcome` `error`.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.routine.id` | string | Always | The routine's stable id (opaque) |
| `cursor.grok_bot.routine_run.id` | string | Always | The run's id, the same value the routine's run history shows (opaque) |
| `cursor.grok_bot.routine_run.trigger` | string | Always | `schedule` (a cron schedule fired it) \| `event` (an outside event fired it: Slack, GitHub, email, ...) \| `manual` (reserved, not emitted today; a manual "Run now" reports as `schedule`) |
| `cursor.grok_bot.routine_run.outcome` | string | Always | `success` (the turn completed or paused for the user) \| `error` (the turn failed) \| `cancelled` (the turn was interrupted or superseded by a new message; the run history shows it as failed) |
| `cursor.grok_bot.routine_run.duration_ms` | int | Always | Fire to settle, wall time |
| `cursor.grok_bot.routine_run.script_fire` | string | Optional | Set when the routine fire carried a saved script: `reported` (the script ran, printed output, and the model reported it) \| `quiet` (the script ran, printed nothing, and ended the run without calling a model, so a `success` run has no `cursor.api.request` records) \| `fallback` (the script failed or couldn't run, so the model took over). Absent on runs without a saved script and from older records |

**Not recorded:**

- A run that pauses on an approval and is settled by the resumed turn. Neither the pause nor the resumed turn records a row. A turn that ends paused for the user without an approval still records `success`.
- A run that failed before the Bot ran its turn, while its team wasn't known yet.
- A run the dispatcher closed as failed before any turn started, such as when delivery failed or the agent's queue was full.
- Runs of a personal (team-less) owner. Action Recording is a team feature, so these are skipped like every other Bot action.

#### `cursor.grok_bot.voice_call`

- **Severity:** `INFO`; `WARN` for a `disconnected` ending and for the `unknown_tool` and `invalid_input` tool outcomes; `ERROR` for a `failed` ending or tool outcome
- **Body:** `grok_bot_voice_call`
- **Family:** `grok_bot_agent_actions`

One event in a voice call with a Bot. Metadata only: never audio, a transcript, anything said on the call, a tool's input or output, or the text the call relays to the Bot.

- **Provenance:** Grok Build records each row from the voice requests it serves (`server` provenance), so the Bot's computer can't omit one. The record time is when Grok Build received the request, not the app's clock.
- **Ids:** every row carries `cursor.grok_bot.voice_call.id` and `cursor.grok_bot.initiated_by=user`. A call isn't a turn, so the rows carry no `turn.id`, `root_turn.id`, `subagent.id`, `box.id`, `event.sequence`, or `tool_call.id`. The rows the Bot's turns record while answering the call carry the same `voice_call.id`.

Kinds:

- `started`: Grok Build issued the first credential for a call the app named. A reconnect records none, and neither does an app that doesn't name its calls, so a call's first row can be a `tool` row.
- `ended`: the call's hang-up receipt, recorded the first time it arrives. An app sends it only for a call whose connection opened, so an `ended` row also means the call went live. A call whose app never sent a receipt (the app was killed) has no `ended` row.
- `tool`: the call asked the Bot to run one voice tool.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.voice_call.kind` | string | Always | `started` \| `ended` \| `tool` |
| `cursor.grok_bot.voice_call.start_surface` | string | Optional | `started` only, when the app reported where the person started the call: `desktop_button` \| `mobile_button` \| `deep_link` \| `siri` \| `shortcut` \| `onboarding_card` |
| `cursor.grok_bot.voice_call.duration_ms` | int | `ended` and `tool` | On `ended`, how long the call was live, as the app measured it. On `tool`, Grok Build's time serving the request |
| `cursor.grok_bot.voice_call.ending` | string | `ended` only | `hung_up` (the person or the model hung up) \| `disconnected` (the line dropped) \| `failed` (the call failed) |
| `cursor.grok_bot.voice_call.ended_by` | string | `ended` only | `model` (the call hung up after Grok Build served the model's `end_the_call` request) \| `unknown` (every other ending). A person's hang-up isn't told apart, so no `user` value is emitted |
| `cursor.tool.name` | string | `tool` only | The voice tool the call asked for: `send_task` \| `recall_text_messages` \| `search_conversations` \| `stay_silent` \| `end_the_call` \| `unregistered` (any other requested name) |
| `cursor.grok_bot.voice_call.tool_outcome` | string | `tool` only | `served` \| `unknown_tool` (no voice tool has that name) \| `invalid_input` (the request's input didn't parse) \| `failed` (the Bot's computer was unreachable, the Bot was gone, or the tool failed) |

**Not recorded:** a call Grok Build couldn't tie to the caller's Bot, a tool request refused before it reached the Bot (voice calls off for the person, a malformed request, a Bot without voice tools, a caller without access to the Bot), and calls of a personal (team-less) owner.

#### `cursor.grok_bot.guardrail`

- **Severity:** `WARN` when the guardrail changed the turn (`warned`, `stopped`): a nudge, a stop, or a wait that ended refused or unanswered. `INFO` when it only observed or the turn went on (`continued`)
- **Body:** `grok_bot_guardrail`
- **Family:** `grok_bot_agent_actions`

A guardrail stepping in on a Bot turn. Four things trip one:

- the loop detector, on repeated output or tool calls
- a site's bot defense refusing the Bot's browser
- Auto-review stopping a tool call to ask a person, and the wait that followed
- the organization's inference hook refusing the turn's model request

Details:

- **Coded fields only:** the classifier's rationale and the card's copy never export.

- **Decisions live elsewhere:** the decision itself (Auto-review's refusal, the person's answer) is a `tool_decision` row and isn't repeated here. An escalation row joins it on `cursor.grok_bot.decision.id`.

- **One row per trip:** a bot-defense wall counts once per episode, so a page that stays on the same wall through reloads is one row.

**Escalations:** one card produces two rows, in the order they happened.

1. `tool_escalation` is the ask. A card was raised because a call under review couldn't run without a person.
2. `pause` is the end of the wait. The person allowed the action (`resumed`) or refused it (`denied`), or nobody answered before the card expired or was withdrawn (`abandoned`). When the wait ended because a person stopped or redirected the turn instead of answering, the second row is `interrupted`.

Both rows carry the escalated tool's `cursor.tool.name`, the call's `cursor.grok_bot.tool_call.id`, and the card's id as `cursor.grok_bot.decision.id`. That id is the value the call's `human` `tool_decision` row carries, so the ask, the wait, and the answer join on one key.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.guardrail.kind` | string | Always | `loop_detected` \| `bot_blocked` \| `tool_escalation` (a card was raised for a tool call) \| `pause` (the wait on the card ended: answered or expired) \| `interrupted` (the wait ended because a person stopped or redirected the turn) \| `inference_hook` (the organization's inference hook refused the turn's model request; one row per refused turn, recorded when the turn ends) |
| `cursor.grok_bot.guardrail.detector` | string | Always | What tripped, as one `snake_case` token: a loop kind (`single_message_single_line`, `multi_message`, `multi_message_outbound_flood`, ...), a bot-block family (`cloudflare_challenge`, `recaptcha`, `datadome`, `akamai`, ...), or, on the escalation kinds, the Auto-review surface that asked (`host_shell`, `box_shell`, `mcp`, `computer`, `automation_write`, `cloud_agent`, `subagent`, `feedback`, `bot_share`), or, on `inference_hook`, the hook's outcome (`deny`: the endpoint returned a deny verdict; `unavailable`: the hook runs in Block mode and returned no verdict) (open) |
| `cursor.grok_bot.guardrail.action` | string | Always | `warned` (the Bot was nudged and kept going) \| `continued` (the guardrail only observed, or the turn went on after a `pause` `resumed`) \| `stopped` (the Bot could not proceed: every `tool_escalation` and `inference_hook` row, and a `pause` or `interrupted` row whose wait ended `denied` or `abandoned`) |
| `cursor.grok_bot.guardrail.source` | string | Always | `runtime` (a detector: `loop_detected`, `bot_blocked`) \| `classifier` (the call went through Auto-review's classifier and escalated to a person; `approval_mode` `auto_review` on the joined `tool_decision`) \| `policy` (a review rule sent the call to a person without classifying; `approval_mode` `ask_human`; and every `inference_hook` row, where the organization's inference hook is the policy) |
| `cursor.grok_bot.guardrail.count` | int | Optional | The count that tripped the detector: the repetitions a `loop_detected` row saw. Absent when the detector counts nothing |
| `cursor.grok_bot.guardrail.target_host` | string | Optional | `bot_blocked` only: the host that refused the Bot, lowercased and without `www.`, port, path, query, or userinfo (open) |
| `cursor.tool.name` | string | Optional | Escalation kinds only: the escalated call's builtin tool id, the same value its `tool_decision` and `tool_result` rows carry |
| `cursor.grok_bot.guardrail.resolution` | string | Optional | `pause` and `interrupted` only: `resumed` (the person allowed the action) \| `denied` (the person refused it) \| `abandoned` (nobody answered: the card expired, Auto-review settings changed, or the turn was interrupted or redirected) |
| `cursor.grok_bot.guardrail.duration_ms` | int | Optional | `pause` and `interrupted` only: the wait, from the card's creation to the answer or the card's retirement. Never negative |
| `cursor.grok_bot.decision.id` | string | Optional | Escalation kinds only: the card's id, which is the `decision.id` of the `human` `tool_decision` row the same call settles with (open) |

- `cursor.grok_bot.tool_call.id` is on the escalation kinds. It's absent on the detections and on `inference_hook`, which aren't attributed to one tool call.
- An inference hook refusing a subagent's model request names the subagent in `cursor.grok_bot.subagent.id`. The hook's deny message and reference id never export.
- A call Auto-review refused with no one to ask raises no card and carries only its `tool_decision`.

#### `cursor.grok_bot.delegation`

- **Severity:** `INFO` for `dispatched`, and for `completed` with `success` or `stopped`; `ERROR` for `completed` with `error`
- **Body:** `grok_bot_delegation`
- **Family:** `grok_bot_agent_actions`

Work a Bot handed to another agent, and the result coming back. The delegate is a background subagent the Bot dispatched, or a Grok Build cloud agent it launched or replied to.

- **Ids and outcome only:** never the prompt, the result text, or the delegate's own actions. A subagent's tool calls are its own `grok_bot.*` rows with `initiated_by=subagent`. A cloud agent's run is in the `cloud_agents` family.

- **Two records per delegation,** sharing `target_id`: `dispatched` when the work was handed over, and `completed` when the result came back to the Bot.

- **Turn:** a `completed` record takes the turn that received the result as its `turn.id`, not the dispatching turn's.

- **Tool call:** `cursor.grok_bot.tool_call.id` is the dispatching call, or the stop call on a `subagent_stop` record. It's on the `dispatched` record and on a subagent's `completed` record, and absent on a cloud agent's completion.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.grok_bot.delegation.direction` | string | Always | `dispatched` \| `completed` |
| `cursor.grok_bot.delegation.kind` | string | Always | `cloud_agent_launch` \| `cloud_agent_followup` (a reply or steer that starts the agent's next run) \| `subagent_spawn` \| `subagent_stop` (the Bot's own stop ending a delegation before its result came back; always `completed` with outcome `stopped`, one per subagent the stop reached) |
| `cursor.grok_bot.delegation.target` | string | Always | `cloud_agent` \| `subagent`; follows from `kind` |
| `cursor.grok_bot.delegation.target_id` | string | Always | The cloud agent's id (`bc-...`, the same value the `cloud_agents` family exports as `cursor.conversation.id`) or the subagent's conversation id (`sand-subagent-...`). Opaque |
| `cursor.grok_bot.delegation.outcome` | string | `completed` only | `success` \| `error` (aborted or expired cloud agent runs included) \| `stopped` (`subagent_stop` only) |
| `cursor.grok_bot.delegation.duration_ms` | int | Optional | Dispatch-to-result wall time on `completed` records. Absent when the delegate ran outside the receiving turn, and on every `dispatched` record |

Known limits:

- Not recorded: a steer injected into a cloud agent's running turn (no new run), a launch or reply Grok Build rejected, a cloud agent cancel, a run someone else started that the Bot only watches, and a routine's subagent waking its parent.
- A stopped subagent can still deliver an `error` completion afterwards, so one `target_id` can carry both a `stopped` and an `error` record.
- A cloud agent's `completed` record is best-effort: when the Bot re-watches an agent it launched in an earlier turn, the completion can carry kind `cloud_agent_launch`, and a launch re-watched mid-run can leave its `dispatched` without a `completed`. Pair the two records on `target_id`, and build your pipeline to accept a `dispatched` record with no `completed`.
- Delivery is at-least-once like every `grok_bot.*` row: a launch, reply, or completion retried after a crash can record twice for one `target_id`. Dedupe on `cursor.event.id` before you pair records.

#### `cursor.security.ingress_ip_allowlist.deny`

- **Severity:** `WARN` when enforced; `INFO` in shadow
- **Body:** `security_ingress_ip_allowlist_deny`
- **Family:** `security_events`, off until you turn it on; see [Families](#families)

One record per request an [IP allowlist](../security/network-controls.md) refused (`enforced`), or would have refused while the list is in **Shadow mode** (`shadow`). A shadow request was let through. A decision that checked several lists still exports one record.

- **Organization lists:** a decision made by an organization IP allowlist your team inherits arrives on your team's destination with `policy_source=inherited_organization` and the resource attribute `cursor.organization.id`. A decision the organization's policy makes at organization scope, outside any one team, exports nothing, because there is no organization-level destination.
- **Rate limits:** Grok Build caps the records it exports per team and per client address, and drops decisions past the cap. Treat the count as a lower bound, not a complete tally.
- **Ids:** the record carries `cursor.request.id` when the request had one. The record timestamp is the decision time.
- **Not exported:** credentials, tokens, allowlist entries, and data from another tenant.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.security.ingress_ip_allowlist.disposition` | string | Always | `enforced` (the request was refused) \| `shadow` (the list would have refused it, and the request was let through) |
| `cursor.security.ingress_ip_allowlist.policy_source` | string | Always | `team` (your team's own list) \| `inherited_organization` (an organization list your team inherits) |
| `cursor.security.ingress_ip_allowlist.surface` | string | Always | What the request was: `login_poll` \| `token_refresh` \| `oauth_token` \| `api_key_exchange` \| `background_composer` \| `public_api` \| `web_login` \| `mobile_session_upgrade` \| `mobile_refresh` \| `mobile_refresh_pair` \| `xai_session_sign_in` \| `xai_token_exchange` \| `grok_build_relay_token` \| `dedicated_accounts_sign_in` \| `mobile_web_sign_in_link` \| `support_impersonation` \| `automation_webhook` \| `provider_trigger` \| `grok_bot` \| `grok_bot_credential` \| `grok_bot_box_connect` \| `grok_bot_third_party` \| `automations` \| `customer_evals` \| `ide` \| `relayed_trigger` \| `grok_bot_trigger` \| `session_route` \| `dashboard_rpc` \| `team_join` \| `user_content` \| `auth_rpc` \| `public_share` \| `xai_relay_grok_bot` \| `xai_relay_dashboard_rpc` \| `xai_relay_background_composer` \| `xai_relay_auth_rpc` \| `xai_relay_session_route` \| `graphite_exchange` \| `route_auth` |
| `client.address` | string | Optional | The trusted client IP the decision judged. Absent when no address could be resolved, and always absent on `support_impersonation`, where the address belongs to the Grok Build support operator. An OpenTelemetry semantic-convention name, outside the `cursor.` namespace |

#### Conversation content

- **Severity:** `INFO` on all three events
- **Family:** `conversation_content`

These are the only log records whose body is a payload (message text, or one side of a tool call) instead of a constant event name. Route on the log event name, as with every other family, and don't parse the body to tell them apart:

- `cursor.conversation.user_message` is a prompt.
- `cursor.conversation.assistant_message` is a response.
- `cursor.conversation.tool_io` is the arguments or the result of a tool call.

**Body:** scrubbed text. Messages are capped at 32 KiB, and each side of a tool call at 8 KiB. `cursor.conversation.content_truncated` is set whenever the exported body is a prefix of the redacted text, whether the source crossed the cap or redaction pushed it over. On `tool_io`, it's also set when scrubbing left a body within the cap unparseable, or dropped the tail of a JSON document the connector had cut.

**Identity:**

- Records carry the [common log attributes](#common-log-attributes).
- `cursor.conversation.id` joins them to the conversation's `api.request`, `skill.activated`, `hook.execution_complete`, `cloud_agent.*`, and `grok_bot.*` logs.
- The only user identifiers are the optional `cursor.user.*` [resource attributes](#resource-attributes). The log attributes carry none.
- Records don't reliably carry `cursor.request.id`, `cursor.usage_event.id`, or, on message records, `cursor.grok_bot.turn.id`, so don't join on them. Grok Bot `tool_io` records carry `turn.id` as a shared `grok_bot.*` attribute.

**Surfaces:** Cloud Agents, local agents, and Grok Bot. To separate them, filter or route on `cursor.surface`.

- Cloud Agent conversations arrive with `cursor.surface=cloud_agent` on the resource. There, `tool_io` covers every MCP and builtin tool call.
- Local agent conversations arrive with `cursor.surface=desktop` (IDE and Glass), `cli` (the CLI, including headless runs, and the Origin CLI), or `sdk` (SDK). Their records follow every `cloud_agent` rule on this page, except that `Task` subagents of local agents don't export. Export is best effort; the [setup page](./opentelemetry-export.md) covers what can drop.
- A Cloud Agent's `Task` subagent exports its own `tool_io` and `assistant_message` records under its own `cursor.conversation.id` when it finishes, behind the same toggles as its parent. Grok Build doesn't export `user_message` records for subagents.
- Grok Bot conversations arrive with `cursor.surface=grok_bot`, alongside the Bot's `grok_bot.*` action logs when Action Recording is on. There, `tool_io` covers MCP calls over `http`.

**Toggles:** each event flows only with the team opt-in and its destination toggle on. `user_message` needs **Prompts**, `assistant_message` needs **Responses**, and `tool_io` needs **Tool I/O**. The [setup page](./opentelemetry-export.md) covers the toggles.

All three events carry these attributes:

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.conversation.provenance` | string | Always | `server` (observed by Grok Build). `client` is reserved; accept it, so a future value doesn't break your pipeline. |
| `cursor.conversation.message.id` | string | Always | Message id within the conversation |
| `cursor.conversation.turn.id` | string | Optional | Turn id within the conversation. Separate from `cursor.grok_bot.turn.id` on message records; equal to it on Grok Bot `tool_io`. On `cursor.surface=cloud_agent`, every record of a turn carries the same value, and an in-process subagent's `tool_io` carries the turn that started the subagent. |
| `cursor.conversation.content_truncated` | bool | Always | True when the body is a prefix of the redacted text, or, on `tool_io`, when scrubbing left it unparseable or dropped the tail of a cut JSON document inside it |

##### `cursor.conversation.user_message`

- **Severity:** `INFO`
- **Body:** the scrubbed text of a user prompt.

##### `cursor.conversation.assistant_message`

- **Severity:** `INFO`
- **Body:** the scrubbed final assistant text for the response.

##### `cursor.conversation.tool_io`

- **Severity:** `INFO`
- **Body:** the scrubbed compact JSON of one side of a tool call, at most 8 KiB. Each tool call exports two records, one per `cursor.conversation.tool_io.direction`.

**When records export:**

- `cursor.surface=grok_bot`: per MCP tool call executed over `http` transport. `stdio` calls on the Bot's computer report metadata only and produce no `tool_io` record.
- `cursor.surface=cloud_agent`: per finished MCP or builtin tool call (shell, file read, edit and delete, search, web fetch, `Task`, and the rest) in a turn, including the calls of in-process subagents, exported after the turn ends. A `Task` subagent runs as its own Cloud Agent and exports its calls under its own `cursor.conversation.id` when it finishes.
- Timing (`cloud_agent`): each record carries the tool call's completion time, and Grok Build exports it when the turn or subagent run ends. A long turn can deliver records timestamped well before they arrive, so order by record timestamp, not arrival time.
- Every surface: a call whose tool-call id does not read as an opaque identifier (letters, digits, `_ . : $ / + = -`, at most 128 characters) produces no `tool_io` records.

**MCP and builtin content:**

- MCP: the `arguments` record carries the JSON object the caller sent (the Bot on `grok_bot`, the agent on `cloud_agent`), and the `result` record carries the connector's reply. On success that is the tool's text and structured content; on failure, the error, rejection, or denial message.
- Builtin: the records carry the tool's own arguments and result as JSON (protobuf JSON field names). A file read exports the text it read. A `Task` result leaves out the subagent's transcript, whose calls export as records of their own.

**Stripped and capped:**

- Each side is capped at 8 KiB. **Truncated bodies** below covers how `cursor.conversation.content_truncated` marks a cut body.
- MCP: image bytes are replaced with their MIME type.
- Builtin: binary fields such as images and screenshots are left out.
- Both sides pass the scrubber described below.

**Join keys:**

- `cursor.tool_call.id`: on both records of a call; joins the two sides on every surface.
- `cursor.grok_bot.tool_call.id` (`grok_bot` only): the same value. Joins the records to the call's [`cursor.grok_bot.mcp_tool_call`](#cursorgrok_botmcp_tool_call) and `cursor.grok_bot.tool_decision` rows. Joining the two `tool_io` sides on it is deprecated: use `cursor.tool_call.id`.
- On `cursor.surface=grok_bot`, the records also carry the shared [`grok_bot.*` correlation attributes](#shared-grok_bot-attributes) (`provenance`, `turn.id`, `tool_call.id`, `event.sequence`), unchanged. On `cursor.surface=cloud_agent`, they carry no `grok_bot.*` attributes.
- Turn (`cloud_agent`): `cursor.conversation.turn.id` is the turn the call ran in, the same value as that turn's prompt and response records.
- `Task` subagents (`cloud_agent`): the parent's `Task` `result` record names the subagent as `success.agentId` in its body. That value is the subagent's `cursor.conversation.id`, so join on it to attach the subagent's records to the parent call. The subagent's records carry no `cursor.subagent.id`.
- In-process subagents (`cloud_agent`, rare): a call carries the turn that started the subagent and names the subagent in `cursor.subagent.id`.

`cursor.tool.name`, `cursor.tool.status`, and `cursor.mcp.server.name` repeat the metadata row's values so each record is readable on its own.

**Toggles:** the destination's **Tool I/O** toggle, in addition to the team opt-in.

| Attribute | Type | Presence | Values / notes |
| --- | --- | --- | --- |
| `cursor.conversation.tool_io.direction` | string | Always | `arguments` \| `result`. `cursor.conversation.message.id` on this record is `<kind>:<tool_call_id>:<direction>`, where `<kind>` is the `cursor.tool.kind` value. |
| `cursor.tool.kind` | string | Always | `mcp` \| `builtin`, the same values as on `cursor.tool.calls` |
| `cursor.tool.name` | string | Always | For `mcp`, the customer-defined MCP tool name, secret-scrubbed and cut at 256 characters (open). For `builtin`, the Grok Build tool id in snake case (`shell`, `read`, `edit`, `grep`, `glob`, `web_search`, `task`, ...) |
| `cursor.tool.status` | string | Always | `success` \| `failure`. The same value on both sides of one call. |
| `cursor.tool_call.id` | string | Always | Join key for the two sides of a call, on every surface. A call whose id is not an opaque identifier produces no `tool_io` record |
| `cursor.mcp.server.name` | string | Optional | `mcp` only. Customer-defined server display name, secret-scrubbed and cut at 256 characters (open) |
| `cursor.subagent.id` | string | Optional | `cloud_agent` only. The in-process subagent that made the call. Cloud Agents rarely start in-process subagents. Absent on the top-level agent's calls and on every record a `Task` subagent exports under its own conversation id |
| `cursor.grok_bot.provenance` | string | `grok_bot` only, always | `server` |
| `cursor.grok_bot.tool_call.id` | string | `grok_bot` only, always | Same value as `cursor.tool_call.id`. Join key to the call's `mcp_tool_call` and `tool_decision` rows. Deprecated as the join between the two `tool_io` sides; use `cursor.tool_call.id` |
| `cursor.grok_bot.parent_tool_call.id` | string | `grok_bot` only, optional | When the MCP call ran nested inside a `TS` code cell, that cell's `cursor.grok_bot.tool_call.id`. Absent for top-level calls and from older Grok Bot versions |
| `cursor.grok_bot.turn.id` | string | `grok_bot` only, optional | Same value as `cursor.conversation.turn.id` on this record |
| `cursor.grok_bot.event.sequence` | int | `grok_bot` only, optional | The sequence number of the call within its turn; absent from older Grok Bot versions |

**Truncated bodies:** when `cursor.conversation.content_truncated` is true, part of the source is missing. Check the flag before parsing; a flagged body that parses is still incomplete. A flagged body is one of:

- A prefix of the redacted text, which doesn't parse as JSON. Either the source crossed the cap, or scrubbing left it unparseable and Grok Build exported it flagged instead of exporting a less-scrubbed body.
- Valid JSON in which a document the connector had cut was closed at its last whole member, and the rest dropped.

**Credential keys:** both sides pass the same scrubber as message text. A second, key-based pass redacts the value of any JSON member or assignment whose key names a credential, whatever the value looks like. A key names a credential when:

- one of its words (split on `_`, `-`, `.`, space, and camel case) is a credential word: `password`, `passcode`, `passphrase`, `secret`, `token`, `auth`, `authorization`, `credential`, `cookie`, `pin`, `otp`, `ssn`, and their compounds such as `client_secret`, `X-Auth`, `secretValue`, or `passwordHash`
- its last word is `pass` or `pwd` (`db_pass`)
- `key` follows a qualifier such as `api`, `access`, `secret`, `private`, or `account` (`api_key`, `x-api-key`, `private_key`, `AccountKey`)

Values that stay:

- A key whose last word is metadata about a credential keeps its value (`token_count`, `token_type`, `api_key_id`, `auth_url`).
- A bare `key` redacts only a value shaped like a minted token, so an issue key exports and an API key doesn't.
- A boolean or null under a credential key stays.

**Nested credentials, headers, and tables:**

- An object or array under a credential key keeps its shape. Every leaf inside becomes the marker except its metadata members (`name`, `type`, `id`, `scopes`, `created_at`, and similar). So `secrets: [{"name":"NPM_TOKEN","value":"..."}]` exports the name and replaces the value.
- Header rows count too. In `[{"name":"Authorization","value":"Basic ..."}]`, the `value` or `val` sibling of a `name`, `key`, `header`, `id`, `label`, or `field` member on the list is redacted. So is a row that marks its own value as secret (`masked: true`, or `type` of `SecureString`, `CONCEALED`, or `password`), and the second item of a two-item array whose first is on the list (`["password","..."]`).
- Card fields held as numbers (`"cvc": 123`) become `[REDACTED: Card]`.
- A US social security number in the `123-45-6789` shape becomes `[REDACTED: SSN]`.
- ASCII `\uXXXX` escapes are decoded before scrubbing.
- In a table given as an array of arrays whose first row names the columns (a Sheets `values` range), every column whose header names a credential or a card field takes the marker in the rows below.
- A private-key block split across the items of one array (lines of a file, text blocks of a result) is redacted from its BEGIN line through its END line. One split across unrelated fields isn't.

**JSON inside text:**

- JSON a connector returns as text gets the same rules as structured content. A string leaf that holds a JSON object or array (an MCP text block, a webhook `body`, a log `message`) is parsed and walked by key like the document around it. So is a document encoded again inside one of those, at any depth up to the 256-level cap.
- The text around a document stays text. A summary line, a markdown fence, or a trailing note is scrubbed as prose, and an NDJSON leaf is walked line by line.
- Grok Build also reads the near-JSON spellings connectors produce: `&quot;` for quotes, a trailing comma before a closer, and a Python `str(dict)` with single quotes and `True` / `False` / `None`.
- A document the walk didn't change exports as the connector wrote it, whitespace and escapes included.
- A document with a redaction in it exports compact: whitespace removed, `\u00e9`-style escapes and `\/` respelled as the characters they name, only the last of duplicate keys kept, and a Python repr respelled as JSON. Numbers keep their digits (`12345678901234567890`, `1.0`, `-0`).
- A document the connector cut short (`[output truncated]`, a closed connection) is closed at its last whole member and walked. When that drops anything, the record is flagged with `content_truncated`.

See [MCP tool I/O](./opentelemetry-export.md) for what the scrubber doesn't catch.

## Options / Props

### Identity and joins

| Goal | Field | Coverage |
| --- | --- | --- |
| Dedupe logs | `cursor.event.id` | Every log record |
| Group by session or Bot | `cursor.conversation.id` | Logs when present. For Grok Bot, this value is the identifier for the Bot (its conversation id). |
| Group Grok Bot activity by turn | `cursor.grok_bot.turn.id` | `grok_bot.*` logs, Bot `skill.activated` logs, Grok Bot `conversation.tool_io` logs, and `api.request` / `api.error` logs with `cursor.surface=grok_bot`, when present. Not reliably present on `conversation.user_message` or `conversation.assistant_message`, so don't group those by it. |
| Order a Bot turn's actions | `cursor.grok_bot.event.sequence` | `grok_bot.*` and `conversation.tool_io` logs from current Grok Bot versions. Sort by it to order a turn's actions; gaps in the numbers are normal |
| Group the rows of one Bot tool call | `cursor.grok_bot.tool_call.id` | `tool_result`, `tool_decision`, `mcp_tool_call`, `computer_use_session`, `file_transfer`, `message_delivery`, `delegation`, guardrail escalations, Bot `skill.activated`, and, with tool I/O enabled, both Grok Bot `conversation.tool_io` sides |
| Tie a Bot's nested calls to their code cell | `cursor.grok_bot.parent_tool_call.id` | `grok_bot.*` logs and Grok Bot `conversation.tool_io` logs for calls that ran inside a `TS` code cell. Equals the cell's `cursor.grok_bot.tool_call.id` |
| Group a Bot voice call | `cursor.grok_bot.voice_call.id` | Every `voice_call` row, and the rows of turns that answered the call when present |
| Join the two sides of a tool call | `cursor.tool_call.id` | Both `conversation.tool_io` sides, on every surface, with tool I/O enabled |
| Join an approval ask to its answer | `cursor.grok_bot.decision.id` | `tool_decision` and the `tool_escalation` / `pause` / `interrupted` `guardrail` rows of the same call |
| Roll a subagent's actions up to its parent | `cursor.grok_bot.root_turn.id` | `grok_bot.*` logs with `client` provenance; `cursor.grok_bot.subagent.id` names the subagent |
| Join a Cloud Agent `Task` subagent to its parent | `success.agentId` in the body of the parent's `Task` `tool_io` result | Equals the subagent's `cursor.conversation.id`, with tool I/O enabled |
| Roll a Cloud Agent in-process subagent's tool calls up to its turn | `cursor.conversation.turn.id` | Cloud Agent `conversation.tool_io` logs, which carry the turn that started the subagent; `cursor.subagent.id` names the subagent |
| Attach prompts and responses to a session | `cursor.conversation.id` | `conversation.*` logs (Cloud Agents, local agents, and Grok Bot), only with the `conversation_content` opt-in |
| Group prompts and responses by turn | `cursor.conversation.turn.id` | `conversation.*` logs when present |
| Group by user | Resource attribute `cursor.user.account_id` | Logs and metrics when present. Joins to `id` in the Admin API `GET /teams/members` response. `cursor.user.email` on the same resource names the member directly. |
| Group by cloud Project | Resource attribute `cursor.project.id` | Logs and metrics from cloud Project runs. `cursor.project.name` on the log record names the Project |
| Reconcile billing | `cursor.usage_event.id` | `api.request`, `api.error`, and `api.correction` logs |

Exported logs carry no OpenTelemetry `trace_id` or `span_id` fields. Use `cursor.conversation.id` and `cursor.grok_bot.turn.id` to correlate Bots and turns. Metrics carry no correlation ids; use `api.request` logs for per-conversation token totals.

See [Joining sessions](./opentelemetry-export.md) on the setup page for recipes.

### Delivery semantics

- **Logs** are at-least-once. Transient failures recover automatically for about **7 days**; dedupe on `event.id`. Terminal rejections (persistent 4xx, bad payloads) are **not** replayed.
- **Metrics** are at-most-once. Failed metric requests are not retried or replayed.
- **No ordering guarantee.** Corrections can arrive after the requests they amend; order by record timestamp.
- **OTLP partial success** is honored. Rejected items are not re-sent.
- No backfill from before destination activation. Source retention upstream of export is also about **7 days** (separate from the delivery retry window).

## Notes

- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export/wire (retrieved 2026-12-23)

## Related

- [OpenTelemetry export](./opentelemetry-export.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
