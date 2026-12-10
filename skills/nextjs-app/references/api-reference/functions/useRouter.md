# useRouter

`useRouter` allows programmatic route changes inside Client Components. Prefer `<Link>` for navigation unless `useRouter` is specifically required.

## Signature / Usage

```tsx
'use client'

import { useRouter } from 'next/navigation'

export default function Page() {
  const router = useRouter()
  return (
    <button type="button" onClick={() => router.push('/dashboard')}>
      Dashboard
    </button>
  )
}
```

## Options / Props

| Method | Description |
| --- | --- |
| `push(href, { scroll?, transitionTypes? })` | Client-side navigation; adds a new browser history entry. |
| `replace(href, { scroll?, transitionTypes? })` | Client-side navigation without adding a new history entry. |
| `refresh()` | Re-fetches data requests and re-renders Server Components for the current route, clearing the client cache (but not server-side cache); preserves client-side/browser state. |
| `prefetch(href, { kind?, onInvalidate? })` | Prefetches a route for faster transitions; `kind` (`'auto' \| 'shell' \| 'full' \| 'prefetch' \| 'navigation'`) controls how much of the route is prefetched; `onInvalidate` fires when prefetched data becomes stale. |
| `back()` | Navigates back in browser history. |
| `forward()` | Navigates forward in browser history. |
| `bfcacheId` | Opaque string identifier scoped to the current route segment; changes when the segment is freshly created by a push or replace navigation, stays the same for back/forward navigations, `router.refresh()`, and search-param- or hash-only navigations. |

## Notes

- Must import from `next/navigation`, not `next/router`, in the App Router.
- Never pass untrusted/unsanitized URLs to `push`/`replace` — risk of XSS (e.g. `javascript:` URLs execute in page context).
- `refresh()` may reproduce the same result if `fetch` requests are cached; use `revalidatePath`/`revalidateTag` to invalidate server-side cache.
- `pathname` and `query` from the old `next/router` are replaced by `usePathname()` and `useSearchParams()`; `router.events` is replaced by composing `usePathname`/`useSearchParams` in an effect.
- With Partial Prefetching, `router.prefetch()` matches `<Link>` options: no `kind` or `'auto'` = `<Link href>`; `'shell'` = `prefetch="shell"`; `'full'` = `prefetch={true}`; `'prefetch'` = `prefetch="prefetch"`; `'navigation'` = `prefetch="navigation"`. The default, `'auto'`, and `'shell'` prefetch the route's App Shell; `'full'` and `'prefetch'` also prefetch the per-link stage, including content below `await prefetch()`; `'navigation'` also prefetches content deferred with `await navigation()`.
- `router.back()` and `router.forward()` do not trigger view transition animations (see the view transitions guide, browser history navigation).
- Introduced (from `next/navigation`) in `v13.0.0`; `onInvalidate` for `prefetch` added in `v15.4.0`; `kind` option for `router.prefetch` (`'auto'`, `'shell'`, `'full'`, `'prefetch'`, `'navigation'`) introduced in `v16.5.0`.

## Related

- [usePathname](./usePathname.md)
- [useSearchParams](./use-search-params.md)
- [redirect](./redirect.md)
