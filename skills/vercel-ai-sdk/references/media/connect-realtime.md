---
source: https://ai-sdk.dev/docs/reference/ai-sdk-core/connect-realtime
---

# experimental_connectRealtime

Opens a server-owned WebSocket connection to a realtime model. It sends normalized client events and yields normalized server events, so you don't wire the socket, the serializer, and the event parser yourself. Provider credentials stay on your server. Part of the experimental realtime API.

## Signature / Usage

```ts
import { google } from '@ai-sdk/google';
import { experimental_connectRealtime as connectRealtime } from 'ai';
import { WebSocket } from 'ws';

const session = await connectRealtime({
  model: google.experimental_realtime('gemini-live-duplex-1', {
    api: 'interactions',
    conversation: 'continuous',
  }),
  sessionConfig: { voice: 'Kore' },
  webSocket: WebSocket,
});

await session.send({
  type: 'input-video-append',
  frame: jpegBase64,
  mediaType: 'image/jpeg',
});

for await (const event of session.events) {
  if (event.type === 'audio-chunk') playAudio(event.delta);
}
```

## Options / Props

Parameters:

| Name | Type | Description |
| --- | --- | --- |
| model | `RealtimeModel` | A realtime model that supports server-owned WebSocket connections (`server-websocket` in `model.capabilities.connections`). |
| sessionConfig | `Experimental_RealtimeSessionConfig \| false` (Optional) | Sent as the model's startup event (`session-update` or `session-start`) right after the socket opens. Defaults to `{}` (provider defaults). Set to `false` to send the startup event yourself. |
| intent | `'conversation' \| 'transcription'` (Optional) | Session intent passed to the model. Defaults to the model default. |
| webSocket | `Experimental_RealtimeWebSocketConstructor` (Optional) | WebSocket implementation. Provider credentials are sent as headers, which the global `WebSocket` of browsers and Node.js does not support; pass a header-capable implementation such as `WebSocket` from `ws`. |
| abortSignal | `AbortSignal` (Optional) | Rejects the connection promise while connecting. After opening, closes the socket and throws the abort reason from the event iterator. |

Returns `Promise<Experimental_RealtimeConnection>`, resolving once the socket is open and, unless `sessionConfig` is `false`, the startup event has been sent:

| Name | Type | Description |
| --- | --- | --- |
| events | `AsyncIterable<Experimental_RealtimeServerEvent>` | Normalized server events in arrival order. Iterate once. Ends when the socket closes; throws on abnormal close or an unparseable frame. Stopping iteration early closes the connection. |
| send | `(event: Experimental_RealtimeClientEvent) => Promise<void>` | Serializes a normalized client event with the model and sends it, in call order. Events the model serializes to `null` are skipped. |
| close | `(options?: { timeoutMs?: number }) => Promise<void>` | The first call sets the deadline and stops accepting new sends. Waits up to `timeoutMs` (default 15 seconds), including queued sends and any `session-close` event; on timeout or finalization failure, requests socket closure and resolves without waiting for the transport. |

## Notes

- Use it on a trusted server only: the connection uses the long-lived credentials of the provider the model was created with.
- Provider health checks (for example, ping/pong) are answered automatically.
- The event buffer has no size limit. A slow reader does not slow down the provider, so audio can accumulate in memory. Start reading `events` as soon as you connect; if you cannot keep up, close the session or abort it.
- Reconnects are not automatic. Handle provider reconnection notices (exposed as `custom` events) in your application.
- The iterator yields buffered events before throwing, so a timeout can follow final usage if the socket stays open.
- Source: https://ai-sdk.dev/docs/reference/ai-sdk-core/connect-realtime (ai@7.1.19, retrieved 2026-12-24)

## Related

- [Realtime](./realtime.md)
- [useRealtime](../ui/use-realtime.md)
