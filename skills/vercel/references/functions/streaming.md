# Streaming

Streaming sends an HTTP response in chunks as data becomes available, so a chat app can show the start of an answer while the model generates the rest.

## Signature / Usage

```ts title="app/api/streaming-example/route.ts"
import { createTextStreamResponse, streamText, toTextStream } from 'ai';

export async function GET() {
  const model = process.env.AI_GATEWAY_MODEL;
  if (!model) return new Response('Missing AI_GATEWAY_MODEL', { status: 500 });

  const result = streamText({
    model,
    prompt: 'Explain how a browser renders a web page.',
  });
  return createTextStreamResponse({
    stream: toTextStream({ stream: result.stream }),
  });
}
```

In Next.js create the route under `app/` even if the rest of the project uses the Pages Router. For a standalone function, use `api/chat-example.ts` instead and request `/api/chat-example`.

```bash
curl --no-buffer http://localhost:3000/api/streaming-example
```

### Prerequisites

- A Vercel Function in a Node.js project
- AI Gateway set up, with `AI_GATEWAY_API_KEY` available locally (on Vercel, OpenID Connect can be used instead)
- `AI_GATEWAY_MODEL` set to a text generation model ID in `creator/model-name` format
- AI SDK 7: `npm i ai@7`

Each request calls the model and can incur charges; protect the route before making it public.

## Supported Runtimes

| Runtime | Streaming support |
|---------|------------------|
| Node.js | Yes (default) |
| Python | Yes |
| Edge | Yes (must begin response within 25s; stream up to 300s, see [edge-runtime.md](./edge-runtime.md)) |

## Web Streams

- Return a `Response` whose body is a `ReadableStream`; set status and headers before the first chunk. If the function fails after that, the client can receive an incomplete response
- Read `response.body` as a stream (`await response.text()` waits for the whole body). For UTF-8 text, pipe through `TextDecoderStream` so a character split across chunks decodes correctly
- Chunk boundaries don't mark the end of a word or record; buffer unfinished lines before parsing (e.g. one JSON object per line)
- Backpressure: fetch the next record in the stream's `pull()` callback; when copying to a `WritableStream`, await each `writer.write()`
- For chats with citations or tool calls, use the AI SDK data stream protocol instead of the text stream protocol

## Other Providers

To call Hugging Face directly, install `@ai-sdk/huggingface`, set `HUGGINGFACE_API_KEY`, pass `huggingFace(modelId)` as `model`, and use `toTextStream` / `createTextStreamResponse` as above. A plain model string routes through AI Gateway.

## Duration

Streaming doesn't extend a function's maximum duration. Configure `maxDuration` for the full response; on timeout the stream can end mid-answer. See [max-duration.md](./max-duration.md). To run work after the response, use `waitUntil()` (see [functions-api-reference.md](./functions-api-reference.md)).

## Notes

- While a Python function streams, each write to standard output creates a separate Runtime Logs entry; check that Log Drains can handle the extra entries and format
- Source: https://vercel.com/docs/functions/streaming-functions (fetched 2026-12-26)

## Related

- [edge-runtime.md](./edge-runtime.md)
- [node-js-runtime.md](./node-js-runtime.md)
- [fluid-compute.md](./fluid-compute.md)
- [limitations.md](./limitations.md)
