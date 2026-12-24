# Messaging Gateway

A single background process that connects to all configured platforms (25+), handles sessions, runs cron jobs, delivers voice messages, and keeps retrying a failing platform until it recovers or you pause it.

## Signature / Usage

```bash
hermes gateway                         # Run in foreground
hermes gateway setup                   # Interactive configuration
hermes gateway install                 # Install as user service (Linux/macOS)
sudo hermes gateway install --system   # Install as boot-time service (Linux)
hermes gateway start/stop/status       # Manage running service
```

## Supported Platforms

Per the v1.0.8 Platform Comparison table: Telegram, Discord, Slack, Google Chat, WhatsApp, WhatsApp Cloud API, Signal, SMS, Email, Home Assistant (plugin), Mattermost, Matrix, DingTalk (Hermes Labs plugin), Feishu/Lark (official plugin), WeCom and WeCom Callback (Hermes Labs plugins), Weixin (official plugin, installed by default), BlueBubbles, Photon (iMessage), QQ Bot (official plugin, installed by default), Yuanbao (Labs plugin in v0.23; its `hermes-yuanbao` toolset adds the `yb_*` group/DM/sticker tools), Microsoft Teams, LINE, ntfy, Raft, IRC, Buzz, SimpleX, A2A (agent-to-agent); plus API Server (OpenAI-compatible), Webhooks, and your browser. Hermes Relay (experimental) is a connector system that fronts Discord, Telegram, Slack, and WhatsApp through an external connector that owns the credentials; its capabilities are negotiated per connector at handshake.

Home Assistant moved to a catalog plugin in v0.22.0 (toolset `hermes-homeassistant` with `ha_list_entities`, `ha_get_state`, `ha_call_service`, `ha_list_services` comes from the `homeassistant` plugin). One multiplexed gateway per machine serving all profiles is the default in v0.22.0; `hermes update` folds per-profile gateways into it when nothing conflicts (a bot token still cannot be opened by two gateways).

### Messaging status in Desktop and the dashboard

Locally, Hermes Desktop starts or joins the agent's gateway (`hermes gateway ensure`), the same one your messaging channels use. A Remote gateway connection in Desktop is different: it expects the URL of a `hermes serve` backend you run yourself on the other machine, not a messaging-platform setting (v1.0 docs; see Desktop "Connecting to a remote backend").

Status belongs to the selected agent on the selected machine. Credentials saved by `hermes gateway setup` can enable a credential-based platform without a `platforms` entry; an explicit `platforms.<name>.enabled: false` still disables it (and wins over credentials left in `.env`). **Saved** means credentials are stored, not that the gateway is running or the platform connected.

### Intentional Silence Tokens

If the agent's final response is exactly one supported token (`[SILENT]`, `SILENT`, `NO_REPLY`, `NO REPLY`, or the Chinese renderings `[静默]` / `静默` / `[沉默]` / `沉默`; whitespace and case normalized, and in v1.0 whitespace inside the brackets is ignored too, so `[ SILENT ]` silences; invisible Unicode `Cf` format characters such as a zero-width space are ignored; the label `[审核]` / `审核` is also accepted), the gateway sends nothing. The silence turn stays in the transcript; failed turns still surface as errors. On a message from a person a bare token is replaced by a short notice. A platform adapter may report a message as not addressed to the bot so the token can stand: Slack (messages opening by @mentioning someone else, unmentioned top-level messages starting a thread in a free-response channel, and with `slack.thread_followup_silence: true` unaddressed thread replies) and, new in v0.23, Telegram (group messages not addressed to the bot); other platforms always get the notice.

Per-platform and per-room opt-in (room-level v0.23, platform-level v1.0): `platforms.<name>.allow_silence: true` (for example `platforms.slack` or `platforms.whatsapp`, relay-fronted chats use the underlying platform's block) covers every chat of that platform, DMs included, so set `allow_silence: false` on any DM or channel that must always get an answer; `platforms.<name>.channel_overrides.<chat-or-thread-id>.allow_silence: true` lets a successful marker-only turn stay silent even when Hermes was mentioned or addressed. Omitted, `null` or `false` keeps the visible warning; internal notifications, heartbeats and known-unaddressed messages keep their exemptions. Lookup is chat id, thread id, then parent id, first match wins (including an explicit `false`; an entry setting only other keys also matches first, so repeat `allow_silence` there). A room's value overrides the platform's; an entry setting only other keys takes the platform's value, not its parent's; a quoted `"false"` counts as `false` and opting in takes a real `true`. WhatsApp room IDs must match exactly (`<id>@g.us`, or `<number>@s.whatsapp.net` / `<id>@lid` for direct chats). With `display.suppress_warning_notifications` on for the platform, the notice is also hidden in group chats, channels, threads and webhook sources (never in a DM) unless `allow_silence: false` is set. Restart the gateway after editing. A reply written beside a housekeeping-only tool call (memory, todo, skill management, session search) before a bare marker is delivered as the final answer even in opted-in rooms.

```yaml
platforms:
  matrix:
    channel_overrides:
      "!exampleTeamRoom:example.org":
        allow_silence: true
```

### Gateway diagnostics

- `kill -USR2 <gateway pid>` (Linux/macOS) appends all thread stacks to `~/.hermes/logs/gateway_faulthandler.log`.
- An event-loop watchdog (`gateway.loop_watchdog_probe_interval_s` default 30, `gateway.loop_watchdog_max_strikes` default 3; `gateway.loop_watchdog: false` disables) dumps stacks, marks `gateway_state.json` degraded, and exits with code 75 so the supervisor restarts it. `hermes gateway status` reports degraded and stale-heartbeat states.
- Linux/systemd only: `gateway.systemd_watchdog_seconds: 120` makes the generated unit `Type=notify` with `WatchdogSec` (regenerate with `hermes gateway install --force`). Under `Type=notify` the gateway reports ready only after every served agent's adapters have made their first connect attempt (v1.0: secondary agents are prepared one at a time, then connect together in waves that never put two agents on one bot token or listener) and sends `EXTEND_TIMEOUT_USEC` before each preparation step and connect wave, so a large multi-agent boot can run past systemd's default 90 s start timeout while a stalled boot is still killed.
- The watchdog's stack dump and state stamp are best effort (v1.0): if writing them stalls, the watchdog still exits within about 5 seconds and the stamp may be missing or partial; `faulthandler` holds the interpreter lock while it writes, so a disk that stops answering mid-dump can still hold the process until the write returns.

## Slack Setup (Socket Mode)

Slack runs over Socket Mode, so the host only needs **outbound** connectivity — no public URL, no inbound port, no request URL.

**Two tokens are required, and only one of them can come from a manifest.**

| Token | Env var | Where it comes from |
|-------|---------|---------------------|
| Bot token (`xoxb-`) | `SLACK_BOT_TOKEN` | OAuth & Permissions, after *Install to Workspace* |
| App-level token (`xapp-`) | `SLACK_APP_TOKEN` | Basic Information → App-Level Tokens → *Generate*, scope `connections:write`. **Cannot be created by a manifest — always a manual step.** |

In the app manifest, `socket_mode_enabled` and `event_subscriptions` belong **under `settings:`**. Placing them at the top level is rejected as an invalid schema.

```yaml
settings:
  event_subscriptions:
    bot_events: [app_mention, message.channels, message.groups, message.im, message.mpim, assistant_thread_started]
  socket_mode_enabled: true
```

### Slack troubleshooting

| Symptom (in gateway logs) | Cause | Fix |
|---------------------------|-------|-----|
| `apps.connections.open` → `invalid_auth` | App-level token is wrong, or lacks the `connections:write` scope | Regenerate the `xapp-` token with `connections:write` |
| `chat.postMessage` → `not_in_channel` | The bot is not a member of `SLACK_HOME_CHANNEL` | `/invite @<bot>` in that channel |

Test each token independently to tell them apart — a valid bot token with a broken app token looks like a total auth failure:

```bash
curl -s -X POST https://slack.com/api/auth.test \
  -H "Authorization: Bearer $SLACK_BOT_TOKEN"            # bot token   → {"ok":true,...}
curl -s -X POST https://slack.com/api/apps.connections.open \
  -H "Authorization: Bearer $SLACK_APP_TOKEN"            # app token   → {"ok":true,"url":"wss://..."}
```

A working connection logs `[Slack] Socket Mode connected` in `~/.hermes/logs/gateway.log`. Extra checks: no authentication errors and an established socket.

Adapted (not in the official docs): these log and socket checks are not on the official page; they use the host unit name `hermes-gateway`.

```bash
journalctl --user -u hermes-gateway --no-pager -n 100 | grep -c invalid_auth   # → 0
ss -tnp | grep "pid=$(systemctl --user show hermes-gateway -p MainPID --value)" # → ESTAB ... :443
```

## One Host Gateway for Several Agents

A messaging bot token cannot be shared across profiles. Give each agent its own bot tokens and run one host gateway: the default agent's gateway brings up each agent's enabled platforms under that agent's own credentials. A named agent does not get a second process: `hermes -p <name> gateway install` is refused with exit 78, whether or not the host already serves that agent. `hermes -p <name> gateway stop` parks a served agent (its bots and cron stop, the other agents keep running). `hermes -p <name> gateway start` brings a parked agent back on the host gateway; for an agent that is not parked it is refused with exit 78 like `install`. Separate gateways need `--force` or `gateway.standalone: true`. A single agent can also connect to several workspaces (see [Slack](./slack.md)).

```bash
# Create profiles (once)
hermes profile create coder
hermes profile create personal-bot
hermes profile create research

# Configure each agent's bot tokens and model
hermes -p coder setup
hermes -p personal-bot setup
hermes -p research setup

# Install and start the one host gateway from the default agent
hermes gateway install
hermes gateway start
```

On a headless host, the user unit needs lingering to start at boot and survive logout. `hermes gateway install` tries `loginctl enable-linger <user>` without sudo first; run this only if the install reports that linger was denied or unavailable:

```bash
sudo loginctl enable-linger "$USER"
```

## Platform Feature Comparison

Same values as the Platform Comparison table of the official messaging page at v1.0.8 (all rows compared 2026-12-24).

| Platform | Voice | Images | Files | Threads | Reactions | Typing | Streaming |
|----------|:-----:|:------:|:-----:|:-------:|:---------:|:------:|:---------:|
| Telegram | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Discord | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Slack | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Google Chat | — | ✅ | ✅ | ✅ | — | ✅ | ✅ |
| WhatsApp | — | ✅ | ✅ | — | — | ✅ | ✅ |
| WhatsApp Cloud API | ✅ | ✅ | ✅ | — | — | ✅ | — |
| Signal | — | ✅ | ✅ | — | — | ✅ | — |
| SMS | — | — | — | — | — | — | — |
| Email | — | ✅ | ✅ | ✅ | — | — | — |
| Home Assistant (plugin) | — | — | — | — | — | — | — |
| Mattermost | ✅ | ✅ | ✅ | ✅ | — | ✅ | ✅ |
| Matrix | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DingTalk (Labs plugin) | — | ✅ | ✅ | — | ✅ | — | ✅ |
| Feishu/Lark (plugin) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| WeCom (Labs plugin) | ✅ | ✅ | ✅ | — | — | — | — |
| WeCom Callback (Labs plugin) | — | — | — | — | — | — | — |
| Weixin (plugin) | ✅ | ✅ | ✅ | — | — | ✅ | — |
| BlueBubbles | — | ✅ | ✅ | — | ✅ | ✅ | — |
| Photon (iMessage) | ✅ | ✅ | ✅ | — | ✅ | ✅ | — |
| QQ (plugin) | ✅ | ✅ | ✅ | — | — | ✅ | — |
| Yuanbao (Labs plugin) | ✅ | ✅ | ✅ | — | — | ✅ | ✅ |
| Microsoft Teams | — | ✅ | — | ✅ | — | ✅ | — |
| LINE | — | ✅ | ✅ | — | — | ✅ | — |
| ntfy | — | — | — | — | — | — | — |
| Raft | — | — | — | — | — | — | — |
| IRC | — | — | — | — | — | — | — |
| Buzz | — | ✅ | — | ✅ | — | — | — |
| SimpleX | ✅ | ✅ | ✅ | — | — | ✅ | — |
| A2A (agent-to-agent) | — | — | — | — | — | — | — |

**Voice** = TTS audio replies and/or voice message transcription. **Streaming** = progressive message updates via editing.

## Chat Commands

| Command | Description |
|---------|-------------|
| `/new` or `/reset` | Start a fresh conversation |
| `/model [provider:model]` | Display or switch the active model |
| `/personality [name]` | Set conversation personality |
| `/retry` | Retry the last message |
| `/undo` | Remove the last exchange |
| `/status` | Show session information |
| `/stop` | Interrupt a running agent |
| `/approve` / `/deny` | Handle dangerous command prompts |
| `/sethome` | Set the primary notification channel |
| `/compress` | Compress conversation context |
| `/title [name]` | Set a session title |
| `/usage` | Display token consumption |
| `/insights [days]` | Show usage analytics |
| `/reasoning [level\|show\|hide]` | Configure reasoning display |
| `/voice [on\|off\|tts\|join\|leave\|status]` | Control voice features |
| `/rollback [number]` | Restore filesystem checkpoints |
| `/bg <prompt>` | Run an independent background task |
| `/btw <question>` | Ask a side question without interrupting the conversation |
| `/whoami` | Show your slash command access on this scope (admin / user / unrestricted) |
| `/resume [all] [full] [search <query>]` | List previous named sessions (v1.0: replaces `/sessions`; `/resume <number, name or id>` resumes one; `full` adds unnamed sessions; `all` is admin-only) |
| `/platforms list\|pause <name>\|resume <name>` | Bare or `list`: status of every adapter (connected, retrying or paused). `pause <name>` stops retrying an adapter that is already failing; `resume <name>` re-queues it. A connected adapter cannot be paused |
| `/reload mcp` | Refresh MCP servers (v1.0 spelling; v0.23 `/reload-mcp`) |
| `/update` | Upgrade to the latest version |
| `/help` | Display the command list |
| `/<skill-name>` | Execute an installed skill |

## Session Management

Sessions persist conversation context across messages until you reset explicitly.

**Session continuity (retired in v0.22.0: idle/daily reset policies):** gateway conversations no longer reset after inactivity or at a daily boundary (the earlier `daily` 4:00 AM / `idle` 1440-minute defaults and `reset_by_platform` overrides are gone). Use `/new` or `/reset` for a new conversation; context compression stays automatic. Core ignores legacy `session_reset` settings, reset-policy overrides, and reset-timer environment variables; gateway startup and `hermes doctor` warn if `session_reset.mode` is still `idle`, `daily`, or `both`. To keep time-based resets, install the catalog plugin: `hermes plugins install hermes-session-reset-policy`.

- `/resume` lists previous named sessions for the current chat, most recently active first; `/resume <number>`, `/resume <name>` or `/resume <id>` resumes one; `/resume full` adds unnamed sessions and `/resume search <query>` (alias `find`) filters by title or id. v0.23 documented this as `/sessions`.
- A `/model` switch persists across gateway restarts (credentials are re-resolved, never written); `/model reset` clears it and keeps the conversation (new in v0.23); `/new` clears it with a fresh conversation; `/model <name> --global` writes through to `config.yaml`; `/model <name> --once` applies for one turn.
- Delivery reliability: final responses are recorded in a durable delivery ledger (`state.db`) and redelivered after a crash (at-least-once; mid-send replies get a "Recovered reply" prefix; 3 attempts, 24-hour freshness, delivered rows pruned after 7 days). Disable with `gateway.delivery_ledger: false`.

**Per-channel overrides** (`platforms.<name>.channel_overrides.<channel-or-thread-id>` with optional `model`, `provider`, `system_prompt`, from v0.23 `allow_silence`, and in v1.0 `idle_compact_after_seconds`, a per-channel `compression.idle_compact_after_seconds` where `0` turns idle compaction off for that channel; edits take effect after a gateway restart): lookup is exact id then parent channel; model priority is session `/model` override, then `channel_overrides`, then global config.

**Admins vs regular users** (per platform and per scope via `extra`): `allow_admin_from` admins run every slash command; `user_allowed_commands` lists what non-admins may run (floor: `/help`, `/whoami`); `group_allow_admin_from` / `group_user_allowed_commands` for group scope. If `allow_admin_from` is unset the split is disabled for that scope. v1.0: forms folded into another command have their own key (`goal-add` for `/goal add|remove|subgoals`, `model-runtime` for `/model --runtime`, `status-egress`, `help-pages` for `/help <page>`); a list naming an old command (`subgoal`, `codex-runtime`, `egress`, `commands`) grants its new key and `topup` grants `billing`; `reload-mcp` and `reload-skills` still admit `/reload mcp` and `/reload skills` (one each), and `reload` admits both. Answering a dangerous-command approval (`/approve` / `/deny`) or a slash-command confirmation counts as running that command, so in a gated scope a non-admin cannot answer by typing `yes` or tapping a button either.

## Security

### Other bots in a chat (new in v0.23)

Hermes treats a sender as a bot when the platform says so (Discord, Slack, Telegram, Feishu, QQ guild, Mattermost bot accounts). On platforms whose events carry no bot flag (Matrix, Signal, IRC, Mattermost personal-access-token bots, ...), list the peer's user ids under that platform's `bot_users` in `config.yaml`:

```yaml
mattermost:
  bot_users: ["peer_bot_user_id"]
```

A bot sender is admitted only through that platform's `*_ALLOW_BOTS` setting. Hermes never sends it runtime notices (busy/interrupt acknowledgements, progress, "not processed" and retry hints, model-fallback and inactivity warnings, failed-delegation notices), only the model's reply. `gateway.bot_loop_guard` ends the exchange: `max_hops` (default 4) bot messages after your last message, a repeated message counted once, and no answer to a bot answering a reply Hermes delivered to it unless `bot_replies_expect_reply: true`; `enabled: false` turns the rules off.

### Authorization

By default the gateway denies unauthorized users unless they are explicitly allowlisted or paired via DM.

```bash
# Environment variable allowlisting
TELEGRAM_ALLOWED_USERS=123456789,987654321
DISCORD_ALLOWED_USERS=123456789012345678
GATEWAY_ALLOWED_USERS=123456789,987654321
GATEWAY_ALLOW_ALL_USERS=true  # Not recommended for terminal-access bots
```

### DM Pairing

What an unknown user who sends a direct message gets by default:

- No allowlist configured: a one-time pairing code.
- `GATEWAY_ALLOWED_USERS` set, or the platform's own allowlist on platforms such as Telegram: the message is ignored.
- Email: always ignored, with or without an allowlist.

To send pairing codes in the last two cases, set `unauthorized_dm_behavior: pair` for that platform. Codes expire after one hour and are cryptographically randomized.

```bash
hermes pairing list                          # View pending/approved users
hermes pairing approve telegram XKGH5N7P    # Approve by code
hermes pairing revoke telegram 123456789    # Revoke by user ID
```

## Background Sessions

Run independent tasks asynchronously without blocking the main chat. Each `/bg` invocation spawns a separate agent instance with isolated session storage, inheriting the current model and provider configuration.

```
/bg <prompt>
```

Results are delivered to the originating channel prefixed with "✅ Background task complete" or "❌ Background task failed".

**Notification frequency** in `~/.hermes/config.yaml`:

```yaml
display:
  background_process_notifications: concise    # concise | all | result | error | off
```

## Busy input, clarify, and tool progress

- Messaging a busy agent redirects its active turn by default (a foreground terminal command is moved to the background, not killed); `/stop` is a hard stop. Set `display.busy_input_mode: queue | steer | interrupt`; related keys `display.busy_ack_enabled`, `display.busy_text_debounce_seconds` (0.35), `display.busy_text_hard_cap_seconds` (1.0). `queue` gives each follow-up its own turn in arrival order; `steer` injects via `/steer` after the next tool call and falls back to queue if the agent has not started.
- `clarify` supports multi-select: reply with numbers separated by commas or spaces (e.g. `1, 3`), option text, or a free-form answer.
- `display.tool_progress: off | new | all | verbose | log`; `log` sends no chat bubbles and appends each tool call to `~/.hermes/logs/tool_calls.log` (5 MB x 3 backups, secrets redacted). `tool_progress_grouping: accumulate | separate`. An unrecognised `tool_progress` value is logged once and the platform keeps its own default (v1.0).
- v1.0: a steer carries text only, so a message with an attachment is queued with the attachment as the next turn; with no agent running, `/queue` or `/steer` as an attachment's caption sends it as a normal message. A small text file whose caption is a slash command (`/goal summarize this`) is attached without inlining its text so the command still runs.
- `platforms.<name>.enabled: false` is authoritative over credentials in `.env`; `gateway.trust_env: false` ignores an inherited HTTP(S) proxy.

## Service Management

### Linux (systemd)

```bash
hermes gateway install               # Install as user service
journalctl --user -u hermes-gateway -f  # View logs

# Lingering (keeps the user service running after logout):
# `hermes gateway install` tries `loginctl enable-linger <user>` without sudo first.
# Run this manually only if non-root lingering was denied or unavailable:
sudo loginctl enable-linger "$USER"

# Or install a boot-time system service that still runs as your user
sudo hermes gateway install --system
```

### macOS (launchd)

```bash
hermes gateway install                      # Install as launchd agent
tail -f ~/.hermes/logs/gateway.log          # Stream logs
```

The plist is written to `~/Library/LaunchAgents/ai.hermes.gateway.plist` and includes `PATH`, `VIRTUAL_ENV`, and `HERMES_HOME` variables. The plist runs the gateway through `/usr/bin/osascript` so macOS Local Network Privacy treats it as an Apple platform binary (otherwise LAN hosts fail with `errno 65 No route to host`); `ps` shows `osascript → stderr_timestamp → gateway run`. New in v0.23: without an installed service, a gateway Hermes starts for you (Desktop, a chat or TUI client, the restart after `hermes update`) runs the same way as a one-off launchd job labelled `com.nousresearch.hermes.runtime.<id>` (never in `~/Library/LaunchAgents`, never at login, never restarted by launchd); macOS file-access prompts for that gateway name osascript, not Hermes.

### Windows (Task Scheduler)

```powershell
hermes gateway install   # Register the Hermes_Gateway Scheduled Task (runs at logon)
hermes gateway start     # Start the gateway hidden, without a console window
hermes gateway stop      # Drain and stop the service
hermes gateway status    # Check status, including registration drift
```

The task runs `wscript.exe` on a generated `.vbs` launcher under `%USERPROFILE%\.hermes\gateway-service\` that starts `python.exe -m hermes_cli.main gateway run` hidden and exits immediately. `RestartOnFailure` covers only the launcher, not a gateway that crashes later; a gateway killed from outside stays down until `hermes gateway start` or `schtasks /Run /TN <task>`. `hermes gateway start` and `hermes update` re-register a task that predates the current template.

## Platform-Specific Toolsets

| Platform | Toolset | Capabilities |
|----------|---------|--------------|
| CLI | `hermes-cli` | Full access |
| Telegram | `hermes-telegram` | Full tools including terminal |
| Discord | `hermes-discord` | Full tools including terminal |
| Slack | `hermes-slack` | Full tools including terminal |
| Raft | `hermes-raft` | Wake-only channel; the agent uses the Raft CLI for message I/O |
| All other messaging platforms | Various | Full tools including terminal |
| Home Assistant | `hermes-homeassistant` | Full tools + device control |
| Feishu/Lark | `hermes-feishu` | Full tools + the `feishu_doc` / `feishu_drive` document-comment tools from the official `feishu` plugin |
| DingTalk / WeCom / WeCom Callback | `hermes-dingtalk` / `hermes-wecom` / `hermes-wecom-callback` | Full tools including terminal, from the `dingtalk` / `wecom` Hermes Labs plugins |
| Weixin / QQ Bot | `hermes-weixin` / `hermes-qqbot` | Full tools including terminal, from the official `weixin` / `qqbot` plugins (installed by default) |
| API Server | `hermes-api-server` | Full tools (drops `clarify`, `text_to_speech`) |

## Notes

- `GATEWAY_ALLOW_ALL_USERS=true` is not recommended for bots with terminal access.
- Pairing codes expire after one hour; approve them promptly.
- Background tasks inherit the model/provider of the session that spawned them but run in fully isolated storage.
- v1.0.2: when the system service runs as another account than the one running the command (for example `sudo hermes gateway status --system` for a service that runs as you), status skips the checks that read that account's profile configs (duplicate credentials, other profiles' gateways, standalone profiles); run `hermes gateway status` as that account for them. Installing such a unit, or `uninstall --decline`, does not record `gateway.service_install_choice` in that account's config either.
- On macOS, `hermes gateway install` writes a launchd plist; on Linux without `--system` it installs a systemd user unit.
- Restart notifications (v1.0): the "shutting down" and "online" home-channel notices come as a pair, whatever stopped the gateway; a `--replace` takeover sends neither; in a restart loop at most `gateway.restart_loop_guard.max_restarts` (default 3) shutdown notices are sent. Set the destination with a `home_channel` object holding both `platform` and `chat_id` (v0.23 docs showed `home_chat_id`), opt out with `gateway_restart_notification: false`. A notice that cannot go out yet is kept until the platform reconnects; a `/restart` reply still undelivered after 30 minutes is discarded.
- `hermes gateway restart` (v1.0) asks the gateway to restart when idle: it keeps serving, exits at the first moment no work is in flight (warning every `agent.restart_after_turn_timeout` seconds, default 1800, with what it is still waiting on), and lets the supervisor relaunch it.
- `display.background_process_notifications` (env `HERMES_BACKGROUND_NOTIFICATIONS`): `concise` (default) sends one status line on completion, with a short output tail on failure; `all` also sends running output; `result` only the final message; `error` only a final message for a non-zero exit; `off` none (background completions then no longer wake the agent; subagent results still do).
- Removed from this page: `/provider` and the `/background` spelling of `/bg`. Neither is in the command registry (`hermes_cli/commands.py`) at v0.21.7, v1.0.3 or v1.0.8.
- Failing platforms: the gateway keeps retrying and never pauses an adapter by itself. After `agent.reconnect_attention_after` it flags the platform as needing attention in `hermes status` and retries continue. Only `/platforms pause <name>` stops the retries, until `/platforms resume <name>`. Check the gateway log and `/platforms list` for the reason.
- Corrected: the official messaging page describes a circuit breaker that pauses an adapter automatically, a `paused-by-breaker` state, and pausing a connected adapter. The v1.0.8 source (`gateway/run_shutdown.py`, `gateway/slash_commands.py`) and the official slash-command reference have only the manual pause of a failing adapter.
- When an enabled platform's dependencies are missing at gateway start, they install in the background (one install at a time) while the other platforms connect; `/platforms list` and `hermes status` show that platform as `retrying` (0 attempts). On success it connects by itself; on failure it is flagged as needing attention (the gateway log names the missing requirement) and the install is retried when that profile is rescanned or the gateway restarts. A platform paused while it installs stays paused until `/platforms resume <name>`.
- On a multiplexing gateway, a served profile's platform installs the same way and its status is recorded under `<profile>:<platform>`. `/platforms list`, `pause` and `resume` act on the gateway's own profile only; to keep a served profile's platform from connecting once its install finishes, set `platforms.<name>.enabled: false` in that profile's `config.yaml`.
- Source: https://hermesagent.com/docs/user-guide/messaging (Platform Feature Comparison table; pinned to v1.0.8, `apps/docs/content/en/user-guide/messaging/index.md`, compared 2026-12-24)
- Source: https://hermesagent.com/docs/user-guide/messaging (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- v1.0.3 (system service owned by another account): when `hermes gateway` commands act on a system unit whose `User=` is not the invoking account, they skip some writes into that account's tree and print a note for each. `stop` writes no planned-stop marker (units installed by current Hermes write it themselves from the `ExecStop=` hook; `hermes gateway install --system --force` adds the hook to an older unit). `restart --all` writes no restart marker, so that gateway comes back without its online notice to home channels. A stale `gateway.pid` is left for the gateway to replace on start. If stopping such a unit fails or times out, `stop`, `stop --all` and `restart --all` exit with an error and leave the gateway to systemd; there is no safe manual stop from the command. The unit's account comes from `systemctl show` (`User=`, with drop-ins; empty means root). A `--system` install does not publish the launcher into a checkout that account can change: the note names the command that publishes it as that account (`sudo -u <user> -- <python> -I <checkout>/hermes_cli/_launchers.py <checkout>/.hermes/bin`), and the install stops when no launcher is there yet. An installed system unit without `User=` is refreshed as root's only when its `[Service]` section holds nothing but keys Hermes writes (with `PrivateUsers=` and `DynamicUser=` absent or set to a false value); any other key or value leaves the unit untouched and `install --system` exits 1, so follow the printed repair instructions (a forced reinstall needs the intended account and, for a non-default unit, the same service home).

## Related

- [Security](../security/security.md)
- [Voice Mode](../features/voice-mode.md)
- [Configuration](../configuration/configuration.md)
- [CLI Commands](../cli/commands.md)
