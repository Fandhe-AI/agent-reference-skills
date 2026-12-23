---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/servers/events.md
---

# Events

`registerEvent` with a `check` function publishes an **event type**: the SDK reads new events from your upstream for every client that subscribes.

## Signature / Usage

```ts
import { EventsExtension } from '@modelcontextprotocol/server/ext/events';
import * as z from 'zod/v4';

// Your upstream: here, a log of ticket changes, each with the time it happened, where a cursor is a position in the log.
const changes: Array<{ changeId: string; at: string; queue: string; ticketId: string; status: string }> = [];

const events = new EventsExtension();

events.registerEvent('ticket.updated', {
    description: 'A ticket in a queue changed status',
    inputSchema: z.object({ queue: z.string() }),
    payloadSchema: z.object({ ticketId: z.string(), status: z.string() }),
    check: (ctx, { queue }, cursor) => {
        if (cursor === null) return { events: [], cursor: String(changes.length) };
        const from = Number(cursor);
        const to = Math.min(changes.length, from + (ctx.maxEvents ?? changes.length));
        const page = changes.slice(from, to).filter(change => change.queue === queue);
        return {
            events: page.map(({ changeId, at, ticketId, status }) => ({ eventId: changeId, timestamp: at, data: { ticketId, status } })),
            cursor: String(to),
            hasMore: to < changes.length
        };
    }
});
```

Clients subscribe by poll (`events/poll`) or push (`events/stream`), or by webhook (`events/subscribe`) once you turn it on, and the SDK runs each mode from this one definition. `check` returns the events since `cursor` and the cursor to resume from; for a subscription that starts now the SDK passes `cursor: null` and sends only the cursor you return. Return at most `ctx.maxEvents` events, set `hasMore` when more are waiting, and set `truncated: true` when the upstream no longer has the history since `cursor`. Give every event an `eventId` that stays the same whenever `check` returns that event again, so clients can drop a replayed one; the SDK drops an event without one and reports it to `onerror`.

Clients resume from their cursor after a disconnect or a restart, for as long as your upstream accepts it. A `check` that returns `cursor: null` marks a type that cannot resume. The SDK then calls `check` with `cursor: null` every time: it drops the events of a subscription's first call, as for any subscription that starts now, and sends the events of every later call, so return what happened since the previous call for the same `ctx.subscriptionId`. The SDK never reports `truncated` for such a type, and ignores `maxAgeMs` for it.

Poll serves such a type one subscription per lease, keyed by principal, event name and arguments: clients that share a lease (every caller on a server without `getPrincipal`, or one user's several clients) split its events between them, and a client's first poll on an existing lease can return events from before it subscribed. The SDK caps every `nextPollMs` it sends at half of `pollSubscriptionTtlMs`, how long a lease lives without a poll (5 minutes by default), but a client that polls less often than that starts a new lease each time and gets nothing. Clients that need every event use push or webhook.

### Emit events as they happen

Pass `emitOnly: true` when your upstream pushes to you, and call `emit()` on the handle `registerEvent` returns.

```ts
// The open subscriptions, by the id the SDK gives each one.
const open = new Set<string>();

const incidents = events.registerEvent('incident.created', {
    emitOnly: true,
    description: 'A new incident was opened',
    inputSchema: z.object({ severity: z.enum(['P1', 'P2', 'P3']).optional() }),
    payloadSchema: z.object({ incidentId: z.string(), title: z.string(), severity: z.enum(['P1', 'P2', 'P3']) }),
    match: (ctx, event, { severity }) => severity === undefined || event.data.severity === severity,
    onSubscribe: ctx => {
        open.add(ctx.subscriptionId);
    },
    onUnsubscribe: ctx => {
        open.delete(ctx.subscriptionId);
    }
});

// Wherever your upstream reports an incident, for example in its webhook handler:
await incidents.emit({ eventId: 'INC-7', data: { incidentId: 'INC-7', title: 'Checkout is down', severity: 'P1' } });
```

`emit()` sends the event to every subscription that `match` accepts, and `transform` reshapes it per subscription. Route an event meant for one subscriber with `match`, on the subscription's arguments or `ctx.principal`. `match` and `transform` must be synchronous. An event emitted without an `eventId` gets one the SDK generates, which every replay of it keeps. The SDK drops an event whose `data` fails `payloadSchema`, or whose `transform` output does, and one that cannot be serialised to JSON (a `BigInt` in its `data` or `_meta`, say), and reports it to `onerror`, for both kinds.

Poll clients read emit-only events from an in-memory buffer (`emitBuffer`, by default the last 10 minutes and at most 10 000 events), so events emitted before a restart are lost, and a poll from a cursor the buffer has since evicted gets `truncated: true` with the oldest events it still holds. Push and webhook subscriptions that pass a cursor replay that buffer first. `onSubscribe` and `onUnsubscribe` run as a subscription starts and ends, in every mode, and `ctx.subscriptionId` names it.

Set `replay: false` on an emit-only type whose subscribers never resume from a cursor, or whose webhooks are delivered by processes that share a webhook store but not the buffer (serverless functions, several replicas): every mode then sends `cursor: null` and `truncated: false` and ignores a client's cursor and `maxAgeMs`, so nothing is replayed and no `gap` POST is sent, not even by a process that delivers to a subscription created before it started. Poll then keeps each lease's place in the buffer, so clients that share a lease (the same principal, event name and arguments) split its events between them.

### Serve the event types from every server

Pass the extension in each server's `extensions` option; one `EventsExtension` serves every server constructed with it.

```ts
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';

const handler = createMcpHandler(() => new McpServer({ name: 'helpdesk', version: '1.0.0' }, { extensions: [events] }));
```

While it is constructed, each server advertises the extension and calls its `setup`, which registers the `events/*` methods (see [Extensions](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/advanced/extensions.md)). Push streams under every `responseMode`, `'json'` included, as `subscriptions/listen` does. On a host that buffers whole responses push cannot work: the SDK's client falls back to poll once its first push stream times out, or set `delivery: { push: false }` on the event type so clients choose poll at once.

A push stream carries no SSE comment keepalive. The server sends `notifications/events/heartbeat` whenever the stream has been quiet for the granted interval, `heartbeatMs` (30 seconds by default) or a shorter one the client asks for, and the SDK's client reconnects after three intervals of silence. Keep `heartbeatMs` below your load balancer's idle timeout.

Both hold under `createMcpHandler`. A custom HTTP entry built directly on `PerRequestHTTPServerTransport` must stream `events/stream` itself: serve it with `responseMode` `'auto'` or `'sse'`, never `'json'`, and the transport's `keepAliveMs` applies to it as to any stream.

Over HTTP, the SDK hands a push stream's next message to the response only while its client has at most 1 MiB unread, so a replay or a burst goes out at the pace the client reads. A stream whose client leaves more than that unread for its whole heartbeat interval is abandoned: the SDK drops the unread bytes and ends the subscription, and the SDK's client reconnects from its cursor. So is an emit-only stream that gets a live event while its client is over that bound and `emitBuffer.maxEvents` live events already wait for it (the replay it starts with does not count, and a burst emitted while the client keeps up waits in full), and a stream that ends while its client is more than 1 MiB behind, or falls that far behind as its last messages go out. An abandoned stream's response body errors, and a runtime that serves the web `Response` aborts the HTTP response; under `toNodeHandler` the response ends once the client reads what its socket already holds, or closes when the client disconnects. On a transport that cannot tell how far its client has read, such as stdio, an emit-only stream that gets a live event while `emitBuffer.maxEvents` live events already wait for it, and while the transport has been writing its current message for longer than the stream's heartbeat interval, is abandoned, whatever their size, as it is once that many have waited for a whole heartbeat interval even while the transport keeps writing, so only a burst that drains within the interval does not count: the subscription ends, the events still queued for it are not sent, and its final result follows what the transport already holds, so the SDK's client reconnects from its cursor once it reads again.

On every transport, a `check` type's stream runs its next `check` only once its last batch has been written to the transport: at once when that batch was a page with more waiting (`hasMore`) that moved on (had events or a new cursor), otherwise after `checkIntervalMs`. Push passes `ctx.maxEvents` (100), as poll passes the `maxEvents` its request asks for (100 by default), which the server caps at 1 000 for every poll, so a long backlog goes out a page at a time.

One `EventsExtension` serves at most `maxSubscriptions` subscriptions at once, 1024 by default, counting its poll leases, push streams and the webhook subscriptions this process created; it refuses more with `resourceExhausted` (`data.limit: 'subscriptions'`). With `getPrincipal` set, each principal may hold a quarter of them (for a new webhook subscription, counting also the webhook subscriptions this process serves for it), and so may all callers without a principal together, refused past that with `data.limit: 'principalSubscriptions'`; without `getPrincipal` only the process-wide limit applies. In every mode it refuses `arguments` longer than 65 536 characters as canonical JSON, and a request longer than 131 072 as the SDK keeps it (its id, params and `_meta` as received, counting only the `inputResponses` entries it accepts), with `invalidParams`.

### End a subscription

`terminate` ends subscriptions with an `EventsError`, for example when the subscriber lost access.

```ts
import { EventsError } from '@modelcontextprotocol/server/ext/events';

// Ends one subscription, by the id its hooks received as ctx.subscriptionId.
function revoke(subscriptionId: string): Promise<void> {
    return incidents.terminate(new EventsError('forbidden', 'Access revoked'), { subscriptionId });
}
```

Without `subscriptionId`, `terminate` ends every subscription of the type. The client gets the error in its mode's form (an error response to the lease's next poll, a push `terminated` notification after the events emitted before it, a webhook `terminated` POST; a push stream whose client is, or falls, more than 1 MiB behind as it ends is abandoned instead, as above), and the SDK's client ends its loop with it, unless it is `notFound` and the type is still offered in that mode. A push client may reconnect at any time, including when it closes its own stream while its loop is behind, and a later poll for the same principal, event name and arguments (from another client that shares the lease, or the same one polling again) starts a new lease, so refuse them in `onSubscribe` too when the end must stick. `terminate` reaches webhook subscriptions on every replica through the store, and push and poll subscriptions on this process only.

Throw an `EventsError` from `onSubscribe` to refuse a subscription, or `EventsError('forbidden', …)` from `check` to end one. Change an event type with the handle's `update()` for additive changes only; registering the name again with a different schema ends its subscriptions with `unsupported` (`reason: 'schema_changed'`), and `remove()` ends them with `notFound`.

### Know the limits

- A waiting `settled()` keeps a Node.js process alive through every retry. Pass a `signal` to stop waiting.
- A push reconnect runs `onUnsubscribe`, then `onSubscribe`. If those hooks stop and start an emit-only type's upstream listener, the events in between are lost, and a type with replay reports no gap. Keep the listener running, or use a `check` type.
- On Cloudflare Workers, set the `enable_request_signal` compatibility flag to serve push. Without it a client that disconnects goes unnoticed: `onUnsubscribe` does not run, and its stream keeps counting toward `maxSubscriptions`.
- A webhook refresh does not run `onSubscribe`, and a refresh on one replica can undo a `terminate()` on another. Check access in `match` or `check` too.
- Each process verifies at most ten webhook endpoints a minute per callback host; further subscribers on that host start late.
- A burst of failed webhook deliveries suspends the subscription until its next refresh, so keep `webhookTtlMs` short.
- Replaying or emitting thousands of events to many push streams at once blocks the event loop. Lower `emitBuffer.maxEvents` and pace large bursts.

## Notes

- **Warning (Experimental)**: Events is an MCP extension at the Beta stage, defined by SEP-3415; see [its specification](https://github.com/modelcontextprotocol/ext-events/blob/main/specification/beta/events/events.mdx). Its SDK API is new and may change in a minor release.
- **Info**: Events is served on protocol 2026-07-28 only; a 2025-11-25 connection sees no Events capability and gets `-32601` for well-formed `events/*` requests — see [Protocol versions](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/protocol-versions.md).
- **Warning**: An `EventsError` thrown from `onUnsubscribe`, `match` or `transform` only reaches `onerror`, since nothing waits for an answer there; a throwing `match` or `transform` also skips the event for that subscription. By default `onerror` writes to stderr with `console.warn`.
- Editorial note: webhook delivery is on a separate page, [Events over webhooks](./events-webhooks.md).
- Omitted: the Recap section.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/servers/events.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Events over webhooks](./events-webhooks.md)
- [Notifications](./notifications.md)
