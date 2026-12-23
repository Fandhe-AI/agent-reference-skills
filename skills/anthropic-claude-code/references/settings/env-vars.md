<!-- source: https://code.claude.com/docs/en/env-vars.md / last verified: 2026-12-10 -->

# Environment variables

Reference for environment variables that control Claude Code behavior: model selection, authentication, request routing, and feature toggles. Many behaviors are also configurable via a settings file field, a CLI flag, or an in-session command like `/model`.

## Set environment variables

**In your shell**: lasts for that terminal session.

```bash
export API_TIMEOUT_MS="1200000"
claude
```

**In a settings file**: applies every time `claude` runs, under the `env` key.

```json ~/.claude/settings.json
{
  "env": {
    "API_TIMEOUT_MS": "1200000",
    "BASH_DEFAULT_TIMEOUT_MS": "300000"
  }
}
```

| File | Applies to |
| --- | --- |
| `~/.claude/settings.json` | You, in every project |
| `.claude/settings.json` | Everyone in the project, checked into source control |
| `.claude/settings.local.json` | You, in this project only (gitignored) |
| Managed settings | Everyone in your organization |

A running session applies new/changed `env` values on file save; a feature that reads its variables once at startup (e.g. OpenTelemetry monitoring) keeps its startup values until relaunch. Removing a variable from the file doesn't unset it in a running session.

## Precedence

Some behaviors have both an environment variable and a dedicated settings key, and which one Claude Code reads first differs per key. For `ANTHROPIC_MODEL` and `CLAUDE_CODE_AUTO_CONNECT_IDE`, Claude Code reads the variable first and uses the `model` or `autoConnectIde` setting only when the variable is unset. `ANTHROPIC_DEFAULT_MODEL` applies only when no settings file sets `model`. For the pair you're setting, check the variable's row below and the key's entry in the settings reference.

When the same variable is set in both your shell and a settings file `env` block, the settings file value applies in most sessions (Claude Code writes each `env` entry into the process environment, replacing the shell-inherited value); a few sessions keep the inherited value instead, and a few variables are special-cased. In a settings file you can set a variable but you can't remove one. To override a variable you can't unset (such as a stale `CLAUDE_CODE_USE_VERTEX` exported by a shell profile), set it to an empty string in the `env` block: `"CLAUDE_CODE_USE_VERTEX": ""`. Claude Code treats the empty value as unset for provider selection (subprocesses still inherit the empty value). Between settings files, `env` follows settings precedence (a managed entry overrides the same variable in user or project settings). Project and local settings can't set some variables, such as `CLAUDE_CONFIG_DIR` and the OpenTelemetry exporter variables (apart from a few OTel off values).

How an environment variable interacts with CLI flags and in-session commands varies per feature: `--model` and `/model` override `ANTHROPIC_MODEL`, while `CLAUDE_CODE_EFFORT_LEVEL` overrides `--effort` and `/effort`. Claude Code reads shell environment variables at startup; `env` values in settings files are reapplied to a running session when the file changes, except for startup-only features.

Numeric variables (timeouts, token budgets, retry counts) accept scientific notation and digit separators (`2e3` = 2000, `64_000` = 64000), except where a row notes plain digits only. Before v2.1.211, these spellings could silently set a much smaller value, such as `1e6` setting a timeout to 1. For on/off variables, `1`/`true`/`yes`/`on` = on, `0`/`false`/`no`/`off` = off (any casing), **except** these which read only "is it set at all" (any non-empty value including `0` turns it on; unset or empty turns it off): `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, `DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`, `CLAUDE_CODE_TMUX_TRUECOLOR`, `FALLBACK_FOR_ALL_PRIMARY_MODELS`, `IS_DEMO`. `FORCE_HYPERLINK` reads a number; only `0` turns it off.

## Options / Props

Alphabetical reference of every environment variable.

| Variable | Purpose |
| --- | --- |
| `ANTHROPIC_API_KEY` | API key sent as `X-Api-Key`. Overrides a Pro/Max/Team/Enterprise subscription when set. In `-p` mode always used; interactive mode prompts to approve once. `unset ANTHROPIC_API_KEY` to use subscription instead |
| `ANTHROPIC_AUTH_TOKEN` | Custom `Authorization` header value (prefixed with `Bearer `) |
| `ANTHROPIC_AWS_API_KEY` | Workspace API key for Claude Platform on AWS; sent as `x-api-key`, takes precedence over AWS SigV4 |
| `ANTHROPIC_AWS_BASE_URL` | Override Claude Platform on AWS endpoint URL |
| `ANTHROPIC_AWS_WORKSPACE_ID` | Required for Claude Platform on AWS; sent as `anthropic-workspace-id` header |
| `ANTHROPIC_BASE_URL` | Override the API endpoint (proxy/gateway). Non-first-party host disables MCP tool search by default (`ENABLE_TOOL_SEARCH=true` to re-enable if the proxy forwards `tool_reference`). Disables Remote Control when not `api.anthropic.com` |
| `ANTHROPIC_BEDROCK_BASE_URL` | Override Amazon Bedrock endpoint URL |
| `ANTHROPIC_BEDROCK_MANTLE_BASE_URL` | Override Amazon Bedrock Mantle endpoint URL |
| `ANTHROPIC_BEDROCK_REGION_PREFIX` | Cross-region inference profile prefix (`us`, `eu`, `apac`, `jp`, `au`, or `global`) Claude Code tries first instead of the one derived from the AWS region. Ignored in AWS GovCloud regions. Requires v2.1.224 or later |
| `ANTHROPIC_BEDROCK_SERVICE_TIER` | Amazon Bedrock service tier (`default`, `flex`, `priority`); sent as `X-Amzn-Bedrock-Service-Tier` |
| `ANTHROPIC_BETAS` | Comma-separated `anthropic-beta` header values, works with all auth methods |
| `ANTHROPIC_CONFIG_DIR` | Override the path of the Anthropic configuration directory that contains your Anthropic profiles |
| `ANTHROPIC_CUSTOM_HEADERS` | Custom headers, `Name: Value` newline-separated |
| `ANTHROPIC_CUSTOM_MODEL_OPTION` | Model ID added as a custom entry in the `/model` picker |
| `ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION` | Description for the custom model entry (default `Custom model (<model-id>)`) |
| `ANTHROPIC_CUSTOM_MODEL_OPTION_NAME` | Display name for the custom model entry (default: the model ID) |
| `ANTHROPIC_CUSTOM_MODEL_OPTION_SUPPORTED_CAPABILITIES` | Comma-separated capabilities the custom model supports, e.g. `effort,thinking` |
| `ANTHROPIC_DEFAULT_FABLE_MODEL` | Model ID that the `fable` alias resolves to, and the ID Claude Code recognizes as a Fable model for automatic model fallback on third-party providers. See Model configuration |
| `ANTHROPIC_DEFAULT_FABLE_MODEL_DESCRIPTION` / `_NAME` / `_SUPPORTED_CAPABILITIES` | Pinned Fable model display/capability overrides |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | Model ID for the `haiku` alias and background functionality |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL_DESCRIPTION` / `_NAME` / `_SUPPORTED_CAPABILITIES` | Pinned Haiku model display/capability overrides |
| `ANTHROPIC_DEFAULT_MODEL` | Model that new sessions start on by default; applies only when no settings file sets `model`. Requires v2.1.236 or later |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | Model ID for the `opus` alias and plan-mode phase of `opusplan` |
| `ANTHROPIC_DEFAULT_OPUS_MODEL_DESCRIPTION` / `_NAME` / `_SUPPORTED_CAPABILITIES` | Pinned Opus model display/capability overrides |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | Model ID for the `sonnet` alias and execution phase of `opusplan` |
| `ANTHROPIC_DEFAULT_SONNET_MODEL_DESCRIPTION` / `_NAME` / `_SUPPORTED_CAPABILITIES` | Pinned Sonnet model display/capability overrides |
| `ANTHROPIC_FEDERATION_RULE_ID` | Federation rule ID for Workload Identity Federation. When set together with `ANTHROPIC_ORGANIZATION_ID`, Claude Code selects federation credentials, which rank above your `/login` credential |
| `ANTHROPIC_FOUNDRY_API_KEY` | API key for Microsoft Foundry |
| `ANTHROPIC_FOUNDRY_AUTH_TOKEN` | Bearer token for Microsoft Foundry, e.g. Entra access token; takes precedence over `ANTHROPIC_FOUNDRY_API_KEY` and the Azure default credential chain |
| `ANTHROPIC_FOUNDRY_BASE_URL` | Full base URL for the Microsoft Foundry resource |
| `ANTHROPIC_FOUNDRY_RESOURCE` | Microsoft Foundry resource name (required if `ANTHROPIC_FOUNDRY_BASE_URL` unset) |
| `ANTHROPIC_GOOGLE_CLOUD_BASE_URL` | Override the Claude Models on Google Cloud (Anthropic managed) endpoint URL, for example when routing through an LLM gateway |
| `ANTHROPIC_GOOGLE_CLOUD_LOCATION` | Google Cloud location that Claude Code puts in the Claude Models on Google Cloud (Anthropic managed) request URL. Defaults to `global` |
| `ANTHROPIC_GOOGLE_CLOUD_PROJECT` | Google Cloud project ID for Claude Models on Google Cloud (Anthropic managed) |
| `ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID` | Workspace ID for Claude Models on Google Cloud (Anthropic managed). Required, unless you're on v2.1.307 or later and `ANTHROPIC_GOOGLE_CLOUD_BASE_URL` is set |
| `ANTHROPIC_MODEL` | Model setting name (see model-config.md) |
| `ANTHROPIC_ORGANIZATION_ID` | Organization ID for Workload Identity Federation. Set it together with `ANTHROPIC_FEDERATION_RULE_ID` |
| `ANTHROPIC_PROFILE` | Name of the Anthropic profile to authenticate with, such as one created by `ant auth login` or by signing in to a Console account without an API key |
| `ANTHROPIC_SMALL_FAST_MODEL` | Deprecated; use `ANTHROPIC_DEFAULT_HAIKU_MODEL` |
| `ANTHROPIC_SMALL_FAST_MODEL_AWS_REGION` | Override AWS region for the Haiku-class model on Amazon Bedrock/Mantle |
| `ANTHROPIC_VERTEX_BASE_URL` | Override Google Cloud's Agent Platform endpoint URL |
| `ANTHROPIC_VERTEX_PROJECT_ID` | GCP project ID for Google Cloud's Agent Platform; overridden by `GCLOUD_PROJECT`/`GOOGLE_CLOUD_PROJECT`/credential file project |
| `ANTHROPIC_WORKSPACE_ID` | Workspace ID for workload identity federation, when the federation rule spans multiple workspaces |
| `API_FORCE_IDLE_TIMEOUT` | Override the 5-minute streaming body idle timeout; `0` disables it, `1` forces it on for every provider |
| `API_TIMEOUT_MS` | API request timeout in ms (default 600000/10 min; max 2147483647) |
| `AWS_BEARER_TOKEN_BEDROCK` | Amazon Bedrock API key |
| `BASH_DEFAULT_TIMEOUT_MS` | Default long-running Bash command timeout (default 120000/2 min) |
| `BASH_MAX_OUTPUT_LENGTH` | Max characters of Bash output read back (default 30000; max 150000) |
| `BASH_MAX_TIMEOUT_MS` | Max timeout the model can set for Bash commands (default 600000/10 min); ceiling is the larger of this and `BASH_DEFAULT_TIMEOUT_MS` |
| `BETA_TRACING_ENDPOINT` | OTLP/HTTP endpoint for detailed beta tracing: with `ENABLE_BETA_TRACING_DETAILED=1`, logs and traces go there instead of to the configured exporters. Set it in your shell, user settings, or managed settings. Ignored in project and local settings |
| `CCR_FORCE_BUNDLE` | `1` forces `claude --cloud` to bundle/upload the local repo even when GitHub access is available |
| `CLAUDECODE` | `1` in subprocesses Claude Code spawns (Bash/PowerShell tools, tmux, hooks, status line, stdio MCP subprocesses); IDE extensions also set it |
| `CLAUDE_AFK_COUNTDOWN_MS` | On-screen countdown before an unanswered `AskUserQuestion` auto-continues (default 20000) |
| `CLAUDE_AFK_TIMEOUT_MS` | Idle ms before an unanswered `AskUserQuestion` auto-continues; overrides the `askUserQuestionTimeout` setting when set |
| `CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS` | `1` disables built-in subagent types (Explore, Plan) in non-interactive (`-p`) mode |
| `CLAUDE_AGENT_SDK_MCP_NO_PREFIX` | `1` skips the `mcp__<server>__` prefix on SDK-created MCP server tool names |
| `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS` | Stall timeout in milliseconds for subagents. Also covers workflow agents on Claude Code v2.1.286 or later. Default `600000` (10 minutes); if you raise `CLAUDE_STREAM_IDLE_TIMEOUT_MS` while the stream watchdog is on, the default rises with it, as Handle slow or stalled API responses describes |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` | Percentage (1-100) of the auto-compact window that triggers compaction; can only lower, not raise, the default |
| `CLAUDE_AUTO_BACKGROUND_TASKS` | `1` force-enables auto-backgrounding of long-running agent tasks (~2 min) and long MCP tool calls in non-interactive mode |
| `CLAUDE_AX_ANNOUNCEMENT_HOLD_MS` | In screen reader mode, how many milliseconds the screen stops updating after you approve a plan. Default `1000`. Claude Code caps the hold at `10000`. Ignored in project and local settings. Requires Claude Code v2.1.288 or later |
| `CLAUDE_AX_PREPARK_MS` | In screen reader mode, milliseconds Claude Code waits before it writes a new or changed line. Default `0` (before v2.1.287, `50`); capped at `5000`. Requires v2.1.233 or later |
| `CLAUDE_AX_SCREEN_READER` | `1` enables screen-reader flat-text output; `0` forces it off even if the `axScreenReader` setting is `true` |
| `CLAUDE_AX_STARTUP_QUIET_MS` | In screen reader mode, milliseconds Claude Code holds the first interface render after the startup confirmation line. Default `3000`; `0` renders immediately; capped at `600000`. Your first keystroke ends the hold early. Requires v2.1.217 or later |
| `CLAUDE_BASH_MAINTAIN_PROJECT_WORKING_DIR` | Return to the original working directory after each Bash/PowerShell command in the main session |
| `CLAUDE_BYTE_STREAM_IDLE_TIMEOUT_MS` | Timeout for the byte-level streaming idle watchdog only (clamped 10s-30min) |
| `CLAUDE_CLIENT_PRESENCE_FILE` | Path to a file an external tool creates on unlock/deletes on lock; while present, skips Remote Control mobile push notifications |
| `CLAUDE_CODE_ACCESSIBILITY` | `1` keeps the native terminal cursor visible (disables inverted-text cursor) for screen magnifiers |
| `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` | `1` loads memory files (`CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/*.md`, `CLAUDE.local.md`) from `--add-dir` directories |
| `CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT` | `1` repaints the full screen every frame in fullscreen rendering instead of incremental updates |
| `CLAUDE_CODE_ALWAYS_ENABLE_EFFORT` | `1` sends the effort parameter on every request, even for unrecognized model IDs (except models known to reject it) |
| `CLAUDE_CODE_API_KEY_HELPER_TTL_MS` | Interval (ms) to refresh credentials via `apiKeyHelper` |
| `CLAUDE_CODE_ARTIFACT_AUTO_OPEN` | `0` stops auto-opening the browser when a new artifact is published |
| `CLAUDE_CODE_ARTIFACT_COMMENTS` | `0` stops Claude reading and replying to comments on an artifact. No effect when `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` has turned artifacts off. Requires v2.1.221 or later |
| `CLAUDE_CODE_ARTIFACT_COMMENTS_AUTOREACT` | `0` stops Claude replying on its own to comments sent to it. Requires v2.1.228 or later |
| `CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS` | `0` stops Claude applying small changes to an artifact's file as part of publishing it; Claude then edits the file with its file-editing tools and publishes as a separate step. Requires v2.1.300 or later |
| `CLAUDE_CODE_ATTRIBUTION_HEADER` | `0` omits the attribution block (client version + prompt fingerprint) from the system prompt start |
| `CLAUDE_CODE_ATTRIBUTION_PROJECT` | Name the claude.ai Project your usage is reported under: its UUID or ID. Set it in the launch environment. Takes precedence over `attributionProject` and your organization's default, and is sent under the same conditions. Requires Claude Code v2.1.305 or later |
| `CLAUDE_CODE_AUTOMOUNT_ROOTS` | Automount root folders for Claude Code to skip when it looks in the folders above your working directory for files such as `CLAUDE.md`, skills, and `.mcp.json`. Set it when those lookups wait on your automounter. Separate multiple paths with `:` on Unix or `;` on Windows, and give each as an absolute path with no symlink in it. Requires Claude Code v2.1.323 or later |
| `CLAUDE_CODE_AUTO_BACKGROUND_TIMEOUT_MS` | Milliseconds after which a foreground Bash or PowerShell command in the main conversation moves to the background, if that's sooner than the command's timeout. Unset by default. The minimum is `2000` |
| `CLAUDE_CODE_AUTO_BACKGROUND_WORKER_CHECKIN_SECONDS` | Removed in v2.1.283. Use `CLAUDE_CODE_WORKER_CHECKIN_SCHEDULE` instead |
| `CLAUDE_CODE_AUTO_COMPACT_WINDOW` | Set the auto-compact window, which is how full the context gets before compaction, to a token count of `100000` or more. Suffixed values such as `200k` require v2.1.304 or later. For precedence over the other ways to set the window, see Set the auto-compact window |
| `CLAUDE_CODE_AUTO_CONNECT_IDE` | Override automatic IDE connection (`false`/`true`); takes precedence over the `autoConnectIde` setting |
| `CLAUDE_CODE_AUTO_MODE_MODEL` | Sets the model for the classifier requests Claude Code sends in auto mode. Use a full model ID such as `claude-sonnet-4-6`. For the cases where Claude Code ignores it, see Choose the classifier model. Requires Claude Code v2.1.302 or later |
| `CLAUDE_CODE_AUTO_MODE_SERVER` | Controls whether Claude Code asks the server to review auto mode actions. Set to `0` to stop asking the server. On a direct connection to the Anthropic API, requires v2.1.281 or later. From February 16, 2027, v2.1.345 or later ignores the `0` outside cloud sessions. Requires Claude Code v2.1.271 or later. If your self-hosted runners run PR Steward, see what PR Steward needs from them |
| `CLAUDE_CODE_AWS_CHAIN_RESOLVE_TIMEOUT_MS` | Wait time for the AWS default credential provider chain (default 60000) |
| `CLAUDE_CODE_BASH_EDIT_DIFF` | `0` turns off the diff of files that changed while a Bash command ran; `1` records it in every permission mode. Takes precedence over the `bashEditDiffEnabled` setting. Requires v2.1.269 or later |
| `CLAUDE_CODE_BG_TASKS_REPORT_RUNNING` | `0` makes a non-interactive session report an idle status to its host at every turn end, even while background work is still running. By default the session keeps reporting a running status past turn end while background work (background agent or workflow run) is live; background shell commands such as a dev server don't hold it. The default and the `0` opt-out require v2.1.269 or later; on earlier versions, set `1` to hold the running status |
| `CLAUDE_CODE_BRIDGE_SESSION_ID` | Set automatically in Bash/hook subprocesses while a Remote Control connection is active; the session's `session_` ID |
| `CLAUDE_CODE_BS_AS_CTRL_BACKSPACE` | `0` reads the `0x08` byte (`^H`) as plain Backspace, `1` as Ctrl+Backspace; either replaces the platform default (Ctrl+Backspace on Windows except `TERM_PROGRAM=mintty` or `TERM=cygwin`; plain Backspace on macOS/Linux). Set `0` in a Windows terminal where Backspace deletes a whole word |
| `CLAUDE_CODE_CERT_STORE` | Comma-separated CA sources for TLS: `bundled` (Mozilla set) and/or `system`. Default `bundled,system` |
| `CLAUDE_CODE_CHILD_SESSION` | `1` in subprocesses Claude Code spawns directly (Bash/PowerShell/Monitor tools, hooks, status line); not set for stdio MCP subprocesses |
| `CLAUDE_CODE_CLIENT_CERT` | Path to client certificate file for mTLS |
| `CLAUDE_CODE_CLIENT_KEY` | Path to client private key file for mTLS |
| `CLAUDE_CODE_CLIENT_KEY_PASSPHRASE` | Passphrase for encrypted `CLAUDE_CODE_CLIENT_KEY` |
| `CLAUDE_CODE_CONFIG_LOCK_WAIT_MS` | Milliseconds that a command adding or removing a `user` or `local` scope MCP server, such as `claude mcp add`, keeps trying for the lock on `~/.claude.json` before it fails. With it unset, the command waits about 10 to 20 seconds, and a shorter value changes nothing. Requires Claude Code v2.1.318 or later |
| `CLAUDE_CODE_CONNECT_TIMEOUT_MS` | Removed (no-op) since v2.1.186; use `API_TIMEOUT_MS` |
| `CLAUDE_CODE_CUSTOM_HEADERS_HELPER_TTL_MS` | Interval in milliseconds after which Claude Code refreshes the headers from `customHeadersHelper`. Defaults to `300000`, or five minutes. Requires Claude Code v2.1.341 or later |
| `CLAUDE_CODE_DEBUG_LOGS_DIR` | Override debug log file path (a file path, not a directory). Requires `--debug`/`/debug`/`DEBUG` to actually enable logging. Default `~/.claude/debug/<session-id>.txt` |
| `CLAUDE_CODE_DEBUG_LOG_LEVEL` | Min log level written to the debug log: `verbose`, `debug` (default), `info`, `warn`, `error` |
| `CLAUDE_CODE_DIM_BEHIND_DIALOGS` | Set to `0` to keep the conversation at full brightness behind command dialogs such as `/model` in fullscreen rendering, or `1` to dim it unless `CLAUDE_CODE_ACCESSIBILITY` is `1`. Requires Claude Code v2.1.346 or later |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | Set to `1` to turn off 1M context window support. Claude Code removes `[1m]` model variants from the model picker and holds models that run with the 1M window by default to a 200K window. See Turn off 1M context. Useful for enterprise environments with compliance requirements. For its role in correcting the window for an unrecognized `[1m]` model ID, see Correct the window for a gateway or custom model ID |
| `CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING` | `1` disables adaptive reasoning on Opus 4.6/Sonnet 4.6, falling back to a fixed `MAX_THINKING_TOKENS` budget. No effect on Fable 5, Sonnet 5, or Opus 4.7+ |
| `CLAUDE_CODE_DISABLE_ADMIN_ENV_UNION` | `1` stops merging managed-settings `env` blocks per key across admin sources; only the highest-priority source's whole `env` block applies (pre-v2.1.223 behavior) |
| `CLAUDE_CODE_DISABLE_ADVISOR_TOOL` | `1` disables the advisor tool; `/advisor` unavailable, `advisorModel` ignored, `--advisor` accepted but no-op |
| `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` | Set to `1` to stop the requests that write subagents' progress summaries, such as "Running auth module tests". Those requests have `query_source` set to `agent_summary` in the API request event. Subagents keep working without them. Overrides `agentProgressSummaries`: Agent SDK apps passing `true` get subagents' `task_progress` events without the `summary` field. Requires Claude Code v2.1.318 or later |
| `CLAUDE_CODE_DISABLE_AGENT_VIEW` | `1` turns off background agents/agent view (`claude agents`, `--bg`, `/background`). Same as `disableAgentView` setting |
| `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN` | `1` disables fullscreen rendering, using the classic main-screen renderer; native scrollback stays usable. Takes precedence over `CLAUDE_CODE_NO_FLICKER` and the `tui` setting |
| `CLAUDE_CODE_DISABLE_ARTIFACT` | `1` disables the Artifact tool. Same as `disableArtifact` setting |
| `CLAUDE_CODE_DISABLE_ATTACHMENTS` | `1` disables attachment processing; `@` file mentions sent as plain text instead of expanded content |
| `CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK` | `1` makes a Claude Code process run its `gcpAuthRefresh` or `awsAuthRefresh` command itself instead of waiting while another process runs it. Requires v2.1.286 or later |
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY` | `1` disables auto memory; `0` forces it on even under `--bare` or `autoMemoryEnabled: false` |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | `1` disables all background task functionality: `run_in_background`, auto-backgrounding, Ctrl+B |
| `CLAUDE_CODE_DISABLE_BEDROCK_CONTENT_TYPE_DEFAULT` | `1` stops Claude Code treating an Amazon Bedrock streaming response with a missing or empty `Content-Type` header as Bedrock's binary event stream. By default Claude Code assumes a gateway dropped the header, so it decodes the body. Set only for a gateway that also re-emits the stream as server-sent events. Requires v2.1.239 or later |
| `CLAUDE_CODE_DISABLE_BEDROCK_CONTENT_TYPE_GUARD` | `1` skips the check that an Amazon Bedrock streaming response has `application/vnd.amazon.eventstream` content-type (for gateways that rewrite only the header) |
| `CLAUDE_CODE_DISABLE_BG_EXIT_HANDOFF` | Set to `1` to stop the background shell commands started by a background session's process when the supervisor stops, restarts, or updates that process. By default, the commands carry over to the session's next process. Backgrounding a session with `←` or `/background` still carries in-flight background work over. Requires Claude Code v2.1.196 or later |
| `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP` | `1` stops terminating background shell commands on OS memory-pressure signals (macOS/Linux only) |
| `CLAUDE_CODE_DISABLE_BG_STABLE_PATH` | On macOS with the native installer, set to `1` to run each background session's host process from the installed binary, not `~/.local/share/claude/ClaudeCode.app`. macOS may then ask again for permissions such as folder access, including after each update. Set it in the `env` block of user settings, a managed settings file, or an MDM policy, not your shell. To remove `ClaudeCode.app`, delete it yourself. Requires Claude Code v2.1.295 or later |
| `CLAUDE_CODE_DISABLE_BUNDLED_SKILLS` | `1` disables bundled skills/workflows. Same as `disableBundledSkills` setting |
| `CLAUDE_CODE_DISABLE_CFC_PROMPT` | `1` keeps the Claude in Chrome browser tools available while omitting the Chrome section of the system prompt and the `/claude-in-chrome` bundled skill. For hosts that embed Claude Code and supply their own browser guidance. Requires v2.1.257 or later |
| `CLAUDE_CODE_DISABLE_CLAUDE_MDS` | `1` prevents loading any CLAUDE.md memory files (user, project, auto-memory) |
| `CLAUDE_CODE_DISABLE_CRON` | `1` disables scheduled tasks; `/loop` and cron tools unavailable, already-scheduled tasks stop firing |
| `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT` | `1` turns off the time limit on critical-path removal prompts. In `auto` mode Claude Code then sends these removals to the classifier instead; in `bypassPermissions` mode the prompt waits for your answer. Set it in the environment that launches Claude Code (ignored in a settings `env` block). Requires v2.1.281 or later |
| `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` | Set to `1` to skip a deferred tool call when you resume or continue with `-p`. Claude can still repeat the call. Ignored in a settings `env` block. Requires Claude Code v2.1.328 or later |
| `CLAUDE_CODE_DISABLE_EARLY_KEY_GUARD` | When a mod's pane fills the terminal, a prompt that asks you a question over it ignores most keys until you pause typing, except in screen reader mode. Set to `1` to turn off that wait. Ignored in project and local settings. Requires Claude Code v2.1.334 or later |
| `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` | `1` strips `anthropic-beta` headers and beta tool-schema fields for gateways that reject them; also disables MCP tool search |
| `CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS` | Set to `1` to disable the built-in Explore and Plan subagents. Claude explores with its search tools or the general-purpose subagent instead. To remove every built-in subagent type in the Agent SDK or non-interactive mode, use `CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS` instead. Requires Claude Code v2.1.198 or later |
| `CLAUDE_CODE_DISABLE_FAST_MODE` | `1` disables fast mode |
| `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` | Set to `1` to turn off feature-flag fetching. Requires Claude Code v2.1.319 or later. With this variable set, Remote Control and the other features that need feature-flag fetching are unavailable. Telemetry event logging stays on unless `DISABLE_TELEMETRY` is also set. The older name, `DISABLE_GROWTHBOOK`, still works, and it is the only one that v2.1.124 through v2.1.318 read |
| `CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY` | `1` disables the session quality survey. Also disabled by `DISABLE_TELEMETRY`/`DO_NOT_TRACK`/`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` unless `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` opts back in |
| `CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING` | `1` disables file checkpointing; `/rewind` can't restore code changes. Overrides `fileCheckpointingEnabled` |
| `CLAUDE_CODE_DISABLE_FILE_MENTIONS` | `1` stops Claude Code expanding `@` mentions of files and directories; Claude instead gets the mentioned paths with a note to read them using its file tools. Ignored in project and local settings. Requires v2.1.299 or later |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` | `1` removes built-in commit/PR workflow instructions and git status from the system prompt |
| `CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT` | `1` stops Claude Code reading scripts passed to a shell with `-c` (such as `bash -c 'rm -rf ~'`) for critical-path removals; shell variable and positional parameter targets are still checked. Set it in the environment that launches Claude Code (ignored in a settings `env` block). Requires v2.1.288 or later |
| `CLAUDE_CODE_DISABLE_IN_PROCESS_SHELL_READS` | Set to `1` to run read-only Bash commands on Windows in Git Bash rather than inside Claude Code. Requires Claude Code v2.1.333 or later |
| `CLAUDE_CODE_DISABLE_LEGACY_MODEL_REMAP` | `1` prevents auto-remapping Opus 4.0/4.1 to the current Opus version on the Anthropic API |
| `CLAUDE_CODE_DISABLE_LOOPED_CROSS_CERT_DROP` | Set to `1` to stop Claude Code from dropping system store cross-certificates that certify each other in a loop, for a server whose private CA needs one of them. Requires Claude Code v2.1.316 or later |
| `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` | Set to `1` so that Claude waits for the result of an MCP task in an interactive session. While automatic backgrounding is on, it still moves the call to the background after two minutes by default. Requires Claude Code v2.1.304 or later |
| `CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK` | Set to `1` to stop Claude Code from switching to a model that it picks when your provider refuses the session's model. Claude Code still falls back during the startup model checks on Amazon Bedrock and Google Cloud's Agent Platform. Requires Claude Code v2.1.285 or later |
| `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT` | Set to `1` to turn off the mounted drive prompt for paths such as `/Volumes/USB`. Set it in the environment that launches Claude Code, because Claude Code ignores it in a settings `env` block. Requires Claude Code v2.1.304 or later |
| `CLAUDE_CODE_DISABLE_MOUSE` | `1` disables mouse tracking in fullscreen rendering (keyboard scrolling with PgUp/PgDn still works) |
| `CLAUDE_CODE_DISABLE_MOUSE_CLICKS` | `1` disables click/drag/hover in fullscreen rendering while keeping wheel scrolling |
| `CLAUDE_CODE_DISABLE_MTLS_RELOAD_ON_STALE_CONNECTION` | `1` stops Claude Code re-reading the mTLS client certificate and key when an API request fails with a connection-level error (connection reset, TLS handshake error). Rotated files are then loaded only when Claude Code next applies settings or at next startup. Requires v2.1.232 or later |
| `CLAUDE_CODE_DISABLE_NESTED_SESSION_ID` | Set to `1` in a self-hosted runner's environment so that a `claude -p` run started inside a session uses that session's ID and transcript instead of its own. Requires Claude Code v2.1.317 or later |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | Any non-empty value disables auto-updates, telemetry, error reporting, `/feedback`, release notes, gateway model discovery, and availability checks. Unlike most on/off vars, `0`/`false` still disables it |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK` | `1` disables the non-streaming fallback when a streaming request fails mid-stream |
| `CLAUDE_CODE_DISABLE_NOTIFICATION_PRESENCE_CHECK` | `1` sends the `PushNotification` tool's desktop notification even while you're actively typing/focused on the terminal |
| `CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL` | `1` disables automatic registration of the official plugin marketplace (checked at first interactive launch) |
| `CLAUDE_CODE_DISABLE_PERMISSION_PROMPT_NOTIFY_HOOKS` | `1` stops Claude Code running your `Notification` hooks for unanswered permission requests in sessions where it sends them to the Agent SDK's `canUseTool` callback (how Claude Desktop and the VS Code extension host Claude Code). No effect in terminal sessions. Requires v2.1.233 or later |
| `CLAUDE_CODE_DISABLE_POLICY_SKILLS` | `1` skips loading skills from the system-wide managed skills directory |
| `CLAUDE_CODE_DISABLE_POWERSHELL_CMD_RM_DENY` | `1` turns off the PowerShell tool check that denies the `cmd` built-ins `rd`, `rmdir`, `del`, and `erase` on a system path (a drive root or your home directory). Ignored in a settings `env` block. Requires v2.1.283 or later |
| `CLAUDE_CODE_DISABLE_PROXY_SCHEME_REPAIR` | Set to `1` to have Claude Code stop at startup on a plain `host:port` in `HTTPS_PROXY` or `https_proxy` even when it starts with no terminal. Claude Code ignores it in project and local settings. Requires Claude Code v2.1.327 or later |
| `CLAUDE_CODE_DISABLE_REFUSAL_FALLBACK` | `1` turns off the automatic model switch when a safety classifier flags a request (the behavior the `switchModelsOnFlag` setting controls) |
| `CLAUDE_CODE_DISABLE_REPLAYED_THINKING_PROBE` | Except on a direct connection to the Claude API, Claude Code can retry a request twice after a `400` or `422` that it doesn't recognize. The first retry is unchanged, and the second omits the thinking blocks from earlier turns. Set to `1` to turn off both retries. Requires Claude Code v2.1.334 or later |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` | Set to `1` to request uncompressed model responses if your proxy leaves compressed ones unfinished. Not recommended for self-hosted runners or Remote Control. Ignored in project and local settings. Requires Claude Code v2.1.331 or later |
| `CLAUDE_CODE_DISABLE_SHELL_HEAD_START` | Set to `1` to turn off the head start that can run your shell startup files while Claude writes the session's first Bash command, before that command's permission prompt. Requires Claude Code v2.1.327 or later |
| `CLAUDE_CODE_DISABLE_SHIP` | Set to `1` to turn off `/ship` and `/steward`. Requires Claude Code v2.1.331 or later |
| `CLAUDE_CODE_DISABLE_STREAM_DAMAGE_CHECK` | Set to `1` to turn off the check that fails a streamed response when a stream event's name is damaged or missing. With the check off, a tool call can run on incomplete input. Requires Claude Code v2.1.337 or later |
| `CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS` | `1` stops Claude Code sending the structured-output `output_config.format` field and its paired `anthropic-beta` value, for an LLM gateway whose upstream rejects them. Leaves on the other pre-release capabilities that `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` turns off. Requires v2.1.288 or later |
| `CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT` | `1` turns off the critical-path check for a recursive `rm` whose target is entirely the output of a command substitution, such as `rm -rf "$(pwd)"`; other critical-path checks keep running. Set it in the environment that launches Claude Code (ignored in a settings `env` block). Requires v2.1.281 or later |
| `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | `1` disables automatic terminal title updates; also skips the background title-generation request in Agent SDK/`claude -p`, and turns off status reports to your terminal |
| `CLAUDE_CODE_DISABLE_THINKING` | Set to `1` to omit the `thinking` parameter from the API requests for the main conversation's turns, subagent turns, and the compaction summary. This is a compatibility option for proxies and gateways that reject the parameter. On models that think by default, the model may still think. To explicitly disable extended thinking on the Anthropic API, use `MAX_THINKING_TOKENS=0` instead. See where you can't turn thinking off |
| `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK` | Set to `1` so that `claude ultrareview` doesn't exit with `Error: Workspace not trusted` in a folder you haven't trusted when it can't ask you to trust it, such as in CI. Set it in the environment that launches Claude Code, not a settings `env` block, and only where every such run starts in a folder you trust. Runs that can ask still ask. Requires Claude Code v2.1.309 or later |
| `CLAUDE_CODE_DISABLE_ULTRATHINK` | Set to `1` to turn the `ultrathink` keyword off. Requires Claude Code v2.1.316 or later |
| `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` | Set to `1` to keep a `success` result's `is_error` field false when a `claude -p` or Agent SDK run finishes after auto mode couldn't check an action. With text or JSON output, `claude -p` can still exit with code 1 if auto mode's safety check doesn't run for the session. Claude Code reads the variable from the launch environment only. Requires Claude Code v2.1.337 or later |
| `CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT` | `1` skips proactive auto-compaction when Claude Code doesn't recognize the model ID (such as an LLM gateway alias). `CLAUDE_CODE_MAX_CONTEXT_TOKENS` can correct the assumed window instead. Requires v2.1.223 or later |
| `CLAUDE_CODE_DISABLE_VIRTUAL_SCROLL` | `1` disables virtual scrolling in fullscreen rendering, rendering every message |
| `CLAUDE_CODE_DISABLE_WEB_FETCH` | `1` turns off the WebFetch tool; WebSearch stays available. Requires v2.1.285 or later |
| `CLAUDE_CODE_DISABLE_WINDOWS_SHELL_LAUNCHER` | `1` starts PowerShell tool commands on Windows directly instead of through the `cmd.exe` launcher. By default the launcher lets a background PowerShell command carry over to the session's next process; with the variable set, a backgrounded PowerShell command stops when the session's process exits. Bash commands aren't affected. Requires v2.1.269 or later |
| `CLAUDE_CODE_DISABLE_WORKFLOWS` | `1` disables dynamic workflows. Same as `disableWorkflows` setting |
| `CLAUDE_CODE_DROP_UNAVAILABLE_DEFERRED_TOOL` | Set to `1` to drop a deferred tool call whose tool isn't available when you resume with `-p`. Without this variable, the call stays pending and a prompt you send doesn't reach Claude. Requires Claude Code v2.1.319 or later |
| `CLAUDE_CODE_EFFORT_LEVEL` | Effort level for supported models: `low`/`medium`/`high`/`xhigh`/`max`/`auto`. Takes precedence over `/effort` and the `effortLevel` setting |
| `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS` | `1` adds `session_state_changed` messages, which carry the session's state, to the message stream. Requires either the Agent SDK or `--print`, `--output-format stream-json`, and `--verbose` |
| `CLAUDE_CODE_EMIT_STARTUP_TIMING` | Set to `1` to add a `startup_timing` object with per-phase startup durations to the first `init` message. Requires either the Agent SDK or `--print`, `--output-format stream-json`, and `--verbose`. Requires Claude Code v2.1.274 or later |
| `CLAUDE_CODE_ENABLE_AUTO_MODE` | No-op, kept for compatibility; auto mode is available by default on every provider |
| `CLAUDE_CODE_ENABLE_AWAY_SUMMARY` | Override session-recap availability: `0` forces off, `1` forces on regardless of `awaySummaryEnabled` |
| `CLAUDE_CODE_ENABLE_BACKGROUND_PLUGIN_REFRESH` | `1` refreshes plugin state at turn boundaries in non-interactive mode after a background install completes |
| `CLAUDE_CODE_ENABLE_CFC` | `1` starts a CLI session with Chrome integration on, `0` with it off. Takes precedence over the `claudeInChromeDefaultEnabled` setting; the `--chrome` and `--no-chrome` flags take precedence over both. Claude Code ignores `1` in project and local settings |
| `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` | Set to `1` in your shell, user settings, or managed settings to keep using the deprecated advisor tool after it turns off. Ignored in project and local settings. Requires Claude Code v2.1.353 or later |
| `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` | `1` routes the session quality survey to your own OTEL collector instead of Anthropic when nonessential traffic is blocked |
| `CLAUDE_CODE_ENABLE_FINE_GRAINED_TOOL_STREAMING` | Controls whether tool call inputs stream as Claude generates them; `0` opts out, `1` forces on behind a proxy |
| `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY` | `1` populates the `/model` picker from the gateway's `/v1/models` endpoint when `ANTHROPIC_BASE_URL` points at an Anthropic-compatible gateway |
| `CLAUDE_CODE_ENABLE_OPUS_4_7_FAST_MODE` | Removed in v2.1.142 |
| `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` | `false` disables prompt suggestions (the grayed-out predictions after Claude responds) |
| `CLAUDE_CODE_ENABLE_SHARE_BUNDLE` | Set to `1` to make `/share` save its report and the whole session transcript to a local archive under `~/.claude/feedback-bundles/` instead of sending the report to Anthropic. If your organization's policy turns off `/share`, you can't turn it back on with this variable. Requires Claude Code v2.1.299 or later |
| `CLAUDE_CODE_ENABLE_TASKS` | Controls structured Task tools vs. legacy `TodoWrite`; Task tools are default since v2.1.142, `0` reverts to `TodoWrite` |
| `CLAUDE_CODE_ENABLE_TELEMETRY` | `1` enables OpenTelemetry data collection; required before configuring OTel exporters |
| `CLAUDE_CODE_ENABLE_TODO_TOOLS` | `1` gets the task-tracking tools on every model. Without it, Claude Code provides them by default only on the models listed under Task tool availability. `CLAUDE_CODE_ENABLE_TASKS` still selects the Task tools or `TodoWrite`. Requires v2.1.233 or later |
| `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` | Set to `1` to run dangerous `rm` commands with no prompt in `bypassPermissions` mode, which removes a safety prompt for destructive deletes. The linked section lists where it has no effect. Set it in the environment that launches Claude Code, because Claude Code ignores it in a settings `env` block. Requires Claude Code v2.1.311 or later |
| `CLAUDE_CODE_EXIT_AFTER_STOP_DELAY` | Milliseconds to wait after the query loop becomes idle before auto-exiting (automated workflows/SDK) |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `1` enables agent teams (experimental, disabled by default) |
| `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` | Set to `1` to start sessions in Code Mode, an experimental feature. Set to `0` to keep it off, or in managed settings to block it for an organization. The variable doesn't count in every settings file. See the version and account requirements |
| `CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS` | Set to `1` to turn on MCP events. Ignored in project and local settings. Requires Claude Code v2.1.345 or later |
| `CLAUDE_CODE_EXTRA_BODY` | JSON object merged into the top level of every API request body, for provider-specific parameters |
| `CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS` | Override the default token limit for file reads |
| `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE` | `1` forces transcript persistence/prompt history/`claude agents` registration even when launched from inside another Claude Code session |
| `CLAUDE_CODE_FORCE_STRIKETHROUGH` | `1` forces `~~text~~` strikethrough rendering when the terminal supports it but isn't auto-detected |
| `CLAUDE_CODE_FORCE_SYNC_OUTPUT` | `1` force-enables synchronized output (DEC 2026) for terminals not auto-detected; no effect under tmux |
| `CLAUDE_CODE_FORCE_TERMINAL_IMAGES` | `1` draws mod `Image` elements as pictures when your terminal draws kitty graphics protocol images with Unicode placeholders but is not auto-detected; doesn't help inside tmux or screen |
| `CLAUDE_CODE_FORK_SUBAGENT` | `1`/`0` lets Claude spawn forked subagents (inherit full conversation context), overriding server-side rollout |
| `CLAUDE_CODE_FORWARD_SUBAGENT_TEXT` | `1` emits subagent text/thinking blocks in `claude -p --output-format stream-json` output, same as `--forward-subagent-text` |
| `CLAUDE_CODE_FULL_SIGN_IN_LINK` | Set to `1` to print the full login URL. Use it when a short login URL shows an error or your script reads values from the URL. Set it in your shell or user settings. Requires Claude Code v2.1.330 or later |
| `CLAUDE_CODE_GATEWAY_HINT_HEADERS` | `1` sends the gateway hint headers (such as `x-claude-code-request-class` and `x-claude-code-compaction`) on a custom proxy or a third-party provider such as Amazon Bedrock or Claude Platform on AWS. `0` stops sending them on every connection, including a direct Anthropic API connection where they're sent by default. Requires v2.1.273 or later |
| `CLAUDE_CODE_GATEWAY_MODEL_DISCOVERY_TIMEOUT_MS` | Timeout in ms for the gateway model discovery request that `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY` turns on (default `3000`). Plain digits only; `0`, negative values, and other spellings keep the default. Requires v2.1.269 or later |
| `CLAUDE_CODE_GIT_BASH_PATH` | Windows only: path to the Git Bash `bash.exe` when not on PATH |
| `CLAUDE_CODE_GLOB_HIDDEN` | `false` excludes dotfiles from Glob tool results (included by default) |
| `CLAUDE_CODE_GLOB_NO_IGNORE` | `false` makes the Glob tool respect `.gitignore` patterns (ignored by default) |
| `CLAUDE_CODE_GLOB_TIMEOUT_SECONDS` | Timeout for Glob tool file discovery (default 20s, 60s on WSL) |
| `CLAUDE_CODE_GOAL_CHECKIN_MINUTES` | Minutes background work can keep an active goal waiting before Claude Code asks Claude to check on it. Default `30`; `0` turns check-ins off. Whole minutes in plain digits, at most `10080` (one week); any other value is treated as unset. Requires v2.1.234 or later |
| `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` | Comma-separated hosts besides Google's that Claude Code accepts in your Google Cloud credential file, each as `host` or `host:port`. Add a host only when it's your company's token service. Set it in the environment that starts Claude Code or in endpoint-managed settings. Requires Claude Code v2.1.341 or later |
| `CLAUDE_CODE_GZIP_REQUEST_BODIES` | `0` turns off gzip compression of Claude API, telemetry, and artifact publish request bodies sent to `api.anthropic.com`. By default Claude Code compresses large bodies on direct connections and skips compression through a proxy, with a client certificate, or when `NODE_EXTRA_CA_CERTS` is set. Use `0` if an undetected TLS-inspecting proxy mishandles compressed requests |
| `CLAUDE_CODE_HIDE_CWD` | `1` hides the working directory in the startup logo (screenshares/recordings) |
| `CLAUDE_CODE_IDE_HOST_OVERRIDE` | Override the host address used to connect to the IDE extension |
| `CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL` | `1` skips IDE extension auto-installation. Same as `autoInstallIdeExtension: false` |
| `CLAUDE_CODE_IDE_SKIP_VALID_CHECK` | `1` skips validation of IDE lockfile entries during connection |
| `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` | Context size in tokens at which idle compaction applies to a conversation (default `200000`). Positive whole number; anything else is ignored; values below `100000` are raised to `100000`. Idle compaction is on by default for conversations that meet its conditions; set `idleCompaction` to `false` to turn it off. Requires v2.1.290 or later |
| `CLAUDE_CODE_IMAGE_THUMBNAILS` | Set to `0` to hide image thumbnails in fullscreen rendering in Ghostty and Kitty, or `1` to show them. Requires Claude Code v2.1.346 or later |
| `CLAUDE_CODE_LOOP_KEEPALIVE` | Set to `1` to run one extra iteration of an interactive self-paced `/loop` when its second or later iteration ends with nothing scheduled |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | How many subagents can be running in one session before the Agent tool refuses to spawn another. The default on your machine is 64, or 32 with 4 GB of memory or less. Before v2.1.349, it could be as low as 20. Accepts a positive whole number in plain digits and ignores anything else. Requires Claude Code v2.1.217 or later |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | Override the context window size Claude Code assumes for the active model. As of v2.1.193, how it applies depends on how Claude Code resolves the model ID; see Correct the window for a gateway or custom model ID. Use this when routing to a model through `ANTHROPIC_BASE_URL` whose context window does not match the built-in size for its name |
| `CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH` | Max length in characters of MCP tool descriptions and MCP server instructions sent to the model. The value replaces both default limits (4096, and 16384 for the description of a tool loaded through tool search). Positive whole number in plain digits; anything else is ignored. Requires v2.1.280 or later |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | Max output tokens for most requests; defaults to 32000 for unrecognized model IDs |
| `CLAUDE_CODE_MAX_RETRIES` | Number of retry attempts for failed API requests (default 10, capped 15 unless `CLAUDE_CODE_RETRY_WATCHDOG` is set) |
| `CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION` | Cap on subagents one session can spawn (default 200) |
| `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | Subagent nesting depth below the main conversation (default 3); `1` disables nesting |
| `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY` | Maximum number of tool calls from one of Claude's replies that run at the same time. When unset, there is no cap. Requires Claude Code v2.1.348 or later |
| `CLAUDE_CODE_MAX_TURNS` | Cap agentic turns when no explicit `--max-turns` is passed |
| `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | Cap on total WebSearch calls one session can make (default 200) |
| `CLAUDE_CODE_MCP_ALLOWLIST_ENV` | `1` spawns stdio MCP servers with only a safe baseline environment plus the server's configured `env` |
| `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` | Elapsed time before a still-running MCP tool call moves to a background task (default 120000); `0` disables |
| `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` | How long in ms the first turn of a non-interactive session waits for MCP servers still connecting, in place of the default first-turn wait. When set, the wait covers every pending server. `0` skips the wait. A `--permission-prompt-tool` server keeps its own `MCP_TIMEOUT` wait. Requires v2.1.274 or later |
| `CLAUDE_CODE_MCP_TOOL_DISCOVERY` | Set to `1` to tell most MCP servers when tool search or Code Mode is on, with `com.anthropic/tool-search` and `com.anthropic/code-mode` keys in the `_meta` of `tools/list` requests. Set to `0` to omit the keys, which Claude Code can send by default. Ignored in project and local settings. Requires Claude Code v2.1.333 or later |
| `CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT` | Idle timeout for MCP tool calls with no response/progress; overrides per-transport defaults |
| `CLAUDE_CODE_MESSAGING_SOCKET` | Set by Claude Code, not by you: in sessions that bind an inbox socket, Claude Code exports the socket's path to hooks and Bash commands. Other sessions on the machine deliver messages to this path. Settings `env` blocks can't set it. Requires v2.1.224 or later |
| `CLAUDE_CODE_MESSAGING_TOKEN` | Set by Claude Code, not by you: a per-session token exported alongside `CLAUDE_CODE_MESSAGING_SOCKET`. A script posting to the socket can send `{"type":"auth","token":"<token>"}` as its first line; on native Windows Claude Code requires this line and closes any connection that doesn't open with a valid one. Settings `env` blocks can't set it. Requires v2.1.228 or later |
| `CLAUDE_CODE_NATIVE_CURSOR` | `1` shows the terminal's own cursor at the input caret instead of a drawn block |
| `CLAUDE_CODE_NEW_INIT` | `1` makes `/init` run an interactive setup flow (asks which files to generate) |
| `CLAUDE_CODE_NEW_PAINTER` | Set to `0` to use the earlier painting code in the rewritten renderer that `CLAUDE_CODE_NEW_RENDERER` turns on, or `1` to use the rewritten painting code. Requires Claude Code v2.1.341 or later |
| `CLAUDE_CODE_NEW_RENDERER` | Set to `0` to opt out of the rewritten terminal renderer that is rolling out, for example to check whether it causes a display problem. Set to `1` to opt in. Requires Claude Code v2.1.326 or later |
| `CLAUDE_CODE_NEW_VIRTUAL_LIST` | Set to `0` to scroll the conversation in fullscreen rendering with the earlier code, or `1` to use the rewritten code. Requires Claude Code v2.1.341 or later |
| `CLAUDE_CODE_NONBLOCKING_STDOUT` | `1` writes terminal output through a second non-blocking file descriptor, so a terminal that stops reading (a paused tmux control-mode pane, a stalled SSH connection) can't freeze Claude Code mid-session. Applies on macOS, Linux, and WSL when stdout is a terminal. Requires v2.1.261 or later |
| `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` | Limit how many times Claude Code re-sends a non-streaming request that times out. With `0`, the request fails on the first timeout. Requires v2.1.285 or later |
| `CLAUDE_CODE_NO_FLICKER` | `1` enables fullscreen rendering. Same as the `tui` setting; also `/tui fullscreen` |
| `CLAUDE_CODE_OAUTH_REFRESH_TOKEN` | OAuth refresh token for Claude.ai auth; `claude auth login` exchanges it directly. Requires `CLAUDE_CODE_OAUTH_SCOPES` |
| `CLAUDE_CODE_OAUTH_SCOPES` | Space-separated OAuth scopes the refresh token was issued with |
| `CLAUDE_CODE_OAUTH_TOKEN` | OAuth access token for Claude.ai auth; alternative to `/login` for SDK/automation. Generate with `claude setup-token` |
| `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` | Removed in v2.1.160, now a no-op |
| `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` | Max length of content-bearing OTEL attributes in UTF-16 code units (default 61440, i.e. 60KB) |
| `CLAUDE_CODE_OTEL_DIAG_STDERR` | `1` writes OpenTelemetry exporter diagnostic errors to stderr (otherwise only with `--debug`) |
| `CLAUDE_CODE_OTEL_FLUSH_TIMEOUT_MS` | Timeout for flushing pending OTEL spans (default 5000) |
| `CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS` | Interval for refreshing dynamic OTEL headers (default 1740000/29 min) |
| `CLAUDE_CODE_OTEL_SHUTDOWN_TIMEOUT_MS` | Timeout for the OTEL exporter to finish on shutdown (default 2000) |
| `CLAUDE_CODE_OVERLOADED_RETRY_BASE_DELAY_MS` | Starting delay in ms, in place of the default 500, of the exponential backoff between automatic retries of a request rejected with a `529` overloaded error. Whole ms from 500 to 32000 in plain digits; any other value is treated as unset. No effect when `CLAUDE_CODE_RETRY_WATCHDOG` is `1`, or when the rejected request was sent in fast mode. Requires v2.1.292 or later |
| `CLAUDE_CODE_OVERLOADED_RETRY_MAX_DELAY_MS` | Ceiling in milliseconds on the backoff between retries of a request that the API rejects with a `529` overloaded error (default: 32000). Raise it so that later retries keep spreading apart. Give whole milliseconds from 32000 to 300000 in plain digits; Claude Code treats any other value as unset. Values above 64000 require v2.1.323 or later. See when it has no effect. Requires Claude Code v2.1.296 or later |
| `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE` | `1` lets Claude Code run your package manager's upgrade command in the background (Homebrew/WinGet) |
| `CLAUDE_CODE_PERFORCE_MODE` | `1` enables Perforce-aware write protection (Edit/Write/NotebookEdit fail with a `p4 edit` hint) |
| `CLAUDE_CODE_PLUGIN_CACHE_DIR` | Override the plugins root directory (default `~/.claude/plugins`) |
| `CLAUDE_CODE_PLUGIN_DIRS` | Plugin directories to load for the session, each loaded the way a `--plugin-dir` flag loads it. Separate paths with `:` on Unix or `;` on Windows. Give absolute paths or start with `~`; relative paths are skipped. Requires v2.1.280 or later |
| `CLAUDE_CODE_PLUGIN_DIR_WATCH` | Controls whether Claude Code reloads a mod when its files change (applies to a mod loaded from a directory with `--plugin-dir`; on by default in interactive sessions). `1` turns it on in non-interactive sessions too, `0` turns it off in every session. Requires v2.1.287 or later |
| `CLAUDE_CODE_PLUGIN_GIT_TIMEOUT_MS` | Timeout for git operations installing/updating plugins (default 120000) |
| `CLAUDE_CODE_PLUGIN_KEEP_MARKETPLACE_ON_FAILURE` | `1` keeps the existing marketplace cache when `git pull` fails instead of re-cloning (offline/airgapped) |
| `CLAUDE_CODE_PLUGIN_PREFER_HTTPS` | `1` clones GitHub `owner/repo` shorthand over HTTPS instead of SSH |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` | Path(s) to read-only plugin seed directories (`:`/`;`-separated), for pre-populated container images |
| `CLAUDE_CODE_POWERSHELL_RESPECT_EXECUTION_POLICY` | `1` stops passing `-ExecutionPolicy Bypass` when spawning PowerShell; respects the machine's effective policy instead |
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | Max wait after the final turn for background subagents/workflows in `-p` mode (default 600000/10 min); `0` waits indefinitely |
| `CLAUDE_CODE_PROCESS_WRAPPER` | Corporate launcher argv prefix for processes Claude Code starts from its own binary. Set in `env` block only, not shell export |
| `CLAUDE_CODE_PROJECT_DIR_NAME` | Set together with `CLAUDE_CONFIG_DIR` to choose the `projects/` directory name under which that session's transcripts and auto memory are stored, instead of one derived from the working directory path. For example `CLAUDE_CONFIG_DIR=/srv/tenant-a CLAUDE_CODE_PROJECT_DIR_NAME=work claude` stores them under `/srv/tenant-a/projects/work/`. Ignored when `CLAUDE_CONFIG_DIR` is unset; read only from the environment you start `claude` from, never from a settings `env` block. Requires v2.1.234 or later |
| `CLAUDE_CODE_PROMPT_CACHE_TTL` | `5m` or `1h` (the only accepted values): prompt cache TTL for the main conversation (interactive, `-p`, and SDK turns, plus helpers that run inline). Takes precedence over the `promptCacheTtl` setting and over `ENABLE_PROMPT_CACHING_1H`; `FORCE_PROMPT_CACHING_5M` overrides it. 1-hour cache writes are billed at a higher rate. Requires v2.1.242 or later |
| `CLAUDE_CODE_PROPAGATE_TRACEPARENT` | Set to `1` to propagate W3C trace context when `ANTHROPIC_BASE_URL` points at a custom proxy. While tracing is active, Claude Code then adds the `traceparent` header to model requests from your conversation and subagents and to `http` and `sse` MCP requests. Under the same conditions, it sets the `TRACEPARENT` environment variable for some local commands, such as Bash, PowerShell, and hook commands. See Traces (beta) |
| `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST` | Set by embedding host platforms; Claude Code ignores provider-selection/model-selection env vars and managed keys in favor of the host's routing |
| `CLAUDE_CODE_PROXY_RESOLVES_HOSTS` | Set to `1` to allow the proxy to perform DNS resolution instead of the caller. Opt-in for environments where the proxy should handle hostname resolution. When `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST` is set, set this in the environment of the process that starts Claude Code |
| `CLAUDE_CODE_REMOTE` | Set automatically to `true` in cloud sessions; read to detect cloud-session context |
| `CLAUDE_CODE_REMOTE_SESSION_ID` | Set automatically in cloud sessions to the current session ID |
| `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP` | Set to `1` to have `claude -p` restore a damaged `~/.claude.json` from a backup and keep running. Changes made since that backup are lost. Claude Code ignores this variable in a settings file's `env` block. Requires Claude Code v2.1.348 or later |
| `CLAUDE_CODE_RESTRICTED` | `1` starts the session in restricted mode, the same as `--restricted`. Ignored in a settings `env` block. Requires v2.1.248 or later |
| `CLAUDE_CODE_RESUME_HINT_COMMAND` | In a wrapper script that starts Claude Code, set this to the name you type to run the wrapper, such as `mytool`. A local session then prints `mytool --resume <session-id>` at exit in place of `claude --resume <session-id>`. Claude Code ignores a name that doesn't match `^\w[\w-]*$`. It also ignores the variable in a settings file's `env` block. Requires Claude Code v2.1.323 or later |
| `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` | `1` auto-resumes if the previous session ended mid-turn (SDK mode) |
| `CLAUDE_CODE_RESUME_INTERRUPTED_TURN_MAX_AGE_MS` | Max age of the last transcript message for auto-resume to continue automatically; unset/`0` = no bound |
| `CLAUDE_CODE_RESUME_PROMPT` | Override the injected continuation message when resuming a mid-turn session (default `Continue from where you left off.`) |
| `CLAUDE_CODE_RESUME_SHOWS_CUT_OFF_CALLS` | Set to `1` to keep interrupted tool calls, marked as cut off, in a turn that `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` continues. When unset, those calls are dropped before the turn continues. Some calls stay dropped, such as calls to subagents, skills, workflows, and tools that wait on a person. For the VS Code chat panel, see Continue conversations after a reload. Requires Claude Code v2.1.309 or later |
| `CLAUDE_CODE_RETRY_WATCHDOG` | Set to `1` for unattended sessions. Keeps retrying `429` and `529` capacity errors past `CLAUDE_CODE_MAX_RETRIES`. Spend limits and exhausted usage credits can end the retries. See retry limits and fast mode. Requires Claude Code v2.1.186 or later |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_WAIT_MS` | Max time in ms each API request spends waiting out `429` and `529` errors when `CLAUDE_CODE_RETRY_WATCHDOG` is set; once spent, the next such error ends the request. Positive whole number in plain digits (e.g. `1800000` for 30 minutes); unset = no limit. Requires v2.1.295 or later |
| `CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS` | Minimum interval in milliseconds between checks of whether a usage limit was already lifted, while a request waits for that limit to reset with `CLAUDE_CODE_RETRY_WATCHDOG` set. When a check finds the limit lifted, the request goes out at once. Give a whole number in plain digits from `60000`, one minute, to `10800000`, three hours. Checks are made only for a claude.ai subscription's session or weekly limit while usage credits aren't in use, and not while `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set. When this variable is unset or its value is outside that range, no checks are made. Requires Claude Code v2.1.305 or later |
| `CLAUDE_CODE_SAFE_MODE` | `1` starts in safe mode (see `--safe-mode` in `cli-reference.md`); set automatically by that flag |
| `CLAUDE_CODE_SCRIPT_CAPS` | JSON object limiting how many times specific scripts may be invoked per session (with `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`) |
| `CLAUDE_CODE_SCROLL_SPEED` | Mouse wheel scroll multiplier in fullscreen rendering (0-20, fractional allowed) |
| `CLAUDE_CODE_SEND_FEEDBACK` | Removed on December 7, 2026, together with the Claude-drafted feedback it controlled |
| `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` | Time budget for `SessionEnd` hooks (default 1.5s, auto-raised up to 60s) |
| `CLAUDE_CODE_SESSION_ID` | Set automatically to the current session ID in Bash/PowerShell/hook/stdio-MCP subprocesses |
| `CLAUDE_CODE_SHELL` | Shell Claude Code uses for Bash tool commands: a `bash` or `zsh` binary path |
| `CLAUDE_CODE_SHELL_PREFIX` | Command prefix wrapping shell commands Claude Code spawns (Bash tool, hooks, status line, stdio MCP startup), for logging/auditing |
| `CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS` | Set to `1` to show invisible characters in Claude's replies and command output as codes such as `<U+200B>`, or `0` to leave them invisible. Requires Claude Code v2.1.326 or later |
| `CLAUDE_CODE_SIMPLE` | `1` runs with a minimal system prompt and only Bash/file-read/file-edit tools. Same as `--bare` |
| `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT` | `1` uses a shorter system prompt and abbreviated tool descriptions on any model; `0`/`false`/`no`/`off` opts out |
| `CLAUDE_CODE_SKIP_ANTHROPIC_AWS_AUTH` | Skip client-side auth for Claude Platform on AWS (gateways that sign requests themselves) |
| `CLAUDE_CODE_SKIP_ANTHROPIC_GOOGLE_CLOUD_AUTH` | Skip Google Cloud authentication for Claude Models on Google Cloud (Anthropic managed), for gateways that attach the credentials themselves |
| `CLAUDE_CODE_SKIP_AWS_CRED_CACHE` | `1` turns off the in-process AWS credential cache; resolves the chain on every API request |
| `CLAUDE_CODE_SKIP_BEDROCK_AUTH` | Skip AWS authentication for Amazon Bedrock (e.g. via an LLM gateway) |
| `CLAUDE_CODE_SKIP_FAST_MODE_NETWORK_ERRORS` | `1` treats a failed fast mode availability check as available; still honors an org-disabled response |
| `CLAUDE_CODE_SKIP_FAST_MODE_ORG_CHECK` | `1` skips the fast mode availability check entirely (for intercepting proxies) |
| `CLAUDE_CODE_SKIP_FOUNDRY_AUTH` | Skip Azure authentication for Microsoft Foundry, for a proxy that injects its own `Authorization` header |
| `CLAUDE_CODE_SKIP_MANTLE_AUTH` | Skip AWS authentication for Amazon Bedrock Mantle |
| `CLAUDE_CODE_SKIP_MODEL_ACCESS_MEMORY` | The startup model checks on Amazon Bedrock and Google Cloud's Agent Platform remember on this machine, for up to a day, which models your account can't invoke. `1` turns that memory off. Requires v2.1.285 or later |
| `CLAUDE_CODE_SKIP_PROMPT_HISTORY` | `1` skips writing prompt history/session transcripts to disk (ephemeral scripted sessions) |
| `CLAUDE_CODE_SKIP_VERTEX_AUTH` | Skip Google authentication for Google Cloud's Agent Platform |
| `CLAUDE_CODE_STARTUP_FAILURE_RESULTS` | `1` makes a session started with `--output-format stream-json` write a result message naming why Claude Code refused to start, for startup failures that otherwise end with stderr alone. Requires v2.1.274 or later |
| `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` | Max consecutive times a `Stop`/`SubagentStop` hook may block the turn before Claude Code overrides it (default 8); `0` disables |
| `CLAUDE_CODE_STRICT_INLINE_SHELL_RM_PROMPT` | Set to `1` to flag more of the `-c` scripts that Claude Code can't check, including ones that name neither `rm` nor `rmdir`. Set it in the environment that launches Claude Code, not a settings `env` block. Has no effect when `CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT` is `1`. Requires Claude Code v2.1.299 or later |
| `CLAUDE_CODE_SUBAGENT_EFFORT` | The default effort level for subagents and workflow agents: `low`, `medium`, `high`, `xhigh`, or `max`. It doesn't apply to forks, forked skills, or teammates. Requires Claude Code v2.1.315 or later |
| `CLAUDE_CODE_SUBAGENT_HISTORY` | Set to `0` to hide the **Earlier in this session** row in `/tasks`. That row lists subagents that have ended |
| `CLAUDE_CODE_SUBAGENT_MODEL` | Default model for subagents, agent team teammates, and workflow agents not assigned a model another way; a model passed at spawn time and a definition's `model` field (including `inherit`) take precedence, and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` changes that. Setting it to `inherit` is the same as leaving it unset. Before v2.1.251, this variable overrode both the per-invocation model and the definition's `model` field |
| `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` | `1` forces one model onto subagents, teammates, and workflow agents. Requires v2.1.257 or later |
| `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` | `5m` or `1h` (the only accepted values): prompt cache TTL for requests outside the main conversation (subagents, workflows, background work). Takes precedence over the `subagentPromptCacheTtl` setting and over `ENABLE_PROMPT_CACHING_1H`; `FORCE_PROMPT_CACHING_5M` overrides it. 1-hour cache writes are billed at a higher rate. Requires v2.1.242 or later |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` | `1` strips Anthropic/cloud-provider credentials from subprocess environments (Bash tool, hooks, MCP stdio) |
| `CLAUDE_CODE_SYNC_PLUGIN_INSTALL` | `1` in `-p` mode waits for plugin installation to complete before the first query |
| `CLAUDE_CODE_SYNC_PLUGIN_INSTALL_TIMEOUT_MS` | Timeout for synchronous plugin installation; proceeds without plugins on exceed |
| `CLAUDE_CODE_SYNC_SKILLS` | Set to `1` to make Claude Code download the skills enabled for your claude.ai account. A `-p` run on a machine that hasn't synced skills before also waits up to `CLAUDE_CODE_SYNC_SKILLS_WAIT_TIMEOUT_MS` for the skill list. Requires claude.ai authentication. Terminal sessions where you sign in with your claude.ai account sync these skills without this variable. In an interactive session, the variable requires v2.1.323 or later |
| `CLAUDE_CODE_SYNC_SKILLS_INSTALL_TIMEOUT_MS` | Timeout for a mid-session skills resync (default 30000) |
| `CLAUDE_CODE_SYNC_SKILLS_WAIT_TIMEOUT_MS` | Timeout for the first query to wait on the initial skills sync (default 5000) |
| `CLAUDE_CODE_SYNTAX_HIGHLIGHT` | `false` disables syntax highlighting in diff output |
| `CLAUDE_CODE_TASK_LIST_ID` | Share a task list across sessions by setting the same ID in multiple instances |
| `CLAUDE_CODE_TEAM_TEARDOWN_PARK_TIMEOUT_MS` | How long a non-interactive session waits at exit for its agent team to tear down (default 10000, range 1000-60000) |
| `CLAUDE_CODE_TMPDIR` | Override the temp directory for internal temp files (default `/tmp` macOS, `os.tmpdir()` Linux/Windows) |
| `CLAUDE_CODE_TMUX_TRUECOLOR` | Any non-empty value allows 24-bit truecolor inside tmux (default clamps to 256 colors) |
| `CLAUDE_CODE_TOOL_MEMORY_CGROUP_EXCLUDE` | On Linux and WSL, a comma-separated list of the kinds of processes excluded from the tool memory cap, such as `mcp` or `lsp`. `none` caps every kind; `all-new` caps only Bash, PowerShell, and Monitor tool commands. Bash, PowerShell, and Monitor tool commands stay under the cap whatever you list. Requires v2.1.246 or later |
| `CLAUDE_CODE_TOOL_MEMORY_LIMIT` | On Linux and WSL, a size such as `4G` to cap the memory Bash and PowerShell tool commands can use (and Monitor tool commands on v2.1.246 or later). Plain digits, alone for bytes or with a `K`, `M`, `G`, or `T` suffix. `0` or `off` turns the cap off. Once the first process has turned the cap on or off, a changed value takes effect at the next launch. Requires v2.1.233 or later |
| `CLAUDE_CODE_TRANSCRIPT_LOCAL_GC` | `1` limits how large the transcript file of a long `-p` or Agent SDK session grows: after each compaction, once the file is larger than 5 MB, history from before that compaction is removed. Resuming restores the same conversation. Set it in the environment you start Claude Code from (a settings `env` block can't turn it on). Requires v2.1.287 or later |
| `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS` | Deadline in ms before Claude Code cancels a dialog it forwards to a remote client such as a Remote Control or SDK host, or the approval dialog for a held cross-session message (permission prompts and `AskUserQuestion` use their own flows). On v2.1.236 or later it also bounds the mid-session Fable usage-credits consent prompt. Overrides the `dialogExpiry` setting; `0` or a negative value disables the deadline. Ignored in project and local settings |
| `CLAUDE_CODE_USE_ANTHROPIC_AWS` | Use Claude Platform on AWS |
| `CLAUDE_CODE_USE_ANTHROPIC_GOOGLE_CLOUD` | Use Claude Models on Google Cloud (Anthropic managed) |
| `CLAUDE_CODE_USE_BEDROCK` | Use Amazon Bedrock |
| `CLAUDE_CODE_USE_FOUNDRY` | Use Microsoft Foundry |
| `CLAUDE_CODE_USE_MANTLE` | Use the Amazon Bedrock Mantle endpoint |
| `CLAUDE_CODE_USE_NATIVE_FILE_SEARCH` | `1` discovers custom commands/subagents/output styles using Node.js file APIs instead of ripgrep |
| `CLAUDE_CODE_USE_POWERSHELL_TOOL` | Controls the PowerShell tool; behavior varies by platform (auto on Windows without Git Bash, opt-in elsewhere, requires `pwsh` on Linux/macOS/WSL) |
| `CLAUDE_CODE_USE_VERTEX` | Use Google Cloud's Agent Platform |
| `CLAUDE_CODE_WARN_DISK_FREE_GIB` | Set to a whole number of GiB, such as `10`, to have Claude Code warn Claude when free space on the working directory's filesystem falls below that amount. The warning is a system reminder saying how much is free. The reminder is off when the variable is unset, `0`, or not plain digits. Set it in the environment that launches Claude Code, since Claude Code ignores a copy delivered through a settings `env` block. Requires Claude Code v2.1.304 or later |
| `CLAUDE_CODE_WARN_MEMORY_FREE_GIB` | On Linux and WSL, set to a whole number of GiB such as `4` to have Claude Code warn Claude when available memory falls below that amount. The warning is a system reminder saying how much is available. The reminder is off when the variable is unset, `0`, or not plain digits. Set it in the environment that launches Claude Code, since Claude Code ignores a copy delivered through a settings `env` block. Requires Claude Code v2.1.304 or later |
| `CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS` | Milliseconds WebFetch keeps each fetched URL's response cached (default `900000`, 15 minutes). Plain digits only; `0`, a decimal, or any other spelling keeps the default. Read once per launch. Requires v2.1.233 or later |
| `CLAUDE_CODE_WEBFETCH_DEADLINE_MS` | Upper bound in ms on how long WebFetch waits for a page to download, including redirects; a download not complete by then fails with a deadline error. Default `300000` (five minutes); `0` removes the limit. Plain digits only. Requires v2.1.268 or later |
| `CLAUDE_CODE_WEBFETCH_SILENCE_MS` | Upper bound in milliseconds on how long WebFetch waits with no data arriving before the fetch fails with a message such as `No data for 30s`. The default is `30000` on v2.1.336 or later. Set to `0` to turn this limit off. With `0` or a value above `60000`, a fetch can still time out after 60 seconds with no data. Requires Claude Code v2.1.333 or later |
| `CLAUDE_CODE_WEB_SEARCH_MODEL` | Model that runs WebSearch searches and summarizes the results in local sessions: an alias such as `sonnet`, a full model ID, or `inherit` for the model that requested the search. Claude Code ignores a model that `availableModels` blocks. Requires Claude Code v2.1.349 or later |
| `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` | Rate at which a session's WebSearch limit refills, in calls per hour. Default `100` in an interactive terminal session; `0` (refill off) in a non-interactive session. Plain digits only; any other spelling reads as unset. Requires v2.1.290 or later |
| `CLAUDE_CODE_WORKER_CHECKIN_SCHEDULE` | When `CLAUDE_AUTO_BACKGROUND_TASKS` is `1`, how long Claude Code waits before each reminder to Claude to check on still-running background subagents. One or more comma-separated waits in whole seconds from `1` to `86400` (e.g. `600` or `600,1800,3600`); the last value repeats. Plain digits only; unset = no reminders. Requires v2.1.283 or later |
| `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` | How many agents a single workflow run executes at once, from `1` to `256`. Default up to 16 (fewer with fewer CPUs); queued `agent()` calls wait for a free slot. Higher values raise memory use. Plain digits only. Requires v2.1.269 or later |
| `CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS` | Upper bound in ms on how long a workflow agent waits for a same-prefix sibling's first response to begin before sending its own first request, so siblings read the cached prefix. Default `5000`; `0` disables the wait; agents never wait when `DISABLE_PROMPT_CACHING` is set. Requires v2.1.229 or later |
| `CLAUDE_CODE_YOU_SHOULD_KNOW_DEBUG` | `1` shows, above the prompt, a line for each of the last three checks the You should know mod made in this session. Requires v2.1.287 or later |
| `CLAUDE_CONFIG_DIR` | Override the configuration directory (default: `~/.claude`). All settings, session history, and plugins are stored under this path. When set, Claude Code doesn't load instructions from `~/.claude` (v2.1.347+, see [memory](../getting-started/memory.md)). In a settings file, write the absolute path. Set it in your shell, user settings, or managed settings; ignored in project and local settings |
| `CLAUDE_DISABLE_ADOPT` | `1` stops in-flight background work instead of carrying it over when backgrounding a session |
| `CLAUDE_EFFORT` | Set automatically in Bash/hook subprocesses to the active effort level for the turn |
| `CLAUDE_ENABLE_BYTE_WATCHDOG` | `1`/`0` force-enable/disable the byte-level streaming idle watchdog |
| `CLAUDE_ENABLE_BYTE_WATCHDOG_BEDROCK` | `1` enables the byte-level watchdog on Amazon Bedrock eventstream responses (off by default) |
| `CLAUDE_ENABLE_STREAM_WATCHDOG` | `0`/`1` force-disable/enable the event-level streaming idle watchdog (on by default for all providers) |
| `CLAUDE_ENV_FILE` | Path to a shell script Claude Code runs before each Bash command in the same shell process (persist venv/conda activation) |
| `CLAUDE_GATEWAY_KEY_EXCHANGES` | On a Claude apps gateway host, a colon-separated list of TLS key exchanges the gateway offers when it connects out, preferred first, such as `X25519MLKEM768:P-384:P-256:X25519`. A server that accepts none of them refuses the connection, and an unknown name stops the gateway from starting. Postgres connections use the list only with `sslmode=verify-ca` or `sslmode=verify-full`. Requires Claude Code v2.1.348 or later |
| `CLAUDE_JOB_DIR` | Set by Claude Code in each background session to that session's `~/.claude/jobs/<id>` directory. Write scratch files to `$CLAUDE_JOB_DIR/tmp`: Claude's `Write` and `Edit` calls there don't prompt for permission, and the directory is removed when the session is deleted |
| `CLAUDE_PID` | Set automatically to Claude Code's own process ID in spawned subprocesses; used to refuse a self-matching `pkill` pattern |
| `CLAUDE_REMOTE_CONTROL_SESSION_NAME_PREFIX` | Prefix for auto-generated Remote Control session names (default: hostname) |
| `CLAUDE_STREAM_FIRST_BYTE_TIMEOUT_MS` | Deadline in ms for the first response byte of a streaming request, on the connections where the first-byte deadline runs. Requires v2.1.242 or later |
| `CLAUDE_STREAM_IDLE_TIMEOUT_MS` | Timeout before the event-/byte-level streaming watchdogs close a stalled connection (min 300000 when set explicitly) |
| `CLAUDE_SUBAGENT_BG_SHELL_MAX_MS` | Removed in v2.1.260 and now a no-op. Previously capped how long a background shell command that a subagent started could run (60-minute default) |
| `DEBUG` | `1` enables debug mode (equivalent to `--debug`); only `1`/`true`/`yes`/`on` are truthy |
| `DISABLE_AUTOUPDATER` | `1` disables automatic background updates; manual `claude update` still works |
| `DISABLE_AUTO_COMPACT` | `1` disables automatic compaction; manual `/compact` remains available. Overrides `autoCompactEnabled` |
| `DISABLE_COMPACT` | `1` disables all compaction, automatic and manual `/compact` |
| `DISABLE_COST_WARNINGS` | `1` disables cost warning messages |
| `DISABLE_DOCTOR_COMMAND` | `1` hides the `/doctor` skill and `/checkup` alias (doesn't affect `claude doctor` terminal command) |
| `DISABLE_ERROR_REPORTING` | Any non-empty value opts out of error reporting; `0`/`false` still opts out |
| `DISABLE_EXTRA_USAGE_COMMAND` | `1` hides `/usage-credits` |
| `DISABLE_FEEDBACK_COMMAND` | `1` disables the `/feedback` command and Claude-drafted feedback. Also disables `/bug` and `/share`, which report through the same path; before v2.1.212 they were aliases of `/feedback`, so the command was disabled under every name |
| `DISABLE_GROWTHBOOK` | `1` disables GrowthBook feature-flag fetching; uses code defaults, makes Remote Control unavailable |
| `DISABLE_INSTALLATION_CHECKS` | `1` disables installation warnings |
| `DISABLE_INSTALL_GITHUB_APP_COMMAND` | `1` hides `/install-github-app` |
| `DISABLE_INTERLEAVED_THINKING` | `1` prevents sending the interleaved-thinking beta header |
| `DISABLE_LOGIN_COMMAND` | `1` hides `/login` |
| `DISABLE_LOGOUT_COMMAND` | `1` hides `/logout` |
| `DISABLE_PROMPT_CACHING` | `1` disables prompt caching for all models (takes precedence over per-model settings) |
| `DISABLE_PROMPT_CACHING_FABLE` | `1` disables prompt caching for Fable models |
| `DISABLE_PROMPT_CACHING_HAIKU` | `1` disables prompt caching for Haiku models |
| `DISABLE_PROMPT_CACHING_OPUS` | `1` disables prompt caching for Opus models |
| `DISABLE_PROMPT_CACHING_SONNET` | `1` disables prompt caching for Sonnet models |
| `DISABLE_TELEMETRY` | Any non-empty value opts out of telemetry; `0`/`false` still opts out. Also disables feature-flag fetching |
| `DISABLE_UPDATES` | `1` blocks all updates including manual `claude update`/`claude install` (stricter than `DISABLE_AUTOUPDATER`) |
| `DISABLE_UPGRADE_COMMAND` | `1` hides `/upgrade` |
| `DO_NOT_TRACK` | `1` opts out of telemetry, same effect as `DISABLE_TELEMETRY`; standard boolean semantics (`0` leaves telemetry on) |
| `ENABLE_BETA_TRACING_DETAILED` | `1`, with `BETA_TRACING_ENDPOINT` set to your OTLP/HTTP collector endpoint, turns on detailed beta tracing, which adds content-bearing span attributes and the `claude_code.hook` span. Interactive CLI sessions also require your organization to be allowlisted for the beta. Both variables are ignored in project and local settings |
| `ENABLE_CLAUDEAI_MCP_SERVERS` | `false` disables claude.ai MCP servers (enabled by default for logged-in users) |
| `ENABLE_PROMPT_CACHING_1H` | `1` requests a 1-hour prompt cache TTL instead of the default 5 minutes (billed at a higher rate) |
| `ENABLE_PROMPT_CACHING_1H_BEDROCK` | Deprecated; use `ENABLE_PROMPT_CACHING_1H` |
| `ENABLE_TOOL_SEARCH` | Controls MCP tool search: unset (auto per-provider), `true` (always defer), `auto`/`auto:N` (threshold mode), `false` (load all upfront) |
| `FALLBACK_FOR_ALL_PRIMARY_MODELS` | Any non-empty value stops every model from retrying with a repeated-overload error when no fallback model is configured; `0`/`false` still enables it |
| `FORCE_AUTOUPDATE_PLUGINS` | `1` forces plugin auto-updates even when `DISABLE_AUTOUPDATER` disables the main auto-updater |
| `FORCE_HYPERLINK` | `1` enables OSC 8 hyperlinks when not auto-detected, `0` disables. Parsed as a number, not a boolean |
| `FORCE_PROMPT_CACHING_5M` | `1` forces the 5-minute prompt cache TTL, overriding `ENABLE_PROMPT_CACHING_1H` |
| `HTTP_PROXY` | HTTP proxy server for network connections |
| `HTTPS_PROXY` | HTTPS proxy server for network connections |
| `IS_DEMO` | Any non-empty value enables demo mode (hides email/org from header and `/status`, skips onboarding); `0`/`false` still enables it |
| `MAX_MCP_OUTPUT_TOKENS` | Maximum number of tokens allowed in MCP tool responses (default: 25000). Tools that declare `anthropic/maxResultSizeChars` use that character limit for text content instead, but image content from those tools is still subject to this variable. A successful text result longer than 50,000 characters from a tool without that annotation is saved to a file regardless of this variable |
| `MAX_STRUCTURED_OUTPUT_RETRIES` | Retries when the model's response fails `--json-schema` validation in `-p` mode (default 5) |
| `MAX_THINKING_TOKENS` | Fixed token budget for extended thinking on models that aren't using adaptive reasoning. Claude Code keeps the budget between 1,024 and one token below the request's max output tokens, and uses that upper limit when you leave this unset. See `CLAUDE_CODE_MAX_OUTPUT_TOKENS` for how max output tokens are set. Set to `0` to turn thinking off on the Anthropic API for models that allow it |
| `MCP_CLIENT_SECRET` | OAuth client secret for MCP servers requiring pre-configured credentials |
| `MCP_CONNECTION_NONBLOCKING` | Set to `0` to make a non-interactive session wait for MCP servers at startup, as Make startup wait for servers describes. In non-interactive mode (`-p`) without `--input-format stream-json`, Claude Code also waits for still-pending servers before the first turn regardless of this variable. When you pass `--mcp-config` explicitly, that wait has a longer deadline; see that flag's entry for the cached-server exception |
| `MCP_CONNECT_TIMEOUT_MS` | How long blocking MCP startup waits for the connection batch (default 5000) |
| `MCP_DISCOVERY_CACHE` | Turns the MCP discovery cache on or off. With the cache on, a remote HTTP or SSE server you've used before can show the `cached` status, and Claude Code connects it on its first tool call instead of at startup. Off by default unless a gradual rollout has enabled it for your account; `1` turns it on, `0` keeps it off even when the rollout has enabled it. Before v2.1.238, the cache was on by default. The `cached` status requires v2.1.221 or later |
| `MCP_DISCOVERY_CACHE_MAX_STALE_S` | Max age in seconds of a discovery-cache entry (default 14400, 4 hours); an older entry is discarded and the server connects at startup. Capped at 7 days. Before v2.1.238, the default was 86400 and the value wasn't capped |
| `MCP_DISCOVERY_CACHE_STRIKES` | At a start where an entry is older than `MCP_DISCOVERY_CACHE_TTL_S`, Claude Code refreshes it in the background; this sets how many refreshes in a row can fail before the entry is discarded and the server connects at the next start (default 1). Requires v2.1.238 or later |
| `MCP_DISCOVERY_CACHE_TTL_S` | Seconds for which a discovery-cache entry is used without refreshing (default 900); an older entry is still used but refreshed in the background, until older than `MCP_DISCOVERY_CACHE_MAX_STALE_S`. Capped at `MCP_DISCOVERY_CACHE_MAX_STALE_S`. Before v2.1.238, the value wasn't capped |
| `MCP_OAUTH_CALLBACK_PORT` | Fixed port for the OAuth redirect callback, alternative to `--callback-port` |
| `MCP_PROTOCOL_NEGOTIATION` | On the v2 MCP client runtime outside compatibility mode, controls whether Claude Code probes servers for MCP protocol revision 2026-07-28. Set `legacy` to turn the probe off, or `auto` to probe the server kinds that support it. Unset, Claude Code probes them but can skip some servers |
| `MCP_REMOTE_SERVER_CONNECTION_BATCH_SIZE` | Max remote MCP servers (HTTP/SSE) to connect in parallel at startup (default 20) |
| `MCP_SDK_GENERATION` | Set `v1` to keep every MCP server on the earlier handshake, without MCP tasks and with weaker MCP OAuth sign-in checks. See compatibility mode. Claude Code reads the value once per process |
| `MCP_SERVER_CONNECTION_BATCH_SIZE` | Max local MCP servers (stdio) to connect in parallel at startup (default 3) |
| `MCP_TIMEOUT` | Timeout for MCP server startup (default 30000/30s) |
| `MCP_TOOL_TIMEOUT` | Timeout for MCP tool execution (default 100000000, ~28 hours); HTTP/SSE/connector servers also have a 60s per-request timer |
| `NO_PROXY` | Domains/IPs to bypass the proxy for |
| `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT` | Standard OTEL SDK attribute value length limit; Claude Code caps content attributes at the smaller of this and `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` |
| `OTEL_LOG_ASSISTANT_RESPONSES` | `1` includes the model's response text on `assistant_response` OTEL log events |
| `OTEL_LOG_MANAGED_SETTINGS` | `1` adds the redacted managed settings, and a SHA-256 digest of the settings before redaction, to `managed_settings_resolved` OpenTelemetry log events. Disabled by default; set in your shell, user settings, or managed settings (not project or local). Requires v2.1.274 or later |
| `OTEL_LOG_RAW_API_BODIES` | `1` emits request/response JSON as OTEL log events; `file:<dir>` writes untruncated bodies to disk |
| `OTEL_LOG_TOOL_CONTENT` | `1` includes tool input/output content in OTEL span events (off by default) |
| `OTEL_LOG_TOOL_DETAILS` | `1` includes tool input arguments, MCP server names, workflow names, raw errors, refusal categories in OTEL (off by default) |
| `OTEL_LOG_USER_PROMPTS` | `1` includes user prompt text in OTEL traces/logs (redacted by default) |
| `OTEL_METRICS_INCLUDE_ACCOUNT_UUID` | `false` excludes account UUID from metrics attributes (included by default) |
| `OTEL_METRICS_INCLUDE_ENTRYPOINT` | `true` includes the session entrypoint in metrics attributes (excluded by default) |
| `OTEL_METRICS_INCLUDE_REPOSITORY` | `true` tags OpenTelemetry metrics and events with `vcs.*` attributes identifying the session's repository (default: excluded). Requires v2.1.269 or later |
| `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES` | `false` excludes `OTEL_RESOURCE_ATTRIBUTES` keys from metric datapoint labels (included by default) |
| `OTEL_METRICS_INCLUDE_SESSION_ID` | `false` excludes session ID from metrics attributes (included by default) |
| `OTEL_METRICS_INCLUDE_VERSION` | `true` includes Claude Code version in metrics attributes (excluded by default) |
| `OTEL_RESOURCE_INCLUDE_HOST` | Set to `1` to add the machine's name and ID to OpenTelemetry resource attributes as `host.name` and `host.id` (default: excluded). Set it in your shell, user settings, or managed settings. Ignored in project and local settings. Requires Claude Code v2.1.326 or later. See Identify the machine a session ran on |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | Character budget for skill metadata shown to the Skill tool (default 1% of context window, fallback 8000) |
| `TASK_MAX_OUTPUT_LENGTH` | Removed in v2.1.277 and now a no-op, together with the `TaskOutput` tool it sized. Previously set the maximum number of characters of a background task's output that the `TaskOutput` tool kept. Claude reads a background task's output file with `Read` instead |
| `USE_BUILTIN_RIPGREP` | `0` uses system-installed `rg` instead of the bundled one |
| `VERTEX_REGION_CLAUDE_*` (per model; e.g. `_3_5_HAIKU`, `_3_5_SONNET`, `_3_7_SONNET`, `_4_0_OPUS`, `_4_0_SONNET`, `_4_1_OPUS`, `_4_5_OPUS`, `_4_5_SONNET`, `_4_6_OPUS`, `_4_6_SONNET`, `_4_7_OPUS`, `_4_8_OPUS`, `_5_OPUS`, `_5_SONNET`, `_5_5_OPUS`, `_5_5_SONNET`, `_5_6_OPUS`, `_5_6_SONNET`, `_FABLE_5`, `_FABLE_5_1`, `_FABLE_5_2`, `_HAIKU_4_5`, `_HAIKU_5_5`) | Override the Google Cloud's Agent Platform region for that specific model version. Added in: `_5_SONNET` v2.1.197, `_FABLE_5` v2.1.170, `_5_OPUS` v2.1.219, `_FABLE_5_1` v2.1.257, `_5_5_OPUS` v2.1.280, `_5_5_SONNET` v2.1.284, `_HAIKU_5_5` v2.1.293, `_5_6_OPUS` and `_5_6_SONNET` v2.1.354. When unset, `_5_6_OPUS` falls back to `_5_5_OPUS` and `_5_6_SONNET` to `_5_5_SONNET`, unless that value is `global` and you set `CLOUD_ML_REGION` |

Standard OpenTelemetry exporter variables (`OTEL_METRICS_EXPORTER`, `OTEL_LOGS_EXPORTER`, `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_PROTOCOL`, `OTEL_EXPORTER_OTLP_HEADERS`, `OTEL_METRIC_EXPORT_INTERVAL`, `OTEL_RESOURCE_ATTRIBUTES`, and signal-specific variants) are also supported; see the monitoring-usage docs.

## Retry-tuning variables

Also documented in `errors.md`: `CLAUDE_CODE_MAX_RETRIES` (default 10, capped 15), `CLAUDE_CODE_RETRY_WATCHDOG` (unset by default; `1` retries `429`/`529` indefinitely and raises other retry counts to ~300), and `API_TIMEOUT_MS` (default 600000).

## What the subprocess environment scrub removes

With `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`, Claude Code removes credentials from the environments of subprocesses it starts (Bash commands, hooks, stdio MCP servers); the Claude Code process keeps them for its own API calls. The scrub recognizes a credential by variable name or value shape, so use it as one layer alongside narrow permission rules.

| Example variable | What the scrub does |
| --- | --- |
| `ANTHROPIC_API_KEY`, `AWS_SECRET_ACCESS_KEY` | Removes it |
| `NPM_TOKEN`, `DB_PASSWORD` | Removes it, because the name looks like a credential |
| `DATABASE_URL` that contains a password | Removes it, because the value looks like a credential |
| `PIP_INDEX_URL` or `NPM_CONFIG_REGISTRY` that contains a password | Keeps the URL and cuts the username and password from it |
| `CLAUDE_CONFIG_DIR` | Removes it |
| `GITHUB_TOKEN`, `GH_TOKEN`, `GH_ENTERPRISE_TOKEN`, `GITHUB_ENTERPRISE_TOKEN` | Leaves it in place, so `gh` and scripts that call the GitHub API keep working |
| `HTTP_PROXY`, `HTTPS_PROXY` | Leaves it in place, including a username and password in the URL |
| `GIT_CONFIG_COUNT`, `GIT_CONFIG_KEY_<n>`, `GIT_CONFIG_VALUE_<n>` | Leaves it in place, whatever it holds |
| A secret whose variable name and value don't look like a credential | Leaves it in place |

On Linux, the scrub also runs Bash subprocesses in an isolated PID namespace, so `ps`, `pgrep`, and `kill` can't see or signal host processes. Before v2.1.251, the scrub removed `ANTHROPIC_API_KEY` and `AWS_SECRET_ACCESS_KEY` and left the table's other example variables unchanged.

## Features that need feature-flag fetching

Claude Code skips fetching feature flags from Anthropic in a session where you set `DISABLE_GROWTHBOOK`, `DISABLE_TELEMETRY`, `DO_NOT_TRACK`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`; on a third-party provider (unless a host sets `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`); and in a Claude apps gateway session. With fetching off you can't, among others, run `/auto-mode-setup`, use Remote Control (with `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `DISABLE_GROWTHBOOK`), run `claude import` / `/import`, run `/skill-doctor`, use the advisor tool, or read or reply to artifact comments.

In your first session after you install Claude Code or upgrade to a version that adds a feature, a flag-gated feature can be missing and the session can start in a different permission mode; Claude Code saves the fetched flags for your next session. Clean environments on every run (CI containers) and a gateway token with no API key (`ANTHROPIC_AUTH_TOKEN` with `ANTHROPIC_BASE_URL` pointing at a non-Anthropic host) leave every session without freshly fetched flags.

## Notes

- `CLAUDE_CODE_ENABLE_APPEND_SUBAGENT_PROMPT` is no longer in the official variable table (removed / undocumented as of 2026-10); `--append-subagent-system-prompt` and `--append-subagent-system-prompt-file` remain documented in cli-reference.md.
- `DISABLE_BUG_COMMAND` (formerly accepted as an older name of `DISABLE_FEEDBACK_COMMAND`) is no longer mentioned in the official docs.
- `CLAUDE_CODE_AUTO_BACKGROUND_WORKER_CHECKIN_SECONDS` was removed in v2.1.283 (use `CLAUDE_CODE_WORKER_CHECKIN_SCHEDULE`); `CLAUDE_SUBAGENT_BG_SHELL_MAX_MS` was removed in v2.1.260.
- `CLAUDE_CODE_DISABLE_MCP_TASKS=1` turns off MCP tasks in the terminal (changelog 2.1.319: "Changed MCP tasks to work in the terminal without feature-flag fetching"; not in the official variable table).
- Not found in the official variable table or the changelog on 2026-12-23 (kept from earlier retrievals, unverified): `CLAUDE_AFK_COUNTDOWN_MS`, `CLAUDE_AFK_TIMEOUT_MS`, `CLAUDE_CODE_DISABLE_ADMIN_ENV_UNION`, `CLAUDE_CODE_TEAM_TEARDOWN_PARK_TIMEOUT_MS`, `CLAUDE_CODE_USE_NATIVE_FILE_SEARCH`, `CLAUDE_DISABLE_ADOPT`, `FALLBACK_FOR_ALL_PRIMARY_MODELS`.
- `DISABLE_GROWTHBOOK` is the older name of `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` (v2.1.319+); it still works and is the only one v2.1.124 through v2.1.318 read.
- Source: https://code.claude.com/docs/en/env-vars.md (retrieved 2026-12-23; the variable names, and the rows whose defaults or version conditions differed, were re-checked, not every description, so `last verified` is unchanged)
- Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (retrieved 2026-12-23)
- Added 2026-12-10 from https://code.claude.com/docs/en/env-vars.md: 23 variables introduced in v2.1.299-v2.1.341 (Claude Models on Google Cloud `ANTHROPIC_GOOGLE_CLOUD_*` / `CLAUDE_CODE_USE_ANTHROPIC_GOOGLE_CLOUD`, `CLAUDE_CODE_CUSTOM_HEADERS_HELPER_TTL_MS`, `CLAUDE_CODE_SUBAGENT_EFFORT`, and others). Changelog 2.1.339 adds `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` (turns off the "This session belongs to another account" dialog); it is not listed on the env-vars page. The per-model `VERTEX_REGION_CLAUDE_*` variables and `ANTHROPIC_DEFAULT_*_MODEL_NAME` / `_DESCRIPTION` / `_SUPPORTED_CAPABILITIES` remain summarized in the aggregated rows above.
- Changelog-only variables (not listed on the official env-vars or monitoring pages as of 2026-12-23): `CLAUDE_CODE_HORIZONTAL_SCROLL=0` wraps wide tables and code blocks in fullscreen instead of the mouse horizontal scrolling (2.1.354); `OTEL_LOG_TOOL_NAMES` logs MCP, skill, and plugin names, without tool inputs, in the OpenTelemetry tool, `skill_activated`, and `plugin_loaded` events (2.1.352); `OTEL_LOG_SYSTEM_PROMPTS` puts custom and appended system prompts on OpenTelemetry trace spans, off by default (2.1.346). Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (retrieved 2026-12-23)

## Related

- [settings.md](./settings.md): the settings-file equivalents and precedence rules
- [settings-reference.md](./settings-reference.md): per-key settings reference, including the `env` key
- [model-config.md](./model-config.md): the `ANTHROPIC_DEFAULT_*_MODEL` family in context
- [errors.md](./errors.md): retry-tuning variables in action
