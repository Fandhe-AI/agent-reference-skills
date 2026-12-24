# Photon iMessage

Connect Hermes to iMessage through Photon, a managed service handling Apple line allocation. It is a persistent-connection channel (gRPC stream via the `spectrum-ts` SDK in a supervised Node sidecar): no webhook, public URL or signing secret.

## Signature / Usage

```bash
hermes gateway setup                              # pick Photon iMessage
hermes photon setup --phone +15551234567          # device login + project + user + sidecar deps
hermes gateway start
hermes photon status
hermes pairing approve photon <CODE>
```

## Options / Props

| Variable | Default | Notes |
|----------|---------|-------|
| `PHOTON_PROJECT_ID` | from `.env` | Spectrum project id; set by setup |
| `PHOTON_PROJECT_SECRET` | from `.env` | Project secret; set by setup |
| `PHOTON_SIDECAR_PORT` | `8789` | Loopback sidecar port |
| `PHOTON_SIDECAR_AUTOSTART` | `true` | Whether the adapter spawns the sidecar |
| `PHOTON_SIDECAR_DIR` | — | Pin an explicit sidecar location |
| `PHOTON_NODE_BIN` | — | Override the Node executable for the sidecar; must point to Node 24 or later |
| `PHOTON_HOME_CHANNEL` / `PHOTON_HOME_CHANNEL_NAME` | unset | Default space id for cron / notifications |
| `PHOTON_ALLOWED_USERS` | unset | Comma-separated E.164 allowlist (unknown senders then silently ignored) |
| `PHOTON_ALLOW_ALL_USERS` | `false` | Dev only |
| `PHOTON_REQUIRE_MENTION` | `false` | Require a wake word in groups (`gateway.platforms.photon.require_mention`) |
| `PHOTON_MENTION_PATTERNS` | Hermes wake words | JSON list / comma / newline regexes |
| `PHOTON_READ_RECEIPTS` | on | `false` keeps messages at `Delivered` |
| `PHOTON_DASHBOARD_HOST` / `PHOTON_SPECTRUM_HOST` | `app.photon.codes` / `spectrum.photon.codes` | Host overrides |

## Notes

- Free tier uses a shared iMessage line pool (5,000 messages per server per day, 50 new-conversation initiations per shared line per day); a shared line cannot message a number that has not texted it first.
- Requires a Photon account, Node.js 24 or later (Hermes uses its managed Node when available, `hermes pm install node` provisions it, and the adapter can fall back to PATH) and a phone number that can receive iMessage. Credentials go to `~/.hermes/.env`; management metadata to `~/.hermes/auth.json`.
- Inbound attachments are metadata-only; outbound images, voice, video, documents, native polls and message effects are supported.
- Cron / `hermes send` reuse the gateway's sidecar via `<hermes-home>/photon-sidecar.json`, so the gateway must be running.
- Sidecar won't start: check `PHOTON_NODE_BIN`, if set, and that `hermes photon install-sidecar` completed without errors.
- Same mention-gating model as BlueBubbles; the iMessage alternative that needs your own Mac is the BlueBubbles page.
- Source: https://hermesagent.com/docs/user-guide/messaging/photon (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23): sidecar file path

- The sidecar port/token file moved from `<hermes-home>/runtime/photon-sidecar.json` (v0.22.2) to `<hermes-home>/photon-sidecar.json` (v0.23.1). It is written once the sidecar passes its health check and removed when it stops.

## Related

- [BlueBubbles (iMessage)](./bluebubbles.md)
- [Messaging Gateway](./messaging.md)
