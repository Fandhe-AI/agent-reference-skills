---
source: https://developers.cloudflare.com/durable-objects/api/stub/
---

# DurableObjectStub

`DurableObjectStub` is the client used to invoke methods on a remote Durable Object. Its type is generic so RPC methods defined on the class can be called on the stub.

## Signature / Usage

```js
import { DurableObject } from "cloudflare:workers";

// Durable Object
export class MyDurableObject extends DurableObject {
	constructor(ctx, env) {
		super(ctx, env);
	}

	async sayHello() {
		return "Hello, World!";
	}
}

// Worker
export default {
	async fetch(request, env) {
		// A stub is a client used to invoke methods on the Durable Object
		const stub = env.MY_DURABLE_OBJECT.getByName("foo");

		// Methods on the Durable Object are invoked via the stub
		const rpcResponse = await stub.sayHello();

		return new Response(rpcResponse);
	},
};
```

```js
const id = env.MY_DURABLE_OBJECT.newUniqueId();
const stub = env.MY_DURABLE_OBJECT.get(id);
console.assert(id.equals(stub.id), "This should always be true");

const namedStub = env.MY_DURABLE_OBJECT.getByName("foo");
console.assert(namedStub.name === "foo", "This should always be true");
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `id` | `DurableObjectId` | — | The ID used to create the stub. |
| `name` | `string \| undefined` | — | Name given via `getByName` or an ID from `idFromName`. `undefined` if the ID came from `newUniqueId`. |

## Notes

### connect (public beta)

Raw TCP connections to Workers and Durable Objects are in public beta. `connect(address, options)` opens a raw TCP connection to the Durable Object and invokes its `connect()` handler (see the base class page). `address` is a `host:port` string or a `SocketAddress` with `hostname` and `port`; the object receives the resulting `host:port` string as the socket's `localAddress`. `options` is an optional `SocketOptions`. It returns a `Socket`.

```ts
connect(address: SocketAddress | string, options?: SocketOptions): Socket
```

```ts
export default {
	async connect(socket: Socket, env: Env): Promise<void> {
		const stub = env.TCP_SESSION.getByName("shared-session");
		const durableObjectSocket = stub.connect("tcp-session:8080", {
			allowHalfOpen: true,
		});

		try {
			await durableObjectSocket.opened;
			await Promise.all([
				socket.readable.pipeTo(durableObjectSocket.writable),
				durableObjectSocket.readable.pipeTo(socket.writable),
			]);
		} finally {
			await Promise.allSettled([socket.close(), durableObjectSocket.close()]);
		}
	},
} satisfies ExportedHandler<Env>;
```

### Other notes

- Durable Objects have E-order semantics: multiple calls to the same object are delivered in the order made, implemented by the Cap'n Proto RPC protocol. There are no ordering guarantees between different stubs.
- If a stub throws an exception, all in-flight and future calls on it fail; recreate the stub to continue.
- The runtime may retry a failed call before the exception reaches your code; see the automatic-retries page.
- Source: https://developers.cloudflare.com/durable-objects/api/stub/index.md (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [DurableObjectNamespace](./namespace.md)
- [DurableObjectId](./id.md)
- [Create stubs and send requests](./create-stubs-and-send-requests.md)
- [Automatic retries](./automatic-retries.md)
- [Troubleshooting](./troubleshooting.md)
