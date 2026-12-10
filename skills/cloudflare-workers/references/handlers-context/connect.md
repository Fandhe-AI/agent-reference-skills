---
source: https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/
---

# Connect handler

The `connect()` handler receives inbound TCP connections as a `Socket`. Use the socket's readable and writable streams to inspect data, implement a TCP protocol, or proxy the connection to another service. Inbound TCP connections to Workers are in public beta.

## Signature / Usage

```ts
export default {
	async connect(
		socket: Socket,
		env: Env,
		ctx: ExecutionContext,
	): Promise<void> {
		const { remoteAddress, localAddress } = await socket.opened;
		console.log("TCP connection opened", {
			remoteAddress,
			localAddress,
		});

		await socket.readable.pipeTo(socket.writable);
	},
} satisfies ExportedHandler<Env>;
```

The example echoes each byte back to the client. Await all stream operations that must remain active for the connection. When the handler's returned promise settles, the inbound socket closes. A Worker without a `connect()` handler rejects forwarded TCP connections.

Forward connections between Workers: another Worker can open a TCP connection through a service binding. This caller returns the bytes sent by the receiving Worker:

```ts
export default {
	fetch(request, env) {
		const socket = env.BACKEND.connect("backend:1234");
		return new Response(socket.readable);
	},
};
```

The receiving Worker can export a `connect()` handler or implement it on a `WorkerEntrypoint` class. Configure the `BACKEND` binding to target this entrypoint:

```ts
import { WorkerEntrypoint } from "cloudflare:workers";

export class Backend extends WorkerEntrypoint {
	async connect(socket: Socket): Promise<void> {
		const writer = socket.writable.getWriter();
		await writer.write(new TextEncoder().encode("Hello from Worker B\n"));
		await writer.close();
	}
}
```

Proxy a TCP connection: the following handler creates an outbound TCP socket and pipes data in both directions.

```ts
import { connect } from "cloudflare:sockets";

export default {
	async connect(socket: Socket): Promise<void> {
		const upstream = connect(
			{ hostname: "origin.example.com", port: 5432 },
			{ allowHalfOpen: true },
		);

		try {
			await upstream.opened;
			await Promise.all([
				socket.readable.pipeTo(upstream.writable),
				upstream.readable.pipeTo(socket.writable),
			]);
		} finally {
			await Promise.allSettled([socket.close(), upstream.close()]);
		}
	},
} satisfies ExportedHandler;
```

Local development: configure a raw TCP listener in `wrangler.jsonc` for your `connect()` handler.

```jsonc
{
	"connect": [{ "protocol": "tcp", "port": 8788 }],
}
```

```sh
npx wrangler dev
```

Then connect a TCP client to port `8788`:

```sh
echo "Hello, Worker" | nc localhost 8788
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `socket` | Socket | The established inbound connection. `socket.readable` contains bytes sent by the client; `socket.writable` sends bytes to the client; `socket.opened` resolves to a `SocketInfo` with the connection addresses; `socket.closed` settles when the connection closes. |
| `env` | Env | The Worker's bindings. |
| `ctx` | ExecutionContext | The handler's execution context. |

Return value: `void` or `Promise<void>`. Keep the returned promise pending while the Worker is processing the connection.

### Connection addresses

- For connections delivered by Spectrum, `remoteAddress` contains the original client's IP address and source port. Extract the IP address for client identification, such as rate limiting.
- `localAddress` contains the destination IP address and Spectrum edge port. Use the port to identify which application port received the connection.
- Addresses include the port, such as `203.0.113.7:12345`. IPv6 addresses use brackets, such as `[2001:db8::1]:12345`. `remoteAddress` is `undefined` when client address metadata is unavailable.
- For service bindings, `localAddress` contains the address the caller passed to `connect()`.

## Notes

- Public beta: use a Spectrum application with a Worker origin (https://developers.cloudflare.com/spectrum/how-to/route-tcp-traffic-to-a-worker/) to send public TCP connections to this handler. Sending an HTTP `CONNECT` request to a Worker's public URL does not invoke this handler.
- Inbound sockets preserve TCP half-closes. When a client closes its writable side, the Worker can continue sending data through `socket.writable`. Set `allowHalfOpen: true` on outbound sockets when a proxy must preserve this behavior (also on intermediate sockets when either side must keep sending after an end-of-file signal).
- TLS: Spectrum Enterprise can terminate TLS before forwarding the connection to the Worker. Without Spectrum TLS termination, the Worker can proxy encrypted bytes to a backend service that terminates TLS. Calling `socket.startTls()` on an inbound socket delivered by Spectrum is not supported, including when Spectrum TLS termination is turned off. SMTP on port `587` and IMAP on port `143` can negotiate a TLS upgrade with STARTTLS; proxy these connections to a backend that handles the upgrade and TLS handshake, because Spectrum TLS termination expects TLS from the start of the connection.
- The TCP `connect()` handler does not require a compatibility flag. Deploy the Worker before selecting it as a Spectrum origin. UDP flows in the `connect()` handler require the `udp_ingress` compatibility flag (see ../configuration/compatibility-flags-platform.md).
- Outbound TCP connections to Cloudflare IP addresses are blocked. Do not connect the Worker back to its own Spectrum hostname.
- Wrangler serves HTTP on port `8787` by default. The separate TCP port is set by the `connect` configuration; it does not follow the HTTP port automatically.
- To expose the Worker publicly, create a Spectrum application with the Worker as its origin. Spectrum accepts connections on the configured hostname and edge port, then invokes this handler. Dashboard, Cloudflare CLI, and REST API instructions are at https://developers.cloudflare.com/spectrum/how-to/route-tcp-traffic-to-a-worker/.
- For a gRPC example (bidirectional streaming through Spectrum, a Worker, and a Cloudflare Container), see https://developers.cloudflare.com/containers/examples/bidirectional-grpc/; the cloudflare-sandbox-containers skill covers Containers.
- Type definitions (checked against `@cloudflare/workers-types` 5.20261208.1): `ExportedHandler.connect` is `(socket: Socket, env: Env, ctx: ExecutionContext) => void | Promise<void>`; the `WorkerEntrypoint` / `DurableObject` method is `connect?(socket: Socket): void | Promise<void>`. The `connect` Wrangler configuration key (array of `{ protocol: "tcp", port, address? }`) exists in the `wrangler` 4.172.1 config schema.
- Source: https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [Context (ctx)](./context.md)
- [Handlers overview](./handlers-overview.md)
- [TCP sockets and service bindings](../bindings-rpc/README.md)
- [Web APIs](../web-apis/README.md)
