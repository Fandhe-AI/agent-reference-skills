---
source: https://developers.cloudflare.com/workers/cache/cache-keys/
---

# Workers Cache keys

How Workers Cache builds the cache key, and how to control it with `ctx.props`, `cf.cacheKey`, and version settings.

## Signature / Usage

Override the URL component of the key from a gateway entrypoint calling a cached entrypoint through `ctx.exports`:

```ts
export default {
	async fetch(request, env, ctx): Promise<Response> {
		const url = new URL(request.url);

		// Strip a tracking parameter so that requests differing only by
		// `utm_source` resolve to the same cached entry.
		url.searchParams.delete("utm_source");

		return ctx.exports.Backend.fetch(request, {
			cf: { cacheKey: url.pathname + url.search },
		});
	},
} satisfies ExportedHandler<Env>;
```

Wrangler configuration (gateway uncached, `Backend` cached):

```jsonc
{
	"name": "my-worker",
	"main": "src/index.ts",
	"upload_source_maps": true,
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"cache": { "enabled": true },
	"exports": {
		"default": { "type": "worker", "cache": { "enabled": false } },
		"Backend": { "type": "worker", "cache": { "enabled": true } },
	},
}
```

Per-caller isolation with `ctx.props` (part of the key automatically):

Adapted (not in the official docs): `Backend` is a named export (the official example uses `export default class`); see Notes.

```ts
import { WorkerEntrypoint } from "cloudflare:workers";

interface Props {
	userId: string;
}

export class Backend extends WorkerEntrypoint<Env, Props> {
	async fetch(request: Request): Promise<Response> {
		// ctx.props.userId is set by the caller (for example, an auth gateway).
		// Because it is part of the cache key, User A and User B requesting the
		// same URL get separate cache entries — there is no way for one to
		// see the other's response.
		const { userId } = this.ctx.props;
		const data = { userId, timestamp: Date.now() };

		return new Response(JSON.stringify(data), {
			headers: {
				"Content-Type": "application/json",
				"Cache-Control": "public, max-age=300",
			},
		});
	}
}
```

Adapted (not in the official docs): gateway that authenticates the caller, passes `props`, and keeps the per-user response out of shared caches; see Notes.

```ts
export default {
	async fetch(request, env, ctx): Promise<Response> {
		// Replace with real verification of the credential; never trust
		// a user ID taken from unverified input.
		const userId = await authenticateUser(request, env);
		if (!userId) {
			return new Response("Unauthorized", { status: 401 });
		}

		const cached = await ctx.exports
			.Backend({ props: { userId } })
			.fetch(request);

		const res = new Response(cached.body, cached);
		res.headers.set("Cache-Control", "private, no-store");
		return res;
	},
} satisfies ExportedHandler<Env>;
```

## Notes

- Adapted from the official docs: the `ctx.props` example returns `Cache-Control: public, max-age=300` for per-user data. That header is needed for Workers Cache but must not reach clients; a gateway that returns the cached response after authenticating copies it and sets `Cache-Control: private, no-store` so shared proxies and browsers cannot reuse one user's response. `authenticateUser()` is a placeholder (see `workers-cache-examples.md`).
- Corrected from the official docs: the official `ctx.props` example uses `export default class Backend`, which would collide with the gateway's `export default` and cannot be reached as `ctx.exports.Backend` or the `"Backend"` entry in `exports`; it is a named export here (the gateway keeps the default export).
- Key components: target entrypoint; path and query string (order and trailing slashes matter); Worker version (default; disable with `cache.cross_version_cache`); `ctx.props` for service-binding/RPC invocations.
- Anti-poisoning additions: the `x-http-method-override`, `x-http-method`, `x-method-override` headers; `x-forwarded-host`, `x-host`, `x-forwarded-scheme` (unless `http`/`https`), `x-original-url`, `x-rewrite-url`, `forwarded`; and the `Cloudflare-Workers-Version-Key` request header (not set automatically; only if a caller adds it).
- Not in the key: HTTP method (`GET` and `HEAD` share an entry; a cold `HEAD` is converted to `GET`), host, request body, and other headers (`User-Agent`, `Accept-Language`, `Cookie`, `Authorization`). Use `Vary` for content negotiation.
- The cache belongs to the Worker, not a domain: `api.example.com`, `api.example.net`, `workers.dev`, and service bindings share one cache. For per-hostname/tenant content, pass the tenant identifier via `ctx.props` from a gateway.
- Service binding `fetch()` URLs: the hostname is a placeholder and ignored; only path and query string (plus entrypoint and `ctx.props`) count.
- Multi-tenant caution: authentication via a custom header is not part of the key, so callers can receive each other's responses; move it into `ctx.props` (or rely on automatic bypass for `Set-Cookie` / `Authorization`).
- While a deployment reaches every location, a cache miss can run a different version from the one the request was for; Cloudflare returns that response with `Cf-Cache-Status: BYPASS` and does not store it (see workers-cache-debugging.md).
- Deployments: a new version starts cold (default). Hit rate resets on deploy. With `cross_version_cache`, either tag responses with the version ID and purge the tag on rollback, or call `ctx.cache.purge({ purgeEverything: true })` after deploy.
- A custom `cf.cacheKey` replaces only the path and query string; entrypoint and `ctx.props` remain. Same URL with different `cacheKey` gives separate entries; different URLs with the same `cacheKey` share one. Empty or omitted falls back to the URL. Honored only for same-account calls and ignored for eyeball requests.
- The computed key cannot be inspected. Use `Cf-Cache-Status`, cache-hit information in Workers observability, and the cache analytics on your Worker's Metrics page (see workers-cache-debugging.md).
- Source: https://developers.cloudflare.com/workers/cache/cache-keys/ (cloudflare-docs production 9849621, fetched 2026-12-10); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [workers-cache.md](./workers-cache.md)
- [workers-cache-configuration.md](./workers-cache-configuration.md)
- [workers-cache-purge.md](./workers-cache-purge.md)
- [workers-cache-debugging.md](./workers-cache-debugging.md)
