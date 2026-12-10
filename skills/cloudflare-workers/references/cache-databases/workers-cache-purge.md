---
source: https://developers.cloudflare.com/workers/cache/purge/
---

# Purge and invalidate Workers Cache

Delete cached responses with `ctx.cache.purge()` or mark them stale with `ctx.cache.invalidate()`, by tag, path prefix, or everything.

## Signature / Usage

```ts
import { cache } from "cloudflare:workers";

export default {
	async fetch(request, env, ctx): Promise<Response> {
		// Using the module import — no need to thread ctx through helper functions.
		await cache.purge({ tags: ["blog-posts"] });

		// Equivalent, using ctx directly:
		// await ctx.cache.purge({ tags: ["blog-posts"] });

		return new Response("Purged", { status: 200 });
	},
} satisfies ExportedHandler;
```

Check the result:

```ts
export default {
	async fetch(request, env, ctx): Promise<Response> {
		const result = await ctx.cache.purge({ tags: ["blog-posts"] });

		if (!result.success) {
			console.error("Cache purge failed", result.errors);
			return new Response("Purge failed", { status: 500 });
		}

		return new Response("Purged", { status: 200 });
	},
} satisfies ExportedHandler;
```

Combined call (fields are unioned):

```ts
export default {
	async fetch(request, env, ctx): Promise<Response> {
		// Combined call: purges everything tagged "blog-posts" AND
		// everything under /blog/ in a single round-trip.
		await ctx.cache.purge({
			tags: ["blog-posts"],
			pathPrefixes: ["/blog/"],
		});

		return new Response("Purged", { status: 200 });
	},
} satisfies ExportedHandler;
```

Purge everything:

```ts
export default {
	async fetch(request, env, ctx): Promise<Response> {
		await ctx.cache.purge({ purgeEverything: true });

		return new Response("Purged", { status: 200 });
	},
} satisfies ExportedHandler;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `tags` | string[] | Purge every response tagged with one of the values via `Cache-Tag`. Per entrypoint. |
| `pathPrefixes` | string[] | Purge responses whose request path starts with a prefix. Paths only (no scheme, host, query, fragment); leading slash optional. Per entrypoint. |
| `purgeEverything` | boolean | Purge everything stored by the calling entrypoint. Exclusive: do not combine with `tags` / `pathPrefixes`. |

Result: `{ success, errors }`, where each error has a numeric `code` and a `message`.

## Notes

- `invalidate()` takes the same options, scoping, and result as `purge()`. Matching entries are kept but marked stale; the next request revalidates with `If-None-Match` / `If-Modified-Since`. Your Worker answers based on whether the content changed. Unchanged: answer `304 Not Modified`; the cache keeps the stored body and serves it with `Cf-Cache-Status: REVALIDATED`, and later requests are `HIT`s again. Changed: answer a full `200` that carries a new `ETag` (or a later `Last-Modified` if there is no `ETag`); that response replaces the cached one. It saves work only if the Worker emits `ETag` / `Last-Modified` and answers matching conditional requests with `304`; if it emits no validators, every revalidation regenerates the response and saves no work compared to `purge()`.
- Answer conditional requests per the HTTP rules (RFC 9110):
  - Answer a matching `If-None-Match` with `304`, not `200`, on `GET` / `HEAD` (section 13.1.2). Compare entity tags with the weak comparison function, which ignores the `W/` prefix (section 8.8.3.2).
  - Change the `ETag` whenever the content changes. Responses that share an `ETag` are interchangeable as far as caches are concerned (section 8.8.1). Derive the `ETag` from the content, or from a revision that changes with it, or do not send an `ETag` at all.
  - Keep `Last-Modified` accurate (section 8.8.2). When a `GET` / `HEAD` request carries `If-Modified-Since` without `If-None-Match`, answer `304` if the content has not changed since that time; when it carries both, ignore `If-Modified-Since` and let `If-None-Match` decide (section 13.1.3).
  - A `200` that repeats the cached `ETag` tells every cache the old and new bodies are interchangeable, even if its `Last-Modified` is later. With tiered cache, the lower tier revalidates with the upper tier; the upper tier receives the new body from your Worker, but its `ETag` matches the lower tier's copy, so it answers the lower tier with `304` and the lower tier keeps serving the old body. Browsers that cached the old response keep their copy too.
- Purge and invalidate are scoped to the Worker and, within it, to the entrypoint that calls them. Tags and prefixes in other entrypoints are unaffected; call from each entrypoint (or from a method on the cached entrypoint, as in the leaderboard example). Zone-level purges (dashboard, API, Terraform) do not affect Workers Cache.
- No "purge by URL" or "purge by host" mode. Use a single-element `pathPrefixes` (may over-purge paths that extend it) or a tag for exact semantics.
- Tags: printable ASCII, max 1024 chars each, up to 1000 per response, case-insensitive; invalid tags silently dropped. Hierarchical tags such as `_path:/blog/2025/` let one purge cover a subtree.
- Version-specific purging applies only with `cache.cross_version_cache` enabled: add the version metadata binding (`"version_metadata": { "binding": "CF_VERSION_METADATA" }`), emit `Cache-Tag: ...,v:${env.CF_VERSION_METADATA.id}`, then purge `v:<id>` on rollback.
- Purges use Instant Purge infrastructure with the same propagation guarantees as zone purges, but rate limits always follow the Free tier regardless of plan; when rate-limited `success` is `false`.
- Use `purgeEverything` sparingly: all subsequent requests miss until refilled.
- Source: https://developers.cloudflare.com/workers/cache/purge/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [workers-cache.md](./workers-cache.md)
- [workers-cache-configuration.md](./workers-cache-configuration.md)
- [workers-cache-keys.md](./workers-cache-keys.md)
- [workers-cache-examples.md](./workers-cache-examples.md)
