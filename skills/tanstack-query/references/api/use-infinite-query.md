---
source: https://tanstack.com/query/latest/docs/framework/react/reference/useInfiniteQuery
---

# useInfiniteQuery

Extends `useQuery` for managing paginated/infinite data fetching in either or both directions.

## Signature / Usage

```tsx
const {
  data,
  fetchNextPage,
  fetchPreviousPage,
  hasNextPage,
  hasPreviousPage,
  isFetchingNextPage,
  isFetchingPreviousPage,
} = useInfiniteQuery({
  queryKey: ['posts'],
  queryFn: ({ pageParam }) => fetchPage(pageParam),
  initialPageParam: 1,
  getNextPageParam: (lastPage, allPages) => lastPage.nextCursor,
})
```

## Options / Props

Accepts all `useQuery` options, plus:

| Name | Type | Description |
|------|------|-------------|
| `initialPageParam` | `TPageParam` | Required. The starting page parameter for the first fetch |
| `getNextPageParam` | `(lastPage, allPages, lastPageParam, allPageParams) => TPageParam \| undefined \| null` | Required. Returns the next page parameter, or `undefined`/`null` if no next page exists |
| `getPreviousPageParam` | `(firstPage, allPages, firstPageParam, allPageParams) => TPageParam \| undefined \| null` | Returns the previous page parameter, or `undefined`/`null` when none available |
| `maxPages` | `number` | Sets maximum stored pages; reaching the limit removes the oldest/newest page. `undefined` or `0` means unlimited. Both `getNextPageParam` and `getPreviousPageParam` must be defined if `maxPages > 0` |

## Returns

Includes all `useQuery` return properties, plus:

| Name | Type | Description |
|------|------|-------------|
| `data.pages` | `TQueryFnData[]` | Array of all fetched pages |
| `data.pageParams` | `TPageParam[]` | Array of all page parameters used; the type is inferred from `initialPageParam` |
| `fetchNextPage(options?)` | function | Loads subsequent results; supports `cancelRefetch` option |
| `fetchPreviousPage(options?)` | function | Loads prior results; supports `cancelRefetch` option |
| `hasNextPage` / `hasPreviousPage` | `boolean` | Whether more pages are available in either direction |
| `isFetchingNextPage` / `isFetchingPreviousPage` | `boolean` | Loading states for directional fetches |
| `isFetchNextPageError` / `isFetchPreviousPageError` | `boolean` | Error states per direction |

## Notes

- Imperative fetch calls may interfere with default refetch behaviour, resulting in outdated data. Use these functions only for user-triggered actions or guard with conditions like `hasNextPage && !isFetching`

- `status` (same semantics as `useQuery`): is `error` if the query has an error from a fetch that failed after its retries or if `select` threw; `success` if the query has cached data (even if `select` returns `undefined`) or data from `placeholderData`; otherwise `pending`. `isPending` is `true` when there is no cached data, no `placeholderData` data and no error; `isLoadingError` when the query has an error and no data to display; `isRefetchError` when it has an error and still has data to display
- `notifyOnChangeProps` accepts `'all'` or an array of result keys
- By default `data` is `InfiniteData<TQueryFnData, TPageParam>`; if you provide `select`, its return type determines the type of `data`. `data.pageParams` is inferred from `initialPageParam` as of 5.108.9 ([react-query CHANGELOG](https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/packages/react-query/CHANGELOG.md))
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/docs/framework/react/reference/functions/useInfiniteQuery.md (tag `release-2026-12-18-1846`, fetched 2026-12-23)

## Related

- [useSuspenseInfiniteQuery](./use-suspense-infinite-query.md)
- [infiniteQueryOptions](./infinite-query-options.md)
- [InfiniteQueryObserver](./infinite-query-observer.md)
