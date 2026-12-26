# plugin-axios: Server-sent events

## Signature / Usage

Consume typed server-sent events and JSON Lines with the generated Axios client, and stop, resume, or handle errors.

### How Kubb detects a stream

Kubb generates a stream call when the success response declares only a stream content type:

| The success response declares                                                              | Each item                                      |
| ------------------------------------------------------------------------------------------ | ---------------------------------------------- |
| `text/event-stream`, and the item schema declares `event` or `data`                        | `TypedEvent<Item>`, narrowed by `event.event`  |
| `text/event-stream`, with any other item schema                                            | `ServerSentEvent<Item>`, with `Item` in `data` |
| `application/jsonl`, `application/x-ndjson`, `application/json-seq`, or a `+json-seq` type | `Item`, one per line                           |

An `application/json-seq` record must fit on one line. With `text/event-stream` next to another content type, Kubb generates a normal call instead. See [JSON or an event stream](#json-or-an-event-stream).

OpenAPI 3.2 puts the schema of one event or line on `itemSchema`, here with named events:

```yaml [petStore.yaml]
/chat:
  post:
    operationId: streamChat
    responses:
      '200':
        content:
          text/event-stream:
            itemSchema:
              type: object
              required: [event]
              oneOf:
                - properties:
                    event: { const: message_delta }
                    data: { $ref: '#/components/schemas/MessageDelta' }
                - properties:
                    event: { const: ping }
```

For a payload only, set `itemSchema: { $ref: '#/components/schemas/PetEvent' }`, and add `schema: { type: string }` for tools that do not read `itemSchema`. For JSON Lines, put the `itemSchema` under `application/jsonl`. In OpenAPI 3.0 and 3.1, put the item schema on `schema` instead, with a `discriminator` on `event` for typed events.

When an event's `data` is a string with `contentMediaType: application/json` and a `contentSchema`, Kubb types and parses it as that schema.

### The generated function

```typescript
export function streamChat<ThrowOnError extends boolean = true>(
  options: StreamOptions<StreamChatOptions, ThrowOnError> = {},
): Unwrappable<StreamResult<StreamChatResponses, ThrowOnError, TypedEvent<SuccessOf<StreamChatResponses>>>>
```

A `StreamResult` has the `RequestResult` fields of the first connection, plus `stream` and `lastEventId`, and iterates its items. [Stream Server-Sent Events and JSON Lines](./client-streaming.md#type-each-item) in `@kubb/plugin-client` explains the item type argument.

| Setting                       | The call returns                                                                                                    |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Default                       | `Unwrappable<StreamResult<…>>`                                                                                      |
| `returnType: 'data'`          | `Promise<UnwrappedStreamResult<…>>`: the items, or the full result with `throwOnError: false`                       |
| The response declares headers | The `…WithHeaders` variant of either type, such as `StreamResultWithHeaders`, so `headers.get` suggests their names |

A call also takes these stream options:

| Option         | What it does                                                                                   |
| -------------- | ---------------------------------------------------------------------------------------------- |
| `terminator`   | Ends the stream when an event's `data`, or a JSON line, equals this value, such as `[DONE]`.   |
| `transform`    | Maps each server-sent event before validation. Not for JSON Lines.                             |
| `maxEventSize` | The most characters in one event or line. Default `16 * 1024 * 1024`. `Infinity` turns it off. |
| `signal`       | An `AbortSignal` that ends the request and the loop.                                           |

> [!NOTE]
> In the browser, a stream call switches to the axios fetch adapter, because the default XHR adapter buffers the whole body. An `adapter` you set on the call or on `getAxiosInstance()` is kept. In Node.js, the axios http adapter streams the body, with its proxy and agent settings.

### Consume items

```typescript [Typed events]
for await (const event of await streamChat({ body: { prompt: 'Hi' }, terminator: '[DONE]' })) {
  if (event.event === 'message_delta') render(event.data.text) // MessageDelta
}
```

```typescript [Payload only]
const { stream } = await streamPetEvents({ path: { petId: 1 } })
for await (const { data } of stream) console.info(data.type) // PetEvent
```

```typescript [JSON Lines]
for await (const entry of await streamLogs()) console.info(entry.level) // LogEntry
```

With `returnType: 'data'`, the call resolves to the items.

An undeclared event falls through your checks, so declare heartbeat and `error` events too. An unnamed event takes `message`. The `id` carries over to later events, and `retry` holds the reconnect hint.

With `validator: 'zod'`, each item is validated: the whole event for typed events, `data` for a payload, and each line for JSON Lines. To keep going past a failing item, return `{ value }` from `onValidationError`.

### Stop, abort, and resume

- `break` out of the loop to stop. The runtime cancels the reader and releases the connection.
- Pass `signal` to stop from outside. The call or the loop rejects with the signal's reason.
- A dropped connection ends the loop with the transport's error, unless [`retry`](./axios-base-url.md) is set.

With `retry`, the runtime retries a failed connect and reopens a dropped `text/event-stream` with a `Last-Event-ID` header. The limit counts failures in a row, and resets after each delivered event. A failed reopen throws from the loop, also with `throwOnError: false`. The runtime does not reopen a stream that ends, or a JSON Lines stream. `streamChat` is a `POST`, so `retry.methods` has to name it:

```typescript
for await (const event of await streamChat({ body, retry: { limit: 3, methods: ['POST'] } })) render(event)
```

To resume by hand, leave `retry` off and send a new call with a `Last-Event-ID` header, declared as a header parameter in the spec. `lastEventId` is the `id` of the last event the server completed:

```typescript
async function* resumeChat(attempts = 3) {
  let lastEventId = ''

  for (let attempt = 1; ; attempt++) {
    try {
      const result = await streamChat({ body, headers: lastEventId ? { 'Last-Event-ID': lastEventId } : {} })
      for await (const event of result) {
        lastEventId = result.lastEventId
        yield event
      }
      return
    } catch (error) {
      if (attempt === attempts || ResponseError.is(error) || error instanceof ValidationError) throw error
    }
  }
}

for await (const event of resumeChat()) render(event)
```

The loop rethrows the last failure, so a cut stream never looks complete. It rethrows a `ResponseError` or `ValidationError` at once, because a retry would skip the failing event. Rethrow your abort reason the same way. An error from `render` is thrown outside the generator, so it is never retried.

#### Event IDs when you resume

- `lastEventId` is empty until the server sends an `id`, and an empty `id:` clears it. After a clear, the resume loop sends no `Last-Event-ID`.
- A connection that drops before its first event keeps the ID from the connection before.
- A JSON Lines stream has no event IDs.
- With `returnType: 'data'`, the items carry no `lastEventId`, so pass `throwOnError: false` to get the full result.

### Handle errors

| What happens                                | Where it fails                                                                                     |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Non-2xx response                            | The call throws a `ResponseError`.                                                                 |
| Non-2xx response with `throwOnError: false` | The call resolves with `status` and `error`. `data` is `undefined`, and the stream yields nothing. |
| 2xx response whose body is not a stream     | The call throws a `TypeError` with the body as its `cause`.                                        |
| 2xx response with an empty body             | No error. The stream is empty.                                                                     |
| Dropped connection or abort                 | The loop throws.                                                                                   |
| An item fails its schema                    | The loop throws a `ValidationError`, unless `onValidationError` returns `{ value }`.               |
| An event is larger than `maxEventSize`      | The loop throws a `RangeError`.                                                                    |
| A JSON line is not valid JSON               | The loop throws a `SyntaxError`.                                                                   |

An error thrown from the loop skips `client.interceptors.error`, except a failed `retry` reopen that gets an error status or a body that is not a stream. In a response interceptor on a stream call, `data` is the raw body stream. `.unwrap()` resolves to the items, as on a regular call.

### JSON or an event stream

When `text/event-stream` sits next to another success type, such as `application/json`, Kubb generates a normal call that sends `Accept: text/event-stream`. Pass `contentType: { response: 'application/json' }` to ask for JSON. When the server streams, `data` is the raw `ReadableStream<Uint8Array>`. Read it with `parseEventStream`, or with `parseJsonLines({ stream })` for JSON Lines:

```typescript
if (result.contentType === 'text/event-stream') for await (const { data } of parseEventStream(result.data)) render(data)
```

### Stream with the client

`client.stream(config)` sends a stream request by hand, with the same interceptors and transport as `client(config)`, and validates each item with `validator.response`:

Adapted (not in the official docs): `StreamLogsResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it.

```typescript
const result = await client.stream<StreamLogsResponses, true, SuccessOf<StreamLogsResponses>>({
  method: 'GET',
  url: '/logs',
  contentType: { response: 'application/jsonl' },
})
```

- Without `contentType.response` or an `Accept` header, `client.stream` sends `Accept: text/event-stream`.
- The item type defaults to `ServerSentEvent` around the success body.
- Pass `eventShape` and `rawData` as a generated call does. [Read the stream fields](./client-streaming.md#read-the-stream-fields) in `@kubb/plugin-client` explains both. Without `rawData`, `data` is parsed as JSON when it parses.
- To stream another format, register a `stream` handler, as [Add a media type](./axios-serialization.md#add-a-media-type) shows.

Import every stream helper and type, such as `parseEventStream` and `StreamResult`, from `.kubb/client`. Do not edit the `.kubb/` files, because Kubb rewrites them on each run. The parsers follow the WHATWG event stream rules.

## Notes

- Migration (5.x → 6.0): `toEventStream(call, { shape })` is replaced by `client.stream({ ...config, eventShape })`, and `EventStreamResult` / `EventStreamCall` are gone in favor of `StreamResult` named with the responses record and the event type, such as `StreamResult<StreamPetsResponses, true, ServerSentEvent<PetEvent>>` (a stream typed with `TypedEvent<…>` stays the same); `ServerSentEvent`, `TypedEvent`, and `StreamResult` moved from `.kubb/sse.ts` to `.kubb/client.ts` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (5.x → 6.0): an operation whose only success content type is JSON Lines now returns a `StreamResult` with one parsed item per line (it used to return the whole body as one string); a stream response that declares headers returns `StreamResultWithHeaders`, or `UnwrappedStreamResultWithHeaders` with `returnType: 'data'`; a stream call sends `Accept: text/event-stream` (or the JSON Lines media type); an aborted call or stream rejects with the signal's reason (migrate-to-v6)
- Migration (5.12 → 5.13): a successful stream call with a body that is not a stream, such as a JSON body, throws a `TypeError` with the body as its `cause`, and an event the server ends without a blank line is dropped, as browser `EventSource` does, so end every event with a blank line (migrate-to-v6, "From 5.12 or earlier")
- Migration (6.0.1 → 6.8.4): the official guide was reorganized (How Kubb detects a stream / Stop, abort, and resume / Handle errors / JSON or an event stream / Stream with the client), and the resume example now retries a failed reconnect and rethrows the last failure, without skipping events after a validation / render error (6.7 series). The `retry` option can reopen a dropped `text/event-stream` with `Last-Event-ID` (6.3.0). A 2xx whose body is not a stream gives a `TypeError` carrying the body in `cause`, an event over `maxEventSize` gives a `RangeError`, an invalid JSON line gives `ValidationError` (changed from `SyntaxError` in 6.6.0), and an item that does not match the schema gives `ValidationError` (unless `onValidationError` returns `{ value }`). Errors inside the loop skip `client.interceptors.error`, except when a failed `retry` reopen gets an error status or a non-stream body
- Adapted (not in the official docs): `StreamLogsResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: JSON Lines (`application/jsonl` / `application/x-ndjson` / `application/json-seq`) was added in 6.0. The query plugins and `@kubb/plugin-mcp` generate no hooks for JSON Lines operations, just as for event streams
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/server-sent-events (`packages/plugin-axios/docs/guides/server-sent-events.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [fetch-serialization](./axios-serialization.md)
- [fetch-error-handling](./axios-error-handling.md)
- [fetch-server-sent-events](./fetch-server-sent-events.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
