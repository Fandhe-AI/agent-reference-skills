---
source: https://tanstack.com/router/latest/docs/framework/react/guide/ssr
---

# SSR

Server-side rendering utilities for rendering the router on the server and hydrating on the client, in non-streaming or streaming flavors.

## Signature / Usage

Shared router factory:

```tsx
// src/router.tsx
import { createRouter as createTanstackRouter } from '@tanstack/react-router'
import { routeTree } from './routeTree.gen'

export function createRouter() {
  return createTanstackRouter({ routeTree })
}

declare module '@tanstack/react-router' {
  interface Register {
    router: ReturnType<typeof createRouter>
  }
}
```

Non-streaming server entry:

```tsx
// src/entry-server.tsx
import { createRequestHandler, defaultRenderHandler } from '@tanstack/react-router/ssr/server'
import { createRouter } from './router'

export async function render({ request }: { request: Request }) {
  const handler = createRequestHandler({ request, createRouter })
  return await handler(defaultRenderHandler)
}
```

Streaming server entry:

```tsx
import { createRequestHandler, defaultStreamHandler } from '@tanstack/react-router/ssr/server'
import { createRouter } from './router'

export async function render({ request }: { request: Request }) {
  const handler = createRequestHandler({ request, createRouter })
  return await handler(defaultStreamHandler)
}
```

Client entry:

```tsx
// src/entry-client.tsx
import { hydrateRoot } from 'react-dom/client'
import { RouterClient } from '@tanstack/react-router/ssr/client'
import { createRouter } from './router'

const router = createRouter()
hydrateRoot(document, <RouterClient router={router} />)
```

Custom render with `RouterServer` (manual `Wrap`/providers):

```tsx
import { createRequestHandler, renderRouterToString, RouterServer } from '@tanstack/react-router/ssr/server'
import { createRouter } from './router'

export function render({ request }: { request: Request }) {
  const handler = createRequestHandler({ request, createRouter })
  return handler(({ request, responseHeaders, router }) =>
    renderRouterToString({ request, responseHeaders, router, children: <RouterServer router={router} /> }),
  )
}
```

Use `renderRouterToStream` in place of `renderRouterToString` for manual streaming.

### Choosing when to send the shell

> **Experimental:** The `ssr.streaming` policy and `shouldStream` API are experimental and subject to change.

`defaultStreamHandler` and `renderRouterToStream` allow progressive rendering for browsers and wait for a complete render for detected bots. Pass `ssr: { streaming: { render: false } }` to `createRequestHandler` to always wait, or choose based on the request and its loaded routes:

```ts
const handler = createRequestHandler({
  request,
  createRouter,
  ssr: {
    streaming: ({ request, matches }) => {
      if (matches.some((match) => match.status === 'error')) {
        return { render: false }
      }
      if (request.headers.get('x-app-render') === 'progressive') {
        return { render: true }
      }
      return undefined
    },
  },
})
return handler(defaultStreamHandler)
```

The callback runs once after loaders and boundary selection, before `head`. Redirects skip it. `matches` is the read-only rendered branch, in route order. The callback can return a promise; `undefined` selects the default. An explicit `render` value takes precedence over bot detection. From `head` onwards, `router.serverSsr!.shouldStream('render')` returns the effective boolean synchronously.

The last match can be an error, a not-found page or a route that skipped SSR. Its search and path parameters may still contain raw values. Check `match.status === 'success' && match.ssr !== false && !match._notFound` before relying on validated values or completed `beforeLoad` context.

`true` permits an early shell but does not guarantee a fallback. `false` waits for rendered content without disabling hydration, buffering the entire response or waiting for unrelated deferred data. This option does not change string rendering.

## Options / Props

| Name | Description |
|------|-------------|
| `createRequestHandler({ request, createRouter })` | Builds a handler from a web-standard `Request`; returns a web-standard `Response` promise |
| `defaultRenderHandler` | Non-streaming render + automatic dehydration/hydration + `RouterServer` |
| `defaultStreamHandler` | Streaming equivalent of `defaultRenderHandler` |
| `renderRouterToString` / `renderRouterToStream` | Manual render allowing custom `Wrap`/providers via `RouterServer` |
| `<RouterServer router>` | Implements the router's `Wrap` option server-side |
| `<RouterClient router>` | Renders the app client-side; implements `Wrap` automatically |
| `ssr.streaming` (`createRequestHandler` option) | Experimental. `{ render: false }` or a callback returning `{ render }` / `undefined`; see "Choosing when to send the shell" above |

## Notes

- **TanStack Router is not Next.js, Remix, or React Router DOM** — do not use `src/pages/`, `app/layout.tsx`, `getServerSideProps`/`getStaticProps`, Remix-style `loader`/`action` exports, or imports from `react-router-dom`/`next/`. Use `src/routes/` + `createFileRoute`, `Link`/`useNavigate`/`redirect` from `@tanstack/react-router`, and `createServerFn` from `@tanstack/<framework>-start` for Start. Wrong-framework code typically fails to build or produces conflicting `/` routes.
- On the client, Router defaults to `createBrowserHistory`. On the server, the Router SSR request handler and TanStack Start automatically create a lightweight history containing only the request URL; it keeps no navigation stack and ignores `push`, `replace`, `go`, `back`, and `forward`.
- On the server, `router.navigate()` and `router.commitLocation()` are no-ops (their promises resolve without changing the request location or running another load). To redirect a request, use `throw redirect({ to: '/login' })` in `beforeLoad` or a loader.
- `renderRouterToString` uses React's native synchronous string renderer: suspended components render their Suspense fallback without waiting, while the router still finishes serializing hydration data before returning the response. Use `renderRouterToStream` when the server must render suspended content after it resolves.
- IMPORTANT: for streaming, render `<Scripts />` inside `<body>` of the root route. It emits the route scripts and marks where the router inserts streamed hydration data. Without it the response still completes, but the page cannot hydrate.
- Resolved loader data is automatically dehydrated/hydrated; deferred/streamed data additionally requires the Streaming SSR setup (see the streaming server entry above).
- Built-in serialization supports `undefined`, `Date`, `Error`, `FormData`; `Map`/`Set`/`BigInt` need a custom serializer.
- Experimental: internal implementation is shared with TanStack Start and may change until Start reaches stable.
- If using an Express-style server with its own Request/Response objects, convert to/from the web-standard `Request`/`Response` expected by `createRequestHandler`.
- Share the route tree and a `createRouter` factory between your server and client entry files. Create a fresh router for each SSR request. The browser creates its own router for hydration and keeps it for subsequent navigations.
- `createRequestHandler` and TanStack Start call `router.load()` once for the requested document before rendering. Use the loaded router in your render callback. Calling `router.load()` or `router.invalidate()` again on that server router is unsupported.
- `ssr.streaming` was added in `@tanstack/react-router` 1.172.0 as an experimental policy.
- Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/router/guide/ssr.md (pinned release-2026-12-23-1819, retrieved 2026-12-26)

## Related

- [Data Loading](./data-loading.md)
- [Deferred Data Loading](./deferred-data-loading.md)
- [Document Head Management](./document-head-management.md)
