# Messaging Gateway

Run Hermes as a persistent bot on Telegram, Discord, Slack, and other platforms via the gateway service.

```bash
# Interactive platform configuration
hermes gateway setup

# Run in foreground (for testing)
hermes gateway

# Install as a background service
hermes gateway install          # Linux (systemd user) / macOS (launchd)
sudo hermes gateway install --system  # Linux boot-time service

# Service management
hermes gateway start
hermes gateway stop
hermes gateway status

# Stream logs
journalctl --user -u hermes-gateway -f   # Linux
tail -f ~/.hermes/logs/gateway.log        # macOS
```

```bash
# ~/.hermes/.env — example for Telegram
TELEGRAM_BOT_TOKEN=123456789:ABC...
TELEGRAM_ALLOWED_USERS=123456789,987654321
```

```text
# In-chat: explicit conversation reset (no idle / daily auto-reset)
/new
/reset
```

## Notes

- By default the gateway denies all users who are not in an allowlist (`TELEGRAM_ALLOWED_USERS`, `DISCORD_ALLOWED_USERS`, ...) or paired via DM; `GATEWAY_ALLOW_ALL_USERS=true` is not recommended for bots with terminal access.
- Without an allowlist, unknown users who DM the bot receive a one-time pairing code; approve with `hermes pairing approve telegram <code>`. With `TELEGRAM_ALLOWED_USERS` set, as here, they are ignored unless `unauthorized_dm_behavior: pair` is set for the platform.
- In-chat slash commands (`/new`, `/model`, `/compress`, `/bg <prompt>`, etc.) work across all supported platforms.
- On Linux `hermes gateway install` tries `loginctl enable-linger` without sudo first, so the user service survives logout; run `sudo loginctl enable-linger "$USER"` only if the install reports that linger was denied or unavailable.
- `/platforms list` shows the status of every adapter. `/platforms pause <name>` stops retrying an adapter that is already failing and `/platforms resume <name>` re-queues it; a connected adapter cannot be paused.
- On macOS `hermes gateway install` writes a launchd plist to `~/Library/LaunchAgents/`.
- Retired in v0.22.0: gateway conversations no longer reset after inactivity or at a daily boundary. Core ignores legacy `session_reset` settings (including `idle_minutes` per-platform overrides) and reset-timer environment variables; startup and `hermes doctor` warn if `session_reset.mode` is still `idle`, `daily` or `both`. Use `/new` or `/reset`. To keep time-based resets, install the catalog plugin: `hermes plugins install hermes-session-reset-policy`.
- One gateway per machine is the default (a multiplexed gateway serves every profile); `hermes update` folds per-profile gateways into the multiplexed default when nothing conflicts.
- v1.0.0: DingTalk, Feishu/Lark, WeCom, WeCom Callback, Weixin and QQ Bot are plugins (Weixin and QQ Bot installed by default; DingTalk and WeCom are Hermes Labs plugins installed on request); see the per-platform pages under references/messaging. A multiplexed gateway serves every agent (profile); under `Type=notify` systemd readiness waits until every served agent has made its first connect attempt.
- v1.0.2: when the system service runs as another account than the one running the command (for example `sudo hermes gateway status --system`), status skips the checks that read that account's profile configs; run `hermes gateway status` as that account for them. Installing such a unit, or `uninstall --decline`, does not record `gateway.service_install_choice` in that account's config either.
- v1.0.3: for a system service that runs as another account, `stop` / `stop --all` / `restart --all` exit with an error if stopping the unit fails or times out (the gateway is left to systemd), and `restart --all` brings it back without its online notice to home channels. `sudo hermes gateway install --system` stops when it cannot publish the launcher into a checkout that account can change; it prints the command to run as that account. See references/messaging/messaging.md Notes.
- Source: https://hermesagent.com/docs/user-guide/messaging (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
