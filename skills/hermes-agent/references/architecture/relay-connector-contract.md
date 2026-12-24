# Relay Connector Contract (v1, experimental)

Wire contract between the Hermes gateway relay adapter (`gateway/relay/`) and an external connector. The gateway dials out to the connector, receives a `CapabilityDescriptor`, then exchanges normalized `MessageEvent`s and outbound actions over that WebSocket. The gateway never learns which platform is behind it. The contract may change without a deprecation cycle while experimental; changes are additive, gated by `contract_version` (currently `1`).

## Signature / Usage

```text
gateway connects -> handshake() -> connector returns CapabilityDescriptor
connector -> gateway: inbound / interrupt_inbound / passthrough_forward frames
gateway -> connector: outbound action ops
```

```bash
hermes gateway enroll --wake-url <url>
```

```yaml
platforms:
  relay:
    extra:
      slack:
        reply_in_thread: true   # default
```

## Options / Props

### CapabilityDescriptor

Required: `contract_version`, `platform`, `label`, `max_message_length` (0 means 4096), `supports_draft_streaming`, `supports_edit`, `supports_threads`, `markdown_dialect`, `len_unit` (`chars` or `utf16`). Optional: `emoji`, `platform_hint`, `pii_safe`, `supports_context`, `supports_inchannel_continuable`, `supports_block_formatting`, `supported_ops`. Without `supported_ops` only `send`, `edit`, `typing` and `follow_up` are assumed. The gateway ignores unknown fields.

### Outbound ops

| `op` | Purpose |
| --- | --- |
| `send`, `edit`, `typing` | Text delivery; an empty-string `typing` `content` clears the Slack status |
| `follow_up` | Use a connector-held capability by naming `session_key` and `kind`, never a token |
| `send_media` | Media by reference (`image`, `voice`, `audio`, `video`, `document`), size cap 25 MB |
| `prompt` | Native buttons for approvals, confirms and clarify pickers |
| `react` | Add or remove the bot's reaction; best-effort, never fails a turn |
| `thread_create`, `thread_rename` | Handoff threads and topics; `only_if_current_name` avoids overwriting a human rename |

`get_chat_info(chat_id)` returns at least `{name, type}`.

### Management routes (connector side)

| Route | Purpose |
| --- | --- |
| `POST /manage/link` | One-time code; the user DMs `/link <code>` to the shared bot to bind an account |
| `POST /manage/scope`, `/manage/scope/release` | Claim or release a `(guild, channel)` scope |
| `POST /manage/principal` | `owner-only`, `allow-list` or `any` |
| `POST /manage/dm-default` | DM default instance |
| `POST /relay/policy` | The only one the gateway calls: `requireAddress`, `freeResponseScopes`, `allowOtherBots` |

### Gateway-side Slack controls (`platforms.relay.extra.slack`)

`reply_in_thread` (default `true`; `false` gives one flat rolling DM session) and `dm_top_level_threads_as_sessions` (default `true`). Changes apply on gateway restart.

## Notes

- Session keys come from `SessionSource`; `scope_id` (Discord guild, Slack workspace) is required for isolation, or two servers can collide into one session. `guild_id` is a legacy alias the connector no longer reads.
- Inbound arrives over the gateway's own outbound WebSocket, so the gateway needs no inbound port. The relay plane carries no platform secrets: the connector verifies signatures, decrypts and strips shared-bot capabilities at the edge, and the gateway re-validates nothing.
- The WebSocket upgrade is authenticated with a per-gateway secret (`hermes gateway enroll`, HMAC-SHA256). A mismatch or revocation closes with `4401`; after a successful handshake that is terminal and the platform is reported disabled.
- Reconnects use full-jitter backoff from a 5 s window doubling to 60 s; `1013` skips one rung. Frames are never replayed after a write attempt.
- A `send` result has no partial-delivery field, so an approval card with a shortened preview is preceded by the full command only when it fits one message; otherwise the card is Deny-only.
- Delivery to a shared bot is per instance and fail-closed: a message from an unlinked author reaches no instance.
- Scale-to-zero primitives: `going_idle` / `going_idle_ack` / `inbound_ack` buffer and drain inbound, and a buffered event pokes the registered wake URL with a payload-free GET (best-effort, rate-limited). Suspend only when every messaging connection is relay-fronted.
- Source: https://hermesagent.com/docs/developer-guide/relay-connector-contract (v1.0.8, retrieved 2026-12-24; condensed)

## Related

- [Gateway internals](./gateway-internals.md)
- [Chronos managed-cron contract](./chronos-managed-cron-contract.md)
