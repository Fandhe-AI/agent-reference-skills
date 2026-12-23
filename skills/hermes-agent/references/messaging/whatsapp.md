# WhatsApp

Hermes connects to WhatsApp through a built-in Baileys bridge that emulates a WhatsApp Web session (not the official Business API). No Meta developer account is needed.

## Signature / Usage

```bash
# ~/.hermes/.env
WHATSAPP_ENABLED=true
WHATSAPP_MODE=bot                          # "bot" or "self-chat"
WHATSAPP_ALLOWED_USERS=15551234567         # country code, no +; or * to allow everyone
# WHATSAPP_ALLOW_ALL_USERS=true            # same effect as *
```

```bash
hermes whatsapp     # wizard: choose mode, install bridge deps, scan QR (Settings -> Linked Devices -> Link a Device)
hermes gateway
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `WHATSAPP_ENABLED` | env | Enable the adapter |
| `WHATSAPP_MODE` | `bot` (recommended, dedicated number) / `self-chat` (default) | Operating mode |
| `WHATSAPP_ALLOWED_USERS` | env | Phone numbers (country code, no `+`) or `*` |
| `WHATSAPP_ALLOW_ALL_USERS` | env (default `false`) | Allow all senders |
| `WHATSAPP_DM_POLICY` | env (default `pairing`) | DM admission policy |
| `WHATSAPP_GROUP_POLICY` / `whatsapp.group_policy` | `pairing` (default, forwards nothing) / `allowlist` / `open` | Group gating |
| `WHATSAPP_GROUP_ALLOWED_USERS` / `whatsapp.group_allow_from` | group JIDs | Groups admitted by `allowlist`, e.g. `120363001234567890@g.us` (`WHATSAPP_GROUP_ALLOW_FROM` is accepted too) |
| `WHATSAPP_REQUIRE_MENTION` / `whatsapp.require_mention` | bool (default `false`) | In groups, answer only @mentions, replies to the bot, or slash commands such as `/help` |
| `WHATSAPP_FREE_RESPONSE_CHATS` / `free_response_chats` | group JIDs | Groups exempt from the mention requirement |
| `WHATSAPP_MENTION_PATTERNS` / `mention_patterns` | list (env: JSON array) | Regex wake words for groups |
| `whatsapp.unauthorized_dm_behavior` | `pair` / `ignore` | `ignore` keeps a private number silent |
| `WHATSAPP_REPLY_PREFIX` / `whatsapp.reply_prefix` | string | Header on replies (default `☤ **Hermes Agent**`; empty disables) |
| `WHATSAPP_SEND_READ_RECEIPTS` / `whatsapp.send_read_receipts` | bool (default `false`) | Mark accepted inbound messages read |
| `WHATSAPP_WEB_VERSION` / `whatsapp.web_version` | string (default automatic) | Pin the WhatsApp Web build |
| `WHATSAPP_FORWARD_OWNER_MESSAGES` | env (default `false`) | Bot mode: forward messages you type from the linked phone in allowlisted chats to Hermes as owner messages, instead of dropping them |
| `WHATSAPP_MAX_MESSAGE_LENGTH` | env (default `4096`) | Characters per outgoing chunk |
| `WHATSAPP_CHUNK_DELAY_MS` | env (default `300`) | Delay between chunks of a long reply |
| `WHATSAPP_SEND_TIMEOUT_MS` | env (default `60000`) | Per-message send timeout in the bridge |
| `WHATSAPP_NPM_INSTALL_TIMEOUT` | env (default `300`) | Seconds allowed for the bridge's first `npm install` |
| `platforms.whatsapp.extra.bridge_port` | int | Bridge port (launch agent 3000; secondaries pick 3001-3999) |
| `gateway.platforms.whatsapp.extra.text_batch_delay_seconds` | float (default 0.3, max 2.0) | Debounce quiet period; `0` disables batching. Messages are buffered per sender within the same chat |
| `gateway.platforms.whatsapp.extra.text_batch_split_delay_seconds` | float (default 1.0, max 4.0) | Extended delay near split threshold |
| `WHATSAPP_DEBUG` | env (default `false`) | `true` logs raw message events to `bridge.log` |

## Notes

- Unofficial API: small risk of account restriction. Use a dedicated number, do not send bulk or unsolicited messages.
- Requires Node.js v20+ and npm (v0.22.2 said v18+). Ordinary QR pairing needs no browser; accounts that require passkey verification also need an installed Chrome or Edge browser with access to that account's passkey.
- Passkey accounts (v0.23): if WhatsApp requests a passkey after the QR scan, run `hermes whatsapp --passkey-browser "/absolute/path/to/browser"` (placeholder path; use your real Chrome or Edge executable). Setup opens WhatsApp Web in a temporary browser window (no regular profile or password manager), you approve with your passkey and compare any confirmation code with your phone; Hermes enables WhatsApp only after pairing succeeds. Needs an interactive terminal and a graphical browser on the setup machine; not available through dashboard onboarding or headless SSH. Phone and OS passkey availability and real-account acceptance still need end-to-end validation per the docs.
- Delivery and read status of messages Hermes sends is logged to `gateway.log`, one line per status change (`server_ack`, `delivered`, `read`, `played`, or `error` with WhatsApp's error code; in groups one line per recipient with `recipient=`). Messages typed by a person on the linked phone are not logged.
- Session lives in `~/.hermes/platforms/whatsapp/session` (full account credentials; `chmod 700`, never commit). Re-pair with `hermes whatsapp`.
- Multiple profiles: `hermes -p work whatsapp` pairs a secondary; give each gateway-per-profile a distinct `bridge_port` and keep `session_path` distinct. Failures: `whatsapp_unpaired`, `whatsapp_bridge_foreign_session`, `whatsapp_bridge_unresponsive`.
- Responses split at 4,096 characters; Markdown converted (`**bold**` -> `*bold*`, `# Heading` -> `*Heading*`, links -> `text (url)`).
- Voice in: `.ogg` opus transcribed by STT; voice out: MP3 attachments. Native polls (clarify-as-poll; never for approvals) and location pins supported in bot mode.
- For a stable business bot see the Cloud API page (official Meta path, needs a public webhook URL).
- Group senders are checked like any other gateway principal: with `WHATSAPP_ALLOWED_USERS` set, a participant must be on it (or paired); with no sender allowlist, `allowlist` admits every participant of a listed group, while `open` still needs the participant paired or `WHATSAPP_ALLOW_ALL_USERS=true`.
- `hermes send --to whatsapp:<group>@g.us --mention <number> "@<number> ..."` mentions group participants natively: repeat `--mention` for each person (a phone number or participant JID) and include the matching `@<number>` near the start of the text. `--mention` works only for WhatsApp targets.
- Source: https://hermesagent.com/docs/user-guide/messaging/whatsapp (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Changes in v1.0.0 (from v0.23.1)

- A 405 reconnect loop means WhatsApp refused the WhatsApp Web build, not that the account logged out; do not re-pair for it. Update Hermes first (`hermes update`).
- WhatsApp Web version: the bridge looks the build up on every connect (Baileys' published version and web.whatsapp.com, newest wins; falls back to the newest build seen in this run, then to the build bundled with Baileys). On a 405 it backs off from 3 s up to 5 minutes, logs the build and its source to `bridge.log`, and `/health` reports `waVersion`, `waVersionSource` and `versionRefusals`. Pairing stops at once with the close code. Emergency pin in the agent's `config.yaml` (three dot-separated numbers; `""` or absent = automatic; the pin wins over lookups; a value under `platforms.whatsapp.extra` wins over other locations; a malformed value stops the connection with status `whatsapp_web_version_invalid`; takes effect after `hermes gateway restart` or the next pairing run; remove it once automatic resolution works again):

```yaml
# ~/.hermes/config.yaml (or ~/.hermes/profiles/<name>/config.yaml)
whatsapp:
  web_version: "2.3000.1023456789"   # three dot-separated numbers; "" or absent = automatic
```

- Bridge adoption: a bridge left running by a crashed gateway is adopted only when it was started with the settings this gateway would use (DM and group policy, allowlists, mode, reply prefix, read receipts, other bridge settings, and the bridge's `package.json`); otherwise it is restarted without re-pairing (one started by an older Hermes is restarted once). Changing any bridge setting (including `web_version`, debug, owner-message forwarding, message length, chunk delay, send timeout, media cache directories) restarts the bridge on the next connection without re-pairing.
- Bridge API authentication: the bridge (loopback only) requires a bearer token on every route, read from `platforms/whatsapp/session/.bridge-token` (owner-only, created by the gateway on first start; every newly spawned bridge gets a fresh secret). The gateway adopts a running bridge only after it proves it holds the secret via `GET /auth-proof`; a listener that fails the proof is never stopped by port, and once this session's bridge was stopped by its pidfile a listener still holding the port fails WhatsApp with `whatsapp_bridge_foreign_session`. Cron and `hermes send` read the same file and never create it (`No WhatsApp bridge token` until the gateway has started the session). A bridge launched by hand without `HERMES_WHATSAPP_BRIDGE_TOKEN` refuses to serve.
- Wake words: regex wake words go in `mention_patterns`; a captionless voice note matches them only with `voice_mention_patterns: true` (transcribed first; off by default because every unaddressed group voice note then goes to your STT provider; the turn reuses the transcript).
- The session directory stays owner-only (`0700`) and the bridge writes its key files and `bridge.log` (which carries QR pairing payloads) as `0600`; managed (NixOS/systemd) installs and containers keep the modes their umask or mount sets.
- Customer-facing bot: if the bot number answers customers (`WHATSAPP_ALLOWED_USERS=*`, `WHATSAPP_ALLOW_ALL_USERS=true`, or a customer list), set `display.platforms.whatsapp.tool_progress` to `"off"` (default `new`) and `interim_assistant_messages: false` (default `true`), set a home channel to your own operator chat (`platforms.whatsapp.home_channel` with `platform` and `chat_id`, or `WHATSAPP_HOME_CHANNEL`; otherwise every new session's first message gets a `/sethome` prompt and anyone running `/sethome` takes over cron delivery), and set `extra.allow_admin_from` / `group_allow_admin_from` so customers keep only `/help` and `/whoami` (plus `user_allowed_commands`); send `/whoami` from your phone for the exact ID. `hermes whatsapp` warns when bot mode allows everyone and no home channel is set.
- Troubleshooting additions: pairing that stops with "WhatsApp closed the connection before linking (405 ...)" means WhatsApp rejected this build (rerun `hermes whatsapp`, `hermes update`, or pin `whatsapp.web_version`); `bridge.log` repeating "WhatsApp refused WhatsApp Web ... (405 ...)" means the session is fine, do not re-pair; "WhatsApp cannot decrypt incoming messages ... (Bad MAC)" means the paired session no longer decrypts (dashboard shows `retrying`, `/health` reports `healthy: false` with a `decrypt` block): re-pair from the dashboard or `hermes whatsapp`. Re-pair after bridge crashes only if the log says the session logged out.
- Terminology: the docs now say "agent" for "profile" (section "Multiple agents"; the launch agent uses bridge port 3000, secondaries pick the first free port in 3001-3999).

## Related

- [WhatsApp Business (Cloud API)](./whatsapp-cloud.md)
- [Messaging Gateway](./messaging.md)
