---
source: https://docs.grok.com/build/agents-window/sdk/changelog
---

# Grok Build SDK Changelog

Release notes for the Grok Build SDK, covering `@cursor/sdk` on npm and `cursor-sdk` on PyPI (versions 1.0.20 through 1.4.1).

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

- Source: https://docs.grok.com/build/agents-window/sdk/changelog (retrieved 2026-12-07)
- TypeScript and Python ship from the same release and share a version number starting with 1.0.24.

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
