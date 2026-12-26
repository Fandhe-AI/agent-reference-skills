<!-- source: https://code.claude.com/docs/en/cli-reference.md / last verified: 2026-12-10 -->

# CLI reference

Complete reference for the Claude Code command-line interface: commands and flags. `claude --help` doesn't list every flag, so absence from `--help` doesn't mean unavailable.

## Signature / Usage

```bash
claude "explain this project"
claude -p "explain this function"
cat logs.txt | claude -p "explain"
claude --continue
claude --resume auth-refactor
```

## CLI commands

| Command | Description |
| --- | --- |
| `claude` | Start interactive session |
| `claude "query"` | Start interactive session with initial prompt |
| `claude -p "query"` | Query via SDK, then exit |
| `cat file \| claude -p "query"` | Process piped content |
| `claude -c` / `claude -c -p "query"` | Continue most recent conversation in current directory |
| `claude -r "<session>" "query"` | Resume session by ID or name |
| `claude update` | Update to latest version |
| `claude gateway` | Start the self-hosted Claude apps gateway server (`--config gateway.yaml` required) |
| `claude install [version]` | Install/reinstall the native binary (`stable`, `latest`, or a version like `2.1.118`) |
| `claude auth login` | Sign in (`--email`, `--sso`, `--console`) |
| `claude auth logout` | Log out |
| `claude auth status` | Auth status as JSON (`--text` for readable); exit 0 logged in / 1 not |
| `claude agents` | Open agent view for background sessions (`--cwd`, `--json`, `--json --all`, `--permission-mode`, `--model`, `--effort`, `--agent`, `--settings`, `--add-dir`, `--plugin-dir`, `--mcp-config`) |
| `claude attach <id\|name>` | Attach to a background session in this terminal. Passing part of a running session's name in place of the ID requires v2.1.290 or later |
| `claude auto-mode defaults` | Print built-in auto mode classifier rules as JSON (`--label <prefix>`, matched case-insensitively; v2.1.208+). `claude auto-mode config` shows your effective config with settings applied |
| `claude auto-mode reset` | Restore default auto mode config, removing `autoMode` from user settings (`-y`/`--yes`; v2.1.212+); managed settings or `--settings` rules still apply |
| `claude daemon logs` | Follow the background-session supervisor's log file, `~/.claude/daemon.log`, until `Ctrl+C` |
| `claude daemon run` | Run the background-session supervisor in the foreground of this terminal, printing its log |
| `claude daemon status` | Print background-session supervisor state/version/socket dir/worker count; exits 1 if the supervisor isn't running |
| `claude daemon stop --any` | Stop the supervisor and its sessions (`--keep-workers` to leave sessions running). `--any` confirms stopping an on-demand supervisor, which is the default |
| `claude doctor` | Read-only install/settings diagnostics without starting a session |
| `claude import [source]` | Start an interactive session that runs `/import` to bring configuration from other coding agents into Claude Code; accepts `--dry-run` and `--yes`. Not available on Bedrock, Agent Platform, Foundry, or Claude Platform on AWS, or when feature-flag fetching is off. Requires v2.1.213 or later (e.g. `claude import codex --dry-run`) |
| `claude logs <id\|name>` | Print recent output from a background session. Passing part of a session's name requires v2.1.290 or later |
| `claude mcp` | Configure MCP servers |
| `claude mcp login <name>` | Run an MCP server's OAuth flow (`--no-browser` for SSH; v2.1.186+) |
| `claude mcp logout <name>` | Clear stored OAuth credentials for an MCP server (v2.1.186+) |
| `claude mcp add --web <name> <url>` | Add a remote MCP server to your claude.ai account as a connector. Sends you to claude.ai to finish adding it. Requires Claude Code v2.1.330 or later, and v2.1.332 or later on Team and Enterprise plans |
| `claude plugin` (alias `claude plugins`) | Manage plugins |
| `claude purge [path]` | Delete all local state for a project: transcripts, task lists, debug logs, file-edit history, prompt history lines, and the project's entry in `~/.claude.json`. Omit `[path]` to pick from a list (`--dry-run`, `-y`/`--yes`, `-i`/`--interactive`, `--all`) |
| `claude remote-control` | Start a Remote Control server (server mode, no local interactive session) |
| `claude respawn <id>` | Restart a background session, running or stopped. `--all` restarts running sessions, for example to pick up an updated binary |
| `claude rm <id>` | Remove a background session from the list (transcript stays on disk). A refusal over the session's worktree prints the exact flag to pass: `--discard-unpushed <commit>@<worktree-id>` (v2.1.260+) or `--force-remove-worktree <worktree-id>` (v2.1.268+) |
| `claude self-hosted-agent-proxy` | Run a self-hosted Agent Proxy, which adds saved credentials to requests from sessions in your self-hosted environment (`run`, `download`, `status`, `doctor`). Linux only, in public beta. v2.1.352+ |
| `claude self-hosted-runner` | Start a runner process that registers this machine or container with a self-hosted environment and hosts cloud sessions on your infrastructure. `setup` (guided walkthrough), `doctor` (diagnose a deployed runner), `orchestrator` (spawn on-demand runners). Requires v2.1.224 or later |
| `claude setup-token` | Generate a long-lived OAuth token for CI/scripts |
| `claude stop <id>` (alias `claude kill`) | Stop a background session |
| `claude ultrareview [target]` | Run ultrareview non-interactively; prints findings to stdout, exits 0 on success or 1 on failure (`--json`, `--timeout <minutes>`, 45-minute default; `--post` posts the findings to a `github.com` PR as one comment, `--no-post` is the default; `--post` / `--no-post` require v2.1.227+) |

If you mistype a subcommand, Claude Code suggests the closest match and exits without starting a session (for example `claude udpate` prints `Did you mean claude update?`). `claude --dangerously-skip-permissions daemon <subcommand>` runs the `daemon` subcommand; only a leading `--dangerously-skip-permissions` or `--allow-dangerously-skip-permissions` routes to `daemon` this way.

## CLI flags

| Flag | Description |
| --- | --- |
| `--add-dir` | Add additional working directories (file access only, not config discovery); persist via `permissions.additionalDirectories`. Validates that each path exists as a directory |
| `--advisor <model>` | Deprecated (the advisor turns off starting in January 2027). Enable the server-side advisor for this session with `fable`, `opus`, `sonnet`, or a full model ID; takes precedence over `advisorModel`. `fable` requires Fable access |
| `--agent` | Specify an agent for the session (overrides `agent` setting) |
| `--agents` | Define custom subagents via JSON (same fields as frontmatter, plus `prompt`) |
| `--allow-account-switch` | If `claude -p` with `--resume` or `--continue` stops with a `This session was started with` message, add this flag to continue on your current sign-in. v2.1.341+ |
| `--allow-dangerously-skip-permissions` | Add `bypassPermissions` to the Shift+Tab cycle without starting in it |
| `--allowedTools`, `--allowed-tools` | Tools that execute without prompting |
| `--append-subagent-system-prompt` | Append text to every subagent's system prompt (print mode only; v2.1.205+) |
| `--append-subagent-system-prompt-file` | Load text from a file and append it to subagent system prompts; can't be combined with `--append-subagent-system-prompt`. Print mode only; v2.1.261+ |
| `--append-system-prompt` | Append text to the default system prompt |
| `--append-system-prompt-file` | Append system prompt text from a file |
| `--autocompact <auto\|tokens>` | Set the auto-compact window for this session (v2.1.221+) |
| `--ax-screen-reader` | Screen-reader friendly flat-text output; forces classic renderer (v2.1.181+) |
| `--bare` | Minimal mode: skip hooks/skills/plugins/MCP/auto memory/CLAUDE.md discovery; sets `CLAUDE_CODE_SIMPLE` |
| `--betas` | Beta headers for API requests (API key users only) |
| `--bg`, `--background` | Start as a background agent, print session ID and return immediately; combine with `--exec` or `--agent`; cannot combine with `-p` |
| `--channels` | (Research preview) MCP servers whose channel notifications to listen for |
| `--chrome` / `--no-chrome` | Enable/disable Chrome browser integration |
| `--cloud` | Create a new web session on claude.ai |
| `--continue`, `-c` | Load the most recent conversation in the current directory, including a background session that has finished (v2.1.257+) |
| `--correlation-id <id>` | With `--environment`, pass an ID to the `spawn-runner` hook as `CLAUDE_RUNNER_CORRELATION_ID`. Requires Claude Code v2.1.328 or later |
| `--dangerously-load-development-channels` | Enable non-allowlisted channels for local development |
| `--dangerously-skip-permissions` | Skip permission prompts; equivalent to `--permission-mode bypassPermissions` |
| `--debug` | Debug mode with optional category filter, e.g. `--debug='mcp,startup'` or `--debug='!1p'` |
| `--debug-file <path>` | Write debug logs to a specific path; implicitly enables debug mode |
| `--desktop` | Open the Claude Desktop app on the current directory and exit without starting a terminal session. With a Claude subscription, add `--continue`, or `--resume` with a session ID, to open that session in Desktop. Takes no prompt and no other flags except `--verbose` and the `--debug` flags. v2.1.285+. Same requirements as `/desktop`: macOS, Windows (ARM64 v2.1.334+), or Linux outside WSL (v2.1.335+, graphical desktop; not in Docker, over SSH, or in a background session); Claude subscription, or Console account or API key (v2.1.347+, or v2.1.339+ with feature-flag fetching on; not through an LLM gateway); not on third-party providers or a Claude apps gateway |
| `--disable-slash-commands` | Disable all skills and commands for this session |
| `--disallowedTools`, `--disallowed-tools` | Deny rules; bare tool name removes the tool, `"*"` removes all, `"mcp__*"` removes MCP tools |
| `--effort` | Effort level for the session: `low`/`medium`/`high`/`xhigh`/`max`/`ultracode` |
| `--environment <environment-id>` | Create a new cloud session that runs on the self-hosted environment with the given ID (IDs start with `ccpool_`). Requires v2.1.224+ |
| `--exclude-dynamic-system-prompt-sections` | Move per-machine system-prompt sections into the first user message (improves cache reuse) |
| `--exec` | Run a shell command as a PTY-backed background job instead of a Claude session (use with `--bg`) |
| `--fallback-model` | Comma-separated fallback model chain, tried in order |
| `--fork-session` | On resume, create a new session ID instead of reusing the original |
| `--forward-subagent-text` | Emit subagent text/thinking as `assistant`/`user` messages with `parent_tool_use_id` (needs `--print --output-format stream-json`; v2.1.211+) |
| `--from-pr` | Open the session picker filtered to sessions linked to a PR/MR |
| `--ide` | Auto-connect to IDE on startup if exactly one is available |
| `--init` | Run Setup hooks with the `init` matcher before the session (print mode only) |
| `--init-only` | Run Setup and `SessionStart` hooks, then exit without starting a conversation |
| `--include-hook-events` | Include hook lifecycle events in the output stream (`--output-format stream-json`) |
| `--include-partial-messages` | Include partial streaming events (`--print --output-format stream-json`) |
| `--input-format` | `text` or `stream-json` (print mode) |
| `--json-schema` | Get JSON output matching a JSON Schema after the workflow completes (print mode only) |
| `--maintenance` | Run Setup hooks with the `maintenance` matcher before the session (print mode only) |
| `--max-budget-usd` | Max USD spend on API calls before stopping (print mode only; subagent spend counts) |
| `--max-turns` | Limit agentic turns (print mode only); errors when reached |
| `--mcp-config` | Load MCP servers from JSON files or strings (space-separated). With `-p`, the first turn waits for still-pending servers up to the `MCP_TIMEOUT` startup timeout (30 seconds by default; v2.1.221+); a server with a cached tool list skips the wait |
| `--metadata <key=value>` | With `--environment`, label the new session for the orchestrator's `--hook-label`. Repeatable. Don't put secrets in labels. Requires Claude Code v2.1.328 or later |
| `--model` | Model alias (`sonnet`/`opus`/`haiku`/`fable`) or full name for this session |
| `--name`, `-n` | Set a display name for the session (shown in `/resume`, terminal title) |
| `--no-session-persistence` | Disable session persistence (print mode only) |
| `--output-format` | `text`, `json`, or `stream-json` (print mode) |
| `--permission-mode` | `default`/`acceptEdits`/`plan`/`auto`/`dontAsk`/`bypassPermissions`/`manual` (alias for `default`, v2.1.200+); overrides `defaultMode` |
| `--permission-prompt-tool` | MCP tool to handle permission prompts in non-interactive mode |
| `--permission-prompts` | Set who answers permission prompts in print mode: `host` (default; sends them to the Agent SDK host or the `--permission-prompt-tool` tool) or `none` (denies them when nobody can answer). v2.1.259+ |
| `--plugin-dir` | Load a plugin from a directory or `.zip` for this session only (repeatable) |
| `--plugin-url` | Fetch a plugin `.zip` from a URL for this session only (repeatable) |
| `--print`, `-p` | Print response without interactive mode |
| `--prompt-suggestions` | Emit a `prompt_suggestion` message after each turn (needs `--print --output-format stream-json --verbose`) |
| `--ref <branch>` | With `--environment`, base the new session's checkout on a named ref instead of local `HEAD` |
| `--remote` | Deprecated alias for `--cloud` |
| `--remote-control`, `--rc` | Start an interactive session with Remote Control enabled |
| `--remote-control-session-name-prefix <prefix>` | Prefix for auto-generated Remote Control session names (default: hostname) |
| `--replay-user-messages` | Re-emit most user messages from stdin back on stdout for acknowledgment (requires `--input-format stream-json` and `--output-format stream-json`) |
| `--restricted` | Start in restricted mode, for an evaluation harness driving `claude` on a shared machine: removes built-in tools that run commands or code and WebFetch (unless named in `--tools`), confines file tools to the working directories, loads only managed settings and `--settings`, refuses `bypassPermissions` and cloud-session creation. v2.1.248+ |
| `--resume`, `-r` | Resume a session by ID/name (or absolute path of a `.jsonl` transcript), or show a picker. Resuming a still-running background session opens it in this terminal through `claude attach` (before v2.1.285 Claude Code refused and printed the command) |
| `--safe-mode` | Disable all customizations to troubleshoot a broken configuration; sets `CLAUDE_CODE_SAFE_MODE` |
| `--session-id` | Use a specific session ID (must be a valid UUID) |
| `--setting-sources` | Comma-separated setting sources to load: `user`, `project`, `local` |
| `--settings` | Path to a settings JSON file or inline JSON string (max 2 MiB); overrides matching keys for this session |
| `--strict-mcp-config` | Skip the MCP servers configured in places such as `.mcp.json`, `~/.claude.json`, or a plugin, and load the ones you pass with `--mcp-config`. Claude Code can still load the built-in `claude-artifacts` server that Claude uses to publish artifacts, unless artifacts are turned off for the session |
| `--system-prompt` | Replace the entire system prompt |
| `--system-prompt-file` | Load system prompt from a file, replacing the default |
| `--system-prompt-snapshot` | Pass `off` to rebuild the system prompt on every request instead of reusing the prompt recorded on the conversation's first request. v2.1.257+ (behavior changed in v2.1.265 and v2.1.268, see below) |
| `--teleport` | Resume a web session in the local terminal |
| `--teammate-mode` | Agent-team teammate display: `in-process` (default), `auto`, `tmux`, `iterm2` |
| `--tmux` | Create a tmux session for the worktree (requires `--worktree`; `--tmux=classic` for traditional tmux) |
| `--tools` | Restrict which built-in tools Claude can use (`""` disables all, `"default"` all, or a comma list) |
| `--verbose` | Full turn-by-turn output; overrides `viewMode` setting |
| `--version`, `-v` | Output the version number |
| `--worktree`, `-w` | Start in an isolated git worktree at `<repo>/.claude/worktrees/<name>`; accepts `#<number>`, a GitHub PR URL, or a GitLab merge request URL (GitLab requires v2.1.233+) |

## System prompt flags

Claude Code provides five flags for customizing the system prompt. Four set its text (`--system-prompt` replaces; `--system-prompt-file` replaces with file contents; `--append-system-prompt` appends; `--append-system-prompt-file` appends file contents), and with `--system-prompt-snapshot` you control whether a conversation keeps the text it started with. All five work in both interactive and non-interactive modes. Flags can be combined; with v2.1.283 or later you can also pass a flag together with its own file form (both are used; the file's contents come first). Add a line containing only `__SYSTEM_PROMPT_DYNAMIC_BOUNDARY__` between per-run-constant instructions and changing context so Claude Code splits the prompt there and caches the static part (v2.1.275+).

By default Claude Code builds the system prompt once, on a conversation's first request, records it in the session, and reuses it until compaction (including on `--resume` / `--continue`). `--system-prompt-snapshot off` rebuilds it on every request. In bare mode (`--bare` or `CLAUDE_CODE_SIMPLE=1`) recording stays off unless you pass `--system-prompt-snapshot on`. Before v2.1.268, sessions that don't fetch feature flags (including Bedrock, Agent Platform, Foundry) rebuilt the prompt on every request and the flag had no effect; before v2.1.265, passing any system prompt flag also turned recording off unless you passed `--system-prompt-snapshot on`.

## Notes

- `claude project purge [path]` was renamed to `claude purge [path]` in v2.1.288 (the claude-directory page states "Before v2.1.288, the command was `claude project purge`").
- `--enable-auto-mode` was removed in v2.1.111; use `--permission-mode auto` instead.
- Session-scoped flags (`--model`, `--effort`, `--fallback-model`) apply only to the session launched with them and don't persist as a saved default; use `/model`, `/effort`, or the corresponding settings key to persist.
- Changelog 2.1.325 (2026-11-13): read-only git commands ask first in a repository that isn't the project's or one you trusted; name that repository with `--add-dir`, not the `additionalDirectories` setting, to run them without prompts.
- `--permission-mode auto` (or `auto` from a settings file or the built-in default) starts the session in Manual when auto mode isn't available to the session. Source: https://code.claude.com/docs/en/permission-modes.md (retrieved 2026-11-14).
- Source: https://code.claude.com/docs/en/cli-reference.md and https://code.claude.com/docs/en/changelog.md (retrieved 2026-12-10; 2.1.326-2.1.341 changelog entries below, changelog-only items are not on the cli-reference page)
- Changelog 2.1.341 (2026-12-09): `claude -p` stops before continuing another account's or API key's session (rolling out); `--allow-account-switch` or `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` lets it continue (the variable is from changelog 2.1.339; it is not in the env-vars page). MCP sign-in picks its local port differently; if your provider accepts only one port, set it with `--callback-port` (changelog only).
- Changelog-only items (not on the cli-reference page):
  - 2.1.353: `claude -p --output-format json` adds `earlier_results`, the answers of earlier turns when background work starts another turn.
  - 2.1.347: `/remote-control <message>` turns Remote Control on and sends the message to Claude (name the session with `/rename`); `/remote-control off` turns it off.
  - 2.1.346: `claude mcp get` hides secret header and environment values (`[REDACTED]`); `claude -p` with text or JSON output exits with status 1, not 0, when a skill or custom command can't build its prompt.
  - 2.1.345: `/release-notes` is now `/changelog` (the old name still works); `claude login` / `claude logout` point you to `claude auth login` / `claude auth logout` instead of starting a session.
- Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (retrieved 2026-12-23)
- Source: https://code.claude.com/docs/en/cli-reference.md (retrieved 2026-12-23; commands, flags, and changed rows were re-checked, not every description, so `last verified` is unchanged)
- Source: https://code.claude.com/docs/en/cli-reference.md (retrieved 2026-12-26; only the `--strict-mcp-config` row was re-checked, so `last verified` is unchanged)
- Changelog 2.1.340: accept edits mode asks before every `mv`; headless, background, and scheduled runs in that mode need an allow rule such as `Bash(mv *)`.

## Related

- [settings.md](./settings.md): the settings-file equivalents of many flags (`model`, `effortLevel`, `fallbackModel`, `defaultMode`)
- [env-vars.md](./env-vars.md): env vars behind several flags (`CLAUDE_CODE_SAFE_MODE`, `CLAUDE_CODE_SIMPLE`)
- [errors.md](./errors.md): the `--bg and --print conflict` and other command-line errors
