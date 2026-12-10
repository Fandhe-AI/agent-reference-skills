---
source: https://developers.cloudflare.com/agents/runtime/routing/authentication/
---

# Routing authentication

Anyone who knows an agent's URL can send it requests. Check the caller in your Worker, before `routeAgentRequest()` forwards a request to the Durable Object. `routeAgentRequest()` matches every Durable Object binding in `env`, so a check on `route.name` alone would let a user reach an object with the same name in another class; check `route.className` as well.

## Signature / Usage

Adapted (not in the official docs): the official `authenticate()` returned a user for any non-empty `Authorization` header (fail-open); this placeholder rejects every request until you implement real verification; see Notes. The hook checks both `route.className` and `route.name`, as the official example does.

```ts
import { routeAgentRequest } from "agents/routing";

type User = { id: string };

async function authenticate(request: Request, env: Env): Promise<User | null> {
	// Verify a session cookie, a JWT, or an API key here.
	// This placeholder rejects every request until you implement verification.
	return null;
}

export default {
	async fetch(request: Request, env: Env): Promise<Response> {
		const check = async (
			req: Request,
			route: { className: string; name: string },
		) => {
			const user = await authenticate(req, env);
			if (!user) {
				return new Response("Unauthorized", { status: 401 });
			}
			// Each user can only reach the UserAgent named after them.
			if (route.className !== "UserAgent" || route.name !== user.id) {
				return new Response("Forbidden", { status: 403 });
			}
			const forwarded = new Request(req);
			forwarded.headers.set("x-user-id", user.id);
			return forwarded;
		};

		return (
			(await routeAgentRequest(request, env, {
				onBeforeConnect: check,
				onBeforeRequest: check,
			})) ?? new Response("Not found", { status: 404 })
		);
	},
} satisfies ExportedHandler<Env>;
```

## Options / Props

Hook contract (`onBeforeConnect` before a WebSocket upgrade, `onBeforeRequest` before an HTTP request; both run in the Worker):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| return `Response` | Response | — | Rejects the request. |
| return `Request` | Request | — | Replaces the request, for example to add a header the object trusts. |
| return nothing | void | — | Forwards the request unchanged. |
| `route.className` | string | — | The matched Durable Object binding name, written as it is in `env` (for example `UserAgent`), not the kebab-case URL segment (`user-agent`). |
| `route.name` | string | — | The object's name, exactly as it appears in the URL; the router does not percent-decode it. |

## Notes

- Adapted from the official docs: the page's `authenticate()` placeholder returned `{ id: "user-123" }` for any `Authorization` header. A copy-pasted example would let every caller in as that user; the placeholder now fails closed.
- Set both hooks. `onBeforeConnect` runs for WebSocket upgrades and `onBeforeRequest` for other requests; if you set only one, the other kind of request is not checked. With the `cors` option set, `routeAgentRequest()` answers a matched `OPTIONS` preflight request with the CORS headers before either hook runs, and the request never reaches the object.
- Check the route, not the URL: use the `className` and `name` the hooks receive instead of parsing `request.url` yourself, so the check and the routing always agree on which object a request reaches. A check in front of `routeAgentRequest()` that reads the pathname itself (for example `url.pathname.startsWith("/agents/")` and `url.pathname.split("/")[3]`) must parse every URL the way the router does, and the two can disagree: in `agents` 0.35.0 and earlier the router ignores empty path segments, so it routes `//agents/user-agent/alice` to the object `alice`, a path that does not start with `/agents/` so the pathname check does not run for it. If your Worker checks the URL before calling `routeAgentRequest()`, move that check into `onBeforeConnect` and `onBeforeRequest`. For routes `routeAgentRequest()` does not handle, check the caller in the code that serves them (see Custom routing).
- Browsers cannot set an `Authorization` header on a WebSocket upgrade. For WebSocket clients, read a token from a cookie or a query parameter in `onBeforeConnect`; `useAgent` and `AgentClient` accept a `query` option for this.
- A header you add in the hook (such as `x-user-id`) is only trustworthy if clients cannot reach the object any other way, and only if the hook overwrites any client-supplied value (`headers.set` does). Route every request to the object through the same check.
- Alternative: pick the object name on the server from the session so the client never names the object (see Custom routing). If you do and your Worker also calls `routeAgentRequest()`, use its hooks to reject requests for those objects; otherwise a client can still reach any of them by name at `/agents/...`.
- Authentication decides who reaches the object. Inside the object, the `WebSockets` capability can still limit each connection, for example with readonly connections for viewers.
- Source: https://developers.cloudflare.com/agents/runtime/routing/authentication/ (cloudflare-docs production 9849621, fetched 2026-12-09)

## Related

- [Routing options](./routing-options.md)
- [Custom routing](./custom-routing.md)
- [WebSockets](./websockets.md)
