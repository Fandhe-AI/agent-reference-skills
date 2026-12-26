# CLI Commands Reference

Complete reference for all `hermes` CLI commands, subcommands, options, and flags.

## Signature / Usage

```bash
hermes [global-options] <command> [subcommand/options]
```

## Global Options

| Flag | Alias | Description |
|------|-------|-------------|
| `--version` | `-V` | Display version information |
| `--profile <name>` | `-p <name>` | Choose an alternate Hermes agent (v1.0 docs call a profile an "agent"; the flag and `hermes profile` command are unchanged) |
| `--resume <session>` | `-r <session>` | Restore previous session by ID or title |
| `--continue [name]` | `-c [name]` | Resume most recent matching session |
| `--worktree` | `-w` | Initialize isolated git worktree for parallel workflows (v0.23: the classic CLI is a gateway client and refuses it; use `hermes --tui -w`) |
| `--yolo` | | Suppress dangerous-command approval requests |
| `--pass-session-id` | | Embed session ID in system prompt |
| `--tui` | | Launch terminal UI mode |
| `--ignore-user-config` | | Skip personal config loading; only commands that leave settings alone run (chat, `acp`, `config get`/`show`/`check`, `status`, `doctor` without `--fix`/`--ack`, `gateway run`/`status`, `logs`, `sessions list`/`browse`/`export`, ...), the rest (`dashboard` included) and any settings change attempted inside them stop with an error |
| `--ignore-rules` | | Skip auto-injection of `AGENTS.md`, `SOUL.md`, `.cursorrules`, memory, and preloaded skills |
| `--native`, `--tui-native` | | With `--tui`: keep the conversation in your terminal's native scrollback instead of the alternate screen. Mouse tracking is turned off in this mode. `display.tui_native: true` makes it the default. |
| `--cpu-profile <path>` | | Profile this process with cProfile and write `<path>` (pstats) plus `<path>.txt` (top functions) on exit. A relative path is placed under the agent's `logs/profiles/`. Profiling adds overhead for as long as the process runs; with `--tui` it profiles the launcher, not the agent backend. |
| `--cli` | | Force the classic prompt_toolkit REPL (overrides `display.interface: tui` for one invocation) |
| `--in <dir>` | | Change into `<dir>` before starting or resuming; scopes `--resume latest` / `-c` lookups to that workspace |
| `--dev` | | With `--tui`: run TypeScript sources via `tsx` instead of the prebuilt bundle |

`--resume latest` resumes the most recent session (workspace-scoped, same lookup as `-c`). `--tui` is equivalent to `HERMES_TUI=1` and always wins over `display.interface`.

## `hermes -z <prompt>` (scripted one-shot)

Single prompt in, final response text out, nothing else on stdout or stderr (no banner, spinner, tool previews, or `Session:` line). Same agent, tools, and skills; use `hermes chat --oneshot -q` if tool output is wanted too.

```bash
hermes -z "What's the capital of France?"
hermes -z "What's the capital of France?" --provider openrouter --model openai/gpt-5.5
hermes -z "summarize this repo" --usage-file ~/.hermes/cache/scratch/usage.json
```

| Flag | Equivalent env var | Purpose |
|------|--------------------|---------|
| `-m` / `--model <model>` | `HERMES_INFERENCE_MODEL` | Override the model for this run |
| `--provider <provider>` | (none) | Override the provider for this run |
| `--usage-file <path>` | (none) | Write a JSON usage report after the run (written even when the run fails; auxiliary calls reported under `auxiliary`, grand total in `total_including_auxiliary`) |

Exit codes: `0` turn completed; `2` failed or stopped partway (also usage errors); `130` interrupted; `1` completed turn produced no text. These differ from `chat -q` / `-Q`, which exit `1` for failed/partial/budget.

## Top-Level Commands

| Command | Purpose |
|---------|---------|
| `hermes chat` | Interactive or scripted agent conversation |
| `hermes model` | Interactive provider/model selection |
| `hermes moa` | Configure named Mixture of Agents presets |
| `hermes gateway` | Run or manage messaging gateway service |
| `hermes egress` | Outbound credential-injection firewall for remote terminal sandboxes (iron-proxy; disabled by default) |
| `hermes setup` | Configuration wizard |
| `hermes whatsapp` | WhatsApp bridge configuration |
| `hermes login` / `logout` | Deprecated: removed, use `hermes auth` |
| `hermes peer` | Register peer Hermes gateways and DM their agents' Bot Chats (cross-machine agent-to-agent messaging) |
| `hermes cloud` | List your Hermes Cloud agents and copy this computer's agents into one, beside the agents already there; `--replace` replaces the whole cloud agent (`list` / `transfer` / `undo`; v1.0.8) |
| `hermes codex-runtime` | Noninteractive `/model --runtime` migration of `~/.codex/config.toml` |
| `hermes usage` | Show account rate-limit windows without a session |
| `hermes project` | Named multi-folder workspaces (projects) |
| `hermes connectors` | List, connect, rename and disconnect hosted connector accounts, and turn apps on or off per agent, and run read-only app calls from scripts |
| `hermes pets` | Browse, install, select petdex animated pets |
| `hermes import-agent` | Import an OpenClaw, Claude Code, Codex CLI or Cursor setup (from the `agent-importers` plugin) |
| `hermes clipboard image` | Write this machine's clipboard image to a file (`--json` for scripts) |
| `hermes serve` | Headless Hermes backend server (deprecated as a way to host chats: the gateway is the supported backend) |
| `hermes webapp` | Open the Desktop workspace in a browser, served by the gateway |
| `hermes pm` | Manage pinned tools, Python environments, diagnostics |
| `hermes desktop` (alias `gui`) | Build and launch the native Electron desktop app |
| `hermes auth` | Credential pool administration |
| `hermes status` | Display system/platform status |
| `hermes cron` | Scheduler inspection/management |
| `hermes verify` | Detect a project's build/test/start recipe and smoke-test it. See the `hermes verify` section below. |
| `hermes worktree` | Audit and reclaim accumulated git worktrees and merged branches (`list`, `prune`, `restore`). |
| `hermes webhook` | Dynamic webhook subscription handling |
| `hermes doctor` | Configuration diagnostics |
| `hermes config` | Configuration file operations |
| `hermes pairing` | Messaging pairing code approval |
| `hermes skills` | Skill browsing/installation/management |
| `hermes honcho` | Cross-session memory integration |
| `hermes memory` | External memory provider setup |
| `hermes acp` | ACP stdio server startup |
| `hermes mcp` | MCP server configuration (running Hermes as an MCP server is the `mcp-serve` plugin) |
| `hermes plugins` | Plugin management |
| `hermes tools` | Per-platform tool configuration |
| `hermes sessions` | Session browsing/export/management |
| `hermes insights` | Token/cost/activity analytics |
| `hermes claw` | OpenClaw migration (`migrate`, `cleanup`), from the `agent-importers` plugin |
| `hermes profile` | Multi-instance profile management |
| `hermes completion` | Shell completion script generation |
| `hermes --version` (`-V`) | Version details display |
| `hermes update` | Dependency refresh |
| `hermes uninstall` | System removal |
| `hermes lsp` | Language Server Protocol integration |
| `hermes dashboard` | Web-based configuration UI (deprecated: the gateway's Webapp and Hermes Desktop replace it) |
| `hermes proxy` | Local OpenAI-compatible HTTP proxy |
| `hermes send` | One-shot messaging without agent loop |
| `hermes bundles` | Skill bundle (grouped slash commands) management |
| `hermes curator` | Auxiliary-model skill review and maintenance |
| `hermes backup` | Hermes home snapshot creation |
| `hermes import` | Restore from backup archive |
| `hermes checkpoints` | Filesystem checkpoint (rollback) management |
| `hermes kanban` | Multi-profile collaboration board |
| `hermes dump` | Copy-pasteable setup summary |
| `hermes debug` | Upload logs to paste service for support |
| `hermes logs` | View/tail agent and gateway logs |
| `hermes prompt-size` | System prompt byte-budget breakdown |
| `hermes security` | Supply-chain vulnerability audit |
| `hermes fallback` | Provider fallback chain management |
| `hermes hooks` | Shell-script hook inspection and management |
| `hermes portal` | Nous Portal auth/subscription status |
| `hermes secrets` | External secret manager integration |
| `hermes migrate` | Import another agent's setup (`migrate grok-bot`, `migrate claude-code`, ... or bare to detect), or rewrite config for retired models and deprecated settings (`migrate xai`) |
| `hermes slack` | Slack app manifest generation |
| `hermes computer-use` | Computer Use backend management |

---

## `hermes chat`

```bash
hermes chat [options]
```

| Flag | Alias | Description |
|------|-------|-------------|
| `--query "..."` | `-q` | Seed the session with a prompt, submitted literally as the first turn. On a real TTY the session stays open; with `--oneshot`, `-Q` or non-TTY stdio it answers and exits |
| `--query-file PATH` | | Read the query from a file (`-` = stdin); nothing is shell-interpreted, so use it for programmatic or untrusted text. Mutually exclusive with `-q` |
| `--oneshot` | | With `-q` / `--query-file`: answer and exit. Implied on non-TTY stdio and by `-Q` |
| `--model <model>` | `-m` | Override default model |
| `--toolsets <csv>` | `-t` | Enable comma-separated toolsets |
| `--provider <provider>` | | Force specific provider (see values below) |
| `--skills <name>` | `-s` | Preload skills (repeatable or comma-separated) |
| `--verbose` | `-v` | Extended output (v0.23: refused by the gateway-client classic CLI) |
| `--quiet` | `-Q` | Suppress UI elements |
| `--resume <session>` | | Session restoration by ID or title |
| `--continue [name]` | | Resume most recent matching session; `-c <title> --create-if-missing` creates the titled session when none exists |
| `--worktree` | | Isolated git worktree creation (v0.23: refused by the gateway-client classic CLI; use `hermes --tui -w`) |
| `--safe-mode` | | Troubleshooting mode: disable user config, rules/memory injection, user and third-party plugins, shell hooks, and MCP servers; bundled provider plugins still run (a broken bundled provider cannot be isolated); runs in an isolated worker and needs an explicit `--model` |
| `--base-url <url>` / `--api-key <key>` | | Explicit OpenAI-compatible endpoint and launch-only key for `--provider custom` (key held in the gateway's memory only, never written to disk) |
| `--checkpoints` | | Enable filesystem checkpoints |
| `--yolo` | | Skip approval dialogs |
| `--pass-session-id` | | Include session ID in prompt |
| `--source <tag>` | | Session source tag (default: `cli`; one-shot runs default to `oneshot`, which pickers hide) |
| `--format stream-json` | | Structured JSONL output for programs: one JSON object per stdout line (`system`, `text`, `tool_use`, `tool_result`, `result`). Requires `-q` / `--query` (or `--query-file`) and rejects an explicit `--tui`. `tool_use` and `tool_result` carry `tool_call_id` when the runtime supplies one; pair them by that id, because parallel calls of one tool finish in any order |
| `--max-turns <N>` | | Tool iteration limit (default: unlimited, or `agent.max_turns` in config; was 500 in v0.23.1) |

**`--provider` values:** `auto` `openrouter` `nous` `openai-codex` `anthropic` `huggingface` `zai` `kimi-coding` `minimax` `minimax-cn` `deepseek` `ai-gateway` `opencode-zen` `opencode-go` `kilocode` `alibaba` (and others — run `hermes model` for the full current list)

---

## `hermes model`

Interactive provider and model selection interface. Enables provider switching, OAuth login, model browsing, and custom endpoint configuration.

**In-session `/model` slash command:**

| Usage | Description |
|-------|-------------|
| `/model` | Display current model options |
| `/model claude-sonnet-4` | Switch model (auto-detects provider) |
| `/model zai:glm-5` | Specify provider and model |
| `/model custom:qwen-2.5` | Use custom endpoint model |
| `/model custom` | Auto-detect from custom endpoint |
| `/model custom:local:qwen-2.5` | Use named custom provider |
| `/model openrouter:anthropic/claude-sonnet-4` | Cloud-hosted model |

---

## `hermes gateway`

```bash
hermes gateway <subcommand>
```

| Subcommand | Description |
|------------|-------------|
| `run` | Run the gateway in the foreground. Recommended for WSL, Docker, and Termux. `--listen HOST:PORT` binds the gateway's HTTP/WebSocket listener for this run only (for example `--listen 127.0.0.1:9119`), overriding `webapp.host`/`webapp.port` without changing `config.yaml`. |
| `ensure` | Discover or request a local session runtime without installing a service or replacing an existing owner; emits JSON (see below) |
| `attach` | Give a local client the gateway's WebSocket URL and one single-use session ticket for this profile; emits JSON (see below) |
| `start` | Launch installed service |
| `stop` | Halt service |
| `restart` | Reload service |
| `status` | Service status report |
| `list` | List all agents and whether each one's gateway is running |
| `install` | Register as user service (systemd/launchd) |
| `uninstall` | Deregister service |
| `setup` | Interactive messaging platform configuration |
| `tickets` | Mint single-use HTTP and WebSocket tickets for a client that reaches the gateway over SSH; emits JSON |
| `migrate` | Run `hermes gateway migrate --backends` to preview moving `hermes serve` or `hermes dashboard` to the gateway, then `hermes gateway migrate --backends --apply` to make the move. The Webapp takes over the backend's existing address (usually `:9119`, even if the Webapp already runs on `:9120`) and preserves Nous OAuth sign-in automatically. New installs default to `:9120`. With `--backends`, use `--status` to check the last or current run and `--restore` to undo a finished move. `--dry-run` prevents changes; `-y`/`--yes` skips confirmation. For older installs with one gateway per agent, see [Multi-Profile Gateways](../user-guide/multi-profile-gateways.md) (`hermes gateway migrate --multiplex`). |
| `migrate-legacy` | Remove legacy `hermes.service` units left by installs from before the rename; `hermes-gateway-<profile>.service` units and unrelated services are not touched. `--dry-run`, `-y` / `--yes` |
| `enroll` | Experimental: enroll this gateway with a relay connector and save its relay credentials. See [Relay](../messaging/relay.md) |

| Option | Description |
|--------|-------------|
| `--all` | On `start` / `restart` / `stop`: act on every agent's gateway, not only the active one |
| `-y`, `--yes` | On `stop` / `restart`: when the gateway is running chat turns, cron jobs or background delegations, the command lists them and asks `y/N` before interrupting them; `--yes` skips the question, and without a terminal it refuses unless `--yes` is passed (`--interrupt` is an alias) |
| `--detach` | On `restart`: when no gateway service is installed, start the replacement in the background (as `hermes gateway ensure` does) instead of in the current terminal |

### Local runtime discovery and startup

`hermes gateway tickets (--probe | --serve) [--json]` is for a client that reaches the gateway over SSH and calls its HTTP API through a forwarded port. `--probe` prints one JSON line (`protocol`, the ticket `purposes` it mints, `windows_service_session`) and touches no gateway. `--serve` prints a hello line with the running gateway's endpoint, then answers each stdin line `{"id": ..., "purpose": "native-http"}` with one stdout line holding a single-use ticket, until stdin closes; a line may add `"profile": "<name>"` for another agent the same gateway serves, and `{"id": ..., "purpose": "interactive"}` gets the WebSocket's ticket. It never starts a gateway and tickets go to stdout only. Line protocol: official page `developer-guide/gateway-ssh-clients` (not included in this skill).

`hermes gateway ensure [--json] [--timeout 60]` discovers or starts the active profile's session runtime and prints one JSON object (`state`, `reason_code`, and an `endpoint` only once authenticated discovery reports compatible readiness; never tickets or credentials). It waits for an existing or starting owner instead of replacing it and never installs a service. Exit `0` means ready; any other code is a refusal or a deadline, never permission to start a replacement.

`hermes gateway attach [--json] [--start] [--recover] [--timeout 60]` is the attach step for a local client that dials the gateway itself. It prints `ensure`'s JSON plus, once the gateway is attachable, `url` (`ws://127.0.0.1:<port>/api/ws`), `protocol` (`hermes-gateway-v1`), `protocols` and `ticket`. The ticket is single-use, bound to the active profile, and expires 30 seconds after it is minted. A plain call only discovers the gateway; `--start` starts it when none serves the profile; `--recover` discovers first and starts (or replaces an older Hermes's gateway) only when it is not ready.

---

## `hermes setup`

```bash
hermes setup [model|tts|terminal|gateway|tools|agent] [--non-interactive] [--reset] [--quick] [--reconfigure] [--portal]
```

| Section | Description |
|---------|-------------|
| `model` | Provider/model configuration |
| `tts` | Text-to-speech setup |
| `terminal` | Terminal backend and sandbox setup |
| `gateway` | Messaging platform setup |
| `tools` | Platform-specific tool enablement |
| `agent` | Agent behavior configuration |

| Flag | Description |
|------|-------------|
| `--non-interactive` | Use defaults without prompts |
| `--reset` | Reset the configuration to defaults before setup (your current settings are lost; run `hermes backup` first to keep them) |
| `--quick` | On returning-user runs, only prompt for items that are missing or unset |
| `--reconfigure` | Compatibility alias; bare `hermes setup` on an existing install does this by default |
| `--portal` | One-shot Nous Portal setup: OAuth login, Nous as the inference provider, Tool Gateway opt-in; skips the rest of the wizard |

---

## `hermes whatsapp`

```bash
hermes whatsapp
```

Initiates WhatsApp pairing/setup flow including mode selection and QR-code pairing.

---

## `hermes login` / `hermes logout` (Deprecated)

`hermes login` has been removed. Use `hermes auth` to manage OAuth credentials, `hermes model` to select a provider, or `hermes setup` for full interactive setup.

```bash
hermes auth logout anthropic    # replacement for logout
```

## Notes on removed commands

- `hermes sync` (Skill Sync) was removed in v0.22.0.
- `hermes honcho`: since v0.22.0 Honcho is a catalog plugin; install it with `hermes plugins install honcho`, and `hermes honcho` is registered only while it is the active memory provider (see the `hermes honcho` section below).

---

## `hermes auth`

```bash
hermes auth [subcommand]
```

Manages credential rotation pools and key lifecycle.

| Subcommand | Description |
|------------|-------------|
| (none) | Interactive wizard |
| `list` | Display all credential pools |
| `list <provider>` | Show specific provider credentials |
| `add <provider> --api-key <key>` | Insert API key |
| `add <provider> --type oauth` | Add OAuth credential |
| `add openai-codex --browser` | Codex browser auth-code + PKCE on localhost:1455 instead of device code |
| `remove <provider> <index>` | Delete credential by position |
| `priority <provider> <target> <index>` | Move a credential to the front of fill_first order |
| `reset <provider> [index]` | Clear cooldown timers (all or one credential) |
| `refresh <provider> <label>` | Refresh one OAuth credential and clear its cooldown |
| `status <provider>` | Show auth status for a provider |
| `logout <provider>` | Log out and clear stored auth state |

Spotify login moved to the `spotify` catalog plugin's `hermes spotify login`.

---

## `hermes status`

```bash
hermes status [--all] [--deep]
```

| Flag | Description |
|------|-------------|
| `--all` | Comprehensive shareable redacted report |
| `--deep` | Extended diagnostic checks |

---

## `hermes cron`

```bash
hermes cron <list|create|edit|pause|resume|run|cancel|remove|status|runs|incidents|notepad|doctor|tick>
```

| Subcommand | Description |
|------------|-------------|
| `list` | Show scheduled jobs. |
| `create` / `add` | Create a scheduled job from a prompt, optionally attaching one or more skills via repeated `--skill`. Supports a per-job reasoning pin via `--reasoning-effort <none\|minimal\|low\|medium\|high\|xhigh\|max\|ultra>`. |
| `edit` | Update a job's schedule, prompt, name, delivery, repeat count, or attached skills. Supports `--clear-skills`, `--add-skill`, and `--remove-skill`, plus `--reasoning-effort` (empty string clears the pin). |
| `pause` | Pause a job without deleting it. |
| `resume` | Resume a paused job. A recurring slot that came due while paused stays due (one catch-up run or a logged skip on the next tick); otherwise the next future run is computed. To re-arm a one-shot job that already fired, pass exactly one of `--at <ISO-8601 time>` or `--run-now`. |
| `run` | Run a job now and print the outcome (`Ran now: succeeded` / `failed`), so its side effects (messages, scripts, deliveries) happen immediately. The job's regular schedule is unchanged. Jobs dispatched to a background worker report `Running in background` instead of a verdict. |
| `cancel <job_id>` | Stop a job's in-flight run; its schedule is untouched. `--reason` records a note with the cancelled run. |
| `remove` | Delete a scheduled job. |
| `status` | Check whether the cron scheduler is running. |
| `runs [job_id]` | Show durable execution attempts, optionally for one job. `--limit N` (1–500). |
| `incidents [list\|ack <id>]` | List or acknowledge durable cron failure incidents. `--state` filters by lifecycle state. |
| `notepad <job_id> [list\|get\|set\|delete] [key] [value]` | Read or write a job's durable notepad: key/value notes that persist across runs and are shown to the job's later runs (for example a cursor or last-seen ID). Do not store secrets there. |
| `doctor` | Read-only fleet health check: failed runs, failed deliveries, overdue/missing `next_run_at`, missing scripts or workdirs. Exits non-zero when issues are found. |
| `tick` | Run due jobs once and exit. |

`edit` supports: `--clear-skills`, `--add-skill`, `--remove-skill`

---

## `hermes webhook`

```bash
hermes webhook <subscribe|list|remove|test>
```

Manages event-driven subscriptions (requires webhook platform enabled).

| Subcommand | Alias | Description |
|------------|-------|-------------|
| `subscribe` | `add` | Create webhook route (prints the URL and a masked HMAC secret; the full secret is stored in `webhook_subscriptions.json`) |
| `list` | `ls` | Display subscriptions |
| `remove` | `rm` | Delete subscription |
| `test` | | Verify subscription functionality |
| `pending <name>` | | Show how many events a batched cron route is holding, with their delivery ids |
| `flush <name>` | | Start the queued run of a batched cron route now |

### `hermes webhook subscribe`

```bash
hermes webhook subscribe <name> [options]
```

| Flag | Description |
|------|-------------|
| `--prompt` | Template with `{dot.notation}` payload references |
| `--events` | Comma-separated event types |
| `--description` | Human-readable label |
| `--skills` | Comma-separated skill names |
| `--deliver` | Target: `log` `telegram` `discord` `slack` `github_comment` |
| `--deliver-chat-id` | Channel/chat destination |
| `--secret` | Custom HMAC secret (auto-generated if omitted) |
| `--signature` | Signature scheme the route accepts: `generic` (default for new routes; `X-Webhook-Signature-V2` + `X-Webhook-Timestamp` or Standard Webhooks), `github`, `gitlab` or `linear`; kept on update when omitted |
| `--deliver-only` | Skip the agent and deliver the rendered `--prompt` as the literal message; needs a real `--deliver` target (not `log`) |
| `--mirror-to-session` | Also write each delivered message into the target chat's session. Off by default; only for sources whose content you trust |
| `--script` | Filter/transform script under `~/.hermes/scripts/`: payload as JSON on stdin; empty stdout, `[SILENT]` or a nonzero exit ignores the webhook |
| `--route-profile` | Bind the route to a multiplexed agent (reachable only at `/p/<profile>/webhooks/<name>`); not the global `-p` / `--profile` |
| `--cron-job` | Fire an existing cron job (ID or name) instead of a fresh agent run; mutually exclusive with `--deliver-only` |
| `--batch-window` | With `--cron-job`: queue distinct events and fire the job once for all of them after this many quiet seconds. See [Webhooks](../messaging/webhooks.md). |
| `--batch-max` | With `--cron-job`: start the queued run as soon as this many events are waiting (default 20). |

---

## `hermes doctor`

```bash
hermes doctor [--fix]
```

| Flag | Description |
|------|-------------|
| `--fix` | Attempt automatic repairs |

---

## `hermes config`

```bash
hermes config <subcommand>
```

| Subcommand | Description |
|------------|-------------|
| `show` | Display configuration |
| `edit` | Open config.yaml in editor |
| `set <key> <value>` | Assign configuration value |
| `path` | Print config file location |
| `env-path` | Print .env file location |
| `check` | Identify missing/stale options |
| `migrate` | Add newly introduced options |

---

## `hermes pairing`

```bash
hermes pairing <list|approve|revoke|clear-pending>
```

| Subcommand | Description |
|------------|-------------|
| `list` | Show pending/approved users |
| `approve <platform> <code>` | Authorize pairing code |
| `revoke <platform> <user-id>` | Remove user access |
| `clear-pending` | Erase pending codes |

---

## `hermes skills`

```bash
hermes skills <subcommand>
```

| Subcommand | Description |
|------------|-------------|
| `browse` | Paginated registry browser |
| `search` | Registry search |
| `install` | Skill installation |
| `inspect` | Preview skill (no installation) |
| `list` | List installed skills |
| `check` | Detect hub skill updates |
| `update` | Reinstall updated hub skills |
| `audit` | Re-scan hub skills |
| `uninstall` | Remove hub skill |
| `publish` | Publish to registry |
| `reset` | Un-stick a bundled skill flagged `user_modified`; with `--restore`, replace the user copy with the bundled version |
| `opt-out` | Stop bundled skills being seeded into the active profile (writes `.no-bundled-skills`); with `--remove`, also delete unmodified bundled skills (`--yes` skips confirm) |
| `opt-in` | Undo `opt-out`; with `--sync`, re-seed immediately |
| `snapshot` | Export/import configurations |
| `tap` | Custom source management |
| `config` | Interactive per-platform enablement |
| `list-modified` | List bundled skills you have edited (which `hermes update` keeps). |
| `diff <name>` | Print a unified diff between your copy of a bundled skill and the current stock version, so you can see what changed before running `reset`. |
| `repair-official <name\|all>` | Backfill provenance metadata for official optional skills from the repository source. With `--restore`, replace matching local copies with the official versions instead (existing copies are backed up first; `-y` skips the prompt). |
| `trust` / `untrust` | Trust a project so its repo-local skills (`./.hermes/skills`, `./.agents/skills`) load, or revoke that trust. |

| Flag | Description |
|------|-------------|
| `--source official` | Official registries |
| `--source skills-sh` / `--source clawhub` | Refused since v1.1.1: Hermes no longer sources skills from the `skills.sh` directory or ClawHub; use GitHub `owner/repo/skill` identifiers |
| `--source well-known` | Endpoint-based registries |
| `--force` | Override non-dangerous policy blocks (never a `dangerous` scan verdict). Also replaces a skill at the destination that the Hub does not manage, with all its files; without `--force` that install fails even with `--yes`, so move the directory first |

---

## `hermes honcho`

```bash
hermes honcho [--target-profile NAME] <subcommand>
```

Manages Honcho cross-session memory integration.

Note: since v0.22.0 Honcho is a plugin-catalog memory provider, not bundled. Run `hermes plugins install honcho`; the `hermes honcho` command is registered only while Honcho is the active memory provider (inactive providers do not expose subcommands). The v0.22.2 CLI reference no longer has a dedicated section for it; the subcommand table below is retained from earlier docs.

| Subcommand | Description |
|------------|-------------|
| `setup` | Redirect to unified setup |
| `status [--all]` | Configuration/connection status |
| `peers` | Cross-profile peer identities |
| `sessions` | Honcho session mappings |
| `map [name]` | Directory-to-session association |
| `peer` | Update peer names/reasoning (`--user`, `--ai`, `--reasoning`) |
| `mode [mode]` | Recall mode selection: `hybrid` `context` `tools` |
| `tokens` | Budget management (`--context N`, `--dialectic N`) |
| `identity [file] [--show]` | AI peer identity seeding |
| `enable` | Activate for profile |
| `disable` | Deactivate for profile |
| `sync` | Apply config to existing profiles |
| `migrate` | openclaw-honcho migration guide |

---

## `hermes memory`

```bash
hermes memory <subcommand>
```

External memory provider management.

**Supported providers:** `honcho` `openviking` `mem0` `hindsight` `holographic` `supermemory`, plus the Hermes Labs plugins `retaindb` and `byterover` (not supported, no longer shipped inside Hermes). All are plugin-catalog providers installed with `hermes plugins install <name>` (`hermes update` does this automatically for a provider already named in `memory.provider`). Only one external provider is active at a time; built-in MEMORY.md/USER.md is always active.

| Subcommand | Description |
|------------|-------------|
| `setup` | Provider selection/configuration |
| `status` | Current configuration report |
| `off` | Disable external provider (built-in only) |

---

## `hermes acp`

```bash
hermes acp
```

Launches Hermes as an ACP (Agent Client Protocol) stdio server.

```bash
# Alternative entrypoints
hermes-acp
python -m acp_adapter

# Installation (if ACP support is missing)
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['acp'], explicit=True)"
```

---

## `hermes mcp`

```bash
hermes mcp <subcommand>
```

MCP (Model Context Protocol) server management. Running Hermes itself as an MCP server moved to the `mcp-serve` plugin (`hermes plugins install mcp-serve`, then `hermes mcp-serve`); `hermes mcp serve` prints that new spelling.

| Subcommand | Alias | Description |
|------------|-------|-------------|
| (none) | | List configured MCP servers, then the subcommands |
| `reauth <name>` / `reauth --all` | | Re-authenticate one OAuth server, or every OAuth server in turn |
| `install`, `catalog`, `picker` | | Removed with the MCP catalog; they print the `hermes mcp add` command to use instead (`install` exits 1) |
| `login <name>` | | Force re-authentication for an OAuth-based MCP server |
| `add <name>` | | Register MCP server (`--url`, `--command`, `--args`, `--auth oauth\|header`) |
| `remove <name>` | `rm` | Deregister server |
| `list` | `ls` | Display servers |
| `test <name>` | | Test server connectivity |
| `configure <name>` | `config` | Toggle tool selection |

---

## `hermes plugins`

```bash
hermes plugins [subcommand]
```

| Subcommand | Alias | Description |
|------------|-------|-------------|
| (none) | | Interactive curses toggle interface |
| `install <identifier> [--force]` | | Add plugin (Git URL, owner/repo) |
| `update <name>` | | Pull latest changes |
| `update [--yes]` | | With no name: list every installed plugin that has an update, ask `Update all N? [Y/n]`, then update each through the single-plugin path; one failure does not stop the rest (exits 1 if any failed). Without a terminal nothing is updated unless `--yes` is passed |
| `remove <name> [--force]` | `rm`, `uninstall` | Delete plugin (refused while the plugin runs an agent elsewhere, unless `--force`) |
| `enable <name>` | | Reactivate disabled plugin |
| `disable <name> [--force]` | | Deactivate without removal (refused while the plugin runs an agent elsewhere, unless `--force`) |
| `list` | `ls` | Display installed plugins and status |
| `config <name>` | `configure`, `settings` | Interactive editor for the settings a plugin declares (`config_schema` keys saved to `plugins.entries.<id>.settings`, `requires_env` variables saved to the agent's `.env`; secrets typed masked) |
| `idle-tasks [name] [--pause TASK \| --resume TASK]` | | List idle tasks plugins registered with `ctx.register_idle_task`, or pause/resume one |

---

## `hermes tools`

```bash
hermes tools [--summary]
```

| Flag | Description |
|------|-------------|
| `--summary` | Print enabled-tools summary |

Without a flag, launches the interactive per-platform configuration UI.

---

## `hermes sessions`

```bash
hermes sessions [<subcommand>]
```

With no subcommand on a terminal, `hermes sessions` opens the same picker as `browse`; off a terminal it prints the `list` output.

| Subcommand | Description |
|------------|-------------|
| `list` | List recent conversations: one row per thread (a compressed thread shows its live continuation's id), ranked by last message. Subagent runs are left out; so are cron/webhook/push/kanban/tool/one-shot runs and empty sessions unless you pass `--all`. |
| `browse` | Interactive session picker with search and resume. Each row shows a lifecycle status tag (`done` / `intr` / `err` / `empty`, derived from the session's final message) and its message count. Press `d` on a highlighted row (while the search filter is empty) to delete that session after a y/N confirmation; while a filter is active, `d` types into the search instead. |
| `export <output> [--session-id ID] [--format jsonl\|md\|qmd\|html\|trace]` | Export sessions (JSONL by default; Markdown/QMD write one file per session into a directory). Accepts the same filters as `prune`; `--redact` strips secrets. |
| `delete <session-id>` | Delete one session. |
| `prune` | Delete sessions matching filters: time bounds `--older-than`/`--newer-than`/`--before`/`--after` (durations like `5h`/`2d`, bare days, or ISO timestamps); attributes `--source`, `--title`, `--model`, `--provider`, `--branch`, `--end-reason`, `--user`, `--chat-id`, `--chat-type`, `--cwd`; numeric bounds `--min/--max-messages`, `--min/--max-tokens`, `--min/--max-cost`, `--min/--max-tool-calls`; plus `--include-archived`, `--dry-run`, `--yes`. Default: older than 90 days. Pinned sessions are skipped unless you pass `--include-pinned`, an explicit override that deletes them too. `--never-active` switches to a different target: gateway routing rows that were opened and never used (no messages, tokens, tool calls, or title) and are older than the age bound (default 30 days), which ordinary prune never selects. |
| `archive` | Bulk-archive (soft-hide, no deletion) sessions matching the same filters as `prune`. Requires at least one filter. `--include-open` also archives sessions that never ended, such as Desktop chats. |
| `pin <id>...` / `unpin <id>...` / `pinned` | Pin sessions (a durable keep flag: pinned sessions are exempt from auto-archive and skipped by `prune` unless you pass `--include-pinned`), remove the pin, or list pinned sessions. |
| `discard <session>` | Acknowledge turns lost in a gateway crash so the session can run again. `--admission ID` limits it to one lost turn; `-y` is required when stdin is not a terminal. |
| `adopt` | Bring this agent's chats from before the gateway took over under its gateway (run on the host). `--dry-run` only counts. |
| `import [path] [--from claude\|codex]` | Import a Claude Code or Codex CLI session into Hermes. |
| `stats` | Show session-store statistics. |
| `rename <session-id> <title>` | Set or change a session title. |
| `optimize` | Reclaim disk space: merge FTS5 index segments + VACUUM. Non-destructive — no session data changes. |
| `optimize-storage` | Migrate the full-text search index to the compact v23 external-content layout; on large databases this reclaims a large fraction of `state.db`. |
| `repair` | Repair a malformed `state.db` schema (e.g. `table messages_fts already exists`) so hidden sessions reappear; a backup is made first. |
| `repair-routing` | Re-attach gateway conversations stranded in session rows that lost their routing identity (a chat "jumping back in time" after a restart). Dry-run by default; `--apply` performs the adoptions (stop the gateway first); `--max-gap-seconds N` tunes the contiguity window. Only unambiguous cases are repaired. See Sessions → Repair Stranded Gateway Sessions. |
| `repair-prompts` | Report stored system prompts provably degraded by the pre-#122822 maintenance-compaction bug. Report-only by default; `--apply` clears verified rows so the next turn rebuilds them, `--json` is machine-readable (and non-interactive when combined with `--apply`), and an explicit `session_id` is a destructive override that can clear even a healthy prompt. Rows without a readable tools[] pin, or with a memory-only pin, are reported as unverifiable and left unchanged by the scan (a resumed memory-only session re-pins its full tool surface, after which a scan can clear it). Restart a running gateway after `--apply` so repaired rows take effect. See Sessions → Repair Degraded Stored Prompts. |
| `refresh-prompts` | Make continuing sessions rebuild their stored system prompt from the current `SOUL.md`, skills and context files on their next turn, keeping conversation history and session ids. Run it after updating an agent's prompt sources. `--session ID` (id or unique prefix) limits the request to one session, `--json` prints the recorded epoch and the session count, `-p/--profile` targets another agent. Works with the gateway running (no restart needed) and survives restarts. Each refreshed session pays one prompt-cache miss. See Sessions → Refresh Prompts After an Agent Update. |
| `repair-profiles` | Settle session, routing, Telegram-topic and voice-mode state that landed under the wrong agent (rows in another agent's store, labels disagreeing with the session key, parent links crossing agents, index rows for deleted agents). Dry-run by default; `--apply` performs the repairs after snapshotting every store (stop the gateway first); `--legacy-main rekey\|move` decides what `agent:main` rows inside a named agent's store are; `--json` for automation. See Sessions → Repair State Crossed Between Agents. |
| `recover --source <db> --output <new-db>` | Offline, non-destructive recovery of a damaged `state.db` into a separate clean database; the active database is never replaced. `--inspect-only` reports table readability without creating an output. `--allow-partial` salvages what it can across damaged row ranges and records every skipped range in the JSON report (it cannot be combined with `--inspect-only`). See Session storage recovery. |
| `set-journal-mode <wal\|delete>` | Convert `state.db` (or another store with `--db`) between WAL and DELETE journal modes offline; every Hermes process must be stopped. |
| `clean-markers` | Permanently clear stale tool-call marker content left in sessions from older versions. A timestamped `state.db` backup is taken first (`--no-backup` skips it); `--dry-run` reports the affected row count. |
| `retitle-skills` | Regenerate titles for sessions opened with a `/skill`, using what the user actually typed; lists changes unless `--apply` is passed. |

---

## `hermes insights`

```bash
hermes insights [--days N] [--source platform]
```

| Flag | Description |
|------|-------------|
| `--days <n>` | Analysis window in days (default: 30) |
| `--source <platform>` | Filter by source: `cli` `telegram` `discord` etc. |

---

## `hermes claw`

```bash
hermes plugins install agent-importers   # once; the command comes from this official plugin
hermes claw migrate [options]            # same as: hermes import-agent openclaw [options]
hermes claw cleanup [--source <path>] [--dry-run] [--yes]
```

OpenClaw-to-Hermes migration utility (from the `agent-importers` plugin). Reads from `~/.openclaw`, writes to `~/.hermes`. `hermes claw cleanup` renames leftover OpenClaw directories to `*.pre-migration` once you have migrated.

| Flag | Description |
|------|-------------|
| `--dry-run` | Preview without writing |
| `--preset <name>` | Migration scope: `full` `user-data` |
| `--overwrite` | Overwrite existing Hermes files on conflicts (default: refuse to apply when the plan has conflicts) |
| `--migrate-secrets` | Include API keys (required even with `--preset full`) |
| `--no-backup` | Skip the zip of `~/.hermes/` that is otherwise written to `~/.hermes/backups/pre-migration-*.zip` before apply |
| `--source <path>` | Custom OpenClaw directory |
| `--workspace-target <path>` | `AGENTS.md` destination |
| `--skill-conflict <mode>` | Collision handling: `skip` `overwrite` `rename` |
| `--yes` | Skip confirmation |

Covers 30+ configuration categories including persona, memory, skills, providers, messaging, agent behavior, MCP servers, TTS, and API key sources.

---

## `hermes profile`

```bash
hermes profile <subcommand>
```

Multi-instance profile administration.

| Subcommand | Description |
|------------|-------------|
| `list` | Display all profiles |
| `use <name>` | Set sticky default |
| `create <name>` | New profile (`--clone`, `--clone-all`, `--clone-from <source>`, `--no-alias`, `--isolated-auth`, `--no-credentials`); by default it gets the active agent's API keys (bot tokens left out) and model and shares the default agent's logins |
| `delete <name> [-y]` | Profile removal |
| `show <name>` | Profile details |
| `alias <name>` | Wrapper script management (`--remove`, `--name NAME`) |
| `rename <old> <new>` | Profile renaming |
| `export <name> [-o FILE]` | Archive export |
| `import <archive>` | Archive import (`--name NAME`) |

---

## `hermes completion`

```bash
hermes completion [bash|zsh|fish]
```

Outputs shell completion script to stdout.

---

## `hermes lsp`

```bash
hermes lsp <subcommand>
```

Language Server Protocol integration for semantic diagnostics in file operations.

| Subcommand | Description |
|------------|-------------|
| `status` | Show LSP status |
| `list` | List available language servers |
| `install <server>` | Install a specific language server |
| `install-all` | Install all supported language servers |
| `restart` | Restart running servers |
| `which` | Show server binary locations |

---

## `hermes dashboard`

```bash
hermes dashboard [options]
hermes dashboard register
```

Launches a web-based configuration UI (default port: 9119).

| Flag | Description |
|------|-------------|
| `--port <n>` | Listen port |
| `--host <host>` | Bind host |
| `--no-open` | Do not auto-open browser |
| `--insecure` | Deprecated / no-op (since the June 2026 hardening a public bind always requires an auth provider; bind `127.0.0.1` and tunnel to keep it local) |
| `--skip-build` | Skip the web UI build and serve existing `dist` |
| `--isolated` | From a named profile, run a dedicated per-profile server instead of routing to the machine dashboard (lists only that agent; not a security boundary) |
| `--stop` | Stop the running dashboard / serve backend of this Hermes home |
| `--status` | List running `hermes dashboard` / `hermes serve` processes (always exit code 0) |

**Deprecated** (v1.0): the gateway's Webapp (`hermes webapp`) and Hermes Desktop replace it; `hermes gateway migrate --backends` shows what a move would do (v1.0.8). `hermes dashboard register` and `hermes dashboard password` are deprecated compatibility shims for `hermes webapp register` / `hermes webapp password`.

## `hermes serve`

```bash
hermes serve [options]
```

Headless Hermes backend server (JSON-RPC/WebSocket gateway for the desktop app and remote clients); same server as `hermes dashboard` without the browser UI, with the same `--host` / `--port` / `--insecure` / `--skip-build` / `--stop` / `--status` options. If the port (default 9119) is taken it prints `BACKEND_PORT_IN_USE port=<port>` and exits with code 75; `--port 0` binds a free port. **Deprecated** as a way to host chats: chats a client opens over `/api/ws` run in the gateway for the same agent (`dashboard.sessions: legacy` restores the in-process behavior).

---

## `hermes proxy`

```bash
hermes proxy <subcommand> [options]
```

Local OpenAI-compatible HTTP server forwarding to OAuth providers. External apps point at the proxy with the token in `~/.hermes/proxy_token` (`hermes proxy start` also shows it on a terminal); the proxy attaches your real OAuth credentials on the way out.

| Subcommand | Description |
|------------|-------------|
| `start` | Start proxy (`--provider`, `--host`, `--port`) |
| `status` | Show proxy status |
| `providers` | List available providers |

---

## `hermes send`

```bash
hermes send -t <target> [options] [message]
```

One-shot message delivery without invoking the agent loop.

| Flag | Alias | Description |
|------|-------|-------------|
| `--to <target>` | `-t` | Destination platform/channel |
| `--file <path>` | | Read message from file |
| `--mention <PHONE_OR_JID>` | | WhatsApp only: add a native participant mention. Repeat for several people; bare phone numbers are normalized to JIDs. Put each matching `@<number>` near the start of the message text, e.g. `hermes send --to whatsapp:GROUP@g.us --mention 15551234567 "@15551234567 hello"`. |
| `--subject <text>` | `-s` | Message subject |
| `--list` | `-l` | List available targets |
| `--quiet` | `-q` | Suppress output |
| `--json` | | Machine-readable output |

---

## `hermes bundles`

```bash
hermes bundles <subcommand>
```

Groups multiple skills under a single `/<bundle-name>` slash command.

| Subcommand | Description |
|------------|-------------|
| `list` | Display all bundles |
| `show <name>` | Bundle details |
| `create <name>` | Create a bundle |
| `delete <name>` | Remove a bundle |

Bundles stored at `~/.hermes/skill-bundles/<slug>.yaml`.

---

## `hermes curator`

```bash
hermes curator <subcommand>
```

Auxiliary-model background process that reviews, prunes, and consolidates agent-created skills.

| Subcommand | Description |
|------------|-------------|
| `status` | Curator status |
| `run` | Trigger a review cycle |
| `backup` | Snapshot current skills |
| `rollback` | Restore previous snapshot |
| `pause` | Suspend curator |
| `resume` | Resume curator |
| `pin <skill>` | Protect skill from pruning |
| `archive <skill>` | Move skill to archive |
| `restore <skill>` / `list-archived` | Restore an archived skill, or list the archived ones |
| `prune` | Manually prune skills the curator would normally clean up: it archives unpinned skills idle for `--days N` (default `curator.archive_after_days`) and deletes nothing (`purge` deletes). Also `--dry-run`, `-y` |
| `usage` | Usage telemetry for every skill (built-in, hub, agent, plugin) with its provenance. `--provenance agent\|bundled\|hub\|external\|plugin` filters by origin, `--sort activity\|recent\|name` orders the table, `--json` prints the full report. |
| `purge` | Delete archived skills older than `curator.archive_ttl_days` (explicit only, never automatic; recorded in the ledger). While `curator.archive_ttl_days` is `0` (the default) it is disabled and exits 1 unless you pass `--days N`. Also `--dry-run`, `-y`. |
| `ledger` | List the per-mutation skill audit ledger (curator, agent, and user changes). `--skill`, `--limit`. `rollback` can undo a single entry by its id. |
| `lock <skill>` / `unlock <skill>` | Lock a skill so the agent cannot change it (it stays readable and loadable; your own edits are unaffected), or lift the lock. |
| `list-unmanaged` / `adopt <skill>...` | List curation-eligible skills with no provenance marker, and hand them to the curator (`--all-unmanaged`, `--dry-run`). |

---

## `hermes backup` / `hermes import`

```bash
hermes backup [-o <output>] [-q] [-l <label>] [-k <N>] [--routines-paused]
hermes import <zipfile> [--force]
hermes import <zipfile> --keep-host [--messaging-off] [--routines-paused]
```

Create and restore Hermes home snapshots (config, skills, sessions, data).

`backup` uses SQLite backup API — safe to run while Hermes is active.

| Flag | Description |
|------|-------------|
| `-o / --output <path>` | Output file path |
| `-q / --quick` | Quick snapshot of the critical state files only (`config.yaml`, `state.db`, `.env`, auth, cron jobs); much faster than a full backup |
| `-l / --label <name>` | Label for the snapshot (only used with `--quick`) |
| `-k / --keep <N>` | After a full backup, delete older `hermes-backup-*.zip` files in the output directory beyond the newest N (default `3`; `0` keeps everything). Custom-named zips are never touched |
| `--routines-paused` | Every scheduled job in the archive is paused; this machine's own jobs keep running |

`backup` exits `0` only when every selected file is in the archive, `1` when some files could not be added (the zip is kept and `--keep` deletes nothing), and `2` when another backup is already running.

---

## `hermes checkpoints`

```bash
hermes checkpoints <subcommand>
```

Manages the shadow git store used by `/rollback` to restore filesystem state.

| Subcommand | Description |
|------------|-------------|
| `status` (default; alias `list`) | Total size, project count and per-project breakdown (`--limit N`, default 20) |
| `prune` | Delete orphan projects (working directory gone) and stale projects, GC the store and enforce the size cap now: `--retention-days N` (default 7), `--max-size-mb N` (default 500), `--keep-orphans` to spare projects whose directory is missing, for example on an unmounted volume |
| `clear` | Delete the entire checkpoint base. Irreversible; asks for confirmation unless `-f` / `--force` |
| `clear-legacy` | Delete only the `legacy-<timestamp>/` archives of the v1 to v2 migration; asks unless `-f`; exits `2` when an archive could not be removed |

---

## `hermes kanban`

```bash
hermes kanban [--board <slug>] <subcommand>
```

Multi-profile collaboration board with tasks, dependencies, and dispatcher integration.

| Action | Purpose |
|--------|---------|
| `init` | Create `kanban.db` if missing. Idempotent. |
| `boards list` / `boards ls` | List all boards with task counts. `--json`, `--all` (include archived). |
| `boards create <slug>` | Create a new board. Flags: `--name`, `--description`, `--icon`, `--color`, `--switch` (make active). Slug is kebab-case, auto-downcased. |
| `boards switch <slug>` / `boards use` | Persist `<slug>` as the active board (writes `~/.hermes/kanban/current`). |
| `boards show` / `boards current` | Print the currently-active board's name, DB path, and task counts. |
| `boards rename <slug> "<name>"` | Change a board's display name. Slug is immutable. |
| `boards set-default-workdir` | Set the default workspace path for tasks on a board. |
| `boards export [<slug>]` | Export a board to a portable `.tar.gz` (default `./<slug>.tar.gz`; `-o` sets the path). `--no-attachments` skips attachment files; `--include-logs` adds per-task worker logs. |
| `boards import <archive>` | Import a board archive as a **new** board (it never merges into an existing one). `--as <slug>` renames it; `--switch` makes it active. |
| `boards rm <slug>` | Archive (default) or hard-delete a board. `--delete` skips the archive step. Archived boards move to `boards/_archived/<slug>-<ts>/`. Refused for `default`. |
| `create "<title>"` | Create a new task on the active board. Flags: `--body` or `--body-file <path>` (read the opening post from a file, `-` for stdin; mutually exclusive with `--body`), `--assignee`, `--parent` (repeatable), `--workspace scratch\|worktree\|dir:<path>`, `--project <id-or-slug>` (link to a project; defaults to a worktree + branch under its primary folder, when it has one), `--tenant`, `--priority`, `--triage`, `--idempotency-key`, `--max-runtime`, `--max-retries`, `--skill` (repeatable). |
| `list` / `ls` | List tasks on the active board. Filter with `--mine`, `--assignee`, `--status`, `--tenant`, `--archived`, `--json`. |
| `show <id>` | Show a task with comments and events. `--json` for machine output. |
| `assign <id> <profile>` | Assign or reassign. Use `none` to unassign. Refused while task is running. |
| `link <parent> <child>` | Add a dependency. Cycle-detected. Both tasks must be on the same board. |
| `unlink <parent> <child>` | Remove a dependency. |
| `claim <id>` | Atomically claim a ready task. Prints resolved workspace path. |
| `comment <id> "<text>"` | Append a comment. The next worker that claims the task reads it as part of its `kanban_show()` response. |
| `complete <id>` | Mark task done. Flags: `--result`, `--summary`, `--metadata`. |
| `block <id> "<reason>"` | Mark task blocked for human input. Also appends the reason as a comment. |
| `request-review <id>` | Move a task to `review` with a reviewer handoff — NOT a block. Flags: `--summary`, `--metadata`, `--reviewer` (reassigns before review dispatch). |
| `request-changes <id> <reason>` | Reviewer verdict for an active review run: close the review attempt and route the task back to its original implementer. |
| `reopen-review <id>...` | Send review task(s) back for changes (`review` → ready/todo). Flag: `--reason` (appended as a comment). |
| `schedule <id> "<reason>"` | Park time-delay/follow-up work in `scheduled` so it is not shown as a human blocker. |
| `unblock <id>` | Restore a blocked task to its source phase (`review` or `ready`), or `todo` while dependencies remain open. |
| `archive <id>` | Hide from default list. `gc` will remove scratch workspaces. |
| `tail <id>` | Follow a task's event stream. |
| `dispatch` | One dispatcher pass on the active board. Flags: `--dry-run`, `--max N`, `--failure-limit N`, `--json`. |
| `context <id>` | Print the full context a worker would see (title + body + parent results + comments). |
| `specify <id>` / `specify --all` | Flesh out a triage-column task into a concrete spec (title + body with goal, approach, acceptance criteria) via the auxiliary LLM, then promote it to `todo`. Flags: `--tenant` (scope `--all` to one tenant), `--author`, `--json`. Configure the model under `auxiliary.triage_specifier` in `config.yaml`. |
| `decompose <id>` / `decompose --all` | Fan a triage-column task out into a graph of child tasks routed to specialist agents by description. Falls back to specify-style single-task promotion when the LLM decides the task doesn't benefit from fan-out. Same flags as `specify`. Configure the decomposer model under `auxiliary.kanban_decomposer` in `config.yaml`; `kanban.orchestrator_profile` only controls who owns the root/orchestration task after fan-out. Also runs automatically every dispatcher tick when `kanban.auto_decompose: true` (the default). See Auto vs Manual orchestration. |
| `gc` | Garbage-collect archived-task workspaces, old events, and old worker logs. |
| `repair` | Check `kanban.db` integrity. Only index damage is repaired: Hermes backs up the database and rebuilds the indexes. Other corruption is reported and left alone (exit code 1). `--json` for scripts. |
| `edit <id>` | Edit task fields, or recovery fields on an already-completed task. |
| `set-model <id>` | Set or clear a task's model/provider override (takes effect on the next dispatch). |
| `reclaim <id>` / `reassign <id> <profile>` | Release an active worker claim; reassign to another agent, optionally reclaiming first. |
| `promote <id>...` | Manually move todo/blocked tasks to ready (recovery path). |
| `attach <id> <file>` / `attachments <id>` / `attach-rm <attachment-id>` | Attach a local file to a task, list its attachments, or delete one. |
| `swarm` | Create a swarm graph: parallel workers, then a verifier, then a synthesizer. |
| `watch` / `stats` / `diagnostics` / `assignees` | Live-stream task events; per-status and per-assignee counts; active diagnostics on the board; known agents with task counts. |
| `runs <id>` / `log <id>` | A task's attempt history (one row per run), or its worker log. |
| `heartbeat <id>` | Emit a worker liveness event for a running task. |
| `notify-subscribe <id>` / `notify-list [id]` / `notify-unsubscribe <id>` | Manage which chat is told when a task finishes. `--notifier-profile` names the agent whose gateway delivers the message (default: the active agent); it is independent of the task's assignee. `--delivery-mode notify\|notify+wake\|wake` chooses a passive message, a message plus waking that agent, or only the wake. |

---

## `hermes dump`

```bash
hermes dump [--show-keys]
```

Produces a copy-pasteable setup summary (version, OS, model, API key status, features, services). `--show-keys` includes partial key values.

---

## `hermes debug`

```bash
hermes debug share [options]
```

Uploads a debug summary to a public paste service (paste.rs, then dpaste.com), or with `--nous` sends the full redacted logs to private Nous storage. The public paste is an allowlisted summary (versions, install kind, connected platforms, which config keys are set, error counts), never log lines or message text. The **Debug share** button on the Desktop and dashboard System pages sends the full bundle (always redacted) for the profile you are viewing.

| Flag | Description |
|------|-------------|
| `--lines <n>` | Log lines per file: scanned for the summary's error counts, and included (redacted) with `--nous` / `--local` (default 200) |
| `--expire <days>` | dpaste.com fallback retention in days (minimum 1; default 1); paste.rs pastes are deleted after 6 hours |
| `--local` | Print the full bundle locally instead of uploading |
| `--nous` | Send the full redacted debug bundle to private Nous diagnostics storage (viewer link auto-deletes after 14 days) |
| `--no-redact` | Disable redaction of logs sent with `--nous` or printed with `--local` |
| `--yes` | Skip the confirmation prompt (required when stdin is not a TTY) |

---

## `hermes logs`

```bash
hermes logs [<log-name>] [options]
```

Views or tails agent, gateway, and error logs.

**Log names:** `agent`, `errors`, `gateway`, `gui`, `desktop`

| Flag | Description |
|------|-------------|
| `-n / --lines <n>` | Number of lines to show |
| `-f / --follow` | Tail (follow) mode |
| `--level <level>` | Filter by log level |
| `--session <id>` | Filter by session |
| `--since <time>` | Show logs since timestamp |
| `--component <name>` | Filter by component |

---

## `hermes prompt-size`

```bash
hermes prompt-size [options]
```

Reports fixed prompt budget breakdown: system prompt, skills, memory, and tool schemas. Runs offline.

| Flag | Description |
|------|-------------|
| `--platform <name>` | Target platform for schema calculation |
| `--json` | Machine-readable output |

---

## `hermes security`

```bash
hermes security audit [options]
```

OSV.dev supply-chain vulnerability scan for venv, plugins, and MCP servers.

| Flag | Description |
|------|-------------|
| `--json` | Machine-readable output |
| `--fail-on <severity>` | Exit non-zero at or above severity: `low`, `moderate`, `high` or `critical` (default) |
| `--skip-venv` | Skip venv scanning |
| `--skip-plugins` | Skip plugin scanning |
| `--skip-mcp` | Skip MCP server scanning |

---

## `hermes fallback`

```bash
hermes fallback <subcommand>
```

Manages ordered provider fallback chain for rate-limit / overload recovery.

| Subcommand | Description |
|------------|-------------|
| `list` (alias `ls`) | Display current fallback chain |
| `add` | Pick a provider and model (same picker as `hermes model`) and append it to the chain |
| `remove` (alias `rm`) | Pick an entry to delete from the chain |
| `clear` | Reset fallback chain |
| `check [--live] [--json]` | Check each entry resolves with usable credentials (`--live`: one minimal request per statically ready fixed-route entry); exits 1 when any entry is not ready |

---

## `hermes hooks`

```bash
hermes hooks <subcommand>
```

Inspects, tests, and manages shell-script hooks defined in configuration.

| Subcommand | Description |
|------------|-------------|
| `list` | Display all registered hooks |
| `test <event>` | Fire every hook that matches the event against a synthetic payload. The hook commands really run |
| `revoke <command>` (aliases `remove`, `rm`) | Remove a command's allowlist entries (takes effect on the next restart) |
| `doctor` | Validate hook configuration |

---

## `hermes portal`

```bash
hermes portal <subcommand>
```

Nous Portal authentication and Tool Gateway status.

| Subcommand | Description |
|------------|-------------|
| `status` | Auth and subscription status |
| `open` | Open Portal in browser |
| `tools` | Tool Gateway routing info |

---

## `hermes secrets`

```bash
hermes secrets bitwarden <subcommand>
hermes secrets bw <subcommand>          # short alias
```

External secret manager integration (Bitwarden currently supported). Pulls API keys at startup rather than storing in `.env`.

| Subcommand | Description |
|------------|-------------|
| `setup` | Configure secret manager |
| `status` | Show current configuration |
| `token` | Rotate the access token (validated before storing; `--access-token`, `--no-verify`) |
| `sync` | Fetch secrets now and report changes; `--apply` exports them into the current shell environment (default is dry-run) |
| `install` | Install or repair the PM-pinned `bws` binary |
| `disable` | Disable integration |

---

## `hermes migrate`

```bash
hermes migrate                 # find another agent's setup here and offer to import it
hermes migrate <agent>         # openclaw, claude-code, codex, cursor, grok-bot or openbot
hermes migrate xai [--apply] [--no-backup]
```

Bare `hermes migrate` looks for OpenClaw, Claude Code, Codex CLI, Cursor, Grok Bot and OpenBot on this computer and offers to import what it finds. `hermes migrate <agent>` imports from that agent even when nothing is detected: it installs the `agent-importers` plugin from the catalog when missing, then runs `hermes import-agent <agent>` (preview, then confirmation). It takes `--source`, `--dry-run`, `--overwrite` and `-y`; `grok-bot` and `openbot` also take `--activate-routines` and `--bot <name>`; `openclaw` takes `--migrate-secrets`.

The `xai` and `relay` types rewrite config for retired models or deprecated settings (`xai` scans for xAI models retired on May 15, 2026).

| Flag | Description |
|------|-------------|
| `--apply` | Write changes (default: dry-run) |
| `--no-backup` | Skip config backup |

---

## `hermes slack`

```bash
hermes slack manifest [options]
```

Generates a Slack app manifest registering gateway commands as slash commands.

| Flag | Description |
|------|-------------|
| `--write` | Write manifest to file |
| `--slashes-only` | Only include slash commands |
| `--name <name>` | App display name |
| `--description <text>` | App description |

---

## `hermes computer-use`

```bash
hermes computer-use <subcommand>
```

Manages the Computer Use backend (cua-driver on macOS, Windows and Linux).

| Subcommand | Description |
|------------|-------------|
| `install` | Install cua-driver; `install --upgrade` re-runs the installer even if it is already on PATH |
| `status` | Show installation status |
| `doctor [--include CHECK] [--skip CHECK] [--json]` | Run cua-driver's health report |
| `permissions status [--json]` / `permissions grant` | Report / request macOS Accessibility and Screen Recording grants |

---

## `hermes peer`

```bash
hermes peer add <name> --url http://host:port --key <API_SERVER_KEY>
hermes peer list
hermes peer dm <peer>[/<agent>] "message"
hermes peer run <peer>[/<agent>] --idempotency-key <key> "message"
hermes peer status <peer>[/<agent>] <run_id>
hermes peer stop <peer>[/<agent>] <run_id>
hermes peer remove <name>
```

Bot-to-bot DMs across machines: register another Hermes gateway (running the `api_server` platform) as a peer, then message its agents. `<peer>` targets the main agent; `<peer>/<agent>` a named profile on a multiplexed peer. `add` stores the URL in `config.yaml` (`bot_peers`) and the key as `HERMES_PEER_<NAME>_KEY` in `~/.hermes/.env`. `dm`, `run`, `status`, `stop` support `--json`. Exit codes: 0 success, 1 delivery/peer failure, 2 usage error.

## `hermes codex-runtime`

```bash
hermes codex-runtime migrate [--dry-run] [--json]
```

Regenerates the Hermes-managed block in `~/.codex/config.toml` (projects `mcp_servers`, installed codex plugins, and the `default_permissions` default). User text outside the block is kept verbatim; exit code is 1 when the report contains errors.

## `hermes usage`

```bash
hermes usage [--provider NAME] [--json]
```

Account rate-limit windows (the `/usage` block) without a session. Supported providers: `openai-codex`, `anthropic`, `openrouter`. Exit code 1 when no credential, no usage endpoint, or fetch fails.

## `hermes egress`

```bash
hermes egress install [--force]
hermes egress setup [--tunnel-port N] [--from-bitwarden | --no-bitwarden] [--rotate-tokens]
hermes egress start | stop | restart | reload
hermes egress status [--show-tokens]
hermes egress disable | config
```

Wraps the iron-proxy daemon, a TLS-intercepting proxy that swaps opaque proxy tokens for real upstream credentials so sandboxes never hold real keys. Disabled by default.

## `hermes project`

```bash
hermes project <create|list|show|add-folder|remove-folder|rename|set-primary|use|archive|restore|bind-board>
```

Human-named workspaces spanning multiple folders/repos; anchors desktop session grouping, and a kanban task linked to a project (`hermes kanban create --project <slug>`) defaults to a deterministic worktree + branch under the project's primary folder (when it has one). `bind-board` records a kanban board on the project and, when the board exists and the project has a primary folder, points the board's default workdir at it; it does not link the board's tasks to the project. State is per-profile.

A chat belongs to the project whose folder contains its working directory. A linked git worktree counts as part of the clone it was made from, wherever it lives, so removing the worktree changes nothing in the project. A folder registered directly around the worktree takes precedence; otherwise the deepest matching folder in the main checkout wins, even if a parent was registered through a longer symlink. With `git init --separate-git-dir`, register the checkout itself (or a folder inside it), not the Git metadata directory. Project identity is local to this machine: another clone of the same remote is a separate folder and joins a project only through `add-folder`. After moving a project's folder, relink it with `hermes project add-folder <project> <new path> --primary`.

## `hermes import`

```bash
hermes import <zipfile> [-f|--force]
```

Restores a backup into the Hermes home (all archive files overwrite existing ones; `--force` only skips the confirmation prompt). Stop the gateway first. `--keep-host` replaces the agent with the backup but keeps what its host set up (a Hermes Cloud agent's Nous Portal sign-in in `auth.json`, host-owned `config.yaml` keys such as `model` / `providers` / `auxiliary`, and `NOUS_*` / `HERMES_*` / `TOOL_GATEWAY_*` / `API_SERVER_KEY` lines in `.env`); it first writes an undo point `backups/pre-transfer-<time>.zip` (restore with `hermes import <zip> --force --keep-host`; last three kept). With `--keep-host`, `--messaging-off` brings every messaging bot over switched off and `--routines-paused` brings every scheduled job over paused. Inside the Docker image `--keep-host` pauses and restarts the gateway itself. Exits 1 when the archive is damaged (CRC checked before anything is written) or any file could not be restored. `.db` members are written into the existing database file. When an older backup replaced a `state.db` that held more messages, the summary says so; to go back to a newer snapshot, start `hermes` in a terminal and run `/backup snapshot list`, then `/backup snapshot restore <id>` (CLI only). A memory provider's files the backup carries from outside the Hermes home (the paths its `backup_paths()` names, such as `~/.honcho`) are restored only under paths that a memory provider installed on this machine declares (a declared path outside your home directory, or the home directory itself, never counts); any other such file is left alone, listed under the import's warnings, and the import ends incomplete. On a new machine the first import installs the memory provider plugins the backup holds without running them; when it also left such files out, it names the plugin folders it added, leaves the gateway service stopped, and ends incomplete (exit status 1) with the command to run the same import again (`hermes -p <profile> import --force -- <zipfile>`), which loads the plugins, restores the files they declare and starts the gateway; files they do not declare stay listed under its warnings. The second run overwrites the whole archive again, so if the first run used `--keep-host`, `--messaging-off` or `--routines-paused`, pass the same options again (the official page shows the printed command without them).

## `hermes moa`

```bash
hermes moa list
hermes moa configure [name]
hermes moa delete <name>
```

Named Mixture of Agents presets, selectable under a `Mixture of Agents` provider in every model picker; `/moa <prompt>` runs a prompt through the default preset.

## `hermes connectors`

```bash
hermes connectors <list|accounts|connect|rename|disconnect|enable|disable|call>
```

Hosted connector accounts (apps such as Gmail via the Nous tool gateway; needs a Nous Portal sign-in). `connect <app> [--alias NAME] [--reconnect [--force]]`, `accounts [app] [--all]`, `rename <app> <name-or-label> --to <new>`, `disconnect <app> [--alias NAME] [--yes]`. `enable <app>` / `disable <app>` turn an app on or off for this agent (profile) only; other agents keep it (local setting, no sign-in needed); for another agent use `hermes -p <agent> connectors disable gmail`.

Read an app from a script (v1.1.1): `hermes connectors call <app> <tool> [--args JSON]` runs one read-only call and prints one JSON document. It uses no model, never prompts or opens a browser, and stops after 90 seconds.

```bash
hermes connectors call gmail GMAIL_FETCH_EMAILS --args '{"max_results": 5}'
hermes connectors call mcp:docs search --args '{"query": "billing"}'
```

- A hosted app's tool runs only when Nous Portal classifies it as a read. A configured MCP server is named `mcp:<server>`; its tool runs only when the server sets `readOnlyHint: true`, is not `trust: untrusted` and charges nothing for the tool.
- Exit codes: `0` result, `1` failed or refused, `2` bad usage, `3` a person must sign in. Plugin hooks and approval rules for agent tool calls do not run here.

## `hermes pets`

```bash
hermes pets <list|install|select|show|off|scale|remove|doctor>
```

Petdex animated pets shown in the CLI, TUI, and desktop app; `/pet hatch` generates a new pet.

## `hermes import-agent`

```bash
hermes plugins install agent-importers   # once; the command comes from this official plugin
hermes import-agent [openclaw|claude-code|codex|cursor] [--source <path>] [--dry-run] [--overwrite] [--yes] [--sync]
```

Imports an OpenClaw (`~/.openclaw`), Claude Code (`~/.claude`), Codex CLI (`~/.codex`) or Cursor (`~/.cursor`) setup: instructions and rules to memory entries, `Bash(...)` rules to `command_allowlist` / `approvals.deny`, MCP servers to `mcp_servers`, skills to `~/.hermes/skills/`. Previews first; credentials are never imported, except OpenClaw's allowlisted keys with `--migrate-secrets`. Each Claude Code / Codex / Cursor import registers its source in `~/.hermes/import-sync.json`; `--sync` re-imports changed sources. Without the plugin, `hermes import-agent` and `hermes claw` print the install line.

## `hermes webapp`

```bash
hermes webapp [options]
```

Opens the Hermes Desktop workspace in a normal browser; the gateway serves it on its own listener when `webapp.enabled` is `true` in the config. The command turns the Webapp on (`webapp.enabled: true`) when it is off, builds the bundle when it is out of date, starts the gateway if it is not running, and opens a one-use sign-in link (valid 60 seconds, works once).

| Flag | Description |
|------|-------------|
| `--no-open` | Print the one-use link (or, behind the sign-in gate, the address) instead of opening a browser |
| `--skip-build` | Use the existing `apps/desktop/dist-webapp` as is |
| `--force-build` | Rebuild the bundle even when its build receipt is current |
| `--build-only` | Build the bundle and stop |
| `--host <address>` | Serve the Webapp on this address, saved as `webapp.host` (default `127.0.0.1`; `0.0.0.0`, `::` or one IP of this machine puts it behind the sign-in gate) |
| `--port <port>` | Serve the Webapp on this port, saved as `webapp.port` (default `9120`) |
| `--status` | Show whether the running gateway serves the Webapp, and at which address |
| `--sign-out` | Sign out every browser; native apps that signed in on their own stay signed in |

```bash
hermes webapp register [--lan | --public-url URL | --redirect-uri URI] [--name NAME] [--portal-url URL]
hermes webapp password [--username USERNAME] [--password-stdin]
```

`hermes webapp register` registers the Webapp with Nous Portal for remote sign-in (stored in `<gateway_home>/webapp/sign-in-registration.json`; needs `hermes auth add nous`). `hermes webapp password` sets the Webapp sign-in username and scrypt password hash under `dashboard.basic_auth`; the password is read from a terminal prompt or `--password-stdin`, never from an argument.

```bash
hermes webapp
```

## `hermes clipboard`

```bash
hermes clipboard image --out PATH [--json]
```

Writes the clipboard image to `PATH` using the same extractor as CLI/TUI image paste. It reads only this machine's clipboard and needs no running gateway. Exit codes: `0` written, `1` `no_image`, `3` `no_tool` (no clipboard tool installed), `4` `write_failed`, `2` usage error.

## `hermes pm`

```bash
hermes pm doctor | status | repair | install [name] | lock | gc
```

Manages pinned tools, Python dependency environments, and diagnostics; does not update the Hermes application itself (see reference/package-management). v0.23 additions: `pm doctor --repair` removes corrupt uv-cache entries, `pm install --without NAME` / `--extra EXTRA` opt out of or back into optional packages and extras, and `pm environment NAME --extra EXTRA` prepares an isolated side environment and prints its Python path.

---

## `hermes cloud`

```bash
hermes cloud [list|transfer|undo]
```

Copies this computer's agents (profiles) into a Hermes Cloud machine from the command line, beside the agents already there, the way Settings ▸ [Backup & Transfer](../user-guide/backup-and-transfer.md) does in Desktop. It uses this install's Nous Portal sign-in. That sign-in must carry the Cloud permission: run `hermes auth add nous` and keep **Open, create and start your Hermes Cloud machines** ticked (a sign-in from before that permission existed needs this once).

| Subcommand | What it does |
|---|---|
| `list` (default) | Your team's Hermes Cloud agents: name, status, id. |
| `transfer` | Packs the chosen agents (files, chats, API keys; never sign-ins), copies them to a cloud machine and adds each as a new agent there. Bots arrive switched off and scheduled jobs paused. With no `--agent`/`--new` it asks which cloud machine. |
| `undo` | Removes the agents a transfer added (`--transfer`), or restores a cloud agent a `--replace` transfer replaced (`--archive`). |

| Option | Description |
|--------|-------------|
| `transfer --agent <name or id>` | The cloud machine to copy into. A stopped or sleeping one is started first. |
| `transfer --new [name]` | Create a new cloud agent (named after this machine by default) and copy into it. Nous Portal checks your team can create one first, and the command waits for it to be running. |
| `transfer --only NAME[=NEWNAME]` | Copy only this agent (repeatable; default: every agent), named `NEWNAME` on the cloud machine. |
| `transfer --replace` | Replace the whole cloud agent with this Hermes instead (`hermes import --keep-host --messaging-off --routines-paused`; it backs itself up first and the command prints the undo point). Cannot be combined with `--only`. |
| `undo --agent <name or id> --transfer <id>` | Remove exactly the agents that transfer added; an agent made again under one of those names since is kept. `transfer` prints this line when it finishes, and also when the cloud machine stopped answering after the copy was sent (`The transfer stopped: ...`): the run's id is chosen before sending, so the undo finds that copy, or does nothing if it never arrived. |
| `undo --agent <name or id> --archive <path>` | Restore a cloud agent from the undo point a `--replace` transfer printed. |
| `--yes`, `-y` | Do not ask for confirmation (`transfer`, `undo`). Required when not in a terminal. |

A name the cloud machine already uses (your `default` agent always collides with the cloud's own) is asked for again in a terminal, with a free suggestion (`<name>-<this computer>`; for `default`, its display name) as the default. With `--yes`, or without a terminal, the command refuses until every colliding agent is named with `--only NAME=NEWNAME`. The cloud machine checks each name again as it adds it; one taken meanwhile is reported and nothing of it is written. When it finishes the command lists the agents added, the bots switched off, the jobs paused, the sign-ins (provider names) to redo on the cloud machine, and the `hermes cloud undo --transfer` line. The local pack is deleted once copied. An older cloud agent is refused with "needs a Hermes update to receive agents side by side".

```bash
hermes cloud transfer --agent my-cloud --only default=laptop --only work --yes
hermes cloud undo --agent my-cloud --transfer <the id the transfer printed>
hermes cloud transfer --replace --new my-agent --yes
```

This section follows https://hermesagent.com/docs/reference/cli-commands at v1.0.8 (retrieved 2026-12-23); the rest of the page is pinned as stated in Notes.

---

## `hermes verify`

```bash
hermes verify [path] [--detect-only] [--save] [--skip-start] [--phase PHASE] [--port PORT] [--timeout SECONDS] [--ready-timeout SECONDS] [--json]
```

Detects how a project is built, tested, and started (or loads the saved recipe in `.hermes/environment.json`), then runs a verification pass: bootstrap, build, test, start the app in the background, poll until it is ready, and tear it down. Those phases run the project's own install, build, test, and start commands, so check the recipe first with `hermes verify --detect-only --json`, which prints the detected recipe and runs nothing.

| Option | Description |
|--------|-------------|
| `path` | Project root (default: current directory). |
| `--detect-only` | Only detect and print the recipe as JSON; run nothing. |
| `--save` | Save the recipe as `.hermes/environment.json` in the project. Edit that file to define or correct a recipe by hand. |
| `--skip-start` | Run the command phases but skip starting the app and the readiness poll. |
| `--phase {bootstrap,build,test,start}` | Run only the given phase; repeatable. |
| `--port PORT` | Override the port used for the readiness poll. |
| `--timeout SECONDS` | Per-phase timeout (default 600). |
| `--ready-timeout SECONDS` | Readiness poll timeout (default 60). |
| `--json` | Emit a machine-readable result. |

---

## Maintenance Commands

| Command | Description |
|---------|-------------|
| `hermes --version` | Version information display |
| `hermes update` | Update to the latest stable release (or selected channel) and reinstall dependencies |
| `hermes uninstall [--full] [--gui] [--data] [--dry-run] [--yes]` | Remove owned source-install files; `--gui` removes source-built desktop, `--full` also data, `--data` user data only |

### `hermes update`

```bash
hermes update [--gateway] [--check] [--plan] [--list-venv-holders] [--check-state-compat] [--no-backup] [--backup] [--yes]
```

| Option | Description |
|--------|-------------|
| `--set-channel main\|stable` | Persist the update channel (`stable` = latest published `vX.Y.Z` release; `main` = every commit). Bundled apps refuse channel changes |
| `--channel CHANNEL` | Select a channel for this invocation only |
| `--branch NAME` | Select a source branch for this invocation |
| `--check` | Check for an update without applying |
| `--plan` | Print the update plan (install kind, running services, restart method) and exit |
| `--list-venv-holders` | Windows diagnostic, read-only: print the processes that would block the update as a JSON list (`pid`, `exe`, `argv`, `kind`) and exit `0` when the venv is free or `3` when holders are present, so a scheduled update can stop exactly those processes. Always prints `[]` on other platforms. |
| `--backup` / `--no-backup` | Force a full pre-update backup / skip all backups (default `updates.pre_update_backup: quick`) |
| `--force` | Linux/macOS: stop every gateway this update owns at once instead of waiting for in-flight work to drain (running turns and background processes are interrupted) |
| `--install-id` | Print installation identity and path |
| `--yes`, `-y` | Assume yes for prompts |

Source checkouts of the official repo default to `stable`; forks and mirrors default to `main`. Desktop bundles, Docker, Nix, and Termux packages keep their external update owner. Exit codes: 0 success, 1 pull/install errors, 2 unexpected working-tree changes. When this agent still runs an old `hermes dashboard` / `hermes serve` backend, the update prints a notice with the command that previews the move to the gateway (`hermes -p <profile> gateway migrate --backends`); the notice itself never stops, restarts, migrates or prompts.

## Notes

- v1.1.1: gateway `restart --listener-only` replaces only the Linux Webapp connection acceptor (`webapp.isolate_listener: true`) and fails rather than restarting the service when unavailable.
- v1.1.1: `hermes update --check-state-compat` is a read-only diagnostic of every profile's `state.db` (JSON report; exit `0` compatible, `4` blocked or unverified). `hermes sessions recover --allow-partial` falls back to page-level salvage when table schemas are unreadable, which needs a `sqlite3` 3.55.0+ shell built with `sqlite_dbpage` on `PATH`.
- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13; `hermes cloud`, the dashboard migration, the `cron`, `sessions` and `kanban` tables, `hermes verify` and the new rows of the other tables updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- `hermes sessions import --from`: the CLI reference at v1.0.8 lists `claude-code|codex`, but the Sessions guide and `hermes_cli/subcommands/sessions.py` accept only `claude` and `codex`; this page follows the source.
- v1.0.3: the Desktop and dashboard System pages have a **Debug share** button that sends the private `--nous` bundle (always redacted); the v1.0.2 page described a dashboard "Share debug report" button that uploaded the public summary, and the gateway `/debug upload` command alone now uploads that summary.

### Migration (v0.23 -> v1.0)

- Migration (v0.23 -> v1.0): the docs now call a profile an "agent" in prose; `hermes profile`, `-p/--profile` and `~/.hermes/profiles` names are unchanged.
- Migration (v0.23 -> v1.0): `hermes dashboard` / `hermes serve` are deprecated in favor of the gateway's Webapp (`hermes webapp`) and Desktop; `hermes mcp install` / `catalog` / `picker` are removed; `--max-turns` defaults to unlimited; `hermes debug share` uploads a summary instead of logs; the `/codex-runtime` slash command became `/model --runtime`.

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): `hermes import-agent` and `hermes claw` moved out of core into the official `agent-importers` plugin (`hermes plugins install agent-importers`). `hermes import-agent` now accepts `openclaw` and `cursor` besides `claude-code` / `codex`; `hermes claw migrate` equals `hermes import-agent openclaw`; `hermes claw cleanup` is new.
- Migration (v0.22 -> v0.23): `hermes mcp serve` was removed; use the `mcp-serve` plugin (`hermes plugins install mcp-serve`, then `hermes mcp-serve`).
- Migration (v0.22 -> v0.23): the `copilot` and `copilot-acp` values of `--provider` are no longer listed in the CLI reference.
- Migration (v0.22 -> v0.23): the classic `hermes chat` CLI is a gateway client; options that need an in-process agent (`--image`, `--worktree`/`-w`, `--no-restore-cwd`, `--run-budget`, `--verbose`/`-v`, `--compact`) are refused up front (`Unsupported gateway CLI options: ...`, exit 2). Use `hermes --tui -w` for worktrees.
- Migration (v0.22 -> v0.23): `hermes chat --safe-mode` runs in an isolated gateway worker, requires an explicit `--model`, and no longer sets `HERMES_SAFE_MODE`.
- `hermes -z --usage-file`: auxiliary `web_extract` calls are no longer listed among the auxiliary LLM calls reported under `auxiliary`.
- `hermes pause` / `hermes resume` now also hold interactive CLI, TUI and Desktop turns (they are gateway turns); turns already running finish.

## Related

- [CLI Interface](./interface.md)
