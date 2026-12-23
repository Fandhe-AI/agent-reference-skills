---
source: https://developers.cloudflare.com/workers/runtime-apis/tcp-sockets/
---

# TCP sockets

The Workers runtime provides the `connect()` API for creating outbound TCP connections from Workers. It returns a socket with readable and writable streams, imported from `cloudflare:sockets`. The same `Socket` type carries inbound TCP connections and UDP flows into the `connect()` handler.

## Signature / Usage

```typescript
import { connect } from 'cloudflare:sockets';

export default {
  async fetch(req): Promise<Response> {
    const gopherAddr = { hostname: "gopher.floodgap.com", port: 70 };
    const url = new URL(req.url);

    try {
      const socket = connect(gopherAddr);

      const writer = socket.writable.getWriter()
      const encoder = new TextEncoder();
      const encoded = encoder.encode(url.pathname + "\r\n");
      await writer.write(encoded);
      await writer.close();

      return new Response(socket.readable, { headers: { "Content-Type": "text/plain" } });
    } catch (error) {
      return new Response("Socket connection failed: " + error, { status: 500 });
    }
  }
} satisfies ExportedHandler;
```

`connect(address: SocketAddress | string, options?: optional SocketOptions)` : `Socket`

`connect()` accepts either a `"hostname:port"` string (for example `"db.example.com:5432"`) or a `SocketAddress` object. Do not pass a URL string with a scheme (such as `https://db.example.com`): `connect()` requires a hostname and an explicit port without a scheme and throws a `TypeError` otherwise. Configure TLS with `secureTransport`, not a URL scheme.

## Options / Props

### `SocketAddress`

| Name | Type | Description |
|------|------|-------------|
| `hostname` | string | The hostname to connect to. Example: `cloudflare.com`. |
| `port` | number | The port number to connect to. Example: `5432`. |

### `SocketOptions`

| Name | Type | Description |
|------|------|-------------|
| `secureTransport` | "off" \| "on" \| "starttls" (default `off`) | Whether to use TLS. `off`: no TLS. `on`: TLS from the start of the connection. `starttls`: no TLS initially, upgradable by calling `startTls()`. `on` and `startTls()` require TLS 1.2 or higher (TLS 1.0 / 1.1 rejected) and verify the server certificate hostname, expiration, and chain against trusted public CA roots. Custom CA certificates, turning off certificate verification, and `startTls({ expectedServerHostname })` are not supported. |
| `allowHalfOpen` | boolean (default `false`) | When `false`, the writable side automatically closes on EOF; when `true`, it remains open on EOF. Similar to the Node.js `net` module option. |

### `SocketInfo`

| Name | Type | Description |
|------|------|-------------|
| `remoteAddress` | string \| undefined | Address of the remote peer. May not always be set. |
| `localAddress` | string \| undefined | Address of the local network endpoint. May not always be set. |

### `Socket`

| Name | Type | Description |
|------|------|-------------|
| `protocol` | "tcp" \| "udp" | Read-only; available when UDP ingress is enabled. Distinguishes TCP connections from UDP flows in a `connect()` handler. |
| `readable` | ReadableStream | Readable side of the socket. TCP chunks are byte streams; for inbound UDP flows each chunk is one datagram (`Uint8Array`). |
| `writable` | WritableStream | Writable side; accepts `ArrayBuffer` or `ArrayBufferView` values (such as `Uint8Array`). For inbound UDP flows each write sends one datagram. |
| `opened` | `Promise<SocketInfo>` | Resolved when the connection is established; rejected on error. |
| `closed` | `Promise<void>` | Resolved when the socket is closed; rejected on error. |
| `close()` | `Promise<void>` | Closes a TCP socket, forcibly closing both streams. For inbound UDP flows, return from `connect()` to end the flow. |
| `startTls()` | Socket | Upgrades an insecure socket to TLS, returning a new `Socket`. Requires `secureTransport: "starttls"` on the initial `connect()`. |

StartTLS example:

Adapted (not in the official docs): `connect()` calls moved from module top level into a `fetch` handler; see Notes.

```typescript
import { connect } from "cloudflare:sockets"

export default {
  async fetch(request): Promise<Response> {
    const address = {
      hostname: "example-postgres-db.com",
      port: 5432
    };
    const socket = connect(address, { secureTransport: "starttls" });
    const secureSocket = socket.startTls();
    // ... use secureSocket.readable / secureSocket.writable
    return new Response("ok");
  }
} satisfies ExportedHandler;
```

Closing a connection:

Adapted (not in the official docs): duplicate `const reader` redeclaration removed, the second `getReader()` replaced with a read on the already-acquired reader, and the code moved from module top level into a `fetch` handler; see Notes.

```typescript
import { connect } from "cloudflare:sockets"

export default {
  async fetch(request): Promise<Response> {
    const socket = connect({ hostname: "my-url.com", port: 70 });
    const reader = socket.readable.getReader();
    socket.close();

    // After close() is called, you can no longer read from the readable side of the socket.
    // Use the reader acquired above: a second getReader() would throw because the stream
    // is already locked, regardless of close().
    try {
      const { done } = await reader.read(); // may resolve with done: true instead of throwing
      return new Response("readable side is closed, done=" + done);
    } catch (e) {
      return new Response("readable side is no longer usable: " + e, { status: 500 });
    }
  }
} satisfies ExportedHandler;
```

## Notes

- Adapted from the official docs: the official "Closing a connection" snippet redeclares `const reader` on the failing line, which is a syntax error before `close()` is ever reached; the redeclaration was dropped. The official snippet then calls `socket.readable.getReader()` a second time and says it fails after `close()`; that call would throw a `TypeError` because the first reader still holds the stream lock, whether or not the socket was closed, so it does not demonstrate closing. The example now reads from the already-acquired reader instead.
- Reader lock and socket lifetime are independent: `getReader()` locks the stream until `releaseLock()` and says nothing about the connection, while `socket.close()` ends the connection and forcibly closes both streams. After `close()`, a read on the held reader settles as closed (`done: true`) or rejects, depending on how the stream ended; this page does not specify which, so handle both.
- Adapted from the official docs: the official StartTLS and "Closing a connection" snippets call `connect()` at module top level, which conflicts with the rule below that sockets must be created inside a handler; both were wrapped in a `fetch` handler (the surrounding handler and return values are not in the official snippets).
- For PostgreSQL, use Hyperdrive (https://developers.cloudflare.com/hyperdrive/), which provides `connect()` with built-in connection pooling and query caching.
- Outbound TCP connections are sourced from a prefix that is not part of the published Cloudflare IP ranges. Outbound sockets to Cloudflare IP ranges are blocked.
- `startTls()` can only be called if `secureTransport` is `starttls`; once called, the initial socket is closed and existing readers/writers no longer work (create new ones from the returned socket). Call it only once per socket.
- Wrap socket creation, reads and writes in `try...catch` to handle errors.
- TCP sockets cannot be created in global scope and shared across requests; always create them within a handler (`fetch()`, `scheduled()`, `queue()`) or `alarm()`.
- Each open socket counts towards the maximum simultaneous open connections limit.
- In a Durable Object, an open socket keeps the object in memory and incurs duration charges for up to 15 minutes per connection; after that the socket keeps operating but standard eviction rules resume.
- Outbound connections on port `25` (SMTP) are blocked by default; use Cloudflare Email Workers.
- To handle inbound TCP connections or UDP flows, export a `connect()` handler. Another Worker can forward a TCP connection over a service binding, or you can create a Spectrum application with the Worker as its origin (https://developers.cloudflare.com/spectrum/how-to/route-traffic-to-a-worker/) to accept public TCP or UDP traffic. Inbound TCP and UDP traffic is in public beta.
- Workers VPC: `connect()` over VPC Networks and TCP VPC Services can open TLS connections with `secureTransport: "on"`; no compatibility flag is needed, and `starttls` is not supported there. VPC Services use their own TLS settings (custom CA and client certificates); VPC Networks verify against publicly trusted CAs using the hostname passed to `connect()`. The public-CA-only restriction above is therefore for direct sockets, not VPC Services. Source: https://developers.cloudflare.com/changelog/post/2026-12-22-tls-connect/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)
- `startTls()` is not supported on inbound sockets delivered by Spectrum to a Worker's `connect()` handler; see ../handlers-context/connect.md for supported TLS options.
- Type definitions (`@cloudflare/workers-types` 5.20261217.1): `Socket.protocol` is `"tcp" | "udp"`; `SocketInfo.remoteAddress` and `SocketInfo.localAddress` are `string | undefined`.
- Troubleshooting: `proxy request failed, cannot connect to the specified address` (disallowed address such as Cloudflare IPs, `localhost`, private network IPs; use `fetch` for HTTP on port 80/443); `TCP Loop detected` (Worker connecting back to itself; unsupported); `Connections to port 25 are prohibited`.
- Source: https://developers.cloudflare.com/workers/runtime-apis/tcp-sockets/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [Streams](./streams.md)
- [Fetch](./fetch.md)
- [Encoding](./encoding.md)
