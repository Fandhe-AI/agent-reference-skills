# cacheLife

`cacheLife` sets the cache lifetime (stale, revalidate, expire) of a function or component, used alongside the `use cache` directive.

## Signature / Usage

```tsx
'use cache'
import { cacheLife } from 'next/cache'

export default async function BlogPage() {
  cacheLife('days') // Blog content updated daily
  const posts = await getBlogPosts()
  return <div>{/* render posts */}</div>
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| profile | `string` | `'default'` | Preset profile name (`seconds`, `minutes`, `hours`, `days`, `weeks`, `max`) or a custom profile name defined in `next.config.ts`. |
| profile (inline) | `{ stale?: number; revalidate?: number; expire?: number }` | — | Inline object for one-off cache timing. |

### Cache profile properties

| Property | Description |
| --- | --- |
| `stale` | How long the client can use cached data without checking the server. |
| `revalidate` | After this time, the next request triggers a background refresh. |
| `expire` | After this time with no requests, the next request waits for fresh content. |

### Preset profiles

| Profile | `stale` | `revalidate` | `expire` |
| --- | --- | --- | --- |
| `default` | 5 minutes | 15 minutes | never |
| `seconds` | 30 seconds | 1 second | 1 minute |
| `minutes` | 5 minutes | 1 minute | 1 hour |
| `hours` | 5 minutes | 1 hour | 1 day |
| `days` | 5 minutes | 1 day | 1 week |
| `weeks` | 5 minutes | 1 week | 30 days |
| `max` | 5 minutes | 30 days | 1 year |

## Notes

- Requires the `cacheComponents` flag enabled in `next.config.ts`.
- Version history: `v16.0.0` stabilized `cacheLife` and deprecated `unstable_cacheLife` (update imports from `unstable_cacheLife` to `cacheLife`).
- A `stale` of at least 30 seconds but under 5 minutes is included in prerenders but excluded from the route's App Shell; a `stale` under 30 seconds is excluded from prerenders.
- Must be called within a `use cache` directive scope; calling at module scope throws an error.
- Optional — if omitted, the `default` profile applies.
- Only one call should execute per function invocation (conditional branches are fine).
- Custom profiles are defined via `cacheLife` in `next.config.ts` and can override the built-in preset names.
- `stale` controls client cache via the `x-nextjs-stale-time` header; minimum 30 seconds enforced.
- Client cache clearing from Server Actions: `revalidatePath`, `updateTag`, and `revalidateTag` with a profile that resolves to `expire: 0` (including inline `{ expire: 0 }`) clear prefetched routes and the pages kept for back/forward navigation before `stale` is reached. `refresh` clears only the pages kept for back/forward navigation and keeps other prefetched routes. `revalidateTag` with a nonzero `expire` (such as `'max'`) leaves the client cache unchanged.
- Caches with zero `revalidate` or `expire` under 5 minutes are excluded from prerenders and become dynamic holes (wrap in `<Suspense>`).
- With an explicit outer `cacheLife`, that lifetime takes precedence over nested cache lifetimes; without one, shorter inner lifetimes can reduce the outer default. Next.js compares `stale`, `revalidate`, and `expire` separately, so an inner cache can shorten `expire` while `revalidate` stays at the default (e.g. inner `'minutes'` makes the outer revalidate 1 min and expire 1 hour; inner `'hours'` keeps revalidate at 15 min and sets expire to 1 day).
- If more than one `cacheLife` call runs in the same invocation, Next.js uses the shortest `stale`, `revalidate`, and `expire` values across those calls, regardless of order.

## Related

- [cacheTag](./cacheTag.md)
- [revalidateTag](./revalidateTag.md)
- [updateTag](./updateTag.md)
- [refresh](./refresh.md)
