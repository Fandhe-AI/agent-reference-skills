# BlueBubbles (iMessage)

Connect Hermes to Apple iMessage through BlueBubbles, a free open-source macOS server. Inbound arrives via a webhook that Hermes registers itself; outbound uses the BlueBubbles REST API.

## Signature / Usage

```bash
# ~/.hermes/.env
BLUEBUBBLES_SERVER_URL=http://192.168.1.10:1234
BLUEBUBBLES_PASSWORD=your-server-password
```

```bash
hermes gateway setup     # select BlueBubbles (iMessage)
hermes gateway run
hermes pairing approve bluebubbles <CODE>
```

## Options / Props

| Variable | Default | Description |
|----------|---------|-------------|
| `BLUEBUBBLES_SERVER_URL` | required | BlueBubbles server URL (Settings -> API) |
| `BLUEBUBBLES_PASSWORD` | required | Server password |
| `BLUEBUBBLES_WEBHOOK_HOST` | `127.0.0.1` | Webhook listener bind address |
| `BLUEBUBBLES_WEBHOOK_PORT` | `8645` | Webhook listener port |
| `BLUEBUBBLES_WEBHOOK_PATH` | `/bluebubbles-webhook` | Webhook path |
| `BLUEBUBBLES_WEBHOOK_URL` / `platforms.bluebubbles.extra.webhook_url` | built from host/port/path | Callback URL registered with BlueBubbles instead of the built one (e.g. HTTPS via a TLS proxy or tunnel) |
| `BLUEBUBBLES_HOME_CHANNEL` | — | Phone/email for cron delivery |
| `BLUEBUBBLES_ALLOWED_USERS` | — | Comma-separated authorized users |
| `BLUEBUBBLES_ALLOW_ALL_USERS` | `false` | Allow all users |
| `BLUEBUBBLES_REQUIRE_MENTION` | `false` | Require a mention pattern in group chats |
| `BLUEBUBBLES_MENTION_PATTERNS` | Hermes wake words | JSON array / newline / comma-separated regexes |
| `BLUEBUBBLES_SEND_READ_RECEIPTS` / `platforms.bluebubbles.extra.send_read_receipts` | `true` | Mark incoming messages as read once Hermes picks them up (needs Private API) |
| `platforms.bluebubbles.extra.require_mention` / `mention_patterns` | — | YAML equivalents for group mention gating |

## Notes

- Requires an always-on Mac with Messages.app signed in and BlueBubbles Server v1.0.0+.
- Two URLs point in opposite directions: `BLUEBUBBLES_SERVER_URL` (Hermes calls BlueBubbles) and the webhook (BlueBubbles POSTs to Hermes). Hermes registers the `new-message` / `updated-message` webhook itself via `/api/v1/webhook` and removes it on clean shutdown. The registered URL authenticates inbound events with a callback token derived from the server password (`?password=…`); the password itself is never put in the URL, and on connect Hermes removes any older registration whose URL still carries it. If on different machines, set `BLUEBUBBLES_WEBHOOK_HOST` to an address the Mac can reach.
- BlueBubbles calls the webhook over plain HTTP unless you give it an HTTPS address. When the two machines are not on a private link (same host, VPN or Tailscale), put the listener behind a TLS reverse proxy or tunnel and set `BLUEBUBBLES_WEBHOOK_URL` to the public HTTPS callback (e.g. `https://hermes.example.com/bluebubbles-webhook`). Hermes logs a warning on connect when the callback it registers is plain `http` to a non-loopback host.
- For a secondary profile on a shared listener, the proxy must forward to `/p/<profile>/<webhook_path>`, e.g. `https://hermes.example.com/p/work/bluebubbles-webhook` for the `work` profile if the proxy preserves the path.
- Setup does not write `platforms.bluebubbles.enabled`; an explicit `enabled: false` wins over credentials (`hermes config get platforms.bluebubbles.enabled`).
- Private API helper is required for tapback reactions, typing indicators, read receipts and creating chats by address; basic text and media work without it unless the Mac is at the login screen or on another user session.
- Markdown is stripped to plain text. Chats can be addressed by email or phone number.
- Home channel set during unreliable sending can cause "Recovered reply" repeats; leave empty until sending is reliable.
- Source: https://hermesagent.com/docs/user-guide/messaging/bluebubbles (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

## Related

- [Messaging Gateway](./messaging.md)
- [Photon iMessage](./photon.md)
