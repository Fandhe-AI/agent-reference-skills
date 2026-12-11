# plugin-axios: Server-sent events

An operation that returns `text/event-stream` returns a stream of typed events instead of a `RequestResult`. The event types come from the OpenAPI document, and the runtime in `.kubb/sse.ts` parses the stream according to the WHATWG event stream specification.

## Signature / Usage

Each event on the wire has up to 4 fields and ends with a blank line:

| Field   | Meaning                                                                          |
| ------- | -------------------------------------------------------------------------------- |
| `event` | The event name. `message` when the server sends none.                            |
| `data`  | The payload. Parsed as JSON when it is valid JSON, and kept as text otherwise.   |
| `id`    | The last event ID. It carries over to later events and resumes a dropped stream. |
| `retry` | The reconnect delay in milliseconds.                                             |

### Pick a shape

Kubb reads the stream's item schema in one of two shapes, decided by the item's properties:

- `event`: for several named events, such as `message_delta` and `ping`. The item declares `event` or `data`, and the stream yields `TypedEvent<Item>` (see Typed events)
- `data`: for a single payload across all events, such as a `PetEvent` feed. The item declares neither, and the stream yields `ServerSentEvent<Item>` (see Payload only)

`examples/advanced` shows both shapes. `streamOrderEvents` is the event-typed one and `streamPetEvents` the payload-typed one.

### Typed events

In OpenAPI 3.2, put a `oneOf` member per event name in `itemSchema`, with a `const` on `event`. `data` points to the payload schema with `$ref`. A `data` string described with `contentMediaType: application/json` and `contentSchema` is also typed and parsed as that schema:

```yaml
/chat:
  post:
    operationId: streamChat
    responses:
      '200':
        description: One event per oneOf member
        content:
          text/event-stream:
            itemSchema:
              type: object
              required: [event]
              properties:
                data: { type: string }
                event: { type: string }
                id: { type: string }
                retry: { type: integer, minimum: 0 }
              oneOf:
                - type: object
                  required: [event, data]
                  properties:
                    event: { type: string, const: message_delta }
                    data: { $ref: '#/components/schemas/MessageDelta' }
                - type: object
                  required: [event]
                  properties:
                    event: { type: string, const: ping }
                    data: { type: string }
```

In OpenAPI 3.0 / 3.1, put the same `oneOf` in `schema`, with a `discriminator` on `event`. Kubb reads the `schema` as a single event.

An example stream:

```text
event: message_delta
id: 1
data: {"text": "Hel"}

event: ping
data: keep-alive

```

This stream yields two events. The `id` carries over to the second:

```typescript
{ event: 'message_delta', id: '1', data: { text: 'Hel' } }
{ event: 'ping', id: '1', data: 'keep-alive' }
```

Kubb generates one union member per event name:

```typescript
export type StreamChatStatus200 =
  | { data: MessageDelta; event: 'message_delta'; id?: string; retry?: number }
  | { data?: string; event: 'ping'; id?: string; retry?: number }
```

A `switch` on `event` narrows `data` in each `case`:

```typescript
import { streamChat } from './gen/clients/streamChat'

const { stream } = await streamChat({ body: { prompt: 'Hi' } })

for await (const event of stream) {
  switch (event.event) {
    case 'message_delta':
      render(event.data.text) // MessageDelta
      break
    case 'ping':
      break
  }
}
```

The stream yields every event the server sends. An event name the document does not declare reaches the `default` of the `switch`, and with `validator: 'zod'` the event schema rejects it, like any other response that does not match the document.

### Payload only

Point `itemSchema` at the payload. Put `schema: { type: string }` alongside it so tools that read OpenAPI 3.0 / 3.1 accept it:

```yaml
/pet/{petId}/events:
  get:
    operationId: streamPetEvents
    responses:
      '200':
        description: Server-Sent Events stream of pet changes
        content:
          text/event-stream:
            schema:
              type: string
            itemSchema:
              $ref: '#/components/schemas/PetEvent'
```

In OpenAPI 3.0 / 3.1, a `schema` without `event` / `data` properties gives the same shape.

An example stream:

```text
data: {"type": "updated", "pet": {"id": 1, "name": "Rex"}}

data: {"type": "deleted", "pet": {"id": 1, "name": "Rex"}}

```

This stream yields two events. The server sends no `event`, so each is named `message`:

```typescript
{ event: 'message', data: { type: 'updated', pet: { id: 1, name: 'Rex' } } }
{ event: 'message', data: { type: 'deleted', pet: { id: 1, name: 'Rex' } } }
```

Each event is a `ServerSentEvent<PetEvent>`:

```typescript
type ServerSentEvent<TData> = { data: TData; event: string; id?: string; retry?: number }
```

Read `data` directly from each event. The result also carries the native `response` of the first connection:

```typescript
import { streamPetEvents } from './gen/clients/streamPetEvents'

const { stream, response } = await streamPetEvents({ path: { petId: 1 } })
console.info(response.status) // 200

for await (const { data } of stream) {
  console.info(data.type, data.pet.name) // PetEvent
}
```

### JSON Lines

An operation whose success content types are only JSON sequences (`application/jsonl` / `application/x-ndjson` / `application/json-seq`) streams one item per line. Each line is parsed as JSON, and the loop receives an item whenever a line arrives, without waiting for the whole body. An `application/json-seq` record must fit on one line, and a record spanning several lines fails to parse.

Point `itemSchema` at the schema of one line:

```yaml
/logs:
  get:
    operationId: streamLogs
    responses:
      '200':
        description: One LogEntry per line
        content:
          application/jsonl:
            itemSchema:
              $ref: '#/components/schemas/LogEntry'
```

In OpenAPI 3.0 / 3.1, the `schema` of these media types describes one line.

An example stream:

```text
{"level": "info", "message": "started"}
{"level": "warn", "message": "slow"}
```

The call puts the declared media types in `Accept`. A line ending may be CRLF, CR or LF, blank lines are skipped, and a final line without a newline is counted. A line that is not valid JSON throws `ValidationError` from the loop (before 6.6.0 it was `SyntaxError`).

Each item is a `LogEntry` without an event wrapper:

```typescript
import { streamLogs } from './gen/clients/streamLogs'

for await (const entry of await streamLogs()) {
  console.info(entry.level, entry.message) // LogEntry
}
```

`terminator` / `maxEventSize` / `signal` work per line. `transform` applies only to Server-Sent Events. With `validator: 'zod'`, the validator runs on each line. JSON Lines has no event ID, so `lastEventId` stays empty.

### Stream options

Pass it to the call alongside the request parameters:

| Option         | What it does                                                                                                                                                                   |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `terminator`   | Ends the stream when `data` equals this value, such as `[DONE]`. Without it, the sentinel reaches your loop, or fails the `validator` when it does not match the event schema. |
| `transform`    | Maps each event before validation, for example to camelCase its keys.                                                                                                          |
| `maxEventSize` | Largest event in characters. A larger one throws a `RangeError`. Defaults to `16 * 1024 * 1024`. Set `Infinity` to turn it off.                                                |
| `signal`       | An `AbortSignal` that ends the request and the loop.                                                                                                                           |
| `eventShape`   | What the validator checks: `data` for the payload, `event` for the whole event. Generated calls set it.                                                                        |

To stop reading, `break` out of the loop. The runtime cancels the reader and releases the connection.

### Validate events

With the plugin option `validator: 'zod'`, the validator runs on the whole event for typed events and on `data` for payload streams. A failed event calls `onValidationError`. Returning `{ value }` continues, and returning nothing makes the loop throw `ValidationError` (formerly `ParseError`):

```typescript
const { stream } = await streamChat({
  body,
  onValidationError: (error, { value }) => {
    console.warn(error.issues)
    return { value }
  },
})
```

Set `validate: false` on the call or the client to skip it.

### Read the response headers

A stream result also carries the response `headers`, like a normal result. When the response declares headers such as `X-Request-ID`, the call returns `StreamResultWithHeaders`, and `headers.get` completes those names for the narrowed `status`:

```typescript
const result = await streamChat({ body: { prompt: 'Hi' } })

console.info(result.headers.get('X-Request-ID'))
```

### Resume after a drop

- `break` out of the loop to stop. The runtime cancels the reader and releases the connection
- Pass `signal` to stop from outside, and the call or the loop rejects with the signal's reason
- When the connection drops, the loop ends with the transport's error, unless [`retry`](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#retry-a-failed-call) is set

With `retry` set, the runtime retries a failed connection and reopens a dropped `text/event-stream` with a `Last-Event-ID` header. The limit counts consecutive failures, and the count starts over when the stream delivers an event. A failed reopen is thrown from the loop (even with `throwOnError: false`). A stream that has finished and JSON Lines streams are not reopened. `streamChat` is a `POST`, so it must be included in `retry.methods`:

```typescript
for await (const event of await streamChat({ body, retry: { limit: 3, methods: ['POST'] } })) render(event)
```

To resume manually, remove `retry` and send a new call with a `Last-Event-ID` header. `lastEventId` is the `id` of the last event the server completed. Declare `Last-Event-ID` as a header parameter of the operation so the call accepts it in `headers`. Adapted (not in the official docs): the example takes a `signal`, passes it to the call, and rethrows instead of retrying once the signal is aborted:

```typescript
import { ResponseError } from './gen/.kubb/client'
import { ValidationError } from './gen/.kubb/standardSchema'

async function* resumeChat(signal?: AbortSignal, attempts = 3) {
  let lastEventId = ''

  for (let attempt = 1; ; attempt++) {
    try {
      const result = await streamChat({ body, headers: lastEventId ? { 'Last-Event-ID': lastEventId } : {}, signal })
      for await (const event of result) {
        lastEventId = result.lastEventId
        yield event
      }
      return
    } catch (error) {
      if (signal?.aborted || attempt === attempts || ResponseError.is(error) || error instanceof ValidationError) throw error
    }
  }
}

const controller = new AbortController()

for await (const event of resumeChat(controller.signal)) render(event)
```

The loop rethrows the last failure, so a stream cut off midway never looks complete. `ResponseError` and `ValidationError` are rethrown immediately, because retrying does not fix them and would skip the failed event. If you pass `signal`, the abort reason is likewise rethrown. An error in `render` is thrown outside the generator and is not retried. `lastEventId` stays empty until the server sends an `id`, and an empty `id:` field clears it. An `id` containing a NULL character is ignored. Each event carries the server's `retry` hint as `retry`.

### Handle errors

A non-2xx response throws `ResponseError` from the call or the loop:

```typescript
import { ResponseError } from './gen/.kubb/client'

try {
  const { stream } = await streamChat({ body })
  for await (const event of stream) render(event)
} catch (error) {
  if (!ResponseError.is(error)) throw error
  console.error('stream rejected', error.status)
}
```

With `throwOnError: false`, like a normal call, the call resolves instead of throwing. The result has `status` and the `error` body, `data` is `undefined`, and the stream yields nothing. Check `data` to tell them apart. An empty error body sets `error` to `{ status, statusText }`. Checking `status` narrows `error` to the body the document declares for that status:

```typescript
const result = await streamChat({ body, throwOnError: false })
if (!result.data) console.error('stream rejected', result.status, result.error)
else for await (const event of result.data) render(event)
```

Like a normal call, `.unwrap()` resolves to the events. A failed call rejects with `ResponseError` by default, and with the `error` body when `throwOnError: false`:

```typescript
for await (const event of await streamChat({ body }).unwrap()) render(event)
```

A stream call that receives a JSON error body parses it like any other call. A 2xx response that is not an event stream (such as a JSON body) throws a `TypeError` carrying the body in `cause`, and an empty 2xx response ends with an empty stream. An operation that declares another content type next to `text/event-stream` or JSON Lines types becomes a normal call (see JSON or an event stream).

Declare heartbeats and `error` events in the document, and handle each in a `case` of the `switch`.

### JSON or an event stream

Some APIs, such as Wikimedia EventStreams, declare the same response as both `application/json` and `text/event-stream`. Kubb generates a normal call that returns a `RequestResult` for these. The call sends `Accept: text/event-stream`, so the server streams events. To ask for JSON, pass `contentType: { response: 'application/json' }`. Wikimedia returns a never-ending JSON Lines body for JSON, so also pass `parseAs: 'stream'` and read `result.data` with `parseJsonLines({ stream: result.data })` from `.kubb/client`. Otherwise the call waits forever for the endless body.

Check the result's `contentType`. For `text/event-stream`, `data` is a raw `ReadableStream<Uint8Array>`, which you pass to `parseEventStream` from `.kubb/client` to read the events:

```typescript
import { parseEventStream } from './gen/.kubb/client'
import { getV2StreamRecentchange } from './gen/clients/getV2StreamRecentchange'

const result = await getV2StreamRecentchange({ signal })

if (result.contentType === 'text/event-stream') {
  for await (const { data } of parseEventStream(result.data)) render(data)
} else {
  render(result.data) // the JSON body
}
```

To get a stream result with `lastEventId`, send the same request with `client.stream`. It throws a `TypeError` if the server answers with JSON:

```typescript
import { client } from './gen/.kubb/client'

const result = await client.stream({ method: 'GET', url: '/v2/stream/recentchange', eventShape: 'data', signal })
for await (const event of result) render(event.data)
```

### Stream with the client

`client.stream(config)` goes through the same interceptors and transport as `client(config)`. For a 2xx, it reads the body item by item and validates each item with `validator.response`. A non-2xx body is decoded whole, so `error` stays a value. Type it with the responses record, `ThrowOnError`, and the item type (the default is `ServerSentEvent` wrapping the success body):

Adapted (not in the official docs): `StreamLogsResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it.

```typescript
import { client, type SuccessOf } from './gen/.kubb/client'
import type { StreamLogsResponses } from './gen/types/StreamLogs'

const result = await client.stream<StreamLogsResponses, true, SuccessOf<StreamLogsResponses>>({ method: 'GET', url: '/logs' })
```

To stream another format, register a `stream` handler as in [Configure serialization](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/serialization#add-a-media-type).

### Return only the events

With the plugin option `returnType: 'data'`, a stream call returns the events, just as a normal call returns only the body:

```typescript
import { pluginAxios } from '@kubb/plugin-axios'

pluginAxios({ returnType: 'data' })
```

Both modes read the same events. A comparison for one call:

|                                                | `returnType: 'full'` (default)                                 | `returnType: 'data'`                                           |
| ---------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| The call returns                               | `Unwrappable<StreamResult<…>>`                                 | `Promise<UnwrappedStreamResult<…>>`                            |
| Call it                                        | `const result = await streamPetEvents({ path: { petId: 1 } })` | `const events = await streamPetEvents({ path: { petId: 1 } })` |
| Loop over the events                           | `for await (const event of result.stream)`                     | `for await (const event of events)`                            |
| Other ways to loop                             | `result`, `result.data`, or `.unwrap()`                        | none                                                           |
| `event.data`                                   | `PetEvent`                                                     | `PetEvent`                                                     |
| A failed call, by default                      | throws a `ResponseError`                                       | throws a `ResponseError`                                       |
| With `throwOnError: false`                     | the full result                                                | the full result, as in `'full'`                                |
| `status`, `headers`, `response`, `lastEventId` | available                                                      | only with `throwOnError: false`                                |

Loop over the events the call resolves:

```typescript
import { streamOrderEvents } from './gen/clients/streamOrderEvents'
import { streamPetEvents } from './gen/clients/streamPetEvents'

const events = await streamOrderEvents({ path: { orderId: 7 } })

for await (const event of events) {
  if (event.event === 'order_placed') render(event.data) // Order
}

for await (const { data } of await streamPetEvents({ path: { petId: 1 } })) {
  console.info(data.type) // PetEvent
}
```

A failed call throws `ResponseError` before the first event, and a disconnect is thrown from the loop:

```typescript
import { ResponseError } from './gen/.kubb/client'

try {
  for await (const event of await streamPetEvents({ path: { petId: 1 } })) render(event)
} catch (error) {
  if (!ResponseError.is(error)) throw error
  console.error('stream rejected', error.status)
}
```

With `throwOnError: false`, as with a normal call in this mode, the call returns the full result. The events are `data` for a 2xx, and checking `status` narrows `error`:

```typescript
const result = await streamPetEvents({ path: { petId: 1 }, throwOnError: false })

if (!result.data) console.error('stream rejected', result.status, result.error)
else for await (const event of result.data) render(event)
```

Events alone carry neither `response` nor `lastEventId`. To resume a dropped stream, use the default `returnType: 'full'`, or get the full result with `throwOnError: false`.

### The runtime files

`.kubb/sse.ts` holds `parseEventStream` / `parseJsonLines` and the media types `eventStream` / `jsonLines` / `streamMediaTypes`. The types `ServerSentEvent` / `TypedEvent` / `EventStreamOptions` / `StreamOptions` / `StreamResult` / `StreamResultWithHeaders` are in `.kubb/core.ts`. A stream operation takes `StreamOptions` and returns `StreamResult` (`StreamResultWithHeaders` when the response declares headers). These types are the stream versions of `Options` / `RequestResult` / `RequestResultWithHeaders`. `.kubb/client.ts` re-exports `sse.ts`, so import everything from the client. Kubb regenerates these files on every run, so do not edit them:

```typescript
import type { ServerSentEvent } from './gen/.kubb/client'
```

## Notes

- Adapted (not in the official docs): `StreamLogsResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it
- Adapted (not in the official docs): the manual `resumeChat` example accepts a `signal`, passes it to `streamChat`, and rethrows when `signal.aborted` so aborts are not retried
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids such as `petId` become `number`. The default is `bigint`, and calls then pass `1n`
- JSON Lines (`application/jsonl` / `application/x-ndjson` / `application/json-seq`) was added in 6.0. The query plugins and `@kubb/plugin-mcp` generate no hooks for JSON Lines operations, just as for event streams
- Migration (5.x → 6.0): `toEventStream(call, { shape })` is replaced by `client.stream({ ...config, eventShape })`, and `EventStreamResult` / `EventStreamCall` are gone in favor of `StreamResult` named with the responses record and the event type, such as `StreamResult<StreamPetsResponses, true, ServerSentEvent<PetEvent>>` (a stream typed with `TypedEvent<…>` stays the same); `ServerSentEvent`, `TypedEvent`, and `StreamResult` moved from `.kubb/sse.ts` to `.kubb/client.ts` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (5.x → 6.0): an operation whose only success content type is JSON Lines now returns a `StreamResult` with one parsed item per line (it used to return the whole body as one string); a stream response that declares headers returns `StreamResultWithHeaders`, or `UnwrappedStreamResultWithHeaders` with `returnType: 'data'`; a stream call sends `Accept: text/event-stream` (or the JSON Lines media type); an aborted call or stream rejects with the signal's reason (migrate-to-v6)
- Migration (5.12 → 5.13): a successful stream call with a body that is not a stream, such as a JSON body, throws a `TypeError` with the body as its `cause`, and an event the server ends without a blank line is dropped, as browser `EventSource` does, so end every event with a blank line (migrate-to-v6, "From 5.12 or earlier")
- Migration (6.0.1 → 6.8.4): the official guide was reorganized (How Kubb detects a stream / Stop, abort, and resume / Handle errors / JSON or an event stream / Stream with the client), and the resume example now retries a failed reconnect and rethrows the last failure, without skipping events after a validation / render error (6.7 series). The `retry` option can reopen a dropped `text/event-stream` with `Last-Event-ID` (6.3.0). A 2xx whose body is not a stream gives a `TypeError` carrying the body in `cause`, an event over `maxEventSize` gives a `RangeError`, an invalid JSON line gives `ValidationError` (changed from `SyntaxError` in 6.6.0), and an item that does not match the schema gives `ValidationError` (unless `onValidationError` returns `{ value }`). Errors inside the loop skip `client.interceptors.error`, except when a failed `retry` reopen gets an error status or a non-stream body
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/server-sent-events (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/server-sent-events.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- Resolved in 6.8.4: the reconnect example now assigns `lastEventId = result.lastEventId` directly, so an empty `id:` field resets the resume position as described above

## Related

- [fetch-serialization](./axios-serialization.md)
- [fetch-error-handling](./axios-error-handling.md)
- [fetch-server-sent-events](./fetch-server-sent-events.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
