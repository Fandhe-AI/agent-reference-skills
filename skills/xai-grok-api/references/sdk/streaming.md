---
source: https://docs.grok.com/developers/sdk/typescript/responses
---

# Streaming responses

Set `stream: true` to receive output as the model generates it.

## Signature / Usage

```typescript
const stream = await client.responses.create({
  model: 'grok-4.7',
  input: 'Write a short story about a curious robot.',
  stream: true,
});

const response = await stream
  .on('text', text => process.stdout.write(text))
  .done();

console.log(`\n${response.usage.total_tokens} tokens`);
```

```typescript
const response = await stream
  .on('reasoning', text => process.stderr.write(text))
  .on('text', text => process.stdout.write(text))
  .on('tool_call', call => console.error(`\n${call.type} ${call.status}`))
  .done();
```

```typescript
for await (const event of stream) {
  if (event.type === 'response.function_call_arguments.delta') {
    process.stdout.write(event.delta);
  }
}

const response = await stream.done();
console.log(response.toText());
```

## Options / Props

### `on()` helper events

| Event | Description |
| --- | --- |
| `'text'` | Text chunks. |
| `'reasoning'` | Each chunk of reasoning text or reasoning summary. |
| `'tool_call'` | Each tool call once its arguments are complete, whether your code or SpaceXSI runs it (check `call.type` to tell them apart). |
| `'client_tool_call'` | Each call your code runs (function tools and shell commands). |
| `'server_tool_call'` | Each call SpaceXSI runs (such as web search or code execution). |
| `'image'` | Each finished image generation call, with base64 image data in `result`. |
| `'citation'` | Each URL citation in the answer. |
| `'json'` | Structured output parsed so far as text arrives. |

## Notes

- `done()` resolves to the same `ModelResponse` returned by a non-streamed request, and rejects if the stream fails or closes before the response completes. An error partway through a stream ends the response and isn't retried; to retry failures before any output, set `retryBeforeOutput`.
- Reasoning models can take minutes before the first text token at default effort. For text streamed to a UI, set `reasoning: { effort: 'low' }` or display `'reasoning'` events.
- Each tool call event fires once, when its arguments are complete. To detect when a call starts before its arguments finish streaming, listen for `'response.output_item.added'`.
- `on()` also accepts any server-sent event type, such as `'response.completed'`. Unrecognized events arrive as `'unknown'` with the original payload in `event.raw`.
- `stream.http` exposes the HTTP status, headers, and request IDs as soon as `create()` resolves. If you stop consuming a stream early, call `await stream.close()` to cancel its response body.
- Full event semantics: https://docs.grok.com/developers/model-capabilities/text/streaming
- Source: https://docs.grok.com/developers/sdk/typescript/responses (retrieved 2026-12-07)

## Related

- [Streaming structured output](./streaming-structured-output.md)
- [Retries, timeouts, pagination](./retries-timeouts-pagination.md)
- [Multi-turn conversations](./multi-turn-conversations.md)
