---
source: https://tanstack.com/query/latest/docs/framework/react/reference/infiniteQueryOptions
---

# infiniteQueryOptions

A utility function that generates shareable infinite query configuration options, for use across multiple hooks and imperative APIs like `queryClient.infiniteQuery`.

## Signature / Usage

```tsx
import { infiniteQueryOptions } from '@tanstack/react-query'

const postsOptions = infiniteQueryOptions({
  queryKey: ['posts'],
  queryFn: ({ pageParam }) => fetchPage(pageParam),
  initialPageParam: 1,
  getNextPageParam: (lastPage) => lastPage.nextCursor,
})

useInfiniteQuery(postsOptions)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `queryKey` | `QueryKey` | Required. The query key to generate options for |
| `...options` | — | Accepts all parameters compatible with `useInfiniteQuery` |

## Notes

- Options passed to this function can be shared across hooks and imperative APIs
- The returned `queryKey` carries the types of the cached pages and page parameters, even when `select` transforms the data returned by the hook, so `getQueryData` / `setQueryData` also check the page parameter type (5.108.9)
- While the `TExplicitData` type parameter stays at its default (`typeof unsetMarker`), `TData` defaults to `InfiniteData<TQueryFnData, TPageParam>`
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/docs/framework/react/reference/functions/infiniteQueryOptions.md (tag `release-2026-12-18-1846`, fetched 2026-12-23)

## Related

- [useInfiniteQuery](./use-infinite-query.md)
- [queryOptions](./query-options.md)
