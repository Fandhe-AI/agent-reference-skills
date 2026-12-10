---
source: https://tanstack.com/query/latest/docs/framework/react/guides/ssr
---

# Server Rendering & Hydration

Three steps: prefetch on the server, dehydrate into serializable state, hydrate into a client cache via `<HydrationBoundary>`.

## Signature / Usage

App setup (create `queryClient` in React state, per request):

```tsx
const [queryClient] = React.useState(
  () => new QueryClient({ defaultOptions: { queries: { staleTime: 60 * 1000 } } }),
)
```

Full Next.js pages router example:

```tsx
// pages/posts.tsx
import { dehydrate, HydrationBoundary, noop, QueryClient, useQuery } from '@tanstack/react-query'

export async function getStaticProps() {
  const queryClient = new QueryClient()
  await queryClient.query({ queryKey: ['posts'], queryFn: getPosts }).catch(noop)
  return { props: { dehydratedState: dehydrate(queryClient) } }
}

function Posts() {
  const { data } = useQuery({ queryKey: ['posts'], queryFn: getPosts })
}

export default function PostsRoute({ dehydratedState }) {
  return (
    <HydrationBoundary state={dehydratedState}>
      <Posts />
    </HydrationBoundary>
  )
}
```

Quick-start alternative with `initialData` (no hydration API):

```tsx
export async function getServerSideProps() {
  const posts = await getPosts()
  return { props: { posts } }
}

function Posts(props) {
  const { data } = useQuery({ queryKey: ['posts'], queryFn: getPosts, initialData: props.posts })
}
```

## Notes

- **Never** create the `queryClient` at file/module scope for SSR — it must be created per request/component instance to avoid leaking data between users.
- `initialData` never overwrites existing cache data even if fresher — prefer the full hydration flow for repeated navigation.
- `dehydrate(...)` only includes **successful** queries by default; use `shouldDehydrateQuery` to include failed ones.
- Custom SSR setups must escape serialized state to avoid XSS (`JSON.stringify` alone is unsafe) — use `serialize-javascript` or `devalue`.
- Server `gcTime` defaults to `Infinity`: no garbage collection timer is scheduled, and the cache is freed together with the `QueryClient` once the request finishes. A `gcTime` set in `defaultOptions` also applies on the server and replaces `Infinity`; to keep it browser-only, use `gcTime: environmentManager.isServer() ? Infinity : 1000 * 60` (`environmentManager` is exported from `@tanstack/react-query`).
- A finite server `gcTime` schedules a timer per query that keeps the query in memory until it fires (in Node.js the timer also keeps alive the `AsyncLocalStorage` context it was created in). If you set one, call `queryClient.clear()` once you no longer need the client, for example after dehydrating or rendering with it; it removes every query from the cache and can cancel in-flight fetches.
- Avoid `gcTime: 0` — it can cause hydration errors; use `2 * 1000` minimum if you need a short value.
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-08-0832/docs/framework/react/guides/ssr.md (tag `release-2026-12-08-0832`, fetched 2026-12-10)
- For TanStack Start, upstream points to the Start + TanStack Query guide (https://tanstack.com/start/latest/docs/framework/react/guide/tanstack-query) for SSR integration, request-scoped QueryClient setup, and a mutation invalidation example. See the tanstack-start skill.
- For advanced patterns (streaming, Server Components, Next.js app router), see [advanced-ssr.md](./advanced-ssr.md).

## Related

- [advanced-ssr.md](./advanced-ssr.md)
- [prefetching.md](./prefetching.md)
- [request-waterfalls.md](./request-waterfalls.md)
