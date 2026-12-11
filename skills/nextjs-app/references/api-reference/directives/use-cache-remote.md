# use cache: remote

Declares that a cached function/component's output should be stored in a remote, shared cache handler instead of the in-memory cache used by `use cache`, providing durable caching shared across all server instances.

## Signature / Usage

```tsx
import { cacheTag, cacheLife } from 'next/cache'

async function getProductPrice(productId: string, currency: string) {
  'use cache: remote'
  cacheTag(`product-price-${productId}`)
  cacheLife({ expire: 3600 }) // 1 hour

  return db.products.getPrice(productId, currency)
}
```

Requires `cacheComponents: true` in `next.config.ts`. The remote store is configured via [`cacheHandlers`](../config/caching.md#cachehandlers) (hosting providers typically supply this automatically).

## Comparison

| Feature | `use cache` | `use cache: remote` | `use cache: private` |
|---------|-------------|----------------------|------------------------|
| Server-side caching | In-memory or cache handler | Remote cache handler | None |
| Cache scope | Shared across all users | Shared across all users | Per-client (browser) |
| Can access cookies/headers directly | No | No | Yes |
| Additional costs | None | Infrastructure (storage, network) | None |
| Persists across deploys | With a durable cache handler | With a durable cache handler | N/A |

## Notes

- Best suited for content deferred to request time (e.g. behind a `Suspense` boundary reading `cookies()`/`headers()`/`searchParams`), where serverless in-memory caches have low hit rates.
- Avoid when: operations are already fast (< 50ms), cache keys are mostly unique per request, or data changes every few seconds/minutes.
- Nesting rules: remote caches can nest inside other remote caches or inside `use cache`; remote and `use cache: private` **cannot** be nested inside each other.
- Choose the cache-key dimension with fewer unique values (e.g. currency or language, not user ID) to maximize cache utilization.
- Not supported with static export deployment; supported on Node.js server, Docker, and platform-specific adapters.
- Source: https://nextjs.org/docs/app/api-reference/directives/use-cache-remote (v16.5.1)

### Persistence across deploys

Cache entries can persist across deploys when the [cache handler](../config/caching.md#cachehandlers) that stores them is durable. In production builds with Turbopack, the cache key is derived from the cached function's code, the Next.js version, and the runtime environment variables that code reads, so a new deploy reuses an entry while those inputs are unchanged and the entry hasn't expired or been invalidated. A durable handler is the usual case for `use cache: remote` (the hosting provider supplies it or you configure one). The key is built the same way for every `use cache` function, so the same applies to `use cache` if you configure a durable handler for it. With the in-memory handler, entries do not outlive the deployment.

A deploy that changes one of those inputs produces new keys and the previous entries are no longer reachable, so they are recomputed.

#### When entries are not reused

Next.js reuses an entry across deploys only when it knows every environment variable the cached code reads. Otherwise the cache key includes the build ID and the function's entries are recomputed after each deploy. This happens in two cases:

- **Dynamic `process.env` access**: the cached function's module, or a module it imports, reads `process.env` in a way that can't be analyzed statically.
- **webpack builds**: the cache key always includes the build ID.

To keep entries reusable across deploys, read environment variables by name in cached code:

```ts filename="lib/config.ts"
// Reusable across deploys, the variable name is known at build time
const apiUrl = process.env.API_URL

// Not reusable across deploys, any variable could be read
const region = process.env[regionKey]
const settings = loadSettings(process.env)
```

For data that must persist across deploys in those cases, use `unstable_cache` for non-`fetch` functions, or rely on the `fetch` cache.

## Related

- [use cache](./use-cache.md)
- [use cache: private](./use-cache-private.md)
