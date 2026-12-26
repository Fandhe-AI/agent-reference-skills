# plugin-client: Stream Server-Sent Events and JSON Lines

## Signature / Usage

Add `client.stream` and its types to your client module, so streamed operations compile and yield typed events or lines.

### Add a stream method

A Server-Sent Events or JSON Lines operation calls `client.stream<TResponses, ThrowOnError, TItem>(config)` instead of `client`, and expects a `Promise<StreamResult<TResponses, ThrowOnError, TItem>>`:

```typescript [src/gen/clients/chat/streamChat.ts]
export function streamChat<ThrowOnError extends boolean = true>(
  options: Options<StreamChatOptions, ThrowOnError> = {},
): Promise<StreamResult<StreamChatResponses, ThrowOnError, TypedEvent<SuccessOf<StreamChatResponses>>>> {
  const { client: apiClient = client, ...config } = options

  return apiClient.stream<StreamChatResponses, ThrowOnError, TypedEvent<SuccessOf<StreamChatResponses>>>({
    method: 'POST',
    url: '/chat',
    contentType: { response: 'text/event-stream' },
    eventShape: 'event',
    rawData: true,
    ...config,
    throwOnError: config.throwOnError ?? true,
  })
}
```

```typescript [src/client.ts]
export type SuccessOf<TResponses> = TResponses[Extract<keyof TResponses, '200' | '201' | '202' | '203' | '204' | '205' | '206' | '207' | '208' | '226' | '2xx'>]

export type ServerSentEvent<TData = unknown> = { data: TData; event: string; id?: string; retry?: number }

export type TypedEvent<TEvent> = TEvent & Pick<ServerSentEvent, 'id' | 'retry'>

export type StreamResult<TResponses, ThrowOnError extends boolean = true, TEvent = ServerSentEvent<SuccessOf<TResponses>>> = {
  stream: AsyncGenerator<TEvent>
  response: Response
}

client.stream = async <TResponses, ThrowOnError extends boolean = true, TEvent = ServerSentEvent<SuccessOf<TResponses>>>(
  config: RequestConfig,
): Promise<StreamResult<TResponses, ThrowOnError, TEvent>> => {
  // send the request, then parse the body into TEvent values
}
```

Export `client.stream` and `StreamResult` on top of the [contract](./client-write-your-client.md). A custom client gets no typed response headers.

### Type each item

`TItem` follows the document:

| The document           | `TItem`                                                          | Also export               |
| ---------------------- | ---------------------------------------------------------------- | ------------------------- |
| Names each event       | `TypedEvent<SuccessOf<TResponses>>`                              | `SuccessOf`, `TypedEvent` |
| Streams JSON Lines     | `SuccessOf<TResponses>`                                          | `SuccessOf`               |
| Types only the payload | Left out. Default it to `ServerSentEvent<SuccessOf<TResponses>>` | None                      |

### Read the stream fields

Declare these on `RequestConfig`:

| Field         | Passed when                                                      | Value                                                                  |
| ------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `contentType` | The operation has a body, streams, or offers `text/event-stream` | `request`: body media type. `response`: `Accept` value.                |
| `eventShape`  | Server-Sent Events                                               | `'event'` or `'data'`: what `validator.response` checks on each event. |
| `rawData`     | Server-Sent Events that type `data` as a string                  | `true`, or those event names. Keep their `data` as text.               |

A JSON Lines call, such as `application/jsonl`, passes its media type in `contentType.response` and expects one parsed item per line. The shared runtime's `sse.ts` exports `parseJsonLines`, and `parseEventStream`, which applies `rawData`.

### Streams with full or data return types

With [`returnType`](../plugins/plugin-client.md#returntype) `'full'` or `'data'`, stream operations also import `StreamOptions`, and `StreamResult` (`'full'`) or `UnwrappedStreamResult` (`'data'`). These need a `StreamResult` with `data` and `error`, unlike the minimal type above. `@kubb/plugin-client/templates/core.ts` exports them all, and the [shared runtime](./client-write-your-client.md) ships `client.stream`.

## Notes

- Source inconsistency: the page says a custom client gets no typed response headers and lists "None" to export for a payload-only stream, but when a response declares headers the 6.9.2 generator (`packages/plugin-client/src/builders/returnStatement.ts`) imports `StreamResultWithHeaders` (`UnwrappedStreamResultWithHeaders` with `returnType: 'data'`) from the client, plus `SuccessOf` and `ServerSentEvent` for a payload-only stream. Export these from a custom client that serves such operations.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/streaming (`packages/plugin-client/docs/guides/streaming.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
- [fetch-server-sent-events](./fetch-server-sent-events.md)
- [axios-server-sent-events](./axios-server-sent-events.md)
