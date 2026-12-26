# Webhooks

The webhook adapter runs an HTTP server that accepts POST requests from external services (GitHub, GitLab, JIRA, Stripe, etc.), validates signatures, turns payloads into agent prompts and routes responses to the source or another platform.

## Signature / Usage

```bash
# ~/.hermes/.env
WEBHOOK_ENABLED=true
WEBHOOK_PORT=8644        # default
WEBHOOK_SECRET=your-global-secret
```

```yaml
platforms:
  webhook:
    enabled: true
    extra:
      port: 8644
      secret: "global-fallback-secret"
      routes:
        github-pr:
          events: ["pull_request"]
          secret: "github-webhook-secret"
          signature: github
          prompt: |
            Review this pull request:
            PR #{number}: {pull_request.title}
          skills: ["requesting-code-review"]
          deliver: "github_comment"
          deliver_extra:
            repo: "{repository.full_name}"
            pr_number: "{number}"
```

Point the service at `http://your-server:8644/webhooks/<route-name>`; `GET /health` returns `{"status": "ok", "platform": "webhook"}`.

## Options / Props

Route properties (under `platforms.webhook.extra.routes.<name>`):

| Name | Type | Description |
|------|------|-------------|
| `events` | list | Accepted event types (`X-GitHub-Event`, `X-GitLab-Event`, or `event_type`); empty = all |
| `secret` | string (required) | HMAC secret; falls back to the global `secret`; `"INSECURE_NO_AUTH"` skips validation (loopback bind only) |
| `signature` | string | v1.0: pin the route to one scheme: `generic` (`X-Webhook-Signature-V2` + `X-Webhook-Timestamp`, or Standard Webhooks / Svix headers), `github` (`X-Hub-Signature-256`), `gitlab` (`X-Gitlab-Token`, or a GitLab signing token sent as Standard Webhooks headers) or `linear` (`Linear-Signature`). Every other header family gets the same `404` as an unknown route. Omit to accept every supported scheme (the pre-v1.0 behaviour); recommended on every route |
| `profile` | string | Agent authorized to run the route when `gateway.multiplex_profiles` is enabled (`/p/<profile>/webhooks/<route>`) |
| `prompt` | string | Template with `{dot.notation}` fields; `{__raw__}` dumps the whole payload; no prompt dumps the JSON payload by the same size rules (see Notes) |
| `filters` | list | Declarative filters: `exists`, `missing`, `equals`, `not_equals`, `contains`, `in`, `in_file`, `regex`, `all` / `any` / `not` groups; non-match returns `{"status":"ignored","reason":"filter"}` |
| `script` | path | Filter/transform script under `~/.hermes/scripts/`; JSON stdout replaces payload, text stdout becomes `script_output`; empty / `[SILENT]` / nonzero exit ignores |
| `skills` | list | Skills to load for the run |
| `toolsets` | list | Replaces the webhook toolset for this route (manual config edit only); an explicit empty list (`toolsets: []`) is an override too: no platform toolsets and no MCP servers for that route (v1.0) |
| `deliver` | string | `github_comment`, `telegram`, `discord`, `slack`, `signal`, `sms`, `whatsapp`, `matrix`, `mattermost`, `homeassistant`, `email`, `dingtalk`, `feishu`, `wecom`, `weixin`, `bluebubbles`, `qqbot`, or `log` (default) |
| `deliver_extra` | mapping | Delivery config (`repo`, `pr_number`, `chat_id`, `message_thread_id`); values support templates |
| `deliver_only` | bool | Skip the agent; rendered `prompt` is delivered literally (needs a real `deliver` target) |
| `cron_job` | string | Fire an existing cron job by ID/name; mutually exclusive with `deliver_only` |
| `batch` | mapping | With `cron_job`: queue distinct events and hand them to one run. `window_seconds` (30; start once no new event has arrived for this long), `max_wait_seconds` (300; never hold the first event longer), `max_events` (20, max 200; start at once when this many wait). CLI: `--batch-window` / `--batch-max` |
| `coalesce` | mapping | `key` (required), `window_seconds` (30), `max_wait_seconds` (300); debounce events per entity; exclusive with `deliver_only` / `cron_job` |
| `mirror_to_session` | bool (default `false`) | Write delivered text into the chat's session transcript |
| `rate_limit` | int (adapter level, default 30/min per route) | Requests per minute |
| `max_body_bytes` | int (default 1 MB) | Payload size cap |

Environment variables: `WEBHOOK_ENABLED` (`false`), `WEBHOOK_PORT` (`8644`), `WEBHOOK_SECRET`.

CLI:

```bash
hermes webhook subscribe github-issues --events "issues" \
  --prompt "New issue #{issue.number}: {issue.title}" \
  --signature github \
  --deliver telegram --deliver-chat-id "-100123456789"
hermes webhook list
hermes webhook remove github-issues
hermes webhook test github-issues --payload '{"issue": {"number": 42, "title": "Test"}}'
```

## Notes

- Signature methods: GitHub `X-Hub-Signature-256` (`sha256=` HMAC-SHA256); GitLab `X-Gitlab-Token` (plain match); Standard Webhooks (`webhook-id` / `webhook-timestamp` / `webhook-signature`); generic V2 `X-Webhook-Signature-V2` + `X-Webhook-Timestamp` (HMAC-SHA256 of `<timestamp>.<body>`, +/-300 s); generic V1 `X-Webhook-Signature` (v1.0: rejected; it signs only the body, so a captured request stays valid once its delivery identity is no longer remembered; V1-only requests get the same `404` as an unknown route, including on loopback; the gateway logs migration instructions once per route).
- Response codes (direct delivery): 200 delivered / duplicate (`delivery_id` in the body is an opaque identity, e.g. `sha256:...`, not necessarily the provider's id header), 400 malformed JSON, 404 unknown route or bad / missing HMAC signature (v1.0: same response so route names can't be probed; v0.23 returned 401), 413 too large, 429 rate limit (or a full batch waiting behind a running one), 502 target rejected, 503 `Replay receipt unavailable`. `cron_job` and coalesced routes return 202.
- Idempotency (v1.0.2): a delivery is identified by what its signature covers, never by an unsigned id header: the signed message id for Standard Webhooks / Svix (`webhook-id`, `svix-id`), a SHA-256 of `<timestamp>.<body>` for generic V2, and a SHA-256 of the body for GitHub, Linear and GitLab tokens (`X-GitHub-Delivery` is not signed). Identities are remembered for 1 hour, and agent-run routes also keep them in the admission ledger for as long as the session is kept; a repeat is skipped with a `200` `duplicate`. On GitHub, Linear and GitLab routes, two events with byte-identical bodies count as one delivery. A GitLab custom template that renders the same body for distinct events counts as one delivery on an `X-Gitlab-Token` route: use a GitLab signing token or include a per-event field (commit SHA, timestamp). A coalesced batch that fails to start its agent run forgets its identities so a resend is processed. A route `script` runs before the duplicate check. A generic V2 sender that re-signs a retry with a new `X-Webhook-Timestamp` sends a new delivery. An `INSECURE_NO_AUTH` route still uses `X-GitHub-Delivery`, `svix-id`, `webhook-id` or `X-Request-ID`, else a random ID.
- Replay receipts (v1.0.8): `deliver_only`, `cron_job` and coalesced routes act without the admission ledger, so before acting they write a short receipt per route and delivery to `webhook_replay_receipts.json` in the routed profile's home (at most 4,096 receipts, each kept 1 hour). A delivery replayed after a gateway restart is still answered `duplicate` without running the route again; the same delivery on a different route still runs. If the receipt cannot be written, or the file exists but cannot be read or parsed, the request gets a `503` so the provider retries; a corrupt file keeps refusing these routes until it is fixed or removed. A `deliver_only` delivery that fails with a `502` gives its receipt back, so the provider's retry is processed, including after a restart. This is at-most-once, not exactly-once: a gateway that crashes after writing the receipt but before the route acts drops that delivery.
- A rendered prompt is always conversation text: one starting with `/` (an issue comment such as `/marker-text`) never runs a gateway slash command.
- Dynamic subscriptions live in `~/.hermes/webhook_subscriptions.json`, hot-reloaded without restart; static `config.yaml` routes take precedence. `hermes webhook subscribe` deliberately has no toolsets flag.
- Webhook runs default to a constrained toolset (`web_search`, `web_extract`, `vision_analyze`, `clarify`). HMAC authenticates the sender, not the content: sandbox the runtime, scope toolsets, keep approvals on, template narrowly.
- An agent-run route has the agent's built-in memory (`MEMORY.md` and `USER.md`) in its system prompt, so a reply can repeat it. For a route that replies publicly (such as `github_comment`), run it as a dedicated agent with no personal memory (the route's `profile` with `gateway.multiplex_profiles` on, served at `/p/<agent>/webhooks/<route>`), or set `memory.memory_enabled` and `memory.user_profile_enabled` to `false` for the agent that runs it.
- Batched cron routes (`batch`): without it, every event fires the job on its own and an event that arrives while the job is already running is dropped. The queue is one per profile and job (routes firing the same job share it); events appear once, oldest first, and a provider retry of an accepted event is answered `duplicate`. Each accepted event returns `202` with `"status": "queued"` and the `pending` count. Events arriving during a batched run wait for the next run; when `max_events` already wait behind a running batch, further events get `429`. If the job is not started (paused, missing, already running from its schedule), the queued events are logged and their ids forgotten, so a provider retry is accepted again. `hermes webhook pending <name>` lists the waiting delivery ids and `hermes webhook flush <name>` starts the run now. The queue is in memory: stopping the gateway starts any waiting batch first, but a crash loses it.
- Every route needs a secret or the adapter fails at startup; `github_comment` needs an authenticated `gh` CLI on the gateway host.
- Pin the signature scheme (v1.0): GitHub and Linear use the same body-only HMAC digest as generic V1. An unpinned route accepts the GitHub and Linear signature formats but rejects the generic V1 header on its own; a repeated body is recognized as a duplicate only while its delivery identity is remembered. Set `signature` on every route. An unknown value is a configuration error: a static route stops the adapter from starting, a dynamic subscription is skipped. If a sender used body-only V1, rotate that route's secret when moving to V2. Pinned `github` / `linear` routes recognise a resent request only while that body's delivery identity is remembered.
- `hermes webhook subscribe` prints the URL and a masked form of the HMAC secret; the full secret is stored under the route's name in `~/.hermes/webhook_subscriptions.json` (pass `--secret` to choose your own). New subscriptions are pinned to `--signature generic` unless you pass `--signature github`, `gitlab` or `linear`; updating keeps the existing pin. The dashboard's New subscription form has the same Signature select (default `generic`); `POST /api/webhooks` takes an optional `signature` (anything else is a `422`).
- `hermes webhook test` signs the way the route's `signature` pin expects: `X-Hub-Signature-256` for `github`, `X-Gitlab-Token` for `gitlab`, `Linear-Signature` for `linear`, `X-Webhook-Signature-V2` + `X-Webhook-Timestamp` for `generic` or unpinned routes. Without `--payload` each run sends a body with a fresh random `id` (a new delivery); a `--payload` body is sent as given, so repeating the same `--payload` is the same delivery on a `github`, `gitlab` or `linear` route (and on a `generic` route within the same second) and returns `duplicate`, or `503` once the route has been edited; change a field such as an `id` to send a new delivery.
- Troubleshooting (v1.0): a route with `signature` set rejects every other scheme with the same `404 Unknown route` (look for `is pinned to signature` in the gateway log); a bad signature also returns that `404`, so check the gateway log for `Invalid signature` warnings.
- v1.1.1 payload size: a prompt an agent reads is whole up to 100,000 characters; beyond that the largest JSON dumps (`{__raw__}`, `{data}`, nested objects) become a preview of both ends plus the path of a file with the full text (text fields and template instructions are never cut; events of one `batch` share the limit; add `file` to the route `toolsets` if the agent must read all of it, and only for routes whose senders you fully control, since payload text is untrusted and `file` widens what it can reach). `deliver_only` messages stay short: `{__raw__}` is cut at 4,000 and a nested value at 2,000 characters with a visible `[cut: …]` note.
- Source: https://hermesagent.com/docs/user-guide/messaging/webhooks (pinned to v1.0.3, retrieved 2026-12-13; v1.0.8 additions and example skill names, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Messaging Gateway](./messaging.md)
- [Microsoft Graph Webhook Listener](./msgraph-webhook.md)
- [Home Assistant](./homeassistant.md)
