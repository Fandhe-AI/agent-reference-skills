# DingTalk

The DingTalk gateway platform (Stream Mode bot, AI Cards, QR-code setup) is no longer part of Hermes core (v1.0.0). It ships as the `dingtalk` Hermes Labs plugin in NousResearch/hermes-labs-plugins (https://github.com/NousResearch/hermes-labs-plugins/tree/main/dingtalk), which carries the full setup guide. Hermes Labs plugin: built by Nous Research, not supported, and likely not maintained going forward.

## Signature / Usage

```bash
hermes plugins install dingtalk
```

Plugins are installed per agent: use `hermes -p <profile> plugins install dingtalk` for another agent. This Hermes Labs plugin is not installed automatically: run the install command before first use and answer yes to the enable prompt (or add `--enable`); run it again to reinstall (for example after `hermes plugins remove`). The rest of this page (variables, config, behaviour) is the pre-plugin core documentation from v0.23.1; the plugin repository now carries the current setup guide. Names stay the same.

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['dingtalk'], explicit=True)"
```

```bash
# ~/.hermes/.env
DINGTALK_CLIENT_ID=your-app-key
DINGTALK_CLIENT_SECRET=your-app-secret
DINGTALK_ALLOWED_USERS=user-id-1,user-id-2
```

```bash
hermes gateway setup    # QR-code device flow or manual paste
hermes gateway
```

Create the app in the DingTalk Developer Console, add the Robot capability, and choose **Stream Mode** as the message reception mode.

## Options / Props

| Name | Description |
|------|-------------|
| `DINGTALK_CLIENT_ID` / `DINGTALK_CLIENT_SECRET` | AppKey / AppSecret (required) |
| `DINGTALK_ALLOWED_USERS` / `extra.allowed_users` | Allowed user IDs (if both set, only users in both are authorized) |
| `DINGTALK_REQUIRE_MENTION` / `extra.require_mention` | Require @mention in groups (DMs always reply) |
| `DINGTALK_FREE_RESPONSE_CHATS` | Group chat IDs exempt from mention |
| `DINGTALK_MENTION_PATTERNS` | Extra mention regexes (e.g. `^小马`) |
| `DINGTALK_HOME_CHANNEL` | Cron / notification target |
| `DINGTALK_ALLOW_ALL_USERS` | Allow everyone |
| `platforms.dingtalk.extra.card_template_id` | Enable AI Cards with streaming text updates |
| `display.platforms.dingtalk.*` | `show_reasoning`, `streaming`, `tool_progress` (`all` / `new` / `off`), `interim_assistant_messages` |
| `group_sessions_per_user` | Per-user session isolation in groups (default `true`) |

## Notes

- Dependencies from the `dingtalk` extra: `dingtalk-stream`, `httpx`, `alibabacloud-dingtalk`.
- QR setup currently authorizes under an `openClaw` source string (DingTalk consent screen only); the bot is private to your tenant.
- DingTalk user IDs are set by your org admin (Contacts -> Members); the bot also logs `sender_id` of incoming messages.
- Reactions: 🤔Thinking then 🥳Done. Message dedup window 5 minutes; responses capped at 20,000 characters per message.
- "No session_webhook available" means the webhook expired; send a new message (each inbound message provides a fresh webhook).
- Stream reconnect backoff 2s, 5s, 10s, 30s, 60s. Always set `DINGTALK_ALLOWED_USERS`; without it all users are denied.
- v1.0.0: dingtalk left Hermes core. Every name stays the same: `DINGTALK_*` environment variables, the `platforms.dingtalk` block, the `dingtalk` platform name for cron and webhook delivery and the `hermes-dingtalk` toolset. Plugins are installed per agent; restart the gateway after installing so it serves the platform.
- Upgrading: an agent whose `config.yaml` predates the move (schema stamp `_config_version` below 55, or recorded use at 55) and that already used the platform gets the plugin installed automatically by `hermes update` or on its first start (honours `security.allow_lazy_installs`; once per agent: a later `hermes plugins remove` stays removed). An agent that sets the platform up after upgrading gets nothing installed: Hermes Labs code is installed only when asked, and the agent and gateway print one line naming `hermes plugins install dingtalk`. If you ran it with settings only in `.env` before upgrading, run that command once. The dashboard and Desktop Channels pages do not offer Hermes Labs platforms in their add list until the plugin is enabled and loaded.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/dingtalk (pinned to v1.0.0; page body from v0.23.1 core docs, 2026-12-09)

## Related

- [Messaging Gateway](./messaging.md)
- [Feishu / Lark](./feishu.md)
