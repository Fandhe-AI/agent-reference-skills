---
source: https://developers.cloudflare.com/workers/runtime-apis/rpc/lifecycle/
---

# RPC lifecycle

Memory and resource management for RPC stubs: explicit disposal with `using`, automatic disposal rules, `dup()`, and `RpcTarget` disposers.

## Signature / Usage

```js
{
	using counter = await env.COUNTER_SERVICE.newCounter();
	await counter.increment(2);
	await counter.increment(4);
}
```

is equivalent to:

```js
{
	const counter = await env.COUNTER_SERVICE.newCounter();
	try {
		await counter.increment(2);
		await counter.increment(4);
	} finally {
		counter[Symbol.dispose]();
	}
}
```

### Disposer on an `RpcTarget`

```js
class Foo extends RpcTarget {
	[Symbol.dispose]() {
		// ...
	}
}
```

### `dup()`

```js
let stub = await env.SOME_SERVICE.getThing();

// Create a duplicate.
let stub2 = stub.dup();

// Call some function that will dispose the stub.
await func(stub);

// stub2 is still valid
```

Sending the same object several times with independent stubs:

```js
import { RpcTarget, RpcStub } from "cloudflare:workers";

class Foo extends RpcTarget {
	// ...
}

let obj = new Foo();
let stub = new RpcStub(obj);
await rpc1(stub.dup()); // sends a dup of `stub`
await rpc2(stub.dup()); // sends another dup of `stub`
stub[Symbol.dispose](); // disposes the original stub

// obj's disposer will be called when the other two stubs
// are disposed remotely.
```

### Canceling calls

There are two ways to cancel an RPC call: dispose the promise the call returned, or pass the callee an `AbortSignal` and abort it. Dispose the call unless the callee has to stop its own work.

**Dispose the call** (`rpc_dispose_cancels_call` flag). This example gives up on a search after one second:

```ts
export default {
	async fetch(request: Request, env: Env) {
		const query = new URL(request.url).searchParams.get("q") ?? "";
		const call = env.SEARCH.search(query);
		const timer = setTimeout(() => call[Symbol.dispose](), 1000);
		try {
			return Response.json(await call);
		} catch (err) {
			if (err instanceof Error && err.name === "AbortError") {
				return new Response("Search timed out", { status: 504 });
			}
			throw err;
		} finally {
			clearTimeout(timer);
		}
	},
};
```

The callee needs no code for this:

```ts
import { WorkerEntrypoint } from "cloudflare:workers";

export class Search extends WorkerEntrypoint {
	async search(query: string) {
		const response = await fetch(
			`https://search.example.com/?q=${encodeURIComponent(query)}`,
		);
		return await response.json();
	}
}
```

The caller's `await` rejects with an `AbortError` right away. The callee's execution context ends, unless it holds other stubs or has pending `ctx.waitUntil()` tasks, and its pending I/O is canceled, the same as when an HTTP client disconnects. Disposing works for any method without callee changes, stops the caller waiting immediately, releases the stubs the callee received, and works with `using` declarations.

**Pass an `AbortSignal`** (`enable_abortsignal_rpc` flag). The callee gets a signal of its own that aborts with the same reason when the caller aborts. Use it when canceling the call does not stop the work: Durable Objects (pending I/O belongs to the object, so a canceled call still runs to completion) and work that continues after the call returns. This example stops a Durable Object's report when the client that asked for it disconnects:

```ts
import { DurableObject } from "cloudflare:workers";

export class Reports extends DurableObject {
	async build(signal: AbortSignal) {
		const ids = (await this.ctx.storage.get<string[]>("ids")) ?? [];
		const rows = [];
		for (const id of ids) {
			signal.throwIfAborted();
			const response = await fetch(`https://api.example.com/items/${id}`, {
				signal,
			});
			rows.push(await response.json());
		}
		return rows;
	}
}

export default {
	async fetch(request: Request, env: Env) {
		const stub = env.REPORTS.getByName("daily");
		const controller = new AbortController();
		const call = stub.build(controller.signal);
		request.signal.addEventListener("abort", () => {
			controller.abort(); // Tells the object to stop.
			call[Symbol.dispose](); // Stops waiting for the result.
		});
		return Response.json(await call);
	},
};
```

`request.signal` aborts when the client disconnects for compatibility dates on or after `2026-11-17`, or with the `enable_request_signal` flag. A signal passed over RPC behaves as follows:

- It can be passed in either direction, nested in other values, as the `signal` of a `Request`, and on to further calls.
- The abort reason is copied with the structured clone algorithm. If the signal aborts after being sent and the reason cannot be cloned, the receiver gets a `DataCloneError` as the reason.
- Holding the signal does not keep either execution context open.
- The signal aborts only when the sender aborts it, not when the sender's execution context ends or disconnects. To cancel in that case, dispose the call.
- A Durable Object receives aborts, and passes them on to forwarded signals, while it is running. A stateless Worker does so only while its execution context lasts, which `ctx.waitUntil()` can extend.

## Notes

- While a stub exists on the caller, the remote object cannot be garbage collected; isolates cannot see each other's GC, so callers should dispose stubs explicitly for best performance.
- Explicit Resource Management is a TC39 proposal (described as Stage 3 in the source; check current status) (`using`, `Symbol.dispose`, `Symbol.asyncDispose`). Wrangler v4+ supports `using` natively; with earlier versions dispose manually.
- Automatic disposal: (1) at the end of an event handler / execution context (for `fetch()`, when the response is sent; it ends early if the client disconnects, or can be extended by `ctx.waitUntil()`); (2) stubs received as RPC parameters are disposed when the call returns (use `dup()` to keep them longer); (3) disposing a returned object disposes the stubs inside it.
- An RPC-invoked `WorkerEntrypoint` context ends when the RPC returns, unless stubs were passed, in which case it is extended until all such stubs are disposed and their calls have returned. If the client disconnects, the server context is canceled immediately.
- With the `rpc_dispose_cancels_call` compatibility flag (see ../configuration/compatibility-flags-platform.md), disposing the promise returned by an RPC call before it settles cancels the call: the promise rejects with an `AbortError`, and the callee releases the stubs it received for that call. A Durable Object's method still runs to completion when its call is canceled.
- Store RPC results that are objects in a `using` declaration (`using result = stub.foo();`), even if no stubs are returned today. Primitive results cannot have disposers.
- An `RpcTarget` disposer runs after the last stub is disposed, asynchronously: exceptions are reported as uncaught exceptions and do not propagate to the client. It must be `Symbol.dispose`; `Symbol.asyncDispose` is not supported.
- A disposer is invoked once per time the same `RpcTarget` instance was sent, since each send creates a new stub; duplicates only count when created with `dup()` from the same stub. When passing a stub over RPC, ownership transfers, so `dup()` for each send.
- Source: https://developers.cloudflare.com/workers/runtime-apis/rpc/lifecycle/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [rpc.md](./rpc.md)
- [service-bindings-rpc.md](./service-bindings-rpc.md)
