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
          skills: ["github-code-review"]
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
| `prompt` | string | Template with `{dot.notation}` fields; `{__raw__}` dumps the whole payload (4000 chars max); no prompt dumps the JSON payload |
| `filters` | list | Declarative filters: `exists`, `missing`, `equals`, `not_equals`, `contains`, `in`, `in_file`, `regex`, `all` / `any` / `not` groups; non-match returns `{"status":"ignored","reason":"filter"}` |
| `script` | path | Filter/transform script under `~/.hermes/scripts/`; JSON stdout replaces payload, text stdout becomes `script_output`; empty / `[SILENT]` / nonzero exit ignores |
| `skills` | list | Skills to load for the run |
| `toolsets` | list | Replaces the webhook toolset for this route (manual config edit only); an explicit empty list (`toolsets: []`) is an override too: no platform toolsets and no MCP servers for that route (v1.0) |
| `deliver` | string | `github_comment`, `telegram`, `discord`, `slack`, `signal`, `sms`, `whatsapp`, `matrix`, `mattermost`, `homeassistant`, `email`, `dingtalk`, `feishu`, `wecom`, `weixin`, `bluebubbles`, `qqbot`, or `log` (default) |
| `deliver_extra` | mapping | Delivery config (`repo`, `pr_number`, `chat_id`, `message_thread_id`); values support templates |
| `deliver_only` | bool | Skip the agent; rendered `prompt` is delivered literally (needs a real `deliver` target) |
| `cron_job` | string | Fire an existing cron job by ID/name; mutually exclusive with `deliver_only` |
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

- Signature methods: GitHub `X-Hub-Signature-256` (`sha256=` HMAC-SHA256); GitLab `X-Gitlab-Token` (plain match); Standard Webhooks (`webhook-id` / `webhook-timestamp` / `webhook-signature`); generic V2 `X-Webhook-Signature-V2` + `X-Webhook-Timestamp` (HMAC-SHA256 of `<timestamp>.<body>`, +/-300 s); generic V1 `X-Webhook-Signature` (v1.0: rejected; it signs only the body, so V1-only requests get the same `404` as an unknown route, including on loopback; the gateway logs migration instructions once per route).
- Response codes (direct delivery): 200 delivered / duplicate, 400 malformed JSON, 404 unknown route or bad / missing HMAC signature (v1.0: same response so route names can't be probed; v0.23 returned 401), 413 too large, 429 rate limit, 502 target rejected. `cron_job` and coalesced routes return 202.
- Idempotency: delivery IDs (`X-GitHub-Delivery`, `svix-id`, `webhook-id`, `X-Request-ID`) cached for 1 hour.
- Dynamic subscriptions live in `~/.hermes/webhook_subscriptions.json`, hot-reloaded without restart; static `config.yaml` routes take precedence. `hermes webhook subscribe` deliberately has no toolsets flag.
- Webhook runs default to a constrained toolset (`web_search`, `web_extract`, `vision_analyze`, `clarify`). HMAC authenticates the sender, not the content: sandbox the runtime, scope toolsets, keep approvals on, template narrowly.
- Every route needs a secret or the adapter fails at startup; `github_comment` needs an authenticated `gh` CLI on the gateway host.
- Pin the signature scheme (v1.0): GitHub (`X-Hub-Signature-256`), Linear (`Linear-Signature`) and the rejected V1 header carry the same value (HMAC-SHA256 of the body, no timestamp), so on a route without `signature` a captured V1 request can be replayed by moving its MAC into `Linear-Signature` (or `X-Hub-Signature-256` with a `sha256=` prefix) with a fresh delivery ID. Set `signature` on every route. An unknown value is a configuration error: a static route stops the adapter from starting, a dynamic subscription is skipped. If a sender used body-only V1, rotate that route's secret when moving to V2. Pinned `github` / `linear` routes still rely on the 1-hour delivery-ID cache against replays.
- `hermes webhook subscribe` prints the URL and a masked form of the HMAC secret; the full secret is stored under the route's name in `~/.hermes/webhook_subscriptions.json` (pass `--secret` to choose your own). New subscriptions are pinned to `--signature generic` unless you pass `--signature github`, `gitlab` or `linear`; updating keeps the existing pin. The dashboard's New subscription form has the same Signature select (default `generic`); `POST /api/webhooks` takes an optional `signature` (anything else is a `422`).
- `hermes webhook test` signs the way the route's `signature` pin expects: `X-Hub-Signature-256` for `github`, `X-Gitlab-Token` for `gitlab`, `Linear-Signature` for `linear`, `X-Webhook-Signature-V2` + `X-Webhook-Timestamp` for `generic` or unpinned routes.
- Troubleshooting (v1.0): a route with `signature` set rejects every other scheme with the same `404 Unknown route` (look for `is pinned to signature` in the gateway log); a bad signature also returns that `404`, so check the gateway log for `Invalid signature` warnings.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/webhooks (pinned to v1.0.0)

## Related

- [Messaging Gateway](./messaging.md)
- [Microsoft Graph Webhook Listener](./msgraph-webhook.md)
- [Home Assistant](./homeassistant.md)
