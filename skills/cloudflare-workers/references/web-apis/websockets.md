---
source: https://developers.cloudflare.com/workers/runtime-apis/websockets/
---

# WebSockets

WebSockets allow you to communicate in real time with your Cloudflare Workers.

## Signature / Usage

```js
// { 0: <WebSocket>, 1: <WebSocket> }
let websocketPair = new WebSocketPair();
```

The `WebSocketPair` is an Object with two WebSockets at keys `0` and `1`, commonly referred to as `client` and `server`:

```js
let [client, server] = Object.values(new WebSocketPair());
```

## Options / Props

### Methods

| Name | Parameters | Description |
|------|------------|-------------|
| `accept(options?)` | `options` object (optional): `allowHalfOpen` boolean (optional, default `false`) | Accepts the WebSocket connection and begins terminating requests for the WebSocket on Cloudflare's global network. When `allowHalfOpen` is `true`, the runtime does not automatically send a reciprocal Close frame when a Close frame is received from the peer; `readyState` remains `CLOSING` until you explicitly call `close()`. Useful for WebSocket proxying. |
| `addEventListener(eventWebSocketEvent, callbackFunctionFunction)` | `event` WebSocketEvent; `callbackFunction(messageMessage)` Function | Adds callbacks executed when an event occurs on the WebSocket. |
| `close(codenumber, reasonstring)` | `code` integer (optional; close code per the WebSocket spec); `reason` string (optional; human-readable) | Closes the WebSocket connection. |
| `send(messagestring \| ArrayBuffer \| ArrayBufferView)` | `message` | Sends a message to the other WebSocket in this pair. Strings and numbers are cast to strings; objects and arrays should be cast to JSON strings using `JSON.stringify` and parsed in the client. |

### Properties

| Name | Type | Description |
|------|------|-------------|
| `readyState` | number | Current state: `WebSocket.CONNECTING` = `0` (not yet open), `WebSocket.OPEN` = `1` (open and ready), `WebSocket.CLOSING` = `2` (closing), `WebSocket.CLOSED` = `3` (closed). |
| `binaryType` | string | How binary frames are surfaced to the `message` event: `"blob"` or `"arraybuffer"`. Consulted when each incoming binary frame is dispatched, so assigning a new value affects subsequent messages only. Default is controlled by the `websocket_standard_binary_type` compatibility flag. |

### Events

| Event | Description |
|-------|-------------|
| `close` | The WebSocket has closed. The `CloseEvent` includes `code` (number), `reason` (string), and `wasClean` (boolean). |
| `error` | An error occurred with the WebSocket. |
| `message` | A new message received from the client, including the data passed by the client. |

`Message` type: `data` (any; data from the other WebSocket in your pair), `type` (string; defaults to `message`).

## Notes

- Adapted from the official docs: the `binaryType` opt-out example awaited `fetch()` at module top level, which Workers forbid (I/O is only allowed inside a handler); it is wrapped in a `fetch` handler.
- The `send()` row follows the official text; the standard `send()` accepts only `string`, `ArrayBuffer`, or an `ArrayBufferView`, so stringify other values yourself.
- WebSocket messages received by a Worker have a size limit of 32 MiB (33,554,432 bytes). A larger message automatically closes the WebSocket with a `1009` "Message is too large" response.
- Disconnects: a connection can end when a client disconnects or loses network connectivity, which does not mean the server shut down. A client reports close code `1006` when the connection ends without a Close frame (the server does not send it, and the code alone does not identify the cause). Reconnect with backoff and jitter and restore the application session.
- Connection lifetime: during routine runtime updates, existing connections can remain open until the grace period for runtime updates ends, after which they are disconnected. Crashes and shutdowns can disconnect clients earlier. Design clients to reconnect and restore application state.
- Close behavior: with the `web_socket_auto_reply_to_close` compatibility flag (enabled by default on compatibility dates on or after `2026-04-07`), the runtime automatically sends a reciprocal Close frame when it receives one; `readyState` becomes `CLOSED` before the `close` event fires. Calling `close()` inside the `close` handler does nothing, provided its arguments are valid (see the `close()` argument rules below). On earlier dates (or with `web_socket_manual_reply_to_close`), receiving a Close frame leaves the socket `CLOSING` and your code must call `close()`; otherwise the client may see `1006` abnormal closure.
- `close()` arguments: by default, Workers accepts close codes from `1000` through `4999`, except `1004`, `1005`, `1006`, and `1015` (reserved codes that cannot be sent in a Close frame). Do not pass every received close code back to `close()`; an invalid code throws an `InvalidAccessError`. With the `pedantic_wpt` compatibility flag, `close()` accepts only `1000` or codes from `3000` through `4999`, matching the WebSocket standard; for application-defined codes use the private-use range `4000-4999` (`3000-3999` is reserved for registered libraries, frameworks, and applications). If you provide a reason, also provide a code, otherwise `close()` throws an `InvalidAccessError`. With the `websocket_close_reason_byte_limit` compatibility flag (enabled by default on compatibility dates on or after `2026-03-03`), a reason longer than 123 UTF-8 bytes throws a `SyntaxError`. The runtime validates arguments before checking the connection state, so these errors can also occur when the WebSocket is already closing or closed.
- `send()` after a Close frame: calling `send()` after sending a Close frame throws a `TypeError`. This includes automatic replies to received Close frames.
- State and error behavior (accepted Worker WebSockets, including hibernatable WebSockets accepted with `DurableObjectState.acceptWebSocket()`). `readyState` alone does not determine whether `send()` throws, because `CLOSING` can mean either side has sent a Close frame:

  | State or condition | `send()` | `close()` with valid arguments |
  | --- | --- | --- |
  | `OPEN` after acceptance | Queues the message. | Starts the closing handshake. |
  | `CLOSING` after sending a Close frame | Throws `TypeError`. | Does nothing. |
  | `CLOSING` after receiving a Close frame, before replying, while the connection is still writable | Queues the message. | Sends a Close frame to complete the handshake. |
  | `CLOSED` after sending and receiving Close frames | Throws `TypeError`. | Does nothing. |

  After a connection failure, `send()` may silently discard messages; a non-throwing call does not guarantee delivery. The receive-only `CLOSING` case applies to manual-reply and half-open modes, and to hibernatable WebSockets. For standard WebSockets with automatic replies enabled, the runtime closes the outgoing side before delivering the `close` event. When a hibernatable WebSocket receives a Close frame, reply with `ws.close()` in `webSocketClose()` unless you have already closed the outgoing side; this is required even when `web_socket_auto_reply_to_close` is enabled (before your reply `readyState` is `CLOSING`, afterward `CLOSED`; an abnormal disconnection reported as `1006` has no Close frame to acknowledge). Before accepting the server side of a `WebSocketPair`, `send()` throws `TypeError` and `close()` with valid arguments also throws `TypeError`; call `accept()` or `DurableObjectState.acceptWebSocket()` first.
- WebSockets created with `new WebSocket(url)` always auto-reply to Close frames and cannot pass `allowHalfOpen` (they are automatically accepted). For half-open behavior on a client WebSocket, use `fetch()` with the `Upgrade: websocket` header, then call `resp.webSocket.accept({ allowHalfOpen: true })`.
- Binary messages: text frames always arrive as strings. With the `websocket_standard_binary_type` compatibility flag (enabled by default on compatibility dates on or after `2026-03-17`), `binaryType` defaults to `"blob"`; without it, `"arraybuffer"`. With `"blob"`, reading bytes is asynchronous (`await event.data.arrayBuffer()` or `await event.data.bytes()`), so the handler must be `async`. Assign `binaryType` before calling `accept()` to guarantee all messages use the same type. The `no_websocket_standard_binary_type` flag opts the whole Worker out. This flag has no effect on the Durable Object hibernatable WebSocket `webSocketMessage` handler, which always receives `ArrayBuffer`.
- For coordinating multiple WebSocket connections (chat rooms, game matches) use Durable Objects (cloudflare-stateful skill; https://developers.cloudflare.com/durable-objects/) and its extended WebSockets API (https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

Close handling example:

```js
server.addEventListener("close", (event) => {
  // readyState is already CLOSED — no need to call server.close().
  console.log(server.readyState); // WebSocket.CLOSED
  console.log(event.code);        // 1000
  console.log(event.wasClean);    // true
});
```

Half-open mode for proxying (assumes the `pedantic_wpt` compatibility flag is disabled):

```js
server.accept({ allowHalfOpen: true });

server.addEventListener("close", (event) => {
  // readyState is still CLOSING here, giving you time
  // to coordinate the close on the other side.
  console.log(server.readyState); // WebSocket.CLOSING

  // Preserve the peer's code and reason when they can be sent.
  if (event.code >= 1000 && event.code < 5000 &&
      ![1004, 1005, 1006, 1015].includes(event.code)) {
    server.close(event.code, event.reason);
  } else {
    server.close();
  }
});
```

Preserve a sendable peer code and its reason when replying manually; replacing every code with `1000` loses distinctions such as going away (`1001`), policy violations (`1008`), and application-defined errors. With `pedantic_wpt` enabled, you cannot manually forward protocol codes such as `1001` or `1008` unchanged through `close()`. The example omits both arguments for codes that cannot be sent; for `1005`, calling `close()` preserves the absence of a status code. Codes such as `1006` describe a local failure and cannot be forwarded as Close frames; if a backend disconnects abnormally, a proxy can close its downstream client connection with `1011` to report an unexpected server condition. Choose an error code appropriate to the connection and application instead of reporting normal closure (`1000`).

`binaryType` opt-out for a single WebSocket:

Adapted (not in the official docs): wrapped in a `fetch` handler because `fetch()` cannot run in global scope; see Notes.

```js
export default {
  async fetch(request) {
    const resp = await fetch("https://example.com", {
      headers: { Upgrade: "websocket" },
    });
    const ws = resp.webSocket;

    // Opt back into ArrayBuffer delivery for this WebSocket.
    ws.binaryType = "arraybuffer";
    ws.accept();

    ws.addEventListener("message", (event) => {
      if (typeof event.data === "string") {
        // Text frame.
      } else {
        // event.data is an ArrayBuffer because we set binaryType above.
      }
    });
    return new Response("connected");
  },
};
```
- Source: https://developers.cloudflare.com/workers/runtime-apis/websockets/ (cloudflare-docs production 9849621, fetched 2026-12-10); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [Response (webSocket property)](./response.md)
- [Fetch](./fetch.md)
- [EventSource](./eventsource.md)
