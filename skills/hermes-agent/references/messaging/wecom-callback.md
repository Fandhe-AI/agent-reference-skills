# WeCom Callback (Self-Built App)

The WeCom self-built app callback platform (`wecom_callback`) is no longer part of Hermes core (v1.0.0). It ships in the `wecom` Hermes Labs plugin in NousResearch/hermes-labs-plugins (https://github.com/NousResearch/hermes-labs-plugins/tree/main/wecom), together with the WeCom AI Bot mode; the plugin carries the full setup guide. Hermes Labs plugin: built by Nous Research, not supported, and likely not maintained going forward.

## Signature / Usage

```bash
hermes plugins install wecom
```

Plugins are installed per agent: use `hermes -p <profile> plugins install wecom` for another agent. This Hermes Labs plugin is not installed automatically: run the install command before first use and answer yes to the enable prompt (or add `--enable`); run it again to reinstall (for example after `hermes plugins remove`). The rest of this page (variables, config, behaviour) is the pre-plugin core documentation from v0.23.1; the plugin repository now carries the current setup guide. Names stay the same.

```bash
# ~/.hermes/.env
WECOM_CALLBACK_CORP_ID=your-corp-id
WECOM_CALLBACK_CORP_SECRET=your-corp-secret
WECOM_CALLBACK_AGENT_ID=1000002
WECOM_CALLBACK_TOKEN=your-callback-token
WECOM_CALLBACK_ENCODING_AES_KEY=your-43-char-aes-key
WECOM_CALLBACK_PORT=8645
WECOM_CALLBACK_ALLOWED_USERS=user1,user2
```

Callback URL in the WeCom console: `http://YOUR_PUBLIC_IP:8645/wecom/callback` (HTTPS required by WeCom in practice), with the generated Token and EncodingAESKey. Then run `hermes gateway`.

```yaml
platforms:
  wecom_callback:
    enabled: true
    extra:
      host: "0.0.0.0"
      port: 8645
      apps:
        - name: "dept-a"
          corp_id: "ww_corp_a"
          corp_secret: "secret-a"
          agent_id: "1000002"
          token: "token-a"
          encoding_aes_key: "key-a-43-chars..."
```

## Options / Props

`platforms.wecom_callback.extra`:

| Setting | Default | Description |
|---------|---------|-------------|
| `corp_id` / `corp_secret` / `agent_id` / `token` / `encoding_aes_key` | required | App credentials; key is 43 characters |
| `host` | unset (dual-stack) | Bind address (`WECOM_CALLBACK_HOST`) |
| `port` | `8645` | Callback port |
| `path` | `/wecom/callback` | Callback path |
| `apps` | — | Multi-app list; users scoped by `corp_id:user_id` |

Endpoints: `GET /wecom/callback` (URL verification), `POST /wecom/callback` (encrypted messages), `GET /health` (`{"status": "ok"}`). Access: `WECOM_CALLBACK_ALLOWED_USERS` or `WECOM_CALLBACK_ALLOW_ALL_USERS=true`.

## Notes

- Differs from WeCom Bot (WebSocket, works in group chats): this mode is a self-built app.
- Payloads use AES-CBC with SHA1 signature verification, compatible with Tencent's WXBizMsgCrypt SDK; replies go through the proactive API, not the callback response.
- Limitations: no streaming, no typing indicators, text-only input, agent sessions take 3 to 30 minutes, text messages keep only the first 2048 bytes (replies split; CJK about 680 characters per message).
- Signature failures are usually a Token / EncodingAESKey copy error or whitespace around `=` in `.env`. Loopback-bound listeners are unreachable by WeCom: leave `extra.host` unset or front it with a tunnel / reverse proxy.
- v1.0.0: wecom-callback left Hermes core. Every name stays the same: `WECOM_CALLBACK_*` environment variables, the `platforms.wecom_callback` block, the `hermes-wecom-callback` toolset and the default listener port 8645. Plugins are installed per agent; restart the gateway after installing so it serves the platform.
- Upgrading: an agent whose `config.yaml` predates the move (schema stamp `_config_version` below 55, or recorded use at 55) and that already used the platform gets the plugin installed automatically by `hermes update` or on its first start (honours `security.allow_lazy_installs`; once per agent: a later `hermes plugins remove` stays removed). An agent that sets the platform up after upgrading gets nothing installed: Hermes Labs code is installed only when asked, and the agent and gateway print one line naming `hermes plugins install wecom`. If you ran it with settings only in `.env` before upgrading, run that command once. The dashboard and Desktop Channels pages do not offer Hermes Labs platforms in their add list until the plugin is enabled and loaded.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/wecom-callback (pinned to v1.0.0; page body from v0.23.1 core docs, 2026-12-09)

## Related

- [WeCom (Enterprise WeChat)](./wecom.md)
- [Messaging Gateway](./messaging.md)
