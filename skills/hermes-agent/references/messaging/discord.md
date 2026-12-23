# Discord

Hermes Agent runs as a Discord bot in DMs, server channels and threads, with slash commands, voice messages and voice-channel support.

## Signature / Usage

```bash
# ~/.hermes/.env
DISCORD_BOT_TOKEN=your-bot-token
DISCORD_ALLOWED_USERS=284102345871466496
```

```bash
hermes gateway setup    # select Discord; verifies the token, checks intents, prints the invite link
hermes gateway
```

Setup: create an application in the Developer Portal, create the bot, enable **Server Members Intent** and **Message Content Intent** (Presence is optional), copy the token (shown once), invite with `https://discord.com/oauth2/authorize?client_id=YOUR_APP_ID&scope=bot+applications.commands&permissions=309237763136`.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `DISCORD_BOT_TOKEN` | env (required) | Bot token |
| `DISCORD_ALLOWED_USERS` | env | Comma-separated user IDs (usernames resolved on connect; needs Server Members Intent) |
| `DISCORD_ALLOWED_ROLES` | env | Role IDs; a member with an allowed role in the guild where the message or slash command originated is authorized, OR with users; auto-enables Server Members Intent. Role authorization in DMs is off unless `discord.dm_role_auth_guild` is set |
| `DISCORD_ALLOW_ALL_USERS` / `GATEWAY_ALLOW_ALL_USERS` | env (default `false`) | Explicit allow-all opt-in |
| `DISCORD_HOME_CHANNEL` / `DISCORD_HOME_CHANNEL_NAME` | env | Home channel for cron output (`/sethome`) |
| `DISCORD_REQUIRE_MENTION` | env (default `true`) | Respond in server channels only when @mentioned |
| `DISCORD_THREAD_REQUIRE_MENTION` | env (default `false`) | Require @mention in threads too (multi-bot threads) |
| `DISCORD_FREE_RESPONSE_CHANNELS` | env | Channels that need no @mention |
| `DISCORD_FREE_RESPONSE_AUTO_THREAD` | env (default `false`) | Auto-thread in free-response channels (needs `DISCORD_AUTO_THREAD=true`) |
| `DISCORD_AUTO_THREAD` | env (default `true`) | New thread per @mention in a text channel |
| `DISCORD_NO_THREAD_CHANNELS` | env | Respond inline instead of threading |
| `DISCORD_IGNORE_NO_MENTION` | env (default `true`) | Stay silent when a message mentions others but not the bot |
| `DISCORD_IGNORED_CHANNELS` / `DISCORD_ALLOWED_CHANNELS` | env | Deny list (highest priority) / allow list |
| `DISCORD_ALLOW_BOTS` | `none` (default) / `mentions` / `all` | Handling of other bots' messages and webhooks (v1.0: any post carrying a `webhook_id`, such as CI or deploy alerts, counts as a bot even when Discord omits the bot flag) |
| `DISCORD_BOTS_REQUIRE_INLINE_MENTION` | env (default `true`) | Require a literal `<@BOT_ID>` to start a bot handoff |
| `DISCORD_REACTIONS` | env (default `true`) | 👀 start / ✅ success / ❌ error |
| `DISCORD_HISTORY_BACKFILL` / `DISCORD_HISTORY_BACKFILL_LIMIT` | env (default `true` / `50`) | Prepend recent scrollback on mention |
| `DISCORD_REPLY_TO_MODE` | `off` / `first` (default) / `all` | Reply-reference behavior |
| `DISCORD_ALLOW_MENTION_EVERYONE` / `_ROLES` / `_USERS` / `_REPLIED_USER` | env (defaults `false` / `false` / `true` / `true`) | What the bot may ping |
| `DISCORD_COMMAND_SYNC_POLICY` | `safe` (default) / `bulk` / `off` | Native slash-command startup sync |
| `DISCORD_PROXY` | env | Proxy for HTTP/WebSocket/REST (`http://`, `https://`, `socks5://`) |
| `DISCORD_MAX_ATTACHMENT_BYTES` | env (default `33554432`) | Per-attachment download cap; `0` = unlimited |
| `HERMES_DISCORD_TEXT_BATCH_DELAY_SECONDS` / `_SPLIT_DELAY_SECONDS` | env (default `0.6` / `2.0`) | Text batching windows |
| `approvals.discord_prompt_timeout` | seconds (default 300, min 30) | New in v0.23. Lifetime of Discord's interactive button views (command approvals, clarify questions, update prompts, slash-command confirmations); same platform-safe upper bound as `approvals.timeout` |
| `discord.dm_role_auth_guild` | string guild ID (default `""`) | Optional trusted guild ID: when set, a DM sender's membership and allowed roles are checked there (no other mutual guild is scanned). User allowlist entries and approved Hermes pairings authorize independently |
| `discord.channel_prompts` | mapping | Ephemeral per-channel/thread system prompts |
| `discord.missed_message_backfill` | mapping | Opt-in replay after reconnect (`enabled`, `channels`, `window_seconds`, `limit`, `max_dispatches`, `max_attempts`) |
| `discord.voice_fx` | mapping | Ambient bed + verbal acks in voice channels (off by default) |
| `discord.websocket_*` | numbers | WebSocket liveness thresholds (`websocket_liveness_interval_seconds: 15`, etc.) |
| `group_sessions_per_user` | bool (default `true`) | Per-user session isolation in shared channels |
| `display.tool_progress` | `off` / `new` / `all` / `verbose` | Tool progress messages |

## Notes

- Without Message Content Intent Discord rejects the connection ("privileged Gateway Intents are not enabled") and the bot stays offline. Online-but-silent usually means no access policy is configured (fail-closed since 0.18).
- Permission integers: Minimal `117760`, Recommended `309237763136`, Full `309240908864` (adds Connect and Speak). Existing installs must re-invite to gain new permissions.
- `discord.allow_any_attachment` is a no-op (all file types accepted); known text files are auto-injected up to 100 KiB.
- Skills register as native Discord application commands (limit 100 per bot). Set `gateway.platforms.discord.extra.slash_commands: false` on follower gateways sharing an application.
- Slash command split via `allow_admin_from` / `user_allowed_commands`; `/whoami` shows your tier.
- Forum channels: each send creates a new thread; thread name from the first line (max 100 chars).
- Bot loop guard: 20 bot messages in 5 minutes per channel drops further bot messages for 10 minutes.
- Mention control: `@everyone` / `@here` / role pings blocked by default.
- `agent.clarify_timeout` default is `90` seconds in v0.23.1 (`0` or less = unlimited; v0.22.2 said `3600`). `approvals.timeout` (how long a command waits for approval) is separate from `approvals.discord_prompt_timeout` (button views); to allow one hour for both, set both to `3600` under `approvals:`. Each command-approval card answers its own request and its controls retire when that request is answered, cancelled or expires; a shorter Discord timeout retires the buttons without extending or ending the underlying wait.
- Long replies (v1.0): a reply needing more than 8 Discord messages (about 16,000 characters) is sent as one `reply-<id>.md` attachment with a short caption; while a long reply streams, Hermes stops opening new messages at the limit, uploads the finished reply, then deletes the partial messages it had posted.
- Documents over the attachment cap are not downloaded, but the agent gets a notice naming the skipped file and its size next to the user's message (v1.0).
- Editing `discord.allowed_roles`, `discord.allow_from` and the channel lists in `config.yaml` takes effect on the next message without a gateway restart (v1.0), including for every agent a multiplexed gateway serves.
- v1.0 slash-command keys: forms folded into another command keep their own key, so allowing the parent alone does not allow them: `goal-add` (`/goal add`, `/goal remove`, `/goal subgoals`), `model-runtime` (`/model --runtime`), `status-egress` and `help-pages` (`/help <page>`). A list naming an old command (`subgoal`, `codex-runtime`, `egress`, `commands`) grants its new key, and `topup` grants `billing`.
- `DISCORD_HIDE_SLASH_COMMANDS=true` hides slash commands from non-admin members (authorization is still enforced at run time).
- `reload-mcp` and `reload-skills` in an allow list still admit `/reload mcp` and `/reload skills`; `reload` admits both.
- Source: https://hermesagent.com/docs/user-guide/messaging/discord (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)
- v1.0.3: role authorization is guild-scoped. `DISCORD_ALLOWED_ROLES` checks roles only in the guild where a server message or slash command originated, never in other mutual guilds; v1.0.2 scanned mutual guilds for DMs and authorized a user with an allowed role in any shared server. DMs now need `discord.dm_role_auth_guild` in `config.yaml`, for example `discord:` / `  dm_role_auth_guild: "123456789012345678"`.
- v1.0.3: without an allowlist or approved Hermes pairing the gateway denies access unless `DISCORD_ALLOW_ALL_USERS=true`, `GATEWAY_ALLOW_ALL_USERS=true`, or `DISCORD_ALLOWED_CHANNELS` explicitly scopes guild access (the v1.0.2 text said without `DISCORD_ALLOWED_USERS` or `DISCORD_ALLOWED_ROLES`).
- v1.0.3: the `discord` section of `config.yaml` mirrors most env vars and includes config-only settings such as `dm_role_auth_guild`. For bridged platform settings an explicit `config.yaml` key overrides an inherited process env var, while values in `~/.hermes/.env` (or the managed `.env`) still take precedence over `config.yaml` (v1.0.2 said an env var that is already set wins over `config.yaml`).

## Related

- [Messaging Gateway](./messaging.md)
- [Slack](./slack.md)
