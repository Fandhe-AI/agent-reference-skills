---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/servers/events.md
---

# Events over webhooks

Set `webhookTtlMs`, `webhookSender` and `getPrincipal` together to offer webhook delivery. On hosts that freeze or end the process once it has answered a request, such as AWS Lambda and Cloudflare Workers, also follow [Run on serverless hosts](#run-on-serverless-hosts).

## Signature / Usage

### Deliver events to webhooks

```ts
import type { ServerContext } from '@modelcontextprotocol/server';
import { nodeWebhookSender } from '@modelcontextprotocol/server/ext/events/node';

// The user your token verifier authenticated; this one puts the subject in AuthInfo.extra.
function principalOf(ctx: ServerContext): string | null {
    const sub = ctx.http?.authInfo?.extra?.sub;
    return typeof sub === 'string' ? sub : null;
}

const webhookEvents = new EventsExtension({
    webhookTtlMs: 30 * 60_000,
    webhookSender: nodeWebhookSender(),
    getPrincipal: principalOf
});
```

Setting `webhookTtlMs` or `webhookSender` without the other two throws `TypeError`. `getPrincipal` has no default, since `AuthInfo` has no subject field: return the user from wherever your token verifier puts it. A webhook subscription for which `getPrincipal` returns `null` is refused with `forbidden`, on stdio too, and `events/list` leaves `webhook` out of what it offers such a caller (and leaves out a type that then offers no mode), so the list can differ per caller; poll and push use the principal when there is one. A `delivery.url` must be at most 2 048 characters long, and an absolute `https` URL unless its origin is in `trustedOrigins`; the SDK refuses any other with `invalidParams`.

`webhookTtlMs` is the longest a webhook subscription lives without a refresh, and clients refresh before it lapses. The SDK verifies each endpoint with a challenge before the first delivery, signs every POST (Standard Webhooks), and sends a failed POST, an event or a `gap` or `terminated` body, again under the same `webhook-id` after each wait in `webhookRetryDelaysMs` (a POST fails when it gets no answer, or a status other than `2xx`, `410` and `413`): by default after 5 seconds, 30 seconds, 2 minutes and 5 minutes, five attempts in all; `[]` makes one attempt. It sends at most ten event POSTs per subscription at a time, so a replayed backlog goes out ten at a time. Besides those in flight, it holds at most 10 000 of a subscription's events waiting for their turn, between retries, or for a suspended delivery to resume, so a replay, or a `check` result that ignores `ctx.maxEvents`, larger than that, or a receiver that fails often enough to keep that many between retries, loses its oldest held events. It abandons an event past that cap or after its last failed attempt, and reports these to `onerror` at most once a minute per subscription, with how many. A `check` type pages through a backlog in every mode: its webhook loop also passes `ctx.maxEvents` (100), and after a page with more waiting that moved on it reads the next page as soon as every event of the last one has been acknowledged or abandoned. The subscriber learns of an abandoned event, or of one the receiver answered `413` or whose body is over 256 KiB, as a gap: a `gap` POST after the next delivery its receiver acknowledges, and `truncated: true` on every refresh this process answers meanwhile. Each attempt of that POST goes out once none of the subscription's event POSTs is in flight, carrying the watermark then. The gap stays marked until the receiver acknowledges that POST, which is sent again after the next acknowledged delivery if it fails, or until a refresh carries the cursor the last `truncated: true` answer returned, when the refresh that got that answer carried another cursor. It sends each destination host one challenge at a time, so a subscribe waits while another challenge to that host is in flight, and at most ten in any 60 seconds; past that, when ten subscribes already wait for the host, when three of a principal's challenges, to any hosts, are already waiting or being sent, or once three of a principal's challenges to the host, or ten to any hosts, failed within 60 seconds (those last two for that principal only, while others keep their places and the host's remaining room), it refuses with `resourceExhausted` (`data.limit: 'verification'`; `data.retryAfterMs` says when to try again, and the SDK's client does). It answers a principal's subscribes to a URL whose challenge failed with that failure for 60 seconds, without another challenge. `nodeWebhookSender()` requires `https`, resolves the host at every send by querying DNS directly (so `/etc/hosts` does not apply; origins in `trustedOrigins` skip resolution), refuses IANA special-purpose addresses (loopback, private, link-local and the like) and connects only to the addresses it checked, IPv4 and IPv6 (only those of a family the host has an address of that is neither loopback nor link-local, unless that leaves none or the host's interfaces cannot be read); it follows no redirects and gives up after 5 seconds.

### Share webhook subscriptions across replicas

Webhook subscriptions live in a `WebhookSubscriptionStore`, in process memory by default; give every replica one shared store.

```ts
import type { WebhookSubscriptionRecord, WebhookSubscriptionStore } from '@modelcontextprotocol/server/ext/events';

// What the store needs from a database every replica shares, such as Redis.
interface SharedKeyValue {
    get(key: string): Promise<string | undefined>;
    // The database deletes the key at expiresAt (with Redis: SET ... PXAT expiresAt).
    set(key: string, value: string, expiresAt: number): Promise<void>;
    delete(key: string): Promise<boolean>;
    keys(prefix: string): AsyncIterable<string>;
}

function sharedWebhookStore(kv: SharedKeyValue): WebhookSubscriptionStore {
    const read = async (id: string) => {
        const json = await kv.get(`events:sub:${id}`);
        return json === undefined ? undefined : (JSON.parse(json) as WebhookSubscriptionRecord);
    };
    return {
        get: read,
        async put(record) {
            // A minute past expiresAt, so the SDK's expiry timer still reads the record and runs onUnsubscribe.
            const keepUntil = record.expiresAt + 60_000;
            await kv.set(`events:sub:${record.id}`, JSON.stringify(record), keepUntil);
            await kv.set(`events:name:${record.name}:${record.id}`, '', keepUntil);
        },
        async delete(id) {
            const record = await read(id);
            if (record !== undefined) await kv.delete(`events:name:${record.name}:${id}`);
            return kv.delete(`events:sub:${id}`);
        },
        async *listByName(name) {
            const prefix = `events:name:${name}:`;
            for await (const key of kv.keys(prefix)) {
                const record = await read(key.slice(prefix.length));
                if (record !== undefined) yield record;
            }
        }
    };
}

// `kv` is your SharedKeyValue client for that database, connected at startup.
const replicated = new EventsExtension({
    webhookTtlMs: 30 * 60_000,
    webhookSender: nodeWebhookSender(),
    webhookStore: sharedWebhookStore(kv),
    getPrincipal: principalOf
});
```

Records hold each subscription's webhook secret, so protect the store as you protect credentials. The SDK deletes an expired record when it next reads it, or when the expiry timer of the replica that last granted it fires, and runs `onUnsubscribe` then. The store above keeps each record a minute past its `expiresAt`, because a record the database has already dropped is gone when that timer reads it, and `onUnsubscribe` never runs for it. A record that a stopped replica left behind stays until something reads it, so let the store expire records too, as the expiry passed to `set()` above does (with Redis, a key TTL).

A store that outlives the process carries webhook subscriptions across a restart. Emit-only types keep delivering to the stored subscriptions, without a resubscribe or a new verification; a `check` type's loop starts again at the subscription's next refresh, from the cursor the client supplies. The new process delivers to them, refreshes them and may end them (running `onUnsubscribe`) without running `onSubscribe`, so keep what their delivery needs, such as an upstream watcher that calls `emit()`, outside the process. The events of an emit-only type the old process had not delivered are lost with its buffer, so the new process reports a gap for each such subscription created before it started (`onGap` may run more than once for it), whichever comes first: a `gap` POST after its first delivery the receiver acknowledges, or `truncated: true` with a fresh cursor on the first refresh it answers when its buffer cannot serve the client's cursor (and on the next refresh if that carries the same cursor, as a retry after a lost answer does). On Cloudflare Workers, whose clock reads 0 where the extension is built, a process counts as started when it first handles a webhook subscription, so each new isolate counts as one that started.

A replica runs `onUnsubscribe` after its `delete()` resolved `true`. Replicas racing on a store whose `delete()` is not atomic may each run it for one subscription, so keep `onUnsubscribe` idempotent.

`emit()` does not wait for the store: the emits of a type that arrive while its last listing still runs share the next one, which holds at most 10 000 of them, and past that the SDK drops the oldest, reports the drops to `onerror` at most once a minute per type, with how many, and gives every subscription that listing reaches a gap. When a store read fails while `emit()` hands events to their webhook subscriptions, the SDK lists them again, up to three tries within a few hundred milliseconds, and skips those it already reached. A store that keeps failing drops those events for the webhook subscriptions it could not list; the SDK reports the failure to `onerror`, and the type's next listing gives every subscription it reaches a gap.

With a shared store, webhook subscribe, refresh, secret rotation and unsubscribe work on any replica, and `emit()` on any replica reaches every matching webhook subscription. Some state stays on one process:

- `emit()` reaches push streams and the poll buffer on the emitting process only. A poll, or a webhook subscribe that resumes from a cursor, that lands on another replica gets `truncated: true` and a fresh cursor, and so does the first refresh of an emit-only type's webhook subscription that a replica other than the one that created it answers, when its buffer cannot serve that refresh's cursor. A replica that started after the subscription was created (a restart or a new replica) reports that gap by a `gap` POST after its first delivery the receiver acknowledges instead, when that comes first. Either way each replica reports the gap for a subscription once, plus a repeat when an answer is lost (the next refresh it answers carries the same cursor) or a `gap` POST crosses a refresh.
- A webhook subscription to a `check` type runs its `check` loop on every replica that handled its subscribe or a refresh, so its receiver may get an event more than once (same `eventId`, different `webhook-id`); the SDK's client drops the repeats by `eventId`. Prefer emit-only types for webhook subscribers, or run one replica.
- `onSubscribe` runs only on the replica that creates a webhook subscription, while any replica delivers to it, refreshes it and may end it (running `onUnsubscribe`), so keep what its delivery needs, such as an upstream watcher that calls `emit()`, outside any one replica.
- A replica counts toward `maxSubscriptions` only the webhook subscriptions it created, while a principal's share for new webhook subscriptions also counts the ones the replica serves for it, those refreshed here since it started, so after a restart the share holds once the principal's subscriptions have been refreshed; until then the principal may create more. A replica keeps serving a subscription once it has refreshed it, so across a fleet a principal's webhook share tends toward one share in all, and a subscription ended on another replica counts here until its grant ends. The SDK keeps no store-wide total, so after a restart the process-wide limit covers only what the new process created.
- Like `maxSubscriptions`, the verification limits and the suspension of a failing subscription's delivery are counted by each process, so the effective limits grow with the number of processes. A process suspends delivery to a subscription, until its next refresh, once more than 95 % of at least 100 of its attempts in the last 60 minutes failed. On serverless hosts, where instances come and go with traffic, an instance may not live long enough to fill those 60 minutes, or the 60 seconds the verification limits count.
- `remove()` on one replica may skip `onUnsubscribe` for subscriptions another replica handled.
- Retries kept in the process, the delivery watermark and `deliveryStatus` stay with the replica that delivers (a redelivery through `webhookRetryQueue` changes neither), so the `deliveryStatus` a refresh returns covers only the deliveries of the replica that answers it.
- Events a replica abandoned are a gap it reports itself: it keeps answering `truncated: true` to the refreshes that reach it until its `gap` POST is acknowledged or a refresh carries the cursor its last `truncated: true` answer returned (when the refresh that got that answer carried another cursor), so `onGap` may run more than once for one gap.

### Run on serverless hosts

Hosts such as AWS Lambda and Cloudflare Workers freeze or end the process once it has answered a request. `emit()` resolves once the event is buffered and queued for delivery: listing its webhook subscriptions in the store, the POSTs and their retries all run after it. Work still pending when the host freezes the process waits until the host runs it again, and is lost if the host ends it. So give every instance one shared `WebhookSubscriptionStore`, as for replicas, and wait for `settled()` before the handler returns. After a freeze of more than 60 seconds, the next invocation's first use of webhook delivery may give up on work the freeze interrupted before that work resumes: a POST counts as timed out and goes again under the same `webhook-id`, and a fan-out pass is dropped, so the type's next pass gives the subscriptions it reaches a gap (none for a type without replay).

```ts
import type { WebhookRedelivery } from '@modelcontextprotocol/server/ext/events';

// What the functions below use of the host: the context AWS Lambda passes each invocation, and a queue that delivers a message after a delay.
interface InvocationContext {
    getRemainingTimeInMillis(): number;
}
interface DelayQueue {
    send(redelivery: WebhookRedelivery, delayMs: number): Promise<void>;
}

// `queue` is your DelayQueue client, such as one for Amazon SQS.
const serverless = new EventsExtension({
    webhookTtlMs: 30 * 60_000,
    webhookSender: nodeWebhookSender(),
    webhookStore: sharedWebhookStore(kv),
    getPrincipal: principalOf,
    // Short enough for one invocation, where a `terminated` body waits them out; events without a cursor wait them out in the queue.
    webhookRetryDelaysMs: [1000, 3000],
    // Each failed POST of an event without a cursor, with a wait left, goes to the queue to be redelivered after that wait.
    webhookRetryQueue: redelivery => queue.send(redelivery, redelivery.delayMs)
});

const quakes = serverless.registerEvent('quake.detected', {
    emitOnly: true,
    description: 'An earthquake was detected',
    // No cursors: failed POSTs can go to the queue, and a new instance reports no gap.
    replay: false,
    payloadSchema: z.object({ region: z.string(), magnitude: z.number() })
});

// The function that reports a quake: it emits, then waits for the webhook POSTs before it returns.
async function reportQuake(quake: { region: string; magnitude: number }, context: InvocationContext): Promise<void> {
    await quakes.emit({ data: quake });
    // Stop waiting 5 seconds before the invocation's time limit, when settled() rejects with a TimeoutError.
    const signal = AbortSignal.timeout(Math.max(0, context.getRemainingTimeInMillis() - 5000));
    await serverless.settled({ signal }).catch(() => {});
}

// The function the queue invokes with each redelivery once its delay has passed.
async function redeliverWebhook(redelivery: WebhookRedelivery): Promise<void> {
    await serverless.redeliver(redelivery);
}
```

`settled()` resolves once every fan-out pass, and every replay of a new emit-only subscription, started so far has run, every termination applied for a subscribe or refresh given up on as below has had its delete answered or been given up on, and every event POST and `gap` or `terminated` body has been acknowledged, refused (`410` or `413`) or abandoned, or handed to `webhookRetryQueue` and that call has finished; it also waits for such work that starts while it waits. It does not wait for events held while a subscription's delivery is suspended, nor for `check` loops, expiry, push or poll. It rejects with the signal's reason once `signal` aborts, resolves at once without webhook delivery, and can be awaited inside `onSubscribe` and `onUnsubscribe`. While it waits it looks again once a second, so work that a request or invocation that ended left behind counts as failed about 60 seconds after it stalled, as on Cloudflare Workers below, even when nothing else uses webhook delivery meanwhile.

Fit `webhookRetryDelaysMs` to the time the handler has left after `emit()`: the default waits add up to about seven and a half minutes, before the time each attempt takes. For a longer window, set `webhookRetryQueue`. When an event POST to a subscription without a position fails and a wait is left, the SDK passes a `WebhookRedelivery` to `webhookRetryQueue` instead of waiting in the process. Send it to a queue or scheduler that delivers it after `delayMs`, and pass it to `redeliver()` on any server that shares the webhook store. `redeliver()` reads the subscription's record and POSTs the same body under the same `webhook-id`, with a new timestamp and a signature from the record's current secret. After another failure, a sender that rejects included, it hands the redelivery back to `webhookRetryQueue` with the next wait, and after the last it reports the event to `onerror` as abandoned. It drops a redelivery whose subscription is gone, expired or was created again. It rejects when the store does, and when its hand-back to `webhookRetryQueue` rejects or has not settled within 60 seconds, and then makes no attempt itself, so your queue delivers its message again. When delivery's own call to `webhookRetryQueue` rejects, or has not settled within 60 seconds, the SDK reports it to `onerror` and makes that attempt itself after the wait, counting it among the 10 000 events it holds for the subscription; `settled()` waits for it. While a subscription's delivery is suspended, its failed POSTs stay in the process and wait for a refresh; redeliveries already in the queue go on, as each process suspends delivery on its own.

A redelivery carries the event body but no secret, and `redeliver()` signs and sends any JSON event body of at most 256 KiB it is given, so anyone who can write to the queue can have your server send a body to the subscriber: protect the queue as you protect the store.

A subscription has no position when its event type has no replay: emit-only types with `replay: false`, and `check` types that return `cursor: null`, whose event bodies carry `cursor: null`. Types with replay keep their retries in the process, as `gap` and `terminated` bodies do: the cursor in an event body never passes an earlier event still being delivered, and an event waiting in a queue would let later cursors pass it. So set `replay: false` on the emit-only types you deliver this way; as [Emit events as they happen](./events.md#emit-events-as-they-happen) explains, it also keeps each new instance from reporting a gap.

`check` loops and expiry timers need a long-lived process too: serve `check` types to webhook subscribers from one, or set `delivery: { webhook: false }` on them. A lapsed subscription's `onUnsubscribe` may wait until a process next reads its record.

On Cloudflare Workers, pass `settled()` to `waitUntil` after `emit()`, with a signal that aborts within the runtime's `waitUntil` budget of about 30 seconds and retry waits that fit in it: `ctx.waitUntil(events.settled({ signal: AbortSignal.timeout(25_000) }).catch(() => {}))`. Write the `WebhookSender` on `fetch` (`nodeWebhookSender()` uses Node.js's `dns` and `https` modules), following no redirects (`redirect: 'manual'`) and giving up after a timeout of its own, as `WebhookSender` asks. The SDK gives each attempt an `AbortSignal` made when that attempt starts, which the sender may pass to `fetch`. Work that a finished request left behind, such as a POST whose answer never came, a retry timer the runtime dropped, a fan-out pass or a new subscription's replay stuck on a store call, a `webhookRetryQueue` call that never settled, or a subscribe or refresh cut off mid-request, is taken up the next time webhook delivery is used, in any request: a POST or queue call about 60 seconds after it started, a pass or replay once it has made no progress for about 60 seconds, a retry once it is overdue, a subscribe or refresh about 60 seconds after it started. Such a POST counts as a failed attempt and is retried on the schedule, and such a queue call as one that rejected. Such a pass counts as one whose store read failed, so the type's next pass gives the subscriptions it reaches a gap; such a replay gives its own subscription one. A subscribe or refresh unanswered that long is treated as cut off on any host, even one that is only slow: a termination that waited for it is then applied, by an end `settled()` waits for until its store delete is answered; an end not that far about 60 seconds later starts once more, and is given up on and reported to `onerror` if that attempt is not that far 60 seconds later either; any later one for its subscription is applied without waiting for it or the requests behind it; and a subscribe of a new subscription stops counting toward `maxSubscriptions`, so one that still completes can take a place past that limit.

Some work on Workers is not taken up that way:

- A hook that reads `ctx.signal` in a later request than the subscribe that started its watch may throw, as the runtime ties the signal to that request.
- The timer that drops what a process holds for a subscription it only delivers to, at the subscription's expiry, and the timer of a batched abandon report are lost once the runtime drops them: that state stays until the isolate is recycled, and the report may never be written.
- A subscribe, refresh or unsubscribe cut off mid-request leaves the later requests for that subscription waiting behind it in that isolate.
- An end of such a termination that the runtime drops between its store delete and its `terminated` body, outside the time a `waitUntil(settled())` holds the request, loses that body and `onUnsubscribe`. `settled()` holds the request for that body but not for its `onUnsubscribe`, so a slow hook there may be cut off.
- A subscribe that shares an endpoint verification with a subscribe in another request (the same principal and URL), or waits for that request's verification to the same host, depends on that request: if either request ends before the verification is answered, later verifications of that URL or host may not complete in that isolate, and the runtime may cancel a subscribe left waiting with no work of its own.

## Notes

- **Warning**: `trustedOrigins` is for development only. Its exact origins, such as `http://127.0.0.1:9000`, are exempt from the `https` rule and the private-address check, so a receiver on your machine can take deliveries; endpoint verification, signing and the no-redirect rule still apply.
- **Warning (Experimental)**: Events is an MCP extension at the Beta stage, defined by SEP-3415; see [its specification](https://github.com/modelcontextprotocol/ext-events/blob/main/specification/beta/events/events.mdx). Its SDK API is new and may change in a minor release.
- **Info**: Events is served on protocol 2026-07-28 only; a 2025-11-25 connection sees no Events capability and gets `-32601` for well-formed `events/*` requests — see [Protocol versions](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/protocol-versions.md).
- Omitted: the Recap section.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/servers/events.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Events](./events.md)
