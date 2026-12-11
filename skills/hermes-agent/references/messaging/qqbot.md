# QQ Bot

The QQ Bot gateway platform (Official QQ Bot API v2: C2C, group @-mentions, guild and direct messages, voice transcription) is no longer part of Hermes core (v1.0.0). It ships as the official `qqbot` plugin in NousResearch/hermes-official-plugins (https://github.com/NousResearch/hermes-official-plugins/tree/main/qqbot), installed automatically on every Hermes home and idle until `QQ_APP_ID` and `QQ_CLIENT_SECRET` are set; the plugin carries the full setup guide.

## Signature / Usage

```bash
hermes plugins install qqbot
```

Plugins are installed per agent: use `hermes -p <profile> plugins install qqbot` for another agent. This official plugin is installed automatically on every Hermes home; run the install command only to reinstall it (for example after `hermes plugins remove`). The rest of this page (variables, config, behaviour) is the pre-plugin core documentation from v0.23.1; the plugin repository now carries the current setup guide. Names stay the same.

```bash
# ~/.hermes/.env
QQ_APP_ID=your-app-id
QQ_CLIENT_SECRET=your-app-secret
```

```bash
hermes gateway setup    # select QQ Bot
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['messaging'], explicit=True)"
```

```yaml
platforms:
  qqbot:
    enabled: true
    extra:
      markdown_support: true
      dm_policy: "open"          # open | allowlist | disabled
      group_policy: "open"       # open | allowlist | disabled
      stt:
        provider: "zai"
        baseUrl: "https://open.bigmodel.cn/api/coding/paas/v4"
        model: "glm-asr"
        timeout: 60
```

## Options / Props

| Variable | Default | Description |
|----------|---------|-------------|
| `QQ_APP_ID` / `QQ_CLIENT_SECRET` | required | App ID / secret from q.qq.com |
| `QQBOT_HOME_CHANNEL` / `QQBOT_HOME_CHANNEL_NAME` | — / `Home` | Cron / notification OpenID |
| `QQ_ALLOWED_USERS` | open | User OpenIDs for DM access |
| `QQ_GROUP_ALLOWED_USERS` | — | Group OpenIDs |
| `QQ_ALLOW_ALL_USERS` | `false` | Allow all DMs |
| `QQ_PORTAL_HOST` | `q.qq.com` | `sandbox.q.qq.com` for sandbox routing |
| `QQ_STT_API_KEY` | — | STT provider key |
| `QQ_STT_MODEL` | `glm-asr` | STT model |
| `platforms.qqbot.extra.stt.baseUrl` | — | STT base URL (`QQ_STT_BASE_URL` is not read directly) |
| `extra.markdown_support` | — | QQ markdown (`msg_type 2`); config-only |
| `extra.dm_policy` / `group_policy` / `allow_from` / `group_allow_from` | — | Access policy |

## Notes

- Enable the C2C, Group @-messages and Guild messages intents at q.qq.com; sandbox bots only receive from the sandbox test channel.
- Voice: QQ's built-in ASR (`asr_refer_text`) is tried first, then an OpenAI-compatible STT provider (Zhipu GLM `zai` default, or OpenAI Whisper).
- Group messages need an @mention; check `QQ_ALLOWED_USERS` when DMs are restricted.
- Adapted: prefixed `cd ~/.hermes/hermes-agent &&` (as in the upstream ACP / DingTalk / SMS pages) because `pm` lives in the Hermes install checkout.
- v1.0.0: QQ Bot left Hermes core. Every name stays the same: `QQ_*` / `QQBOT_*` environment variables, the `platforms.qqbot` block, the `qqbot` platform name and the `hermes-qqbot` toolset. Plugins are installed per agent; restart the gateway after installing so it serves the platform.
- Upgrading: `hermes update`, or the first start of each agent, installs the plugin from the catalog (honours `security.allow_lazy_installs`; once per agent: a later `hermes plugins remove qqbot` stays removed); existing credentials, access policies and home channels keep working.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/qqbot (pinned to v1.0.0; page body from v0.23.1 core docs, 2026-12-09)

## Related

- [Messaging Gateway](./messaging.md)
- [Weixin (WeChat)](./weixin.md)
