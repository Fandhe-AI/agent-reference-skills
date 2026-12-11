# navigation

`await navigation()` keeps runtime work below it out of the App Shell and per-link prefetches. The work runs when the user navigates, while the fallback of the nearest `<Suspense>` boundary renders in the prefetched output.

## Signature / Usage

```tsx
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, navigation } from 'next/cache'

export default function Page({ params }: PageProps<'/post/[slug]'>) {
  return (
    <>
      <Suspense fallback={<p>Loading post...</p>}>
        <PostBody params={params} /> {/* in a per-link prefetch */}
      </Suspense>
      <Suspense fallback={<p>Loading comments...</p>}>
        {/* the fallback is in the prefetch, the comments are not */}
        <Comments params={params} />
      </Suspense>
    </>
  )
}

async function Comments({ params }: { params: Promise<{ slug: string }> }) {
  await navigation() // runtime work below renders on navigation
  const { slug } = await params
  const sort = (await cookies()).get('comment-sort')?.value ?? 'newest'
  const items = await getComments(slug, sort)
  return <CommentList items={items} />
}

async function getComments(slug: string, sort: string) {
  'use cache'
  cacheLife('hours')
  return db.comments.list({ slug, sort })
}
```

```ts
function navigation(): Promise<void>
```

To load deferred content before the click for a link the user is likely to follow, set `prefetch="navigation"` on the `<Link>`:

```tsx
import Link from 'next/link'

export function NextPost({ slug }: { slug: string }) {
  return (
    <Link href={`/post/${slug}`} prefetch="navigation">
      Next post
    </Link>
  )
}
```

Required configuration (Cache Components plus Partial Prefetching):

```ts
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

## Notes

- Source: https://nextjs.org/docs/app/api-reference/functions/navigation (v16.5.1)

- Parameters: none. Returns a `Promise<void>` that is not meant to be consumed.
- Requires Cache Components (`cacheComponents: true`); throws without it. Meant for routes using Partial Prefetching (`partialPrefetching`), enabled globally or per route.
- Navigation stages: a default `<Link>` loads the App Shell; `<Link prefetch={true}>` can also load content that depends on the link's URL; following the link renders the rest.
- Without Partial Prefetching, `navigation()` still defers the content for a default `<Link>`, but `<Link prefetch={true}>` fetches the whole route, deferred content included, the same as a navigation.
- To keep content out of the App Shell while still including it in a per-link prefetch, use `prefetch()`.
- Deferral is scoped to the component that awaits it and the tree below; sibling branches keep their existing behavior. Place it above the code to defer and wrap the component in `<Suspense>`.
- Put the `"use cache"` directive on a function called below `navigation()`. Awaiting `navigation()` inside a cached scope (`use cache`, `use cache: private`) is not allowed.
- Differs from `connection()`: `connection()` waits for a real request, and the code that follows is excluded from prerendering and from every prefetch, so it never appears in static output. `navigation()` changes only when the code that follows loads: static prerenders still include it, and a `prefetch="navigation"` link can load it before the click.
- Give cached deferred content a `stale` time of five minutes or more and the client-side router reuses it after the first navigation into the route; below that, a short lifetime keeps it out of the App Shell, so each navigation fetches it again.
- When every read of `cookies()`, `headers()`, `params`, and `searchParams` sits below `navigation()`, a prefetch can be served from the static output the build already generated (optional optimization; CDN-cacheable). To require a static App Shell and static per-link prefetches across the route, use `ensureStatic = 'prefetch'`.
- Prefetching deferred content for a likely navigation: `<Link prefetch="navigation">` (or `router.prefetch(href, { kind: 'navigation' })`) loads content deferred with `navigation()` before the click. It reaches past `navigation()` but not past uncached data (an uncached read still renders on navigation). When the deferred content reads request data (cookies, or a param that was not prerendered), each such prefetch is a server render for one user and one link, so weigh it against how often users follow the link. Deferred content that reads no request data is already in the build's static output, so any link loads it without the opt-in; to require that for the whole route use `ensureStatic = 'navigation'`. Without Partial Prefetching, `prefetch="navigation"` behaves like `prefetch={true}`.
- Use `navigation()` when the content below it is expensive to produce and neither the App Shell nor per-link prefetches should generate it.
- No effect on the initial load of a page.
- Reading `cookies()` or `headers()` below `navigation()` does not make the App Shell or per-link prefetches render per request.
- A call outside a `<Suspense>` boundary surfaces an Instant Insight in development.
- Calling it inside `use cache`, `use cache: private`, `unstable_cache()`, `after()`, `generateStaticParams`, or a Client Component throws.
- Version history: `v16.4.0` introduced `navigation`, replacing the `unstable_navigation` name used in earlier canary releases.

## Related

- [prefetch](./prefetch.md)
- [connection](./connection.md)
- [cacheLife](./cacheLife.md)
- [cookies](./cookies.md)
- [headers](./headers.md)
- [unstable_cache](./unstable_cache.md)
- [after](./after.md)
- [generateStaticParams](./generateStaticParams.md)
