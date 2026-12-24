# A2A (Agent-to-Agent)

The Hermes A2A plugin implements the open Agent2Agent protocol (v1.0): your agent can call other A2A agents as tools, and other agents can send tasks to Hermes over HTTP (JSON-RPC 2.0, Agent Card, SSE streaming, push notifications).

## Signature / Usage

```yaml
gateway:
  platforms:
    a2a:
      enabled: true
      extra:
        port: 9900
```

```bash
hermes gateway setup                          # pick A2A
hermes tools enable a2a --platform cli        # outbound tools (off by default)
hermes tools enable a2a --platform a2a        # let inbound tasks call peers (chaining)
```

Known peers:

```yaml
a2a_agents:
  researcher:
    url: "http://research-box.local:9900"
    auth: { type: bearer, token: "..." }
    timeout: 120
    capabilities: [web_search, research]
```

## Options / Props

Outbound tools (`a2a` toolset):

| Tool | Description |
|------|-------------|
| `a2a_discover(url)` | Fetch and summarize a peer's Agent Card |
| `a2a_call(agent, message, context_id?)` | Send a task; multi-turn via `context_id` |
| `a2a_list()` | Configured peers, saved conversations, metrics |
| `a2a_history(context_id)` | Recall a persisted conversation |
| `a2a_orchestrate(capability, message, mode?)` | Fan out to peers advertising a capability (`all` / `first` / `best`) |

Environment variables:

| Env var | Default | Meaning |
|---------|---------|---------|
| `A2A_PEER_TOKENS` | unset | Per-peer credentials `name:token,...` (preferred) |
| `A2A_BEARER_TOKEN` | unset | Shared token; identity falls back to caller IP |
| `A2A_HOST` | `127.0.0.1` | Bind host; only widens when a token is set. IPv6 literals such as `::1` or `::` work too, bare or bracketed (`[::1]`) |
| `A2A_PORT` | `9900` | Inbound port |
| `A2A_AGENT_NAME` | hostname-derived | Name on the Agent Card |
| `A2A_PUBLIC_URL` | unset | Routable URL advertised on the card |
| `A2A_TRUSTED_PEERS` | unset | Allow-list of authenticated identities |
| `A2A_ALLOW_ALL_USERS` | `false` | Allow any authenticated peer (dev only) |
| `A2A_RATE_LIMIT` | `60` | Requests/minute per identity |
| `A2A_MAX_PINGPONG_TURNS` | `5` | Anti-loop turn cap per context (max 20) |
| `A2A_REPLY_TIMEOUT` | `300` | Seconds to wait for the agent's reply |
| `A2A_PUSH_SECRET` | bearer token | HMAC secret for push-notification signing |
| `A2A_ADVERTISED_TOOLSETS` | all registered | Restrict skills on the Agent Card |
| `A2A_TRUSTED_SIGNERS` | unset | JWKS (inline JSON or a file path) of public keys that may sign a peer's Agent Card. When set, a card whose signature does not verify against one of them is refused |
| `A2A_REQUIRE_CARD_SIGNATURE` | `false` | Also refuse a peer whose card is unsigned or cannot be fetched (calls never fall back to the configured URL) |

## Notes

- Inbound endpoints: Agent Card at `GET /.well-known/agent-card.json` (legacy `agent.json` also answers); JSON-RPC at `POST /` with `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask`, push-notification config CRUD, plus pre-1.0 aliases (`message/send`, ...).
- No token means localhost only; remote exposure needs a bearer token and explicit `A2A_HOST`. On Linux, without a token the server also accepts only connections owned by the gateway's OS user (or root) and refuses one whose owner it cannot look up, so a local reverse proxy under its own account (`nginx`, `caddy`) is refused: configure `A2A_BEARER_TOKEN` or `A2A_PEER_TOKENS`. macOS and Windows have no unprivileged way to see the owner, so there every local caller is still accepted; on a shared machine configure a token. Inbound text is filtered as untrusted, remote peers cannot invoke operator slash commands, credentials are scrubbed from replies, exchanges are logged to `~/.hermes/a2a_audit.jsonl`.
- Conversations are keyed by A2A `contextId`; a caller-supplied `contextId` may contain only ASCII letters, digits, `-` and `_` (UUIDs qualify), any other is rejected. With `A2A_PEER_TOKENS`, each named peer owns its tasks and conversations: another peer gets "task not found" from `GetTask`/`CancelTask`/`SubscribeToTask`, sees none in `ListTasks`, and a message naming that peer's `contextId` is rejected. Callers on the shared `A2A_BEARER_TOKEN` (or localhost-only mode) share one pool. Conversations logged before ownership was recorded, or while no named peers were configured, have no owner: once named tokens are configured, the first caller to send to one claims it. For same-machine multi-agent work prefer delegation (subagents) or the kanban board; A2A is for crossing process/machine/framework boundaries.
- Behind a reverse proxy or Kubernetes Service set `A2A_PUBLIC_URL`. `401 Unauthorized` means token mismatch. Every `A2A_PEER_TOKENS` entry must be `name:token`: a bare token is ignored, and a value with no `name:token` pair refuses every caller unless `A2A_BEARER_TOKEN` is also set (the gateway log has an ERROR saying which).
- Peer Agent Card signatures (A2A v1.0 §8.4, docs v1.0.0): off until `A2A_TRUSTED_SIGNERS` is set; a peer card whose signature does not verify is refused by `a2a_discover`, `a2a_call` and `a2a_orchestrate`. An attacker controlling the card can drop its signature, so set `A2A_REQUIRE_CARD_SIGNATURE=true` to refuse unsigned or unfetchable cards too.

```bash
curl -X POST http://your-host:9900/ \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <token>' \
  -d '{"jsonrpc":"2.0","id":1,"method":"SendMessage",
       "params":{"message":{"messageId":"m1","role":"ROLE_USER",
                 "parts":[{"text":"What tools do you have?"}]}}}'
```
- `@` context references in a peer's text stay literal (no file, folder, git or URL content is attached).
- Peer calls stay on the configured origin: an Agent Card naming another scheme, host or port than the `a2a_agents` URL is ignored with a warning.
- Source: https://hermesagent.com/docs/user-guide/messaging/a2a (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)
- No-token hardening (v0.23): without a token the server also refuses browser-originated POSTs (an `Origin` header, a cross-site `Sec-Fetch-Site`, or a non-JSON `Content-Type`) and answers only requests addressed to a loopback name (`localhost`, `127.x.x.x`, `[::1]`) or the `A2A_PUBLIC_URL` host. Troubleshooting `403`s with no token: "Host must be a loopback name..." (call it by a loopback name, set `A2A_PUBLIC_URL`, or configure a token); "Content-Type must be application/json" (add `-H 'Content-Type: application/json'`, plain `curl -d` sends a form type); "browser-originated" / "cross-site request refused" (call from a local script or SDK, or configure a token); "caller runs as another OS user" (Linux: the connection came from another account, such as a reverse proxy's, or its owner could not be determined, for example `/proc/net/tcp` is unreadable in a sandbox; configure `A2A_BEARER_TOKEN` or `A2A_PEER_TOKENS` and have the caller send it).

### Forwarded agent sessions after the ownership cutover (v0.23)

- Forwarding to another local agent submits to that agent's gateway owner; there is no fallback `hermes chat` process writing its session database. New forwarded conversations retain the exact agent, tenant, authenticated peer and context ID in their owner binding.
- Historical forwarded sessions (old titles `a2a-{agent}-{sanitized-context}`, which omitted peer and tenant identity and could already mix contexts such as `ctx/exact` and `ctx-exact`) cannot be identified safely. A matching historical title returns `runtime_coordination_required` instead of attaching a peer or starting a replacement; the session ID, title and messages stay untouched and generic CLI resume does not bypass it.
- Automatic migration of these historical sessions is not yet supported and there is no supported migration command; do not retitle or edit database rows to bypass the ownership check.

## Related

- [Messaging Gateway](./messaging.md)
