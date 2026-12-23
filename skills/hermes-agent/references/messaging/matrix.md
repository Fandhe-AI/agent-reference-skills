# Matrix

Hermes Agent connects to any Matrix homeserver (Synapse, Conduit, Dendrite, matrix.org) via the `mautrix` Python SDK, with threads, reactions-based approvals, native voice messages and optional end-to-end encryption.

## Signature / Usage

```bash
# ~/.hermes/.env  (access-token login)
MATRIX_HOMESERVER=https://matrix.example.org
MATRIX_ACCESS_TOKEN=***
MATRIX_ALLOWED_USERS=@alice:matrix.example.org
MATRIX_ALLOWED_ROOMS=!abc123:matrix.example.org

# or password login
# MATRIX_USER_ID=@hermes:matrix.example.org
# MATRIX_PASSWORD=***
```

```bash
hermes gateway setup    # select Matrix
hermes gateway
```

## Options / Props

| Name | Default | Description |
|------|---------|-------------|
| `MATRIX_HOMESERVER` | required | Homeserver URL (with `https://`, no trailing slash) |
| `MATRIX_ACCESS_TOKEN` / `MATRIX_USER_ID` + `MATRIX_PASSWORD` | required (one form) | Authentication |
| `MATRIX_ALLOWED_USERS` / `matrix.allowed_users` | — | Allowed `@user:server` IDs |
| `MATRIX_ALLOWED_ROOMS` / `matrix.allowed_rooms` | — | Allowed room internal IDs (`!...`); DMs exempt |
| `MATRIX_REQUIRE_MENTION` | `true` | Require @mention in rooms |
| `MATRIX_FREE_RESPONSE_ROOMS` | — | Rooms exempt from mention requirement |
| `MATRIX_IGNORE_USER_PATTERNS` | — | Regexes for bridge ghost users (e.g. `^@telegram_`) |
| `MATRIX_PROCESS_NOTICES` | `false` | Process `m.notice` events |
| `MATRIX_SESSION_SCOPE` | `auto` | `auto` / `room` / `thread` |
| `MATRIX_AUTO_THREAD` | `true` | Auto-create thread per response in rooms |
| `MATRIX_DM_AUTO_THREAD` | `false` | Auto-thread DM messages |
| `MATRIX_DM_MENTION_THREADS` | `false` | Thread when @mentioned in a DM |
| `MATRIX_REACTIONS` | `true` | Lifecycle reactions 👀 / ✅ / ❌ |
| `MATRIX_ALLOW_ROOM_MENTIONS` | `false` | Permit `@room` notifications |
| `matrix.max_message_length` | `15000` | Outbound chunk size in UTF-8 bytes (also max) |
| `MATRIX_E2EE_MODE` | — | `off` / `optional` / `required` (`MATRIX_ENCRYPTION=true` still means required) |
| `MATRIX_RECOVERY_KEY` / `MATRIX_RECOVERY_KEY_OUTPUT_FILE` | — | Cross-signing self-sign on startup / write generated key once (mode 0600) |
| `MATRIX_MAX_MEDIA_BYTES` | `104857600` | Media size cap; only `mxc://` URIs accepted |
| `MATRIX_APPROVAL_REQUIRE_SENDER` | requester-bound | `false` lets any authorized user operate approval / model pickers |
| `MATRIX_HOME_ROOM` | — | Home room (`/sethome`) |
| `GATEWAY_PROXY_URL` / `GATEWAY_PROXY_KEY` / `gateway.proxy_url` | — | Proxy mode: forward to a remote Hermes API server |

## Notes

- Rooms with 2 or fewer joined members are classified as DMs and bypass `MATRIX_ALLOWED_ROOMS`, `MATRIX_REQUIRE_MENTION` and `MATRIX_FREE_RESPONSE_ROOMS`.
- If your client reserves `/`, use `!command` (e.g. `!help`, `!model`, `!stop`; v1.0 docs use `!help` where v0.23 showed `!commands`); only known commands are normalized.
- Reaction controls: ✅ approve once, ♾️ approve always, ❌ deny, number reactions for `/model`. LaTeX `$...$` / `$$...$$` sent as `data-mx-maths`.
- E2EE needs `libolm` plus the `matrix-e2ee` extra (`hermes pm install --extra matrix-e2ee`; v1.0: the plain `matrix` extra never resolves `python-olm`; `python-olm` ships wheels only for Linux on Python 3.11/3.12, elsewhere it compiles libolm and needs `cmake` and a C++ compiler; with E2EE `optional` / `required` the gateway installs it on connect and `hermes update` adds it); crypto store in `~/.hermes/platforms/matrix/store/`. Deleting `crypto.db` leaves stale one-time keys server-side: generate a new access token (fresh device ID), clear the store, set `MATRIX_RECOVERY_KEY`, then `/discardsession` in Element.
- On macOS/Windows run the adapter in a Linux container in proxy mode: host enables `API_SERVER_ENABLED=true`, `API_SERVER_KEY`, `API_SERVER_HOST=0.0.0.0` (port 8642); container sets `GATEWAY_PROXY_URL` + `GATEWAY_PROXY_KEY`. v1 limitations: tool progress and approval prompts are not relayed.
- A host clock ahead of real time causes all events to be dropped as "too old" (5-second startup-grace filter); sync with NTP.
- `/resume` will not resume a named session from another room unless `/resume --cross-room <session name>`.
- Outgoing voice is tagged `org.matrix.msc3245.voice`; an audio file attached via `MEDIA:` without `[[audio_as_voice]]` is sent as a plain `m.audio`.
- Set both user and room allowlists for private deployments; without them anyone reaching the bot in a joined room can trigger an agent turn.
- v1.0 E2EE failure modes: if `mautrix[encryption]` (the `[matrix-e2ee]` extra) cannot be installed or `libolm` is missing, `optional` mode falls back to a plain (unencrypted) client with a warning, and `required` mode refuses to start the Matrix adapter with an error. With `MATRIX_E2EE_MODE=off` (default) nothing is installed and no warning is logged.
- Processed `m.notice` events count as bot messages: they use the gateway's bot loop guard and never get a pairing reply, and a notice sender still needs `MATRIX_ALLOWED_USERS` (or another human rung). By default, after Hermes answers a notice sender, that sender's next notice gets no reply until someone sends a regular message in the room or the room has gone 10 minutes without a notice; set `gateway.bot_loop_guard.bot_replies_expect_reply: true` for back-and-forth (still capped at `max_hops`, default 4).
- Messages sent while the gateway is offline (v1.0): startup drops old events by default and logs one WARNING per connect with the count and age range. Opt in to catch-up with `platforms.matrix.extra.catch_up_window_seconds` (seconds, clamped to 0-86400, default `0`; e.g. `3600`). On restart a saved per-agent sync cursor makes the newest 20 old messages per room within the window eligible, up to 100 overall; room, ignore-pattern and mention rules still apply. The first start has no cursor and does not replay history; your account's own messages and rooms you joined or rejoined at or after the bound are excluded. Limited timelines after long downtime are logged, not recovered. The cursor is saved before dispatch, so a crash mid-batch loses rather than duplicates messages. Only the gateway advances the cursor (cron delivery or `hermes send` while it is stopped does not). Catch-up does not fix clock skew.
- The bot keeps following a thread it replied in; set `MATRIX_THREAD_REQUIRE_MENTION=true` (or `platforms.matrix.extra.thread_require_mention`) to require a mention there too (free-response rooms exempt).
- Source: https://hermesagent.com/docs/user-guide/messaging/matrix (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

## Related

- [Messaging Gateway](./messaging.md)
- [Mattermost](./mattermost.md)
