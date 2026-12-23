# proxy.js

Runs code on the server before a request completes, allowing you to rewrite, redirect, modify request/response headers, or respond directly based on the incoming request. Executes before routes are rendered.

## Signature / Usage

```tsx filename="proxy.ts"
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  return NextResponse.redirect(new URL('/home', request.url))
}

export const config = {
  matcher: '/about/:path*',
}
```

Proxy receives two arguments, `request` and `event`, in that order; declare only the ones you use. `event` is a `NextFetchEvent` whose `waitUntil(promise)` keeps the Proxy invocation alive until the promise settles (background work such as logging or analytics):

```ts filename="proxy.ts"
import { NextResponse } from 'next/server'
import type { NextFetchEvent, NextRequest } from 'next/server'

export function proxy(req: NextRequest, event: NextFetchEvent) {
  event.waitUntil(
    fetch('https://my-analytics-platform.com', {
      method: 'POST',
      body: JSON.stringify({ pathname: req.nextUrl.pathname }),
    })
  )

  return NextResponse.next()
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `proxy` (default or named export) | `(request: NextRequest, event: NextFetchEvent) => Response \| void` | The single required function; only one per file. `NextProxy` type infers both param types. |
| `config.matcher` | `string \| string[] \| MatcherObject[]` | Restricts which paths run the proxy. Without it, proxy runs on **every request** including static/_next assets. |
| `matcher[].source` | `string` | Path/pattern (must start with `/`); supports `:path*` (zero+), `:path?` (zero/one), `:path+` (one+), and regex in parens. |
| `matcher[].locale` | `boolean` | When `false`, ignores locale-based routing in matching. |
| `matcher[].has` / `missing` | `{ type, key, value? }[]` | Conditions on presence/absence of headers, query params, or cookies. |

## Notes

- **Formerly named `middleware.js`** — the convention was deprecated and renamed to `proxy` in `v16.0.0` (defaults to the Node.js runtime now); migrate with `npx @next/codemod@canary middleware-to-proxy .`, which renames the file and the exported function from `middleware` to `proxy`.
- The `runtime` route segment config option is not available in proxy files — setting it throws an error.
- Execution order: `next.config.js` `headers` → `next.config.js` `redirects` → proxy → `beforeFiles` rewrites → filesystem routes → `afterFiles` rewrites → dynamic routes → `fallback` rewrites. Server Functions are not separate routes in this chain — they're POST requests to the route they're used on, so a matcher excluding a path also skips Server Function calls there.
- `matcher` values must be constants (statically analyzable at build time); dynamic variables are ignored.
- `event: NextFetchEvent` extends the native `FetchEvent` and exposes `waitUntil(promise)`. The `NextProxy` type infers both `request` (`NextRequest`) and `event` (`NextFetchEvent`).
- Advanced flags (added in `v13.1`): `skipProxyUrlNormalize` (formerly `skipMiddlewareUrlNormalize`) and `skipTrailingSlashRedirect`, set in `next.config.js` (see the routing config page: `config/routing.md`). `skipTrailingSlashRedirect` disables Next.js trailing-slash redirects so Proxy can handle them; `skipProxyUrlNormalize` disables URL normalization so direct visits and client transitions are handled the same.
- Even when `_next/data` is excluded via a negative matcher, proxy still runs for `_next/data` routes intentionally, to avoid accidentally leaving data routes unprotected.
- Unit testing is experimental (`v15.1`+) via `next/experimental/testing/server` (`unstable_doesMiddlewareMatch`, `isRewrite`, `getRewrittenUrl`; the v16.4.6 docs name the function `unstable_doesMiddlewareMatch`, where v16.4.2 docs wrote `unstable_doesProxyMatch`).
- `event.waitUntil` is best-effort: the work is not retried, and it stops when the Proxy reaches its time limit or the server stops. For work that must complete, see the Background Jobs guide.
- Static export is not supported for proxy (Node.js server / Docker: yes; Static export: no; Adapters: platform-specific).
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/proxy (v16.5.1)
- Directives (`use cache`, `use server`) and `fetch` caching options have no effect in Proxy; see the Proxy getting-started page, section "Limitations" (v16.4.6).
- Security (GHSA-v3w4-h9c5-whmh): on `next` 16.0.0 through 16.5.1, repeating a query parameter with different values could bypass authorization enforced by conditional query matchers; fixed in 16.5.2 (15.5.31). Enforce authorization in the destination route rather than relying only on the conditional matcher. Source: https://github.com/vercel/next.js/security/advisories/GHSA-v3w4-h9c5-whmh (the `proxy.js` page itself did not change between v16.5.1 and v16.5.3).

## Related

- [NextRequest](../functions/NextRequest.md)
- [NextResponse](../functions/NextResponse.md)
- [route-segment-config](./route-segment-config.md)
