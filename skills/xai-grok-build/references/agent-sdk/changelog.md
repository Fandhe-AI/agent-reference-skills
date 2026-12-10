---
source: https://docs.grok.com/build/agents-window/agent-sdk/changelog
---

# Agent SDK changelog

Release history of `@grok/agent-sdk`, 0.2.29 through 0.7.7.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (the `update` command):

```text
agent-sdk update
```

## Options / Props

| Version | Date | Sections in the source entry |
| - | - | - |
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

- This page is a version/date/sections table, not a full copy: the individual bullets of releases 0.7.2 and earlier are not reproduced, except the short Breaking changes and Minimum versions entries below. Releases 0.7.3 to 0.7.7 are reproduced in full under "Releases 0.7.3 to 0.7.7 (verbatim)". Read the source page for the complete per-release bullets of older releases.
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
- Source: https://docs.grok.com/build/agents-window/agent-sdk/changelog (retrieved 2026-12-07; 0.7.3 to 0.7.7 added 2026-12-10)

The sections below are the verbatim releases 0.7.3 to 0.7.7.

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
