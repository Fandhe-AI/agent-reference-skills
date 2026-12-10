# Prefetching

Next.js prefetches route assets ahead of navigation so client-side transitions feel instant, using `<Link>` by default.

## Signature / Usage

```tsx filename="app/ui/nav-link.tsx"
import Link from 'next/link'

export default function NavLink() {
  return <Link href="/about">About</Link>
}
```

```tsx
'use client'
import { useRouter } from 'next/navigation'

export function PricingCard() {
  const router = useRouter()
  return <div onMouseEnter={() => router.prefetch('/pricing', { kind: 'full' })}>...</div>
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `prefetch` (`Link` prop) | `boolean \| 'auto' \| 'navigation' \| null` | `false` disables prefetch; `null` / `'auto'` restores default (static) prefetching; `true` prefetches the full route (with Partial Prefetching: App Shell plus cached URL-specific content); `'navigation'` also loads content below `navigation()` (use in place of `true` when the route defers content with `navigation()`) |
| `router.prefetch(href)` | function | Manual prefetch via `useRouter` from `next/navigation`. With Partial Prefetching it requests the same App Shell as a default `<Link>` |
| `router.prefetch(href, { kind: 'full' })` | function | With Partial Prefetching, also requests the per-link stage (cacheable content below `await prefetch()`), matching `<Link prefetch={true}>` |
| `router.prefetch(href, { kind: 'navigation' })` | function | Also requests content below `await navigation()`, matching `<Link prefetch="navigation">` |
| `router.prefetch(href, { onInvalidate })` | function | Re-prefetch callback invoked when cached data is suspected stale |

## Notes

- Source: https://nextjs.org/docs/app/guides/prefetching (v16.5.1)

- Static pages: full route prefetched, 5 min client cache TTL by default (`staleTimes.static`). Dynamic pages: not prefetched unless `loading.js` exists (only layout-to-boundary is prefetched), no client cache TTL unless `staleTimes.dynamic` set.
- Automatic prefetching only runs in production.
- Prefetch scheduling order: viewport links, then hover/touch-intent links; newer links replace older; off-screen links are discarded.
- With PPR enabled, the static shell is prefetched and streams immediately; the dynamic section streams separately.
- Side effects (e.g. analytics) in a layout/page body run during prefetch too — move them to `useEffect` or a triggered Server Action.
- Disable prefetch for large link lists (e.g. infinite scroll) with `prefetch={false}`, or defer to hover with `prefetch={active ? null : false}` (`prefetch={null}` only restores default prefetching once the user shows intent).
- With Partial Prefetching, use `prefetch={active ? true : 'auto'}` for conditional prefetch: `'auto'` keeps the shared App Shell prefetched before the user shows intent, while `true` resolves cached URL-specific content before navigation after they do. `false` before intent disables the App Shell prefetch.
- Partial Prefetching: one App Shell per route is prefetched and shared across links; uncached data streams in after navigation behind `<Suspense>`; a link can resolve its URL data with `prefetch={true}` (see the Optimizing prefetching guide, `optimizing-prefetching.md`).
- Immediate invalidations clear prefetches (v16.5): data invalidations from Server Actions (`updateTag`, `revalidatePath`, or immediate-expiry `revalidateTag`) clear prefetched routes (previously documented as silently refreshing them). See the `cacheLife` "client cache behavior" section for the differences between revalidation APIs.
- If the route defers content with `navigation()`, use `prefetch="navigation"` in place of `true` to also load that content once the user shows intent. When that content reads request data, such as cookies, each of these prefetches is a server render for one user and one link.
- Preventing prefetches of Route Handlers: `<Link>` treats its `href` as a page. If it points to a Route Handler, prefetching requests that URL and runs the handler even if the user never clicks, which triggers side-effects early (e.g. a `GET` logout handler). Use a plain `<a>` for Route Handlers, file downloads and other non-page URLs, and use `POST` requests for actions like logging out.
- Source inconsistency: the official guide documents only `'full'` and `'navigation'` for `router.prefetch(href, { kind })`; `next@16.5.1` `PrefetchOptions.kind` is typed `'auto' | 'full' | 'shell' | 'prefetch' | 'navigation'`, and `Link`'s `prefetch` is typed `boolean | 'auto' | 'shell' | 'prefetch' | 'navigation' | null`.

## Related

- [Streaming](./streaming.md)
- [Static Exports](./static-exports.md)
