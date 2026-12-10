# instant

The `instant` route segment config tells Next.js to validate that navigations into this segment produce an instant UI, surfacing code that would block the navigation from updating immediately.

## Signature / Usage

```tsx filename="layout.tsx | page.tsx"
export const instant = true

export default function Page() {
  return <div>...</div>
}
```

## Options / Props

| Value | Description |
| --- | --- |
| `true` | Opts the segment into validation at the globally configured level (dev-only warning by default). |
| `false` | Opts the segment out; a `false` set on an ancestor also disables static-shell validation for the routes beneath it. |
| `{ level: 'warning' }` | Opts in explicitly with an option object; `'warning'` (dev-only) is currently the only supported level. |

## Notes

- Only works when [Cache Components](../../config/caching.md) (`cacheComponents`) is enabled.
- Cannot be used in Client Components — throws an error.
- Triggers validation at every shared layout boundary in the route; errors appear in the dev overlay and identify the blocking component (fix by caching with `"use cache"` or wrapping in `<Suspense>`).
- Global default behavior is tuned via `experimental.instantInsights.validationLevel` (`'warning'` validates every Page/Default segment; `'manual-warning'` validates only segments with an explicit `instant`).
- Framework-synthesized routes (`/_global-error`, `/_not-found`) are excluded from implicit validation unless opted in explicitly.
- Next.js does not prefetch in development, so navigations feel less instant there than in `next start`, which is what validation reflects.
- The `instant()` helper from `@next/playwright` (separate from the `export const instant` route option) pauses dynamic content so a test can check the static shell on an initial load or the prefetched UI on a client navigation. See the official Playwright testing guide, "Testing instant navigations" (https://nextjs.org/docs/app/guides/testing/playwright#testing-instant-navigations).
- Differs from `ensureStatic`: `instant` validates whether a navigation shows UI immediately, while `ensureStatic` requires selected server-rendered output to be static. A route can be fully static and still block a navigation (for example a Client Component that loads data in the browser).
- Version history: `v16.3.0` stabilized `instant`, replacing `unstable_instant` (Cache Components only).
- `instant = false` on a layout does not disable navigation validation for all child pages: navigations between pages beneath that shared layout are still validated, including pages validated by default. To opt out a child page, export `instant = false` from that page.
- Client Component pages: `instant` cannot be exported from a `'use client'` module. Move the existing component into a separate file that keeps `'use client'` (e.g. `app/dashboard/dashboard.tsx`) and render it from a Server Component page that exports `instant = false`; pass through any page props the component uses (example below).
- `instant = false` controls instant-navigation validation only; the route still uses prerendering and streaming (see the loading.js status codes note).
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/instant (v16.5.1)

```tsx filename="app/dashboard/page.tsx"
import Dashboard from './dashboard'

export const instant = false

export default function Page() {
  return <Dashboard />
}
```

## Related

- [prefetch](./prefetch.md)
- [Route Segment Config overview](../route-segment-config.md)
- [Instant navigation guide](../../../guides/instant-navigation.md)
- [use cache](../../directives/use-cache.md)
