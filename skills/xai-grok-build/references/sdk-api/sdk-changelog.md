---
source: https://docs.grok.com/build/agents-window/sdk/changelog
---

# Grok Build SDK Changelog

Release notes for the Grok Build SDK, covering `@cursor/sdk` on npm and `cursor-sdk` on PyPI (versions 1.0.20 through 1.5.4).

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/sdk/typescript

```bash
npm install @cursor/sdk
```

Snippet taken from https://docs.grok.com/build/agents-window/sdk/python

```bash
pip install cursor-sdk
```

## Notes

- Source: https://docs.grok.com/build/agents-window/sdk/changelog (retrieved 2026-12-07; 1.4.2 and 1.5.0 to 1.5.4 added 2026-12-10)
- TypeScript and Python ship from the same release and share a version number starting with 1.0.24.

### 1.5.4 (Dec 3, 2026)

#### Breaking changes

- Local agents run a tool that has side effects only after its step's checkpoint is saved, so a resume or a retry never runs it twice. Such a tool now starts when the model finishes streaming its step, not while the model is still streaming, so tools no longer overlap the rest of the step. Nothing changes on your side; the first such tool in a step starts a little later.
- A local agent with extra workspace `dirs` and `"project"` also loads, best effort, the `AGENTS.md` above each workspace root inside its git repository. A single-root agent is unchanged: it already gets these as in-root rules. Set the new `local.loadParentRules` (Python `load_parent_rules`) to `false` to opt out.
- A stdio MCP server that runs inside the sandbox no longer inherits `CURSOR_API_KEY`, `CURSOR_AUTH_TOKEN`, `CURSOR_AUTH_TOKEN_FILE` or `CURSOR_SERVICE_ACCOUNT_KEY` from your process's environment. If a server needs one of them, set it in that server's `env`.
- On Linux, a sandboxed command with network access off can connect only to Unix sockets that its own processes listen on. It can no longer reach other programs through their socket files, such as an SSH agent, a Docker daemon or a tmux server. If an agent's commands need one of those, turn the sandbox off for that agent with `sandboxOptions: { enabled: false }`.

#### Added

- `send(message, { limits: { maxSteps, maxOutputTokens } })` caps one local run. `maxSteps` counts the main agent's model calls, and `maxOutputTokens` counts their output tokens; `Task` subagents are not counted. Once a cap is reached, no further model call starts, and the run ends with `status: "error"`, `error.code: "run_limit_reached"`, and the text and `usage` it already has. Run limits must be turned on for your account: until then, a run that sets them fails before its first model call and asks you to contact Grok Build support. It never runs without the cap. Empty, zero or fractional limits throw a `ConfigurationError`, and so does `limits` on a cloud agent. The `RunLimits` type is exported. TypeScript only for now.
- Cloud runs can hand a `model-call-completed` update to `onDelta` after each model call, as local runs already do, once Grok Build turns this on for cloud agents. Older SDK versions never receive these updates. On cloud runs, `run.usage`, the `usage` stream event and `onStep` still update when the turn ends.
- An `mcpServers` entry takes `skills: "auto" | "approve" | "disabled"`. With `"auto"`, a local agent tells that MCP server it supports MCP skills. Local SDK agents leave skills off for any other value, which is the default. Cloud agents ignore the field. The `McpSkillsMode` type is exported.
- `agent.resumeTurn(options?)` continues a local agent's cancelled, failed or crashed turn from the last step its run saved, and returns a `Run` like `send()`. It never sends a prompt again, keeps the turn's mode (its options take no `mode`), takes `options.model` like `send()`, and ignores `local.force`, so a resume never expires another run. Each run records on its run row what it was started to do, and resume reads that record. Every refusal writes nothing. It throws `ConfigurationError` on cloud agents; a `ConfigurationError` with code `resume_not_interrupted` when the last run finished or its turn already ended in a final answer; and a `ConfigurationError`, not retryable, with code `resume_options_missing` when the send had `local.customTools`, `local.fs`, `local.reportedWorkspacePath` or `mcpServers` and the resume does not, so pass them again.
- `resumeTurn()` throws a retryable `AgentBusyError` (`agent_busy`), unlike `send()`'s, which is not retryable, while another run may still be running the turn: when another run started first, or while the process that ran the turn is alive and this process did not see the turn stop. After `Agent.cancelRun()` from another process, `send()` succeeds and starts a new run, but `resumeTurn()` keeps refusing until the process that ran the turn exits. Right after a cancel, `resumeTurn()` can wait up to 5 s for the stopped run's checkpoint writes, and throws `agent_busy` if they haven't settled.
- `resumeTurn()` throws a `ConfigurationError`, not retryable, with code `resume_nothing_saved` when the run saved nothing of its turn. The SDK does not store prompts, so send yours again yourself when that is safe. It uses code `resume_missing_last_run` when the SDK can't tell how the last turn ended, for example when an older SDK version wrote the run or the last run was a `summarize()`.
- `resumeTurn` is optional on the `SDKAgent` type, so your own `SDKAgent` implementations, mocks and wrappers keep compiling. Every agent the SDK returns has it; call it as `agent.resumeTurn?.()`.

#### Changed

- When a local agent connects to an MCP server, it no longer claims to support form prompts or embedded app views, which the SDK cannot show. Servers that ask for them now take their fallback path instead of getting an error. A tool that requires MCP tasks fails with a message that names the server and the tool.
- Run streams, in TypeScript and Python and for local and cloud agents, no longer send the same `running` tool-call event twice in a row for one call. A call whose arguments change still sends each change, and completed and error events always arrive. `onDelta` still receives every raw update.
- A shell command line that starts with a backslash right after a line break can no longer hide a command from the command checks. Such a command is no longer approved by an allowlist entry for the command before it, and a team denylist refuses it.
- A remote MCP server can no longer redirect its requests to a URL your team's MCP policy blocks.
- Sandboxed commands on Linux can no longer rename a protected `.git` folder aside to get around the sandbox's read-only git config and hooks.
- When GitHub rate-limits a plugin download, local runs pause fetches from that repository for at least a minute instead of asking again for every plugin, and keep loading the plugin versions already installed.

#### Fixed

- When a local run's connection stalls during a built-in tool call and the run resumes on its own, the tool's first result is reused instead of the tool running again. This covers shell commands, file writes, edits and deletes, and subagent tasks.
- A local run whose stdio MCP server must run in the sandbox under your team's MCP policy now starts that server even when the shell sandbox is off or unset. If the machine cannot run the sandbox, an MCP server passed in `mcpServers` fails at once with that reason, instead of being dropped without a message.
- A local turn whose server keeps failing without completing a step ends after three failures with the server's error, instead of retrying for as long as it runs.
- Grep on one binary file, searched by its path, reports the match instead of "No matches found".
- Reading an MCP resource that has several text parts returns all of them, joined with a blank line, instead of only the first.
- On Windows, a PowerShell profile that calls `Set-StrictMode` no longer adds an `InvalidOperation` error to the output of every command.
- Installing a plugin on a machine without git now fails with a message that says how to install git, instead of opening the macOS developer tools prompt or failing with `spawn git ENOENT`.
- With Git older than 2.31, plugins from a team marketplace served by Origin install, and the SDK's git safety settings apply. Before, Git ignored them.
- On the default SQLite store, when several processes call `resumeTurn()` on the same agent at once, only one resumes the turn and the others get `agent_busy`; concurrent `send()` calls there that lose now also get `agent_busy` instead of a raw `UNIQUE constraint failed` error.
- When the shared clone of a plugin repository fails or takes over 30 seconds, local runs fetch only each plugin's own folder instead of the whole repository, and fall back to a full clone of the repository when that fails.

### 1.5.3 (Nov 30, 2026)

#### Changed

- When an MCP tool returns audio, or any other non-text block that carries base64 `data`, the model and the tool result see one short line naming its type, mime type and size, such as `[audio content (audio/wav, 2008 bytes). It is not text, so its contents are not included.]`, instead of the base64 data. Text, images and resources read as before.
- A turn the server refuses with an HTTP/2 `ENHANCE_YOUR_CALM` stream reset (for example, a request that has grown too large for the server's front end) fails on the first attempt with a "Request rejected" error that carries the reset text. Before, the SDK resent the same request up to ten more times over several minutes and then reported "Connection failed repeatedly". If the failed attempt already delivered a checkpoint, the run still resumes from it. Other HTTP/2 resets, and errors the server marks as retryable, retry as before.
- Local runs with subagents rewrite a subagent's transcript only when its state changed, instead of rewriting every subagent's transcript at each checkpoint.

#### Fixed

- A local run's in-process custom tool `execute` runs once per `toolCallId`. When the backend connection dropped mid-call, the run resumed and delivered the same call again, so `execute` ran a second time with the same arguments and only the second result was kept. A repeated delivery now waits for, or returns, the first call's result, including an error. Distinct calls, calls with an empty `toolCallId`, and cloud runs behave as before. A crashed process still runs the tool again on a later resume.
- Python: when `Client.launch_bridge` or `AsyncClient.launch_bridge` fails after the bridge has started, the SDK now stops the bridge's whole process tree before raising. Before, only the launcher shell stopped, and the bridge's `node` process kept listening on a local port with its callback token on its command line. The async client also no longer prints an `Event loop is closed` or `I/O operation on closed pipe` traceback at shutdown.
- A long local run whose connection drops now and then no longer stops with "Connection failed" after ten drops in one turn. The ten-retry limit now counts only drops since the run last completed a step, so a turn that waits on hour-long background shells keeps resuming as long as it moves on. Ten drops in a row without a completed step still end the run, and `maxRetries` still counts the whole turn.
- An MCP tool image whose header declares more pixels than the decoder allows is replaced with an `[Image omitted: …]` note instead of being passed to the model. This covers a PNG with a second IHDR header that declares a larger size, and a WebP the runtime has no codec for.
- Local runs write each managed skill's `SKILL.md` to a temporary file and rename it into place, so a process that exits mid-sync leaves the previous file instead of a truncated one.

### 1.5.2 (Nov 25, 2026)

#### Added

- `RateLimitError` carries `rateLimit`, `{ limit, remaining, reset }`, read from the `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset` headers of a Cloud Agents API 429, next to `retryAfterMs`. A field is set only when the server sent a whole number, and `rateLimit` is absent when none could be read. `toJSON()` includes it. The `SdkRateLimit` and `RateLimitErrorOptions` types are exported. The SDK still retries nothing on its own.
- A run store's `createFollowUpRun` returns a `FollowUpRunRecord`, a `RunRecord` that may carry `closedOrphanRunId`, the run it cancelled because that run's host process had exited. A store that returns a plain `RunRecord` still type-checks.

#### Changed

- `@cursor/sdk` bundles `@bufbuild/protobuf`, `@connectrpc/connect` and `@connectrpc/connect-web` instead of listing them in `dependencies`. An install now resolves only an analytics client and the `zod` peer, so dependency scanners no longer flag protobuf-es 1.x in it.
- When a local agent's run is still active and its host process is alive, `send()` throws `AgentBusyError` with code `agent_busy`, instead of `UnknownAgentError`. The message now names the run and how to free it: `Agent <id> already has active run <runId>. Cancel it with Agent.cancelRun("<runId>") or preempt it with send(message, { local: { force: true } }).` Code that matched the old message exactly should check the error class or code, or match the start of the message. The Python SDK raises `AgentBusyError` for it.

#### Fixed

- A local agent whose host process exited mid-run is no longer stuck busy. `Agent.resume` and the next `send()` cancel that run, record one cancelled status on it, and run the new message, without `force`. A run whose host process is still alive is never cancelled. On Linux a reused process id doesn't count as alive; on macOS and Windows it keeps the run busy. A run that crashed before it started still needs `force`, and a custom run store gets this recovery on `resume` only.
- When a run's stream closes while a tool call is still running and the tool then fails, the host process no longer gets an unhandled `WriteIterableClosedError` rejection.
- When the agent edits a file read as Windows-1252 (`latin1`), characters such as curly quotes, dashes and `€` are written back instead of `?`.
- An edit to a CRLF file whose first line is longer than 8 KB keeps CRLF line endings.
- Local runs no longer delete a skill folder in `~/.cursor/skills-cursor` that they didn't write when the server disables that skill or marks it as not for local agents. A self-hosted worker on the same machine writes its cloud agents' skills there.
- A marketplace plugin whose marketplace entry names its own repo as the source now installs in local runs.

### 1.5.1 (Nov 25, 2026)

#### Added

- `configureCursorSdk({ local: { diagnosticLogs: true } })` writes a local run's internal warnings and errors to stderr, one line each, prefixed `cursor-sdk`. They include the `[AGENT_ERROR_DIAGNOSTICS]` line, which names each failed attempt's request id and why it was retried or given up. It is off by default, so stderr doesn't change unless you turn it on.
- The bridge's `--verbose` flag and `CURSOR_SDK_BRIDGE_LOG=1` also turn on those diagnostic logs.
- The bridge's `RunResult` and `RunSnapshot` carry `request_id`, the request id of the run's first attempt, which Grok Build support uses to find the run. The Python SDK reads it as `RunResult.request_id`. It is absent on older bridges.
- A cloud agent's `env` takes `id` with `type: "cloud"`, to select a saved cloud environment by the id the environments API returns, including one with no saved name. `Agent.get` and `Agent.list` return that id. The Python SDK's `CloudEnvironment` takes `id` too. Neither `id` nor `name` can be combined with `repos`.

#### Changed

- A `preToolUse` hook reply with a top-level `decision` of `block` or `deny` denies the tool call. A top-level `approve` doesn't allow anything.
- A `preToolUse` hook reply with `continue: false` denies the tool call, with the hook's `stopReason` as the message. The turn goes on.
- When a hook denies a tool call, the message is the deny's own reason, even when the reply also holds an allow with its own message. Hook messages and reasons are trimmed, and a blank one counts as none.
- When two `postToolUse` hooks replace an MCP tool's output, the replacement from the higher tier wins, enterprise first. Within a tier, the hook that comes first in the config wins. Before, the last replacement won.
- A shell command that hides another command inside a parameter expansion, such as ``echo ${V:-`touch marker`}``, asks for approval instead of running as the allowlisted outer command. The same goes for backquoted text with a backslash, a substitution in the pattern after `=~`, and similar shapes the parser can't read for certain. A command that a deny entry names is refused even when its parse fails, and a command after the first 32 KB of a long command is checked.
- On macOS, sandboxed commands can't connect to the sockets of Grok Build's agent host daemons (under `~/.cursor-agents`, `~/.grok/agent-host-daemon`, and the agent host's other folders in your home directory) or write in those folders, in every network mode. On Linux, sandboxed commands can't see the agent host's runtime folder under `/tmp`.

#### Fixed

- When Slack's MCP server answers a tool call with a Slack Web API error, the tool result names Slack's error code (`slack_error:<code>`) instead of a parse error.
- A git command that exits before reading its input no longer raises an uncaught `EPIPE` error in the host process. Git runs with `LANGUAGE=en`, so a `LANGUAGE` set to another language no longer breaks the SDK's reading of git's messages.

### 1.5.0 (Nov 24, 2026)

#### Added

- `local.sandboxOptions.binaryPath` takes an absolute path to the `cursorsandbox` helper, for hosts such as Electron where the SDK can't find it. `CURSOR_SDK_SANDBOX_BINARY` is used when the option is blank. When no helper is found, the error says to pass `binaryPath`. A later local agent that names a different helper in the same process fails.
- A `LocalAgentStore` can set `persistRunEvents: false` to skip writing run events. Live runs still stream, and a run started with it off replays no events.
- `Agent.disposeLocalStores()` closes the local stores the process opened. The next local call reopens them.
- Runs stream a shell command's output as `shell-tool-call-delta` updates (`ShellToolCallDeltaUpdate`) with `callId`, `modelCallId`, `stream` (`stdout` or `stderr`) and `content`.

#### Changed

- Local runs emit one `step-started` and `step-completed` pair per model step. Before, a local run emitted no `step-started` and one `step-completed` for the whole turn.
- When team MCP policy blocks a server passed in `mcpServers`, a local agent fails with `InlineMcpServersBlockedError`, which names each blocked server and the policy's reason. Before, the agent ran without that server. Project and user MCP servers that policy blocks are still skipped.
- An OAuth sign-in for a server passed in `mcpServers` is bound to that server's URL. A project or user MCP server with the same name doesn't use it.
- An MCP server whose OAuth refresh fails with a 4xx "Invalid refresh token" asks for a new sign-in instead of reporting the server as unavailable.
- Local runs continue an active `/goal` after the turn ends instead of waiting for the next message.
- Local shells start in the agent's `cwd`, not the Node process directory.
- The agent's Read, Grep, Write and Delete tools refuse files that hold a Grok Build sign-in or other credentials as plain text, in every approval mode.
- A rule, skill, slash command or `.cursor/CLOUD.md` that is a symbolic link loads only when its target is named `.md`, `.mdc`, `.markdown` or `.cursorrules`.
- In Claude-format hooks, a `beforeSubmitPrompt` decision of `block` stops the prompt, and a nested `preToolUse` deny always denies the tool call. A blocked prompt shows the hook's reason before its stop reason.
- A generated image whose file name is taken is saved beside the existing file, as `logo-2.jpg` and so on, instead of replacing it. The tool result names the file written.
- On Linux, sandboxed commands can't call `ptrace`, `process_vm_readv` or `process_vm_writev`, so `strace` and `gdb` fail inside the sandbox. They also can't create a repository's missing git hooks folder or `config.worktree`.
- Plugin versions that Grok Build blocks by version range don't load.
- On a local store scoped to a workspace, `getBlobStore` rejects with `Agent <id> not found` for an agent outside that workspace, and `send()` throws `UnknownAgentError` for it.
- `send()` on a local run reads checkpoint blobs from the store as the turn needs them instead of reading every blob first.

#### Fixed

- When an idle HTTP/2 connection to Grok Build closes while a request waits on it, for example after the machine sleeps or the network drops, the SDK reconnects instead of hanging at 100% CPU.
- On a local run, `Agent.create` returns within about 10 seconds when the model list is slow, and a `429` from the model list doesn't fail it.
- A long-running process can use newly launched models without a restart. The local model list expires after 5 minutes and is fetched again when a requested model isn't in it.
- Grep tool results include each match's line, line number and context lines, with correct file and match totals. Before, a match had only its file, and the totals were `0`.
- Local runs honor the attribution settings in `cli-config.json`.
- `additional_context` from a `sessionStart` hook reaches the first turn.
- A checkpoint write in flight when a local store is disposed is saved instead of dropped.
- When an empty local agent store closes, the SDK deletes only its database files and keeps other files in the agent's folder.
- On macOS, shell commands start without an occasional hang.
- In a multi-root workspace whose folders have different parents, relative paths in file tools resolve in the first folder, and each project hook gets its own folder as `CURSOR_PROJECT_DIR`.
- The worktree guard recognizes another worktree written in another casing, as a `file://` URL or with `~`.
- Repository block rules match whole path segments only.
- Protected file names also match their Windows aliases. Windows paths that contain a space, `#`, `?` or `%` work in file tools.
- On macOS, rules, skills, `.cursorignore` and the sandbox handle folder and file names with non-ASCII characters in either Unicode form.
- `.cursorignore` rules still apply after the file is renamed to another casing.
- An approved delete removes nothing once the path no longer names the approved file.
- MCP allowlist URL rules match a server address that differs only by a trailing slash.
- Plugins load on Windows when git is not on the process's `PATH`.
- `SKILL.md` front matter reads `user-invocable` and `argument-hint`.

### 1.4.2 (Nov 18, 2026)

#### Changed

- MCP OAuth tokens and client credential files, including the SDK's own credential store, are now written owner-only (mode 0600 in a 0700 directory) and atomically. Files that earlier versions wrote are narrowed to owner-only the next time they are read.
- A team MCP rule set to Off now turns its server off under any query string. Before, a rule saved with a query stopped matching when the server's query changed, for example with a new plugin version.

#### Fixed

- In a local run, Grok Build-hosted plugin servers such as Google Drive now list their tools. Before, they answered `401 Missing Cursor credential` and asked you to sign in again.
- When the user and project `mcp.json` both define a server with the same name, a local workspace no longer leaves the unused stdio server running after `release()`.
- When a run is cancelled or fails before its turn ends, `run.usage` and `RunResult.usage` now count the model calls that finished. Before, they stayed empty.
- A rule whose front matter has a YAML comment, such as `alwaysApply: false  # ...`, now applies as written. As in YAML, a `#` after a space starts a comment, so an unquoted value other than `description` ends there.

### 1.4.1 (Nov 17, 2026)

- Admins: local runs say which team MCP allowlist applies to Grok Build-hosted MCP servers. When a local agent connects to a Grok Build-hosted MCP server, the run prints a `[cursor-sdk]` line to stderr naming the MCP allowlist in effect, why it applies, and which servers it allows. Each server's line prints once per process; MCP servers you host yourself never trigger it. Works in TypeScript and Python.
- Python SDK callers now see SDK notices: the `[cursor-sdk]` notices go to your process's stderr, each distinct message once, as in TypeScript. Other diagnostic output goes to the `cursor_sdk.bridge` logger at debug level (`CURSOR_SDK_LOG=debug`). Python agents no longer stall when the SDK's background process writes a lot of diagnostic output.
- Fixes to nested subagents with inherited tools: TypeScript local agents that set `local.subagentInherit` no longer launch subagents endlessly when no inherited tool can finish the task. A subagent can still start one more of its own, but that child has to answer with the tools it has instead of delegating again.

### 1.4.0 (Nov 14, 2026)

- Steer cloud runs from TypeScript and Python. `run.steer(text)` now delivers text into a running cloud run instead of always resolving `revert_to_followup`, and Python adds `Run.steer` and `AsyncRun.steer`. If the cloud run has already ended, the text is queued as a follow-up and the outcome may include the run it starts, so don't send it again. Accounts without steering access get a `FeatureUnavailableError`.
- Token usage for each model call in local runs. In TypeScript, a local run's `onDelta` callback now receives a `model-call-completed` interaction update as each model call finishes, with that call's input, output, cache read, cache write, and reasoning tokens. `turn-ended` still carries the turn's total. The `ModelCallCompletedUpdate` type and `ModelCallCompletedUpdateSchema` are exported.

### 1.3.2 (Nov 10, 2026)

- Compact a local agent's conversation from Python with `agent.summarize()`. `Agent.summarize()` and `AsyncAgent.summarize()` free up context on demand, like `/summarize` in the CLI and `agent.summarize()` in TypeScript. The returned run streams `SDKSummaryMessage` events, and `wait()` returns the summary text. Calling it on a cloud agent raises `ConfigurationError`.
- Fixes to installs and local runs. The SDK now finds its platform-specific package when installed with pnpm or other layouts that place it next to the SDK. Local runs keep their max mode setting and their full result text, even when it contains NUL characters, and pick up checkpoints that another process writes to the same local store.

### 1.2.0 (Oct 27, 2026)

- Run local agents on a file system you provide. Pass `local.fs` to a local agent, either a `FileSystem` or a factory called once per run, and its file tools (Read, Write, StrReplace, LS, Grep, Glob, Delete) and `Task` subagents work on that tree instead of your disk. Shell, hooks, and other tools that touch the host are turned off, and each run gets its own in-memory `/tmp`. Build trees with helpers like `tempFs`, `unionFs`, `overlayFs`, `readOnlyFs`, and `childOverlayFs`. TypeScript only.
- Run the built-in file tools on your own file system. The new `createFileSystemTools(fs, { workspace })` export gives you the native Read, Write, StrReplace, LS, Grep, Glob, and Delete tools on any `FileSystem`, so you can call them outside an agent run. Each `execute` call returns the same tool-call shape a run's `tool_call` event carries, and each tool comes with MCP-style annotations such as `readOnlyHint` and `destructiveHint`.
- Compact a local agent's conversation with `agent.summarize()`. TypeScript only. The run streams `summary` messages as compaction progresses, and `wait()` returns the summary text. Calling it on a cloud agent throws `ConfigurationError`.
- Give a local agent's own session custom executors and a workspace path. Set `local.resourceProviderOptions` and `local.reportedWorkspacePath` on `Agent.create()`. Override either for a single `send`. TypeScript local agents only; setting them on a cloud agent throws a `ConfigurationError`.
- Custom executors can now handle the Delete tool. Set `overrideDeleteExecutor` in `local.resourceProviderOptions`. Your executor replaces the host's permission check and delete approval, so it decides what can be deleted. TypeScript local agents only.
- Fixes to run streaming, error reporting, packaging, and Windows paths. Streaming a cloud agent run now reconnects and replays events when the stream is briefly unavailable, and results keep their duration and git info. Failed local runs report `RunResult.error.code` again, and the published package's `./agent`, `./sqlite`, and `./bundled` entry points resolve to built files. On Windows, local runs no longer fail to start when the project sits at a long path.

### 1.0.40 (Oct 20, 2026)

- Admins: choose which team an SDK agent runs under. If your login belongs to more than one team, pass `teamId` in `Agent.create(...)` options. The same option works on `Agent.list`, `Agent.get`, archive and delete calls, and on `Cursor.me`, `Cursor.models.list`, and `Cursor.repositories.list`. It isn't saved, so pass it again on `Agent.resume` and later calls. TypeScript only.
- Claude Code hooks that deny a tool call now block it in local agents. A `PreToolUse` hook from a Claude Code `settings.json` returning `permissionDecision: "deny"` under `hookSpecificOutput` is now treated as a deny.
- Local runs keep their output when the local agent store can't be opened. A turn that already streamed text now finishes with that text as its result instead of ending as an error; the stream emits a `status` message warning that the run's checkpoint may not be available after the process exits.

### 1.0.39 (Oct 20, 2026)

- Python runs report why they failed: `run.wait()` returns `error_code` and `error_message` on the `RunResult`, and stream result events carry the same fields.
- Fixes to local MCP servers and transcripts. Passing `mcpServers` on an individual send in a local run no longer drops MCP servers loaded from `settingSources`. Local agents keep writing transcripts when the home directory is missing or read-only, using `CURSOR_DATA_DIR` when set or a private temporary directory otherwise.

### 1.0.38 (Oct 16, 2026)

- Fixed local agents failing on models that only run in max mode. Variants that require max mode, such as a 500k-context selection, now send max mode automatically and keep it across later sends and resumes. `Cursor.models.list()` marks those variants with `isMaxMode`, and `ModelSelection` accepts an optional `maxMode`.
- Computer use tool calls show up in run events as a typed `computerUse` call. `args.actions` lists each action (`click`, `type`, `scroll`, `key`, `drag`, `screenshot`, and more), and `result` reports the action count, duration, screen settle time, and an optional screenshot path or error message.
- `zod` is now a peer dependency. `@cursor/sdk` uses the `zod` you install yourself (3.25 or later in the 3.x line, or 4.x). The exported schemas are built with the `zod/v3` API. Add `zod` to your dependencies if your project doesn't already have it.
- Slow-starting stdio MCP servers can take longer to connect. Local agents honor `startupTimeoutSec` on a stdio server in your MCP config (up to 5 minutes; default 60 seconds).
- Brief server outages no longer fail one-off SDK requests: the SDK resends a one-off request once after a short random delay of up to 1 second. Streaming calls such as agent runs are never replayed.
- Background subagents keep running after the tool call that started them.
- Fixed sandboxed runs failing on a non-executable sandbox helper.
- Fixed Python cloud launches with a named cloud environment and no repos failing validation.

### 1.0.35 (Sep 30, 2026)

- Custom tools know which session called them: the `execute` callback of a `local.customTools` entry receives `context.sessionId`. Subagents started with `Task` pass their own id. TypeScript only; unset when the runtime has no session id.
- Fixes to local agents and TypeScript types: local agents work on FIPS-enabled hosts, existing local agent stores move to the new location automatically, agents restored from the same snapshot no longer reuse request and session IDs, and `LocalSubagentInherit` declarations resolve using the newly exported `LocalSubagentResourceProviderFields` and `LocalToolExecutor` types.

### 1.0.34 (Sep 29, 2026)

- Subagents can inherit the parent's executors and tool limits. Set `local.subagentInherit` so agents started by the `Task` tool, including nested ones, use the same custom read, write, and shell executors and reported workspace path as the parent, and the same allowed and excluded tools. Pass it on `Agent.create()` or override it for one `send`. TypeScript local agents only.
- Fixed requests stalling on dropped connections in long-running agents: unused HTTP/2 connections close after 29 seconds, and a connection quiet for about a minute is checked before reuse.
- Stalled connections are retryable and bounded: the run fails with a retryable `NetworkError` carrying the code `connection_stalled`, and a streak of stall retries stops after 3 minutes.
- Fewer dependencies: installing `@cursor/sdk` no longer adds `@connectrpc/connect-node` or `undici` 5.x.

### 1.0.32 (Sep 22, 2026)

- Steer an agent while it waits on background subagents: the steer now runs right away as the next turn; background results still arrive afterward. TypeScript local runs only.
- `onDelta` receives a `tool-requests-listed` update with a `callCount` once the model finishes listing its tool calls for a step, while those tools may still be running.
- Fixes to cloud agent creation: the first `send()` no longer fails with an id conflict when the SDK generated the agent id (it retries with a fresh id, or continues if its own earlier create succeeded). Ids you pin yourself still report the conflict.
- The standalone `cursor-sdk-bridge` executables no longer load `.env` or `bunfig.toml` from the working directory.

### 1.0.31 (Sep 3, 2026)

- Background subagents report back: the result returns to the parent as a follow-up turn on the same run; `run.stream()` keeps yielding and `run.wait()` resolves after them. Local agents, TypeScript and Python.
- Annotate custom tools: `annotations` on a `local.customTools` entry passes MCP tool annotations through to the model (descriptive hints only). TypeScript only.

### 1.0.30 (Aug 26, 2026)

- Long-running local agents keep their credentials fresh: local runs in TypeScript and Python refresh the short-lived access token before it expires. Cloud runs are unaffected.

### 1.0.29 (Aug 26, 2026)

- Output schemas on custom tools: `outputSchema` in TypeScript and `output_schema` in Python. Results are not validated against it. Local agents only.

### 1.0.28 (Aug 13, 2026)

- Ship the SDK as a single file: under Bun, `@cursor/sdk` resolves to a flat single-file bundle, so `bun build --compile` works with no import change. `@cursor/sdk/bundled` and `@cursor/sdk/bundled/sqlite` expose the same build as explicit entries. TypeScript only.

### 1.0.27 (Aug 6, 2026)

- Restrict the agent's toolset with `tools` and `disallowedTools` (Python: `tools`, `disallowed_tools`). Local agents only for now, and not persisted across `resume`.
- Log in from the browser in TypeScript with `Cursor.auth.login()`, `Cursor.auth.status()`, `Cursor.auth.logout()`; keys are stored in `~/.cursor/sdk/auth.json`.
- Usage and cost for local agents: `agent.getUsage()` / `agent.get_usage()` work for local agents too, returning a per-turn breakdown.
- Open PRs as the Cursor GitHub App with `cloud.openAsCursorGithubApp` / `open_as_cursor_github_app`. Service-account keys default to the app; user keys default to the key's owner.
- Multi-root local workspaces with `local.dirs`; `cwd` stays the single primary working directory. Replaces the `cwd` array form, which only ever used the first entry.
- Clearer Python errors that carry the underlying message and code.
- Admins: admin command denylists apply to local runs; matching shell commands are rejected with a policy message before they execute.

### 1.0.26 (Jul 28, 2026)

- Warm up a local workspace before the first send with `platform.prewarmLocalWorkspace(options)`, which returns a release function.
- Control how long workspace scans stay cached with `configureCursorSdk({ local: { workspaceScanCacheTtlMs } })` or the `CURSOR_RIPWALK_CACHE_TTL_MS` environment variable.
- Custom tools run without approval prompts on sandboxed or auto-review local runs. Deny rules and sandbox limits still apply.
- Signed macOS binaries in the `@cursor/sdk` macOS platform packages.
- Cleaner Python exception hierarchy: `PermissionDeniedError`, `BadRequestError`, and `InternalServerError` now inherit directly from `CursorSDKError`.
- Fixed intermittent startup failures in Python (roughly 1 in 64 agent launches).

### 1.0.25 (Jul 23, 2026)

- Billed usage and cost on demand: `agent.getUsage()` / `agent.get_usage()` return token usage, billed cost, and a per-run breakdown for cloud agents; `Agent.getUsage(agentId)` works without a handle. Cost is server-derived, includes discounts, and settles shortly after a run ends. Cloud-only at the time; local runs threw a typed configuration error.

### 1.0.24 (Jul 14, 2026)

- TypeScript and Python release together and share a version number.
- More reliable long-running streams: streaming responses on heavy runs no longer drop mid-stream.

### 1.0.23 (Jul 3, 2026)

- Per-send environment variables for cloud runs: `send(prompt, { cloud: { envVars } })`, including the first send that creates the agent. `Agent.create({ cloud: { envVars } })` still sets agent-scoped defaults.
- Error details on failed runs: local and cloud runs expose a structured error with `message` and `code`.
- Token usage in Python: typed `usage` messages with per-turn token counts; cumulative totals on `run.usage` and `RunResult.usage`.
- Sturdier local run history that survives interrupted writes.
- Fixed streaming stalls on Bun.

### 1.0.22 (Jun 25, 2026)

- Token usage on every run: local runs emit per-turn `usage` events on `run.stream()` and cumulative totals on `run.wait()`; cloud runs surface the same; totals persist for detached local handles.

### 1.0.21 (Jun 24, 2026)

- Run agents under Bun: `agent.send()` works under Bun with the same behavior as Node.
- List APIs and `get_run` in Python accept `runtime="cloud"`, `"local"`, and `"auto"`.

### 1.0.20 (Jun 23, 2026)

- The SDK imports cleanly under Bun.

## Related

- [Overview](./overview.md)
- [TypeScript SDK](./typescript-install-quickstart.md)
- [Python SDK](./python-sdk.md)
