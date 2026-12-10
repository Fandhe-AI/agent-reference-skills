# Ensuring Instant Navigations

Guide to structuring an app so navigations are instant: static/cached/prefetched content renders immediately while the rest streams in, using Cache Components validation, DevTools, and e2e tests.

## Signature / Usage

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

```tsx filename="app/store/[slug]/page.tsx"
import { Suspense } from 'react'

export default function ProductPage(props: PageProps<'/store/[slug]'>) {
  return (
    <div>
      <Suspense fallback={<p>Loading product...</p>}>
        <ProductInfo params={props.params} />
      </Suspense>
      <Suspense fallback={<p>Checking availability...</p>}>
        <Inventory params={props.params} />
      </Suspense>
    </div>
  )
}

async function getProduct(slug: string) {
  'use cache'
  return db.products.findBySlug(slug)
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| "instant" navigation | concept | Browser can start rendering the new page the moment the user clicks, with static/cached/fallback content showing immediately |
| App Shell | prerendered fallback | Generated per route; renders instantly during client navigations when nothing else is ready |
| `instant = false` | route segment config | Opts a segment out of instant-navigation validation feedback (does not force dynamic rendering) |
| Navigation Inspector | Next.js DevTools panel | Freezes the page at its initial loading state to inspect the static shell / prefetched destination |
| `instant()` helper | `@next/playwright` | Scopes Playwright assertions to the UI available immediately on navigation |
| `validationLevel` | `experimental.instantInsights` config | `'warning'` (default, validates every Page/Default) or `'manual-warning'` (only segments exporting `instant`) |

## Notes

- A direct visit gets the static shell as HTML (e.g. from a CDN); a client navigation only re-renders below the shared layout, so `<Suspense>` fallbacks above that point don't apply during the transition.
- With Cache Components enabled, every Page/Default segment is validated in development by default; validation surfaces blocking components and suggests `use cache`, `<Suspense>`, or `instant = false`.
- Quick start: enable Cache Components and Partial Prefetching (`cacheComponents: true, partialPrefetching: true`), then follow the validation errors that appear. The `next-cache-components-adoption` and `next-partial-prefetching-adoption` skills (and `next-dev-loop`) automate each part with an agent.
- `"use cache: private"` results are cached only in the browser (not the server) and cannot be part of the static shell — pairs with per-link prefetching (see the Optimizing prefetching guide, `optimizing-prefetching.md`) instead.
- Prefetch URL data for a link: with Partial Prefetching each visible `<Link>` prefetches the destination's App Shell by default (links to the same route share one App Shell); `prefetch={true}` opts the link into per-link prefetching, which resolves URL data (`params`, `searchParams`, full URL) ahead of the click. First make the route instant with its App Shell; per-link prefetching cannot fix a route that blocks without it.
- Test both initial page load (`page.goto()`) and client navigation (`<Link>` click) since a `<Suspense>` boundary can cover one without covering the other. For client navigations wait for the destination URL before asserting on its UI.
- Run `instant()` e2e tests against `next dev` (testing API enabled automatically). The official guide now defers installation of `@next/playwright`, production-build setup, and search-parameter updates to the Playwright testing guide (`testing/playwright`, sections `installing-the-helper`, `production-builds`, `search-parameter-updates`); the previous inline `experimental.exposeTestingApiInProductionBuild` / `EXPOSE_TESTING_API=1` example is no longer in this guide. Not re-verified against that guide here.
- In the e2e example the route has no `generateStaticParams`, so the product heading is outside the initial static shell: check the product fallback inside the `instant()` scope on a page load and the heading after it finishes; on a client navigation, per-link prefetching (`prefetch={true}`) makes the heading available inside the scope. Official assertions use `.filter({ visible: true })` and `getByRole('heading', { level: 1 })`.
- Navigation Inspector: toggle **Pause on navigations**; the panel shows **Waiting for navigation...** (was "Awaiting navigation..."). A captured client navigation is labeled **Client nav** with source and target routes. If clicking the link closes the panel, reopen it; turning off **Pause on navigations** loads the remaining content. If the DevTools indicator covers part of the app, move the badge to another corner (see the DevTools guide).
- When `next dev` bypasses server caches (see the `cache-bypass-in-dev` message), Instant Navigation validation is skipped for that request, so no validation errors or insights appear; see the Playwright guide's request interception in development.
- Browser automation: `instant()` from `@next/playwright` on the running `next dev` server (Cache Components enabled) pauses the same navigation as the Inspector and resumes it when the callback finishes. For a client navigation, open the source page first, then click the link inside `instant()`; Next.js waits for that link's prefetch to finish. A default `<Link>` shows both fallbacks while `prefetch={true}` with Partial Prefetching shows the cached product name/price; `page.goto()` inside the callback checks the static shell of a page load. This shows what a completed prefetch can display; to measure whether prefetching finished before a click, observe the link in a production test build without pausing.
- Opting out with `instant = false` on a layout: child pages are still validated by default. To opt out a child page, export `instant = false` from that page; for a Client Component page use a Server Component page wrapper (see the `instant` route segment config page).
- See the Optimizing the static shell guide (`optimizing-the-static-shell.md`) for patterns to reduce fallback coverage and make more completed UI available immediately.
- `useSearchParams()` suspends during prerendering (search params are unavailable at build time), but on a client navigation the router already has the params and the hook resolves synchronously, so the same component can render immediately on a client navigation and sit behind a fallback on a page load.

## Related

- [Adopting Partial Prefetching](./adopting-partial-prefetching.md)
- [Migrating to Cache Components](./migrating-to-cache-components.md)
- [Prefetching](./prefetching.md)
