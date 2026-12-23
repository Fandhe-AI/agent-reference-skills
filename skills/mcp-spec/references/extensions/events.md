---
source: https://modelcontextprotocol.io/extensions/events/overview
---

# Events Extension

The `io.modelcontextprotocol/events` extension lets a client subscribe to events in upstream systems, with arguments, and have an agent react when they occur. SEP-3415 is Final and the extension is in Beta.

## Signature / Usage

Client declares support in per-request capabilities:

```jsonc
{
  "params": {
    // Other fields...
    "_meta": {
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/events": {},
        },
      },
    },
  },
}
```

Server advertises support in `server/discover` (set `listChanged` if it sends `notifications/events/list_changed`):

```jsonc
{
  "result": {
    // Other fields...
    "capabilities": {
      "extensions": {
        "io.modelcontextprotocol/events": {
          "listChanged": true,
        },
      },
    },
  },
}
```

Flow:

1. Capability negotiation. Do not send `events/*` requests to a server that has not advertised the extension.
2. Discovery: `events/list`. Each event type has a `name`, `inputSchema`, `payloadSchema` and `delivery` modes.
3. Subscription: event name and arguments, using one of the listed modes. A `null` cursor means "start from now".
4. Delivery: each occurrence is `{eventId, name, timestamp, data, cursor}`; the client stores the cursor after each delivery.
5. Resumption: resubscribe with the stored cursor. If the server cannot serve from that position it answers `truncated: true`.
6. Reaction: the client SDK hands each event to the agent runtime.

## Options / Props

| Mode | Method | How it works | Good fit for |
| --- | --- | --- | --- |
| Poll | `events/poll` | The client asks at the interval the server recommends (`nextPollMs`); the server holds no per-client state. | Stateless and serverless servers, simple clients |
| Push | `events/stream` | The client holds a long-lived request open and the server delivers events as notifications. | Local (stdio) servers, clients that stay connected |
| Webhook | `events/subscribe` | The client registers an `https` callback URL and the server POSTs signed events under a renewable TTL. | Remote servers, clients that cannot hold a connection |

None of the modes is mandatory: an event type lists any non-empty subset. SDKs typically prefer webhook when the client has a callback endpoint, then push, then poll; a client can override the choice per subscription.

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/extensions/events/overview.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/extensions/`). The full specification is in the `modelcontextprotocol/ext-events` repository (not reproduced here).
- Requires protocol revision `2026-07-28` or later, and explicit opt-in from both client and server.
- Use it to react to upstream activity, wake unattended agents and narrow large streams; if the client is waiting for a long-running operation it started itself, use Tasks instead.
- Unlike `notifications/resources/updated` and `list_changed`, events carry arguments and a payload, do not need a live `subscriptions/listen` stream, and support resumption by cursor.
- Cursors are opaque and make delivery at-least-once when the upstream is durable and the client resumes from its last cursor. Replay is optional per event type (`cursor: null` means no addressable history); `maxAgeMs` bounds replay; `eventId` is stable for deduplication; poll and push are ordered within a subscription, webhook ordering is best-effort (use `timestamp`). The client owns its subscription list: there is no server method that lists them.
- Security: payloads are untrusted data that can carry prompt injection (sanitize or sandbox before a model sees them); send minimal payloads; check authorization at subscribe time, re-check at delivery and terminate on revocation; receiving an event never authorizes the agent to act. Webhooks are signed with Standard Webhooks HMAC, callback URLs must be `https`, the server verifies the endpoint before delivering and validates destination IPs against SSRF.
- Server guidance: evolve schemas additively and publish breaking changes under a new event name; use the upstream stable ID as `eventId` and encode the upstream position in the cursor.

## Related

- [Extensions Overview](./extensions-overview.md)
- [Tasks Extension](./tasks.md)
- [Extension Client Matrix](./client-matrix.md)
