# WeCom (Enterprise WeChat)

The WeCom AI Bot gateway platform is no longer part of Hermes core (v1.0.0). It ships as the `wecom` Hermes Labs plugin in NousResearch/hermes-labs-plugins (https://github.com/NousResearch/hermes-labs-plugins/tree/main/wecom), which carries the full setup guide and also serves the WeCom Callback mode. Hermes Labs plugin: built by Nous Research, not supported, and likely not maintained going forward.

## Signature / Usage

```bash
hermes plugins install wecom
```

Plugins are installed per agent: use `hermes -p <profile> plugins install wecom` for another agent. This Hermes Labs plugin is not installed automatically: run the install command before first use and answer yes to the enable prompt (or add `--enable`); run it again to reinstall (for example after `hermes plugins remove`). The rest of this page (variables, config, behaviour) is the pre-plugin core documentation from v0.23.1; the plugin repository now carries the current setup guide. Names stay the same.

```bash
# ~/.hermes/.env
WECOM_BOT_ID=your-bot-id
WECOM_SECRET=your-secret
WECOM_ALLOWED_USERS=user_id_1,user_id_2
WECOM_HOME_CHANNEL=chat_id
```

```bash
hermes gateway setup    # scan-to-create QR flow, or manual Bot ID / Secret
hermes gateway
```

```yaml
platforms:
  wecom:
    enabled: true
    extra:
      bot_id: "your-bot-id"
      secret: "your-secret"
      group_policy: "allowlist"
      group_allow_from: ["group_id_1"]
      groups:
        group_id_1:
          allow_from: ["user_alice"]
```

## Options / Props

`platforms.wecom.extra`:

| Key | Default | Description |
|-----|---------|-------------|
| `bot_id` / `secret` | required | AI Bot credentials |
| `websocket_url` | `wss://openws.work.weixin.qq.com` | Gateway URL (`WECOM_WEBSOCKET_URL`) |
| `dm_policy` | `open` | `open` / `allowlist` / `disabled` / `pairing` (`WECOM_DM_POLICY`) |
| `group_policy` | `open` | `open` / `allowlist` / `disabled` (`WECOM_GROUP_POLICY`) |
| `allow_from` / `group_allow_from` | `[]` | DM user IDs / group IDs |
| `groups` | `{}` | Per-group `allow_from`; `"*"` entry is the default; entries case-insensitive, optional `wecom:user:` / `wecom:group:` prefix stripped |
| `stream_keepalive_enabled` | `false` | Keepalive frames to refresh the ~6-minute reply-stream window |
| `stream_keepalive_interval_seconds` | `120` | Keepalive cadence |
| `stream_safe_duration_seconds` | `330` | Stream age after which finalize prefers proactive send |

Env: `WECOM_BOT_ID`, `WECOM_SECRET`, `WECOM_ALLOWED_USERS`, `WECOM_HOME_CHANNEL`.

## Notes

- Native streaming over `msgtype: "stream"` follows the global `streaming.enabled` (off by default); per-platform `display.platforms.wecom.streaming` defaults to `true` but only applies when the global switch is on.
- Outbound limits: text 4000 chars per message; image 10 MB; file 20 MB (absolute); voice 2 MB (AMR only for native voice); video 10 MB. Larger-than-native media under 20 MB is downgraded to a file. Uploads use 512 KB chunks (init, chunks, finish).
- Inbound AES-256-CBC media is decrypted automatically (needs `cryptography`; `hermes pm repair`).
- Reply mode (`aibot_respond_msg`) correlates responses to the inbound request; falls back to proactive `aibot_send_msg` when the context has expired.
- Heartbeat ping every 30 s; reconnect backoff 2, 5, 10, 30, 60 s; dedup window 5 minutes (max 1000 IDs).
- v1.0.0: wecom left Hermes core. Every name stays the same: `WECOM_*` environment variables, the `platforms.wecom` block and the `hermes-wecom` toolset. Plugins are installed per agent; restart the gateway after installing so it serves the platform.
- Upgrading: an agent whose `config.yaml` predates the move (schema stamp `_config_version` below 55, or recorded use at 55) and that already used the platform gets the plugin installed automatically by `hermes update` or on its first start (honours `security.allow_lazy_installs`; once per agent: a later `hermes plugins remove` stays removed). An agent that sets the platform up after upgrading gets nothing installed: Hermes Labs code is installed only when asked, and the agent and gateway print one line naming `hermes plugins install wecom`. If you ran it with settings only in `.env` before upgrading, run that command once. The dashboard and Desktop Channels pages do not offer Hermes Labs platforms in their add list until the plugin is enabled and loaded.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/wecom (pinned to v1.0.0; page body from v0.23.1 core docs, 2026-12-09)

## Related

- [WeCom Callback (Self-Built App)](./wecom-callback.md)
- [Weixin (WeChat)](./weixin.md)
- [Messaging Gateway](./messaging.md)
