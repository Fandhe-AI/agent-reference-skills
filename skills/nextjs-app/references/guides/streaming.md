# Streaming

Streaming sends parts of the HTML response as they become ready (chunked transfer encoding) instead of waiting for the full page, using React `<Suspense>` boundaries integrated into the App Router.

## Signature / Usage

```tsx filename="app/dashboard/page.tsx"
import { Suspense } from 'react'
import { Revenue } from './revenue'
import { RecentOrders } from './recent-orders'

export default function Dashboard() {
  return (
    <div>
      <h1>Dashboard</h1>
      <Suspense fallback={<p>Loading revenue...</p>}>
        <Revenue />
      </Suspense>
      <Suspense fallback={<p>Loading orders...</p>}>
        <RecentOrders />
      </Suspense>
    </div>
  )
}
```

```tsx filename="app/dashboard/loading.tsx"
export default function Loading() {
  return <div className="animate-pulse">Loading...</div>
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `loading.js` | file convention | Automatically wraps the page in a `<Suspense>` boundary using the file as fallback; prefetched as instant navigation fallback |
| `<Suspense fallback={...}>` | React component | Explicit, granular streaming boundary around any component |
| `use(promise)` | React API | Reads a promise passed down from a Server Component inside a Client Component, suspending until resolved |

## Notes

- Each `<Suspense>` boundary streams and hydrates independently (selective hydration) — sibling boundaries don't block each other; nested boundaries create a progressive reveal.
- Push dynamic access (`params`, `searchParams`, `cookies()`, `headers()`, data fetches) down into the component that needs it — awaiting at the top of a layout/page makes everything below dynamic and un-prerenderable.
- Once streaming starts, HTTP status/headers are already sent and cannot change: `notFound()` mid-stream injects `<meta name="robots" content="noindex">` instead of a real 404; `redirect()` mid-stream becomes a client-side redirect. Call `notFound()` before the Suspense boundary to return a `404`. With Cache Components the prerendered shell and preload headers are sent while the request-time check runs, so a `200` starts even when the shell has no visible UI or the route sets `instant = false`; a later `notFound()` still renders the not-found UI with `noindex`. For a request-time `404`, use Proxy before the page renders (rewrite to a not-found route or return a `404` response explicitly); Proxy can also redirect, rewrite or respond before rendering starts, and `next.config.js` redirects also run before rendering but answer with a redirect, not a `404`.
- Buffering by reverse proxies, CDNs, serverless platforms, or compression can defeat streaming — e.g. disable Nginx buffering via `X-Accel-Buffering: no` response header; enable AWS Lambda response streaming mode explicitly.
- LCP: an LCP element inside a Suspense boundary cannot paint until the boundary's content is swapped in (React streams an inline script alongside the boundary's HTML), and React may also hold back a large boundary because sending its HTML takes time. Rule of thumb: if there is a Suspense boundary, React might use it (under a slow network or busy CPU concurrent rendering can fall back to it), so do not add one you do not need. Use the `preload` prop on `next/image` for a known LCP image that needs to start loading before the browser discovers its `<img>` element (see the Image `preload` guidance to choose between preloading, eager loading and fetch priority); it controls when the image is fetched, not when it paints; an image inside a boundary still waits for the swap. Render non-image LCP elements (text, headings) outside Suspense boundaries. For a complete workflow to expand the static shell, see the Optimizing the static shell guide (`optimizing-the-static-shell.md`).
- Choosing a fallback (v16.5): adding a `<Suspense>` boundary means accepting that React may show its fallback, so choose one you are willing to show. For visible content give an explicit `fallback` (loading message or skeleton matching the final layout); omitting `fallback` or using `fallback={null}` leaves the region empty while loading and can cause layout shifts. Use `fallback={null}` only when showing nothing is intentional (nonvisual work such as analytics, hidden inputs, metadata markers, or an optional decorative indicator whose space is reserved). For a boundary around the document body, an empty fallback means a blank initial loading state; use it only when the whole document must wait for request-time data (e.g. a dynamic viewport) and that delay is acceptable. For independently loading content keep the shell visible and give each region its own fallback.
- Web Vitals: keep LCP elements outside/above Suspense boundaries; size skeleton fallbacks to match final content dimensions to avoid CLS; Suspense-driven selective hydration improves INP.
- Not supported with Static Export.
- Source: https://nextjs.org/docs/app/guides/streaming (v16.5.3)
- Static content inside `<Suspense>` is normally painted directly, but on a page with a lot of HTML React may render the fallback first and place the content later in the same document (prerendered pages too). React reveals content at most once every 300ms, so a shown fallback stays at least that long. Only direct visits behave this way, not client-side navigations. Check by throttling the network and reloading.
- Debug layout shifts with the Layout shifts track in Chrome Performance, and find the fallback with [React introspection](./react-introspection.md). For streaming model output see [Calling AI Models](./ai-models.md).

## Related

- [Prefetching](./prefetching.md)
- [PPR Platform Guide](./ppr-platform-guide.md)
- [Draft Mode](./draft-mode.md)
