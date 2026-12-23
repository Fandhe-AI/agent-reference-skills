---
source: https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/
---

# Connect handler

The `connect()` handler receives inbound TCP connections and UDP flows as a `Socket`. Pair it with a Spectrum application to handle non-HTTP protocols: inspect or proxy TCP byte streams (such as gRPC, MQTT, or custom binary protocols), or receive and reply to UDP messages (such as device telemetry, syslog, or multiplayer game traffic). Inbound TCP and UDP traffic to Workers is in public beta.

## Signature / Usage

```ts
export default {
	async connect(
		socket: Socket,
		env: Env,
		ctx: ExecutionContext,
	): Promise<void> {
		const { remoteAddress, localAddress } = await socket.opened;
		console.log("Connection opened", {
			remoteAddress,
			localAddress,
		});

		await socket.readable.pipeTo(socket.writable);
	},
} satisfies ExportedHandler<Env>;
```

The example echoes incoming data back to the client. Await all stream operations that must remain active for the connection or flow. When the handler's returned promise settles, the inbound socket closes. Without a `connect()` handler, forwarded TCP connections are rejected and UDP packets receive no reply.

### UDP flows

Spectrum groups packets that share the same client source IP address and source port into a single UDP flow, and invokes `connect()` once for that flow, not once per packet.

- **One chunk equals one packet**: each chunk from `socket.readable` is one complete UDP datagram payload as a `Uint8Array`, and each write to `socket.writable` sends one packet back to that client. Empty packets are valid, so iterate with `for await` or check the reader's `done` flag instead of treating a zero-length chunk as the end of the flow.
- **Flows end on inactivity**: when a client stops sending, Spectrum closes the flow after an idle timeout and `socket.readable` ends (`done: true`). A later packet, or a changed IP address or source port (for example after a NAT rebind), starts a new `connect()` invocation. Keep short-lived per-flow state in local variables, and store durable or cross-client state in a Durable Object keyed by an application-level identifier inside the payload.
- **Reply on the inbound flow and bridge to bindings**: UDP ingress has no outbound UDP socket API, and a UDP `Socket` cannot be transferred over Workers RPC. Process packets in the Worker, pass payloads to bindings (Durable Objects over RPC, batched writes to Basin Pipelines), and write replies back to `socket.writable`. Return from `connect()` when you finish and release your writer lock in `finally`.
- **Avoid UDP fragmentation**: Spectrum drops fragmented UDP packets. Keep UDP payloads under 1,200 bytes.

### Route UDP messages to a Durable Object

Extract a session or room identifier from each packet, pass the `Uint8Array` payload to the Durable Object over Workers RPC, and write any reply bytes back on `socket.writable`. Each room maps to its own Durable Object, so traffic scales across sessions and survives client IP or source-port changes.

```ts
import { DurableObject } from "cloudflare:workers";

interface Env {
	GAME_ROOM: DurableObjectNamespace<GameRoom>;
}

const encoder = new TextEncoder();

export class GameRoom extends DurableObject<Env> {
	packets = 0;

	async handleMessage(
		client: string,
		payload: Uint8Array,
	): Promise<Uint8Array | null> {
		this.packets += 1;
		return encoder.encode(
			`room ack #${this.packets} for ${client} (${payload.byteLength} bytes)\n`,
		);
	}
}

export default {
	async connect(socket: Socket, env: Env): Promise<void> {
		const { remoteAddress } = await socket.opened;
		const writer = socket.writable.getWriter();

		try {
			for await (const packet of socket.readable) {
				// First byte identifies the room; remaining bytes are the payload
				if (packet.byteLength < 2) {
					continue;
				}
				const room = env.GAME_ROOM.getByName(`room-${packet[0]}`);
				const reply = await room.handleMessage(
					remoteAddress ?? "unknown",
					packet.subarray(1),
				);
				if (reply) {
					await writer.write(reply);
				}
			}
		} finally {
			writer.releaseLock();
		}
	},
} satisfies ExportedHandler<Env>;
```

### Batch UDP telemetry into Basin Pipelines

Do not make a subrequest for every packet: awaiting a remote write per packet stalls the receive loop and quickly hits per-invocation subrequest limits or per-queue throughput caps. Buffer packets in memory and flush them in batches to a Basin Pipelines stream (up to 1 GB/s per stream, delivered to R2 as Parquet or Apache Iceberg), flushing the remainder in `finally`.

```ts
import type { Pipeline } from "cloudflare:pipelines";

type TelemetryEvent = {
	source: string | undefined;
	payload: string;
	receivedAt: number;
};

interface Env {
	TELEMETRY: Pipeline<TelemetryEvent>;
}

const BATCH_SIZE = 100;
const decoder = new TextDecoder();

export default {
	async connect(socket: Socket, env: Env): Promise<void> {
		const { remoteAddress } = await socket.opened;
		const batch: TelemetryEvent[] = [];

		try {
			for await (const packet of socket.readable) {
				batch.push({
					source: remoteAddress,
					payload: decoder.decode(packet),
					receivedAt: Date.now(),
				});

				if (batch.length >= BATCH_SIZE) {
					await env.TELEMETRY.send(batch.splice(0, batch.length));
				}
			}
		} finally {
			if (batch.length > 0) {
				await env.TELEMETRY.send(batch);
			}
		}
	},
} satisfies ExportedHandler<Env>;
```

### Handle both TCP and UDP in one Worker

With UDP ingress enabled, check `socket.protocol` to dispatch each transport.

```ts
const prefix = new TextEncoder().encode("udp: ");

export default {
	async connect(socket: Socket): Promise<void> {
		if (socket.protocol === "udp") {
			const writer = socket.writable.getWriter();
			try {
				for await (const packet of socket.readable) {
					const reply = new Uint8Array(prefix.byteLength + packet.byteLength);
					reply.set(prefix, 0);
					reply.set(packet, prefix.byteLength);
					await writer.write(reply);
				}
			} finally {
				writer.releaseLock();
			}
			return;
		}

		await socket.readable.pipeTo(socket.writable);
	},
} satisfies ExportedHandler;
```

### Forward connections between Workers

Another Worker can open a TCP connection through a service binding. Service-binding `connect()` supports TCP only; to forward UDP payloads, pass the `Uint8Array` bytes over Workers RPC. This caller returns the bytes sent by the receiving Worker:

```ts
export default {
	fetch(request, env) {
		const socket = env.BACKEND.connect("backend:1234");
		return new Response(socket.readable);
	},
} satisfies ExportedHandler<Env>;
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

### Proxy a TCP connection

The following handler creates an outbound TCP socket and pipes data in both directions.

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

### Local development

Use the Cloudflare CLI (`cf`) or Wrangler to test TCP and UDP `connect()` handlers without creating a Spectrum application. Configure one or more `connect` triggers.

`cloudflare.config.ts`:

```ts
import { defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
  worker: {
  	name: "my-worker",
  	entrypoint,
  	// Set this to today's date
  	compatibilityDate: "2026-12-23",
  	triggers: [
  		triggers.connect({ protocol: "tcp", port: 8788 }),
  		triggers.connect({ protocol: "udp", port: 9000 }),
  	],
  },
});
```

Wrangler:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "my-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "connect": [
    {
      "protocol": "tcp",
      "port": 8788
    },
    {
      "protocol": "udp",
      "port": 9000
    }
  ]
}
```

```toml
name = "my-worker"
main = "src/index.ts"
# Set this to today's date
compatibility_date = "2026-12-23"

[[connect]]
protocol = "tcp"
port = 8788

[[connect]]
protocol = "udp"
port = 9000
```

Start `cf dev` or `npx wrangler dev`, then send test traffic:

```sh
# TCP
echo "Hello, Worker" | nc localhost 8788

# UDP
printf "Hello, Worker\n" | nc -u -w 1 localhost 9000
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `socket` | Socket | The established inbound connection or UDP flow. `socket.protocol` is `"tcp"` or `"udp"` (available when UDP ingress is enabled); `socket.readable` receives data from the client; `socket.writable` sends data to the client; `socket.opened` resolves to a `SocketInfo` with the connection addresses; `socket.closed` settles when the connection or flow closes. |
| `env` | Env | The Worker's bindings. |
| `ctx` | ExecutionContext | The handler's execution context. |

Return value: `void` or `Promise<void>`. Keep the returned promise pending while the Worker is processing the connection or flow.

### Compare TCP and UDP

| Behavior | TCP | UDP |
| --- | --- | --- |
| Data unit | Continuous byte stream | Discrete packets / datagrams (`Uint8Array`) |
| Handler invocation | Once per TCP connection | Once per UDP flow (client IP and source port) |
| End of stream | Client closes connection (`FIN` or `RST`) | Flow goes idle (inactivity timeout) |
| Outbound sockets | Supported via `connect()` | Not supported (reply on the inbound flow only) |
| Transfer `Socket` over RPC or service bindings | Supported | Not supported (pass `Uint8Array` payloads over RPC) |
| Edge TLS termination | Spectrum Enterprise (`tls: "flexible"`) | Not supported |
| Compatibility requirement | None | Compatibility date `2026-12-16` or later, or `udp_ingress` |

### Connection addresses

- For connections and flows delivered by Spectrum, `remoteAddress` contains the original client's IP address and source port. Extract the IP address for client identification, such as rate limiting. For UDP applications, Spectrum uses `remoteAddress` to group packets into a single flow.
- `localAddress` contains the destination IP address and Spectrum edge port. Use the port to identify which application port received the traffic.
- Addresses include the port, such as `203.0.113.7:12345`. IPv6 addresses use brackets, such as `[2001:db8::1]:12345`. `remoteAddress` is `undefined` when client address metadata is unavailable.
- For service bindings, `localAddress` contains the address the caller passed to `connect()`.

## Notes

- Public beta: use a Spectrum application with a Worker origin (https://developers.cloudflare.com/spectrum/how-to/route-traffic-to-a-worker/) to send public TCP or UDP traffic to this handler. Sending an HTTP `CONNECT` request to a Worker's public URL does not invoke this handler.
- Inbound TCP does not require a compatibility flag. Inbound UDP requires a compatibility date of `2026-12-16` or later, or the `udp_ingress` flag (see ../configuration/compatibility-flags-platform.md). Deploy the Worker before selecting it as a Spectrum origin.
- The room identifier in the Durable Object example is the first byte of a packet sent by the client, so it is not authenticated. Do not use it for authorization.
- Inbound TCP sockets preserve half-closes. When a client closes its writable side, the Worker can continue sending data through `socket.writable`. Set `allowHalfOpen: true` on outbound and intermediate sockets when either side must keep sending after an end-of-file signal.
- TLS (TCP): Spectrum Enterprise can terminate TLS before forwarding the connection. Without it, the Worker can proxy encrypted bytes to a backend that terminates TLS. Calling `socket.startTls()` on an inbound socket delivered by Spectrum is not supported, including when Spectrum TLS termination is turned off. SMTP on port `587` and IMAP on port `143` can negotiate a TLS upgrade with STARTTLS; proxy these to a backend that handles the upgrade, because Spectrum TLS termination expects TLS from the start of the connection.
- Outbound TCP connections to Cloudflare IP addresses are blocked. Do not connect the Worker back to its own Spectrum hostname.
- Local development: `idleTimeoutMs` (`idle_timeout_ms` in Wrangler) and `maxPendingBytes` (`max_pending_bytes` in Wrangler) on a UDP trigger simulate flow idle timeouts and burst queue drops. The HTTP development server listens on port `5173` in `cf dev` and port `8787` in Wrangler; raw TCP and UDP listeners always use the ports set in the `connect` triggers.
- For a gRPC example (bidirectional streaming through Spectrum, a Worker, and a Cloudflare Container), see https://developers.cloudflare.com/containers/examples/bidirectional-grpc/; the cloudflare-sandbox-containers skill covers Containers.
- Type definitions (checked against `@cloudflare/workers-types` 5.20261217.1): `Socket.protocol` is `"tcp" | "udp"`. The `wrangler` 4.177.0 config schema accepts `protocol: "udp"` with `idle_timeout_ms` and `max_pending_bytes` in `connect`. The earliest version with UDP support was not checked.
- Source: https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [Context (ctx)](./context.md)
- [Handlers overview](./handlers-overview.md)
- [TCP sockets and service bindings](../bindings-rpc/README.md)
- [Web APIs](../web-apis/README.md)
