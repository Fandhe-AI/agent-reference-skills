---
source: https://docs.slack.dev/ai/openshell-slack-admin-bridge
---

# OpenShell Slack Admin Bridge

A sample that routes OpenShell sandbox network-egress approval requests to Slack admins.

## Signature / Usage

```bash
cp .env.example .env
cp config/admins.example.yaml config/admins.yaml
```

```bash
npm install
npm run dev          # watch mode against a real gateway
npm start            # compiled (after npm run build)
```

Mock gateway testing:

```bash
# Terminal 1: mock gateway (insecure loopback)
npm run dev:mock

# Terminal 2: bridge pointed at the mock
#   set these in .env first:
#   OPENSHELL_GATEWAY_URL=127.0.0.1:17670
#   OPENSHELL_USE_TLS=false
npm run dev
```

## Options / Props

| Setting | Description |
| --- | --- |
| Slack app | Socket Mode, single bot scope `chat:write`; app token with `connections:write` |
| `mtls` auth (single-host default) | `OPENSHELL_CA_CERT`, `OPENSHELL_CLIENT_CERT`, `OPENSHELL_CLIENT_KEY` |
| `bearer` auth (Docker, Helm, Kubernetes) | `OPENSHELL_BEARER_TOKEN` or `OPENSHELL_BEARER_TOKEN_FILE` |
| `CAPTURE_SOURCES` | Comma-separated `file`, `http`; empty disables audit capture |
| `routing.audit_channel` | Must differ from every approval channel |
| `CAPTURE_FILE_PATH` / `CAPTURE_FILE_OFFSET_STATE` | `file` source path (glob allowed) and offset persistence |
| `CAPTURE_RECEIVER_TOKEN` | Required bearer for the `http` receiver |
| `CAPTURE_RECEIVER_BIND` | Default `0.0.0.0:8090` |
| `CAPTURE_RECEIVER_TLS_CERT` / `CAPTURE_RECEIVER_TLS_KEY` | Serve HTTPS |
| `capture.exclude_event_types` | Exact, case-insensitive OCSF class/type filter |

## Notes

- Flow: poll `GetDraftPolicy`, post each pending chunk, then call `ApproveDraftChunk` (with `review_token`) or `RejectDraftChunk`. A stale token gives `FAILED_PRECONDITION` and one refresh-and-retry. Locks and a durable state file keyed by `chunk_id` prevent double decisions and survive restarts.
- Only network egress is covered; filesystem and process policy are fixed at sandbox creation.
- The bot cannot self-join (no `channels:join`); invite it with `/invite @openshell_admin` to approval and audit channels.
- Never commit `.env` or `config/admins.yaml`.
- Audit capture runs separately (`npm run start:capture` / `dev:capture`) and only calls `chat.postMessage`.
- The receiver binds all interfaces by default; restrict it and enable TLS for non-local senders.
- Repository: [openshell-slack-admin-bridge](https://github.com/slack-samples/openshell-slack-admin-bridge).
