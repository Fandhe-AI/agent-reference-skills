---
source: https://tanstack.com/query/latest/docs/framework/react/typescript
---

# TypeScript

TanStack Query is written in TypeScript for type-safety; types flow through `useQuery`/`useMutation` automatically when `queryFn` has a well-defined return type.

## Signature / Usage

```tsx
const fetchGroups = (): Promise<Group[]> =>
  axios.get('/groups').then((response) => response.data)

const { data } = useQuery({ queryKey: ['groups'], queryFn: fetchGroups })
//      ^? const data: Group[] | undefined
```

Registering a global error type:

```tsx
import '@tanstack/react-query'

declare module '@tanstack/react-query' {
  interface Register {
    defaultError: unknown
  }
}
```

Extracting typed query options with `queryOptions`:

```ts
import { queryOptions } from '@tanstack/react-query'

function groupOptions() {
  return queryOptions({
    queryKey: ['groups'],
    queryFn: fetchGroups,
    staleTime: 5 * 1000,
  })
}

useQuery(groupOptions())
const data = queryClient.getQueryData(groupOptions().queryKey)
```

Inferring `data.pageParams` with `useInfiniteQuery`:

```tsx
const { data } = useInfiniteQuery({
  queryKey: ['projects'],
  queryFn: ({ pageParam }) => fetchProjects(pageParam),
  initialPageParam: 0,
  getNextPageParam: (lastPage) => lastPage.nextId,
})

const pageParams = data?.pageParams
//    ^? const pageParams: number[] | undefined
```

## Notes

- Follows DefinitelyTyped's support window: TypeScript versions released within the last 2 years (currently 5.6+)
- Type changes are considered **non-breaking** and released as patch semver — lock to a specific patch version if type stability matters
- Query result uses a discriminated union on `status` (and derived boolean flags like `isSuccess`) to narrow `data`
- Error type defaults to `Error`; can be customized via generics or globally via `Register.defaultError` (module augmentation)
- Global `Meta`, `QueryKey`, and `MutationKey` types can also be registered via the same `Register` interface
- `mutationOptions` mirrors `queryOptions` for extracting reusable typed mutation configs
- `skipToken` provides typesafe query disabling (see disabling-queries guide)
- With `useInfiniteQuery`, `data.pageParams` is inferred from `initialPageParam`; a `select` function's return type determines the type of `data`
- Passing the `queryKey` from `infiniteQueryOptions` to `getQueryData` / `setQueryData` also checks the page parameter type; the cache stores the original pages and page parameters even if `select` transforms the hook result
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/docs/framework/react/typescript.md (tag `release-2026-12-18-1846`, fetched 2026-12-23)

## Related

- [Quick Start](./quick-start.md)
