---
source: https://docs.grok.com/build/agents-window/agent-sdk/changelog
---

# Agent SDK changelog

Release history of `@grok/agent-sdk`, 0.2.29 through 0.8.7.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (the `update` command):

```text
agent-sdk update
```

## Options / Props

| Version | Date | Sections in the source entry |
| - | - | - |
| 0.8.7 | 2026-12-22 | Minimum versions, Behavior changes, Fixes |
| 0.8.6 | 2026-12-22 | Behavior changes, New, Fixes |
| 0.8.5 | 2026-12-21 | Behavior changes, New, Fixes |
| 0.8.4 | 2026-12-18 | Behavior changes, New |
| 0.8.3 | 2026-12-18 | New, Fixes |
| 0.8.2 | 2026-12-18 | Minimum versions, Fixes |
| 0.8.1 | 2026-12-17 | Behavior changes, New, Fixes |
| 0.8.0 | 2026-12-15 | Breaking changes, Behavior changes, New, Fixes |
| 0.7.10 | 2026-12-11 | Behavior changes, New, Fixes |
| 0.7.9 | 2026-12-09 | Minimum versions, Behavior changes, New, Fixes |
| 0.7.8 | 2026-12-05 | Minimum versions, Behavior changes, New, Fixes |
| 0.7.7 | 2026-12-03 | Minimum versions, New, Fixes |
| 0.7.6 | 2026-12-01 | New, Fixes |
| 0.7.5 | 2026-11-30 | Minimum versions, Behavior changes, New, Fixes |
| 0.7.4 | 2026-11-27 | Minimum versions, Behavior changes, New, Fixes |
| 0.7.3 | 2026-11-24 | Behavior changes, New, Fixes |
| 0.7.2 | 2026-11-20 | Behavior changes, New, Fixes |
| 0.7.1 | 2026-11-20 | Fixes |
| 0.7.0 | 2026-11-19 | Minimum versions, Behavior changes, New, Fixes |
| 0.6.0 | 2026-11-03 | Minimum versions, Behavior changes |
| 0.5.0 | 2026-10-28 | Breaking changes, Minimum versions, Behavior changes, New, Fixes |
| 0.4.0 | 2026-10-27 | Breaking changes, Fixes |
| 0.3.0 | 2026-10-25 | GA Release, `persistent` option removed from `defineAgent` |
| 0.2.29 | 2026-10-23 | Bug Fixes |

## Notes

- This page is a version/date/sections table, not a full copy: the individual bullets of releases 0.7.2 and earlier are not reproduced, except the short Breaking changes and Minimum versions entries below. Releases 0.7.3 to 0.8.7 are reproduced in full in the release sections below (the source wording, with heading levels and link targets adjusted). Read the source page for the complete per-release bullets of older releases.
- 0.5.0 Breaking changes (verbatim):
  - No change to which file tools an `fs` agent has or what they do. Their results now use Grok Build's native tool-call shape instead of Agent SDK's earlier MCP-style text, in `tool_call` events, transcripts, and direct tool calls. The same holds without `fs`. Update code that parses these results. For example, a direct `read` call returns `{ status: "success", value: { content } }` instead of numbered lines.
  - With `fs`, a `tools` list gets only the file tools it names. Add `"read"`, `"ls"`, `"glob"`, `"grep"`, `"edit"`, and `"delete"` to keep them.
  - `@grok/agent-sdk/executors` is removed. Remove that import. The npm package has no replacement.
  - `synthesizeFileSystemTools` is removed. Pass your tree as `fs`.
  - `nearestNeighborMissHint` is removed. Read suggests nearby names when a file is missing.
  - `RunnerTurnRequest` carries `fs`, `reportedWorkspacePath`, and `settingSources` instead of `root` and `subagentInherit`.
- 0.4.0 Breaking changes (verbatim): The `FileSystem` type, its helpers, and its errors match the file tools, and the package root exports `readOnlyFs`.
- 0.3.0: GA Release; `persistent` option is removed from `defineAgent`.
- Minimum versions: 0.7.0 requires `@cursor/sdk` 1.4.2, so each model call's usage arrives as a `model_call.completed` event. 0.6.0 requires `@cursor/sdk` 1.3.0. 0.5.0 requires `@cursor/sdk` 1.2.0.
- 0.7.2 note: `channels` is now a reserved agent slug (alongside `v1`, `playground`, and `docs`); `cursorAccount` channel configurations accept up to 50 repositories or projects (up from 20).
- 0.7.0 `New` includes `teamsChannel()` from `@grok/agent-sdk/channels/teams`, `ctx.steer(message, { deliveryId })`, `ReminderHostApi.fireNow(id)`, `ReminderHostApi.createRequest(input)`, `Extension.namespace`, and an optional `agentId` on `launchCloudAgent`.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/changelog (retrieved 2026-12-07; 0.7.3 to 0.7.7 added 2026-12-10; 0.7.8 to 0.8.7 added 2026-12-23)

The sections below are the releases 0.7.3 to 0.8.7 as written in the source (heading levels and link targets adjusted).

### 0.8.7 (2026-12-22)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.7.0. A remote MCP server over HTTP or SSE now has 30 seconds to connect, and a server that takes longer fails with `MCP server connection timed out`. Before, the connection waited with no limit. A background command that a local agent starts now keeps running after the turn that started it ends or is cancelled, until the agent closes.

#### Behavior changes

- The Slack channel downloads an attachment only from an `https` link on a Slack file host, and sends the bot token only there. The Slack file hosts are `slack.com`, `slack-gov.com`, `slack-files.com` and their subdomains. The channel skips an attachment whose link is on any other host, and follows a redirect only while it stays on those hosts. Before, the channel sent the bot token to whatever host the attachment's link named.

#### Fixes

- The `agent-sdk mcp oauth` callback page shows the error value as plain text. Before, the page inserted that value as HTML. The callback pages also send a Content-Security-Policy that blocks scripts and framing, and the SDK drops control characters from the error value before the page or the CLI shows it. See [Authorize MCP OAuth](https://docs.grok.com/build/agents-window/agent-sdk/reference/cli#authorize-mcp-oauth).
- A follow-up turn runs on the model the agent is configured with now. Before, a follow-up sent to a cloud agent kept the model that cloud agent was created with, so every follow-up failed after a deployment moved to another model or the old model left the team's allowlist. When the Cloud Agents API refuses a model as unknown or retired, the turn now moves to the next model in `fallbacks`.
- The `cursor-cloud-agents` extension lists a cloud agent whose launch reply was lost, once that agent's status webhook arrives. The agent appears with its name in the list of the conversation that launched it. Before, the extension could read that agent but left it out of the list. See [Cloud agents](https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents#what-the-agent-can-do).
- `agent-sdk deployment update` changes the event repositories of a regular deployment. Before, it failed with `Deployment "<slug>" was not found` for a regular deployment and worked only for a multi-tenant install. A later `deploy` of a regular deployment still sets the list again, from `--cursor-events-repo` or from the source repository. The fix is on the server and needs no SDK upgrade. See [Replace event repositories](https://docs.grok.com/build/agents-window/agent-sdk/reference/cli#replace-event-repositories).
- On Grok Build hosting, a link to a session opens that session in the playground. This covers a session that is starting or stopped, and a session of a multi-tenant install. Before, such a link could open an empty overview with no session selected. The playground selects the session's row in Runs and loads its chat. The change is on the server and needs no SDK upgrade.

### 0.8.6 (2026-12-22)

#### Behavior changes

- A third-party MCP connection can no longer show a sign-in page on a Grok Build or xAI domain. The SDK declines such a URL sign-in request, whether the connection puts the page in the request's URL or mentions the domain in its message. This covers `cursor.com`, `grok.com`, `x.ai` and their related domains. Before, the SDK passed those requests on. Connections to Grok Build's own MCP service, including `defineConnection({ cursorAccount: true })`, are unchanged. A connection to another Grok Build or xAI service through a plain URL counts as third-party, so a sign-in link it sends to one of these domains is declined.
- On Grok Build hosting, `createReminder` now rejects when the session it is bound to cannot be read from storage. Before, the create succeeded and the reminder woke a second session. This applies only to a reminder created outside its conversation's turn. Catch the rejection in a route handler if the request should still succeed.

#### New

- On Grok Build hosting, the playground shows a Stop button while a session works. Stop asks first, then ends the session. It needs the permission to manage agent deployments. A session that was stopped reads Stopped in the session list. The change is on the server and needs no SDK upgrade.

#### Fixes

- On Grok Build hosting, an agent's connection that uses each person's own account (`credentials: "individual"`) sends that person a Connect card with a sign-in link when they have not connected. Before, the agent could not get a sign-in link, so it sent no card. The change is on the server and needs no SDK upgrade or redeploy. See [Run MCP connectors as the signed-in user](https://docs.grok.com/build/agents-window/agent-sdk/guides/per-user-connections).
- When the agent cannot get a sign-in link for such a connection, it now links the agent's own dashboard page and tells the person to connect their account in the Individual section of its MCP connectors. Before, it had no place to send them. An agent gets the change at its next deploy on this release.
- Sign-in messages on hosted agents link the agent's own dashboard page. A message that asks the agent's owner to reconnect a connection used to link the list of all deployed agents. An agent gets the change at its next deploy on this release.
- On Grok Build hosting, a reminder created outside its conversation's turn wakes that conversation's own session, also when the server has not loaded that session. Before, it woke a second session. An agent gets the change at its next deploy on this release.
- On Grok Build hosting, a reminder that fires while its session's turn still runs now fires again about a minute after it gives up waiting, instead of staying pending for up to 100 minutes. The session's running turn is no longer marked failed. A recurring reminder behind such a turn moves to its next occurrence. The change is on the server and needs no SDK upgrade.
- On Grok Build hosting, the playground shows a running session in Chat, Trace and Runs, also when an earlier session was stopped. Before, one stopped session emptied the session list, Chat and Trace stayed empty, and Runs said `0 runs`. A session the page cannot read no longer hides the others. The change is on the server and needs no SDK upgrade.

### 0.8.5 (2026-12-21)

#### Behavior changes

- Installed Agent SDK skills no longer load into every Grok Build chat. `npm install`, `agent-sdk init`, and `agent-sdk skills install` copy 13 skills into `~/.cursor/skills/agent-sdk`. Before, most of the copies were always applied, so Grok Build loaded them into every chat in every workspace. Now each copy carries file patterns instead. Grok Build keeps the skills out of the agent's skill list until the agent reads a file the SDK loads from a `bot/` or `agent/` folder, such as the agent file, the instructions, a tool, or a channel, or reads `evals/evals.config.ts` or a `*.eval.ts` file under `evals/`. Then it offers all 13. JavaScript projects are covered. You can still call a skill by name from the slash menu in any chat, and a project with its agent file at the root and no `bot/` folder gets the skills there or from its eval files. Existing copies change the next time this version installs: an `npm install` or `npx` of it, `agent-sdk init`, or `agent-sdk skills install`. If a project on the machine pins an earlier version, upgrade it, because each install there writes the old copies back. With pnpm or bun, which skip install scripts unless you allow them, run `agent-sdk skills install` once. If you no longer use the SDK, delete `~/.cursor/skills/agent-sdk`.
- `agent-sdk init` lists every skill the package ships in the new project's `AGENTS.md`, so a coding agent knows the skills before it reads a project file. Before, it named five. An existing project keeps its `AGENTS.md`.
- CLI output and error messages say "Agent SDK" where they said "BDK". The change covers the help for the `agent-sdk skills` commands, the output of `agent-sdk skills install` and `agent-sdk skills list`, and the prompt in `agent-sdk init` that offers to install the skills. It also covers the warning for a replaced OpenTelemetry provider, the error for a missing Grok Build credential, and the error for an `fs` or `root` that already has `/agent/skills`. Update a script that matches the old text. Command names and flags don't change.
- The playground's overview labels the version row "Agent SDK" instead of "BDK".
- On Grok Build hosting, `GET /v1/agent-sdk/:applicationId/sessions/:sessionId/events` returns `status: "idle"` for a session between turns. Such a session runs again when a request or a wake reaches it. `ended` now means the session is over and takes no more requests or wakes. Before, the route returned `ended` in both cases, so a loop that stopped at `ended` missed later turns. Keep polling through `idle` and stop at `ended`. The change is on the server and needs no SDK upgrade. The hosted route results page lists the statuses, and its sample loop now throws when a read returns `ended` with no events. Earlier versions of the page said a session stays `running` between turns. See [Session status](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#session-status).

#### New

- On Grok Build hosting, a read of a `failed` session includes `failure`, with a `code` and a `message`, when hosting can name the reason. `GET /v1/agent-sdk/:applicationId/sessions/:sessionId/events` returns the field. The one code today is `continuation_token_in_use`: a custom channel route's handler passed `send` a `continuationToken` that another session already holds. The change is on the server and needs no SDK upgrade. See [Failure reasons](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#failure-reasons).

#### Fixes

- `agent-sdk login --help` and `agent-sdk login --dry-run` show the default API key label as `agent-sdk (<hostname>)`, and `agent-sdk skills install --help` names the install folder `~/.cursor/skills/agent-sdk`. Before, they showed `bdk (<hostname>)` and `~/.cursor/skills/bdk`, which neither command uses.
- The webhooks guide and the channels reference no longer say that a reused `continuationToken` starts a new session on Grok Build hosting. Hosting fails a turn whose token a request in another session already used: the caller gets its `202`, the turn never runs, and the session's status becomes `failed`. Reuse a token only across requests that carry the same `X-BDK-Session-Key`. The behavior is not new; the docs described it wrongly. See [Keep one hosted session per thread](https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks#keep-one-hosted-session-per-thread).
- The `cursor-cloud-agents` extension matches an Origin repository against `cloud.repos` whether its URL path is `/git/<owner>/<repo>` or `/<owner>/<repo>`. Before, it refused a launch that named the repository in one form when `cloud.repos` listed the other.
- On Grok Build hosting, a turn that a schedule's `run` handler starts in another session, such as a Slack thread it hands work to with `receive()`, asks for the deployment's tools through the schedule's own session, which hosting can route to. Before, the turn asked through its own session, got a `404`, and ran without the tools. An agent gets the change at its next deploy on this release.
- An `optional: true` connection with `advertiseTools` is skipped when its `tools` or `disallowedTools` filter matches no tool on the server. The serve log now carries a warning for it that lists the server's tools, once for each distinct message. Before, nothing was logged. For a required connection, the error that fails the turn now names the server's tools; before, it could say the server listed none.
- The hooks reference no longer lists a `cost` field on `turn.completed`, which the event never carried. Events report token usage only, and a dollar amount exists only for a whole session, from `GET /v1/session/:sessionId/cost`. The hosted route results page documents the `execution` and `unreadableChunks` fields of a session read as [diagnostic fields](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#diagnostic-fields), and says to build on `events` and `status`. Nothing in the SDK or on the server changed.
- The hosted route results page now covers shortened events. A read with `waitMs` can return an event shortened and marked `liveTruncated: true` when the event is over 16 KiB, and a read without `waitMs` returns it whole. The event that ends a turn, `turn.completed` or `turn.failed`, arrives whole: the route holds it back until hosting has stored it, and returns it shortened only if that takes more than two minutes. The page's sample loop reads a shortened turn-end event again, so it returns the whole reply. This is how the server behaves, and it needs no SDK upgrade. See [Shortened events](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#shortened-events).
- On Grok Build hosting, a reminder that a session's turn arms with `createReminder`, or a Cloud Agent launch that the turn's session watches, sends the session's ID with its create request, so hosting can wake the custom-channel session that armed it. Before, the wake ran in a second session, and a conversation kept with `X-BDK-Session-Key` lost the wake's turn from its events on the key's next request. A reminder created outside a turn of its session isn't covered yet and can still wake a second session. An agent gets the change at its next deploy on this release, and reminders armed before that keep the old routing.

### 0.8.4 (2026-12-18)

#### Behavior changes

- `agent-sdk init` scaffolds per-user memory. A new project gets `bot/hooks/memory.ts` with `memoryHook({ scope: perUser })`, a `recall_memory` tool in `bot/tools/recall_memory.ts`, and a `## Memory` section in `bot/instructions.md` that points the model at the tool. Before, a new project kept one journal for every session and user, so what one person told the agent could surface in another person's session. Existing projects don't change, and `memoryHook()` without a scope still keeps the shared journal. See [Memory](https://docs.grok.com/build/agents-window/agent-sdk/reference/memory).

#### New

- `send()` takes an `outputSchema`: a `zod/v3` or `zod/v4` object schema, or a JSON Schema with `type: "object"` at its root. The turn's final reply must match the schema. The parsed value is `output` on the turn result and `data.output` on `turn.completed`, and `result` still holds the reply text. A reply that doesn't match fails the turn with code `structured_output_not_json` or `structured_output_schema_mismatch`. `POST /v1/session` and `POST /v1/session/:sessionId` take `outputSchema` as JSON Schema. A turn in the cloud, or on a model other than Claude, GPT, or Grok, fails. See [Structured output](https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions#structured-output).
- An eval case can fix what a tool returns. Pass `stubs` on the first `t.send` to map a tool name to `{ output }` or `{ error }`. A call to a stubbed tool returns that output or fails with that message, and the tool's code doesn't run. Tools the case doesn't name run for real. A stub can name a server tool, or an MCP tool from a connection with `advertiseTools: true`. `send()` and `POST /v1/session` accept `stubs` only for a session with `purpose: "eval"`. See [Pin what a tool returns](https://docs.grok.com/build/agents-window/agent-sdk/evals#pin-what-a-tool-returns).
- `memoryHook` takes a `scope` that decides which sessions share a memory. `perUser` and `perChannel` from `@grok/agent-sdk/memory` keep one memory per person, or one per Slack channel, Slack DM, or Teams conversation. A scope can also be your own function of the session that returns a key. When a scope returns `null`, the session has no memory, and no shared memory stands in.
- `perUser` gives a shared Slack or Teams thread no memory. On Slack and Teams it returns a key only in a DM, or in a thread that only its author can continue, because a session keeps the identity of whoever started it. To remember per channel in shared threads, use `perUser(session) ?? perChannel(session)`.
- `memoryRecallTool({ scope })` defines a server tool that returns the calling session's memory records. The model reads scoped memory only through this tool, so pass it the same scope as the hook.
- On Grok Build hosting, an agent whose memory hooks all have a scope isn't pointed at the shared journal in the first prompt of a session. Its model reads memory through the recall tool. Other agents get the same prompt as before.
- On Grok Build hosting, a custom channel route's `202` names the session the request runs in when the request carries the alias token. The response has `sessionId` and `followUrl`, and `GET /v1/agent-sdk/:applicationId/sessions/:sessionId/events` returns that session's events to the same token. Your server can send work, then read the reply, the status, and the token usage with no other credential. The change is on the server and needs no SDK upgrade. See [Hosted route results](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results).

### 0.8.3 (2026-12-18)

#### New

- `initSlackManual` from `@grok/agent-sdk/channels/slack` accepts `botScopes` and `chatWriteCustomize`, and applies them to the manifests it writes.

#### Fixes

- `agent-sdk slack manifest` and `agent-sdk slack init --manual` read `slack-manifest.json`. Their manifests request the file's `botScopes` list instead of the default scopes, and follow its `chatWriteCustomize` setting. Before, both commands ignored the file, so a scope you added there never reached the manifest. A malformed file stops the command before it writes anything.

### 0.8.2 (2026-12-18)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.6.1.

#### Fixes

- `launchCloudAgent` accepts `agentId` together with `cloud.envVars`, and generates an `agentId` when you omit one. Retrying a failed launch with the same `agentId` returns the existing cloud agent instead of starting a second one. On Grok Build hosting, launches with `cloud.envVars` also arm a stop watch and return `watching: true` when watched.
- On Grok Build hosting, a retried delivery with `cloud.envVars` continues on the cloud agent from the first try instead of starting a second agent. An agent gets the fix at its next deploy on this release.

### 0.8.1 (2026-12-17)

#### Behavior changes

- `launchCloudAgent` checks a caller-chosen `agentId` before it sends a request. The id must be a `bc-<uuid>` whose UUID is version 1 to 5 or 7. Before, the Cloud Agents API refused any other id with a `400`. Ids the extension generates pass the check.

#### New

- `GitHubPullRequestEvent` has an optional `authorId`, the GitHub account id of the pull request's author. A renamed account keeps its id, so match an author by `authorId` instead of `authorLogin`. The field is undefined when a `--cursor-events` delivery arrives without its webhook body.

#### Fixes

- On Grok Build hosting, a turn that writes 64 MiB or more of events keeps its transcript and final output. Before, the store refused the write and the turn's whole history was lost. The store still refuses a single event of 64 MiB or more, and the turn keeps its other events. An agent gets the fix at its next deploy on this release.
- On Grok Build hosting, a schedule's `run` handler that hands work to a channel with `receive()` keeps the deployment's tools in the session it starts. Before, a turn in that session got a `404` for its tools and ran without them.
- A binary file in `workspaceFiles`, such as a zip or a PDF attached in Slack, reaches the session workspace intact. Before, the write replaced every byte that isn't valid UTF-8, and the file could not be opened. A custom file system that stores text only now refuses a binary file with a `workspaceFiles failed to write` error.
- `classifyExpectedDeliveryFailure` returns `usage_limit` for a failure message that says a team has used all its credits.
- The playground trims trailing whitespace from shell output in linear time instead of backtracking on long runs of whitespace.

### 0.8.0 (2026-12-15)

#### Breaking changes

- Traces follow the OpenTelemetry GenAI semantic conventions v0.1.0 by default. `AGENT_SDK_OTEL_SEMCONV` now defaults to `standard` instead of `legacy`, and an unknown value falls back to `standard`. Turn, tool, and subagent spans are named `invoke_agent <agent>`, `execute_tool <tool>`, and `invoke_agent <subagent>` instead of `agent_sdk.turn`, `agent_sdk.tool`, and `agent_sdk.subagent`. Their attributes move to `gen_ai.*` keys, for example `cursor.conversation.id` to `gen_ai.conversation.id` and `cursor.tool.name` to `gen_ai.tool.name`. Dashboards, monitors, and span-based metrics that query the old names stop matching. To keep the old format, set `AGENT_SDK_OTEL_SEMCONV=legacy`. On a hosted agent, add it to `hosting.secretNames` and set it with `agent-sdk secret set`. Metrics and log records don't change. See [Trace format](https://docs.grok.com/build/agents-window/agent-sdk/guides/opentelemetry#trace-format).
- In the `standard` and `both` formats, turn spans no longer carry `gen_ai.usage.cache_read.input_tokens`, `gen_ai.usage.cache_creation.input_tokens`, or `gen_ai.usage.reasoning.output_tokens`, because the conventions define cache and reasoning usage only on model inference spans. Those counts stay on turn spans as `agent_sdk.usage.cache_read_tokens`, `agent_sdk.usage.cache_write_tokens`, and `agent_sdk.usage.reasoning_tokens`.

#### Behavior changes

- With message content capture on, `gen_ai.output.messages` no longer includes `finish_reason`. Read the reply's finish reason from `gen_ai.response.finish_reasons`. A failed tool call no longer records `gen_ai.tool.call.result`.
- A hosted deploy takes a disk-only snapshot by default, so each session starts a new process from the saved disk instead of resuming a saved memory image. To keep the memory image for one deploy, pass `agent-sdk deploy --snapshot-mode full_vm`. A rollback keeps the snapshot mode of the release it restores.
- A deploy with no `--cursor-events-repo` watches its GitHub or Origin source repository on that forge only. Before, it also watched the repository with the same `owner/name` on the other forge. To watch both, pass `--cursor-events-repo owner/name`. The change applies at an agent's next deploy.

#### New

- `agent-sdk deploy --snapshot-mode` takes `disk_only` or `full_vm` and sets the snapshot that this deploy's sessions start from.
- `--cursor-events-repo` accepts a GitHub or Origin repository URL, with or without `https://` and `.git`, and watches the repository on that forge only. A bare `owner/name` still watches it on both.
- When the server refuses a deploy and names a next step, `agent-sdk deploy` prints that step with the request ID. With `--json`, the error's `details` carries the error code, the source control provider, and whether a retry can help.
- The [Egress IPs](https://docs.grok.com/build/agents-window/agent-sdk/reference/egress-ips) page lists the public IPv4 addresses that hosted agents connect out from, with a JSON feed to read on a schedule. Use it to allowlist a service that accepts traffic only from known addresses, such as an OpenTelemetry collector.

#### Fixes

- A deploy that watches a GitHub repository where Grok Build's GitHub App isn't installed fails on the first try, and the error names the repository and how to fix it. Before, it retried for minutes and then failed with a bare error.
- A GitLab deploy that can't reach the GitLab host, or whose GitLab sign-in expired, fails with an error that says so. Before, both failed as if the project weren't connected.
- When an agent's state store fails to open, the next turn tries to open it again. Before, every later turn failed until the server restarted.
- Ending a session while a turn runs no longer closes the agent under that turn. The agent closes when the turn ends.
- A turn that fails right after it starts a run cancels that run instead of leaving it running with nothing waiting for it.
- The Slack channel redacts `grok_` API keys in tool cards and error replies, as it already does for `crsr_` keys.

### 0.7.10 (2026-12-11)

#### Behavior changes

- An Origin channel that coalesces queued events groups comments by review thread, review requests together, and pull request updates together. Events from different actors can share those queues. Other Origin events still queue by actor. An Origin channel that does not coalesce is unchanged.

#### New

- The Origin channel exports helpers to read a pull request, list its files, find one file, and post a comment. A short rate limit retries once. A long rate limit is returned to the caller.
- The Origin channel exports `resolveOriginPullTarget`. It rejects a repository that is not allowlisted. On an Origin session, it also rejects a pull request that does not match the session.
- The Origin channel exports admission helpers that let concurrent pull request turns run, preempt a superseded head, and release a finished hold.
- `agentSessionUrl`, `cursorOriginUrl`, and `isTrustedCursorUrl` build Grok Build website links. Generated links stay on the configured website origin. A URL that carries credentials is rejected.

#### Fixes

- A hosted turn can run until it finishes, stalls, or reaches its turn ceiling. The previous fixed limit stopped long turns early.
- A hosted agent can keep using a renewed deployment token during a long turn after a disk snapshot restore.

### 0.7.9 (2026-12-09)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.5.6.

#### Behavior changes

- Local MCP tool calls use the Grok Build IDE's bounded timeout by default, with a 120-second idle timeout that progress notifications reset and a 1-hour total cap. The fixed 60-second limit is gone.

#### New

- The `cursor-cloud-agents` extension can pin a saved cloud environment. Set `cloud.env` to `{ type: "cloud", id: "<uuid>" }`, or list saved environment UUIDs in `environments` so `cloud__launch` can target one through `environment_id`. `cloud.env.id` cannot combine with `cloud.repos`, and `POST /v1/session` rejects that pair with HTTP 400. A mount that sets `cloud.env.id` or `environments` defaults `needsApproval` to `false`, as `cloud.repos` does.
- The `cursor-cloud-agents` extension adds the `cloud__artifacts` and `cloud__download_artifact` tools, and exports `listCloudAgentArtifacts`, `downloadCloudAgentArtifact`, and `cloudAgentArtifactViewerUrl`. They list a cloud agent's artifacts, save one into the session workspace, and return a durable `cursor.com` viewer link in place of a short-lived storage URL.
- GitHub check output accepts `images`. `CiCheckOutput` gains an optional `images` field, and `createGitHubCheck`, `createGitHubCheckRun`, and `updateGitHubCheckRun` send each image to GitHub as `image_url`.
- A GitHub or Origin hook can set `admission` to `"preempt"` or `"coalesce"` on the turn dispatch it returns. `GitHubTurnDispatch` gains the field, and `OriginTurnDispatch` already has it. A dispatch that omits `admission` keeps `"preempt"`.
- `OriginChannelState` adds the nullable `headSha`, `headRef`, and `baseRef` fields, as `GitHubChannelState` has. A wake with no pull request refs keeps the last known values.
- On hosted v2 deployments, a GitHub or Origin pull request turn that returns `admission: "coalesce"` joins the running turn for the same pull request, and a turn that returns `"preempt"` stops the running turn. Pull request agents that were frozen on an earlier release keep running turns in order until you redeploy them.

#### Fixes

- Local runs no longer auto-resume a finished turn, and retry restarts are capped per turn so a recurring error stops instead of looping.
- On Bitbucket Cloud, `createBitbucketPullRequestReadApi(ctx.bitbucket).listChangedFiles` reads the pull request's own file list page by page and fetches patches a few files at a time, so a large pull request loads. A file whose patch is over the size limit comes back without `patch`, and the `onDiagnostic` option receives a `patch-too-large` diagnostic. `BitbucketPullRequestDiffInput` is deprecated, and `listChangedFiles` ignores it.
- With `agent-sdk serve --bearer-token`, the playground shows a bearer token field at the top of the page when the server answers `401`, and the token stays after a refresh.

### 0.7.8 (2026-12-05)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.5.5. Local runs proceed unattended without stopping on question prompts, use a 90-second stream stall window for large uploads, and support URL-mode MCP elicitation.

#### Behavior changes

- `agent-sdk deploy` prints a non-blocking warning on stderr when agent source files reference `CURSOR_API_KEY` and points to `getClient()` from `@grok/agent-sdk`. Local `.env` files, `agent-sdk dev`, `agent-sdk serve`, and `agent-sdk deploy --json` stay silent.

#### New

- Interactive Playground and Slack turns handle URL-mode MCP elicitation on configured direct HTTP and stdio MCP connections. Turns show a private sign-in prompt and retry the tool call after sign-in. `@grok/agent-sdk` exports `McpElicitationHandler`, `McpElicitationRequest`, `McpUrlElicitationRequest`, `McpElicitationAction`, `McpElicitationResponse`, and `RunnerTurnRequest.onMcpElicitation`.

#### Fixes

- Agents with `modelFallbacks` now advance to the next model when a provider is unreachable or returns a terminal provider error.
- `agent-sdk serve` opens its HTTP port before loading saved eval history and restores that history on the first eval request.

### 0.7.7 (2026-12-03)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.5.4. Turns reuse built-in tool results on automatic resume, cap repeated server-failure retries, and keep host Grok Build credentials out of sandboxed stdio MCP servers.

#### New

- `getClient()` from `@grok/agent-sdk` (`CursorClient` and `CursorClientOptions`) creates an authenticated Grok Build API client with `fetch()` and `token()`. On Grok Build hosting, `getClient()` and built-in host features use the bound Grok Build API key, or exchange the deployment OIDC token for a short-lived bearer token when no key is bound or pod tokens are enabled for the deployment. Locally, `getClient()` reads `options.apiKey`, `CURSOR_API_KEY`, `CURSOR_API_KEY_FILE` (including symlinks), `CURSOR_SERVICE_ACCOUNT_KEY`, or `agent-sdk login` credentials. See [Workload identity](https://docs.grok.com/build/agents-window/agent-sdk/guides/workload-identity).
- `@grok/agent-sdk/extensions/cursor-cloud-agents` exports `cancelCloudAgent(ctx, agentId)` to cancel a running cloud agent from tool, hook, or channel code.

#### Fixes

- On Grok Build hosting, Slack `@mentions` from other bots now reach agents that configure `engagement.botMentions.allowFrom`. Allowed bots start or continue a session, while unlisted bots skip the turn and log `bot mention dropped`.
- In `slackChannel()`, automatic thread titles and `thread.setTitle()` now run only in the app's direct messages. Public and private channel threads skip the call instead of logging a `no_permission` error from Slack.
- Credentialed shallow clones in `@grok/agent-sdk/scm` pass git configuration in `GIT_CONFIG_PARAMETERS`. Hosts running Git older than 2.31 now send authentication headers instead of failing with `401`.
- The `prompt` template tag trims trailing blank lines in linear time instead of backtracking on long runs of blank lines.
- `agent-sdk serve` loads only the serve command at startup, cutting local cold startup time by 8 to 10 percent.

### 0.7.6 (2026-12-01)

#### New

- The package ships an `agent-sdk-audit` skill. It reviews an existing agent without changing it and writes a ranked report with no secret values.

#### Fixes

- On Grok Build hosting, `receive()` from a channel route handler now starts or continues the target channel's session, as it does locally and from a schedule. For example, a route can hand a question to a Slack thread, and later replies in that thread continue the same session.
- On Grok Build hosting, a delivery whose handed-off turn fails, is cancelled, or hits a usage limit now reports that failure instead of a success.

### 0.7.5 (2026-11-30)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.5.3.

#### Behavior changes

- Non-text MCP tool blocks with base64 `data` (such as audio) now pass a short summary line to the model instead of raw base64 data.

#### New

- Session event streams emit `summary` events for automatic context compaction. The root package exports `SummaryEventData` and adds `summary` to `SessionEventPayload`.
- `teamsChannel()` supports Microsoft Teams Adaptive Card `Action.Execute` clicks alongside `Action.Submit`, with `verb` and `label` on `TeamsCardAction`.
- Cloud Agent skill improvements.

#### Fixes

- Gracefully handle dropped agent connections during long runs.
- Scope multi-project `cursorAccount` GitLab requests on Grok Build hosting to the target project to prevent mixed-credentials errors.
- Bug fixes and improvements.

### 0.7.4 (2026-11-27)

#### Minimum versions

- `@grok/agent-sdk` requires `@cursor/sdk` 1.5.2, so local runs enforce team MCP allowlists on inline MCP servers.

#### Behavior changes

- A `cursorAccount` GitLab or Bitbucket channel no longer publishes a direct webhook URL when its webhook secret is set, which matches GitHub. Its events arrive through your Grok Build account connection. After you redeploy, requests to the old direct URL return 404.
- When a built-in Teams reply splits a long fenced code block across messages, each message closes the fence and the next one reopens it, so every part renders as code. Plain text splits at the same places as before.
- The MCP OAuth callback route (`/v1/mcp-oauth/callback`) now requires the agent's HTTP auth. On hosted deployments and on servers that require auth (such as `--auth-token` or channel auth), interactive turns ask you to run `agent-sdk mcp oauth <connection>` from a terminal (with `--store` on hosted deployments) instead of posting a browser Authorize link that cannot finish there. Connections with `credentials: "individual"` send no Connect link there, and the turn answers without them.

#### New

- `ctx.host.teams` gives tools, hooks, schedules, and channel handlers a Teams client. Use it to send proactive messages, edit or delete messages, and add or remove reactions outside a reply. It uses your Teams channel's credentials, or the default `TEAMS_*` variables when the project has no Teams channel.
- `@grok/agent-sdk/channels/teams` exports `createTeamsConnector`, `TEAMS_REACTION_IDS` with 16 Teams reaction ids, and `splitTeamsMarkdown`, which splits Markdown to fit a Teams message without breaking code blocks.
- `TeamsConversation.aadGroupId` holds the Microsoft Entra group id of a channel conversation, so you can build a Teams link to a thread without extra configuration. It's unset outside channels.
- `agent-sdk channels teams package --outline-icon <file>` and the `outlineIcon` option of `buildTeamsAppPackage` set a custom 32x32 PNG outline icon. Without them, the package keeps the default icon.
- `agent-sdk channels teams doctor --skip-azure` skips the three Azure Bot Service checks for a bot registered in the Teams Developer Portal. It still checks your credentials, token issuance, and messaging endpoint.
- MCP URL-mode elicitation now covers local process MCP servers, hosted `cursorAccount` connections with `credentials: "individual"`, and the CLI. When a tool asks the user to sign in during an interactive turn, the user sees the destination host and a sign-in link, and the tool call resumes after sign-in. A turn without a signed-in user fails with a "needs a signed-in user" error and doesn't fall back to a service account. `agent-sdk chat` prints the link in the terminal, and `agent-sdk run --json` lists pending sign-in requests in `parkedAuths`.

#### Fixes

- On Grok Build hosting, turns that launch a cloud agent work again for agents that don't set `cloud.envVars`. Since 0.7.0, each such turn failed after about 20 seconds with `Bad Request: Invalid bcId format` and created no cloud agent. A retried delivery still continues on the cloud agent that its first attempt created.
- On Grok Build hosting, when a retried turn reattaches to an existing cloud-agent run, replayed tool results keep their output and mark failed, rejected, or permission-denied calls as errors instead of arriving empty as successes.
- Teams app packages from `agent-sdk channels teams package` set `"supportsChannelFeatures": "tier1"` in `manifest.json`, so commercial Teams tenants and org catalogs accept the upload without edits. `TeamsAppManifest` now requires that field.
- Teams activity ids that start with `0:` are normalized. Reactions, edits, and deletes on those messages work, and a channel post and its replies stay in one session.
- In Teams, handlers receive message text without the comma or colon that follows a leading bot mention, so `@Bot, hello` and `@Bot: hello` both arrive as `hello`.
- On Grok Build hosting, a healthy Teams agent's session run logs no longer start with a false `idle: set TEAMS_APP_ID, TEAMS_APP_PASSWORD, and TEAMS_TENANT_ID` warning. An activity that arrives without credentials still gets HTTP 503 and a warning.
- Long conversations no longer slow down the end of each turn. The SDK lists a conversation's saved checkpoints in one call instead of 50 at a time.
- The [Deployment](https://docs.grok.com/build/agents-window/agent-sdk/deployment#how-egress-works) page now says the team egress allowlist applies to the three Microsoft Teams hosts, as the [Teams](https://docs.grok.com/build/agents-window/agent-sdk/guides/teams#deploy) guide does. A team that restricts egress must add all three.

### 0.7.3 (2026-11-24)

#### Behavior changes

- Unfiltered `reminders.list()` calls and `GET /v1/dev/reminders` return only live reminders; lists filtered by `purpose` or `continuationToken` keep finished reminders.
- Runtime and CLI log tags use the `sdk` prefix (`[sdk]`, `[sdk:otel]`, `[sdk/slack]`) instead of `bdk`.

#### New

- Bitbucket Cloud and Data Center support landed (breaking change: Bitbucket and GitLab clients and handles now require `transport`).
- `AGENT_SDK_OTEL_SEMCONV` adds OpenTelemetry GenAI semantic convention trace formats, with opt-in message capture via `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` (see [OpenTelemetry](https://docs.grok.com/build/agents-window/agent-sdk/guides/opentelemetry#trace-format)).
- Direct HTTP MCP servers support URL-mode elicitation in Slack and the playground, showing a private sign-in link and retrying after sign-in.
- `SlackMessage.actionToken` exposes Slack's `action_token` on inbound `app_mention` and `message` events.

#### Fixes

- On Grok Build hosting, scoped-package agents (`@scope/name`) store session records, events, continuations, and logs in framework file storage so history and event views populate.
- In the playground, the run-history table includes all of its compiled styles.

## Related

- [CLI](./reference-cli.md)
- [Agent config](./reference-agent-config.md)
- [Channels](./reference-channels.md)
