# Weixin (WeChat)

The Weixin gateway platform is no longer part of Hermes core (v1.0.0). It ships as the official `weixin` plugin in NousResearch/hermes-official-plugins (https://github.com/NousResearch/hermes-official-plugins/tree/main/weixin), installed automatically on every Hermes home; the plugin repository has the full guide (access policies, media, context tokens, troubleshooting).

## Signature / Usage

```bash
hermes plugins install weixin
```

Plugins are installed per agent: use `hermes -p <profile> plugins install weixin` for another agent. This official plugin is installed automatically on every Hermes home; run the install command only to reinstall it (for example after `hermes plugins remove`). The rest of this page (variables, config, behaviour) is the pre-plugin core documentation from v0.23.1; the plugin repository now carries the current setup guide. Names stay the same.

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['messaging'], explicit=True)"
hermes gateway setup     # select Weixin; scan the QR code with WeChat and confirm on the phone
```

```bash
# ~/.hermes/.env
WEIXIN_ACCOUNT_ID=your-account-id
WEIXIN_DM_POLICY=open
WEIXIN_ALLOWED_USERS=user_id_1,user_id_2
WEIXIN_HOME_CHANNEL=chat_id
```

```bash
hermes gateway
```

## Options / Props

`platforms.weixin.extra` / env:

| Key / Variable | Default | Description |
|----------------|---------|-------------|
| `account_id` / `WEIXIN_ACCOUNT_ID` | required | iLink Bot account ID |
| `token` / `WEIXIN_TOKEN` | required | Auto-saved from QR login (`~/.hermes/weixin/accounts/`) |
| `base_url` / `WEIXIN_BASE_URL` | `https://ilinkai.weixin.qq.com` | iLink API |
| `cdn_base_url` / `WEIXIN_CDN_BASE_URL` | `https://novac2c.cdn.weixin.qq.com/c2c` | Media CDN |
| `dm_policy` / `WEIXIN_DM_POLICY` | `open` | `open` / `allowlist` / `disabled` / `pairing` |
| `group_policy` / `WEIXIN_GROUP_POLICY` | `disabled` | `open` / `allowlist` / `disabled` |
| `allow_from` / `WEIXIN_ALLOWED_USERS` | — | DM user IDs |
| `group_allow_from` / `WEIXIN_GROUP_ALLOWED_USERS` | — | Group chat IDs (not member user IDs, despite the name) |
| `split_multiline_messages` / `WEIXIN_SPLIT_MULTILINE_MESSAGES` | `false` | Legacy multi-line splitting |
| `text_batch_delay_seconds` | `0.3` (max 2.0) | Debounce for rapid texts; `0` disables |
| `text_batch_split_delay_seconds` | `1.0` (max 4.0) | Extended flush delay |
| `WEIXIN_HOME_CHANNEL` / `WEIXIN_HOME_CHANNEL_NAME` | — / `Home` | Cron target |
| `WEIXIN_ALLOW_ALL_USERS` | — | Gateway-level allow-all |

## Notes

- QR login connects an iLink bot identity (e.g. `...@im.bot`), not a scriptable personal account: ordinary WeChat groups usually cannot be joined and group events are typically not delivered, so group policy often has no effect; the gateway warns at startup if `WEIXIN_GROUP_POLICY` is not `disabled`. Allowed users must message the iLink bot identity itself, and `WEIXIN_ALLOWED_USERS` is only an inbound filter.
- Media goes through an AES-128-ECB encrypted CDN (needs `cryptography`); outbound uploads use `getuploadurl`. Messages up to 4000 characters stay one bubble; Markdown is preserved.
- `context_token` per peer is persisted in `<account_id>.context-tokens.json`. Proactive sends with a stale token are retried once without it; fresh pairs need the user to message first.
- Long-poll `getupdates` with a 35 s timeout; session expired `errcode=-14` pauses 10 minutes (re-run setup). Only one gateway can use a token at a time. Dedup window 5 minutes. Outbound media URLs are SSRF-checked.
- Adapted: prefixed `cd ~/.hermes/hermes-agent &&` (as in the upstream ACP / DingTalk / SMS pages) because `pm` lives in the Hermes install checkout.
- v1.0.0: weixin left Hermes core. Every name stays the same: `WEIXIN_*` environment variables, the `platforms.weixin` block, the saved accounts under `weixin/accounts/` and the `hermes-weixin` toolset. Plugins are installed per agent; restart the gateway after installing so it serves the platform.
- Upgrading: `hermes update`, or the first start of each agent, installs the plugin from the catalog (honours `security.allow_lazy_installs`; once per agent: a later `hermes plugins remove weixin` stays removed); existing credentials, access policies and home channels keep working.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/weixin (pinned to v1.0.0; page body from v0.23.1 core docs, 2026-12-09)

## Related

- [WeCom (Enterprise WeChat)](./wecom.md)
- [QQ Bot](./qqbot.md)
- [Messaging Gateway](./messaging.md)
