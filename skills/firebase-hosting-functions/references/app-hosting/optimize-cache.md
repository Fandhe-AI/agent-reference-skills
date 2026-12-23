---
source: https://firebase.google.com/docs/app-hosting/optimize-cache
---

# Cache app content

Every request goes through Cloud CDN first. The basic CDN configuration cannot be changed, but cache headers control what is cached.

## Signature / Usage

Next.js sets cache directives implicitly. In Next.js 15 and later, override them in `next.config.js`, for example to keep a page out of the CDN:

Adapted (not in the official docs): the config object is exported so that Next.js reads it.
```javascript
  /** @type {import('next').NextConfig} */
  const nextConfig = {
      headers: async () => [{
          source: "/YOUR_PRIVATE_PAGE",
          headers: [{
              key: "Cache-Control",
              value: "private"
          }],
      }],
  };

  module.exports = nextConfig;
```

**Next.js 14 and earlier overwrite `Cache-Control` from `next.config.js` for pages in production, so this example does not keep a private page out of the CDN there.** Make a user-specific page dynamic instead, for example with `export const dynamic = 'force-dynamic'` in the App Router, and check the `Cache-Control` header of the deployed response.

Angular SSR sets none by default. To cache all prerendered pages for an hour:

```typescript
import { RenderMode, ServerRoute } from '@angular/ssr';

export const serverRoutes: ServerRoute[] = [
  {
    path: '**',
    renderMode: RenderMode.Prerender,
    headers: {
      'Cache-Control': 'public, max-age=3600',
    }
  }
];
```

To keep a page out of the CDN:

```typescript
import { RenderMode, ServerRoute } from '@angular/ssr';

export const serverRoutes: ServerRoute[] = [
  // ... other routes
  {
    path: 'YOUR_PRIVATE_PAGE',
    renderMode: RenderMode.Server,
    headers: {
      'Cache-Control': 'private',
    }
  }
];
```

A response is cached only if **all** of these hold: it is a `GET`; the status is one of `200, 203, 204, 206, 300, 301, 302, 307, 308, 404, 405, 410, 421, 451, 501`; it has `max-age`, `s-maxage`, or a future `Expires`; it has an `Age` header or explicit `public`; and it is at most 10 MiB. It is **not** cached if it has `Set-Cookie`; a `Vary` value other than `Accept`, `Accept-Encoding`, `Access-Control-Request-Headers`, `Access-Control-Request-Method`, `Origin`, `Sec-Fetch-Dest`, `Sec-Fetch-Mode`, `Sec-Fetch-Site`, `X-Goog-Allowed-Resources`, `X-Origin`, `RSC`, `Next-Router-State-Tree`, `Next-Router-Prefetch`, `Next-Router-Segment-Prefetch`, or `Next-Url`; `no-store` or `private`; or the request has `no-store`, or `Authorization` without an explicit cache directive on the response.

## Options / Props

| Directive | Request | Response |
| --- | --- | --- |
| `no-store` | Response is not cached | Not cached |
| `no-cache` | Ignored | Cached, but revalidated before serving |
| `public` | N/A | Not required; best practice for proxy-cacheable content |
| `private` | N/A | Not cached by the CDN (browsers may cache) |
| `max-age` | Ignored | Cached up to the value |
| `s-maxage` | N/A | Used by the CDN over `max-age`; never served stale. `s-max-age` is invalid |
| `max-stale` | Maximum staleness the client accepts | N/A |
| `stale-while-revalidate` | N/A | Served while revalidating asynchronously |
| `must-revalidate` | N/A | Revalidated after expiry; never served stale |
| `proxy-revalidate` | N/A | Revalidated after expiry; never served stale |
| `no-transform` | N/A | No CDN transforms |

## Notes

- The Angular `path: '**'` example puts **every** page in the shared cache. Do not use it if any page depends on the user; send `private` or `no-store` for those.
- The Next.js version limit is from the Next.js documentation, not the App Hosting page: [version 14](https://nextjs.org/docs/14/app/api-reference/next-config-js/headers#cache-control) says that these headers "will be overwritten in production"; the [current version](https://nextjs.org/docs/app/api-reference/config/next-config-js/headers#cache-control) excludes only immutable assets.
- Next.js appends the headers that components read to `Vary`, and routes affected by middleware are not cached.
- Next.js also caches on the server; see [server caching](./configure-server-caching.md).
- Measure cached and uncached bytes in **App Hosting > Usage** (Cloud CDN outgoing bandwidth), and hit rate per route with [route monitoring](./monitor-routes.md).
- Adapted: the official Next.js sample only declares `nextConfig`; `module.exports` is added because Next.js reads the exported object.
- Source: https://firebase.google.com/docs/app-hosting/optimize-cache (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure server caching on Next.js](./configure-server-caching.md)
- [Route-based monitoring](./monitor-routes.md)
- [Manage cache behavior](../hosting/manage-cache.md)
