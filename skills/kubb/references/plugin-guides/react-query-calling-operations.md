# plugin-react-query: Calling operations

`@kubb/plugin-react-query` が生成する TanStack Query の factory とフックを React で使う。query・mutation・infinite・suspense。各フックは `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-ky` / `@kubb/plugin-client` のクライアント関数を呼ぶ。

## Signature / Usage

### What each plugin generates

Each hook and its helpers live in a file named after the hook, such as `src/gen/hooks/useGetPetById.ts`.

| Operation                                   | Exports                                                                                             |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Query (`GET`, `QUERY`)                      | `getPetByIdQueryKey`, `getPetByIdQueryOptions`, plus `useGetPetById` with `hooks`                   |
| Mutation (`POST`, `PUT`, `PATCH`, `DELETE`) | `updatePetMutationKey`, `updatePetMutationOptions`, plus `useUpdatePet` with `hooks`                |
| Infinite, with `infinite` and `hooks`       | `findPetsByTagsInfiniteQueryKey`, `findPetsByTagsInfiniteQueryOptions`, `useFindPetsByTagsInfinite` |
| Suspense, with `suspense` and `hooks`       | `useGetPetByIdSuspense`, plus `useFindPetsByTagsSuspenseInfinite` with `infinite`                   |
| Server-Sent Events or JSON Lines            | Nothing. Call the client function directly.                                                         |

### Call a hook

The examples set `hooks: true`, and [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter so `petId` is a `number`. Path keys keep their spec names unless you set [`pathParamsCasing`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing).

**Query**

The first argument takes the request groups: `path`, `query`, `headers`. The second takes TanStack Query options in `query`, with `query.client` for the `QueryClient`, and request config such as `baseURL` or `signal` in `client`.

```typescript
import { useGetPetById } from './gen/hooks/useGetPetById'

const { data, error, isLoading } = useGetPetById(
  { path: { petId: 1 } },
  { query: { staleTime: 60_000 }, client: { baseURL: 'https://api.example.com/v1' } },
)
```

**Mutation**

A mutation hook takes only the options object, with `mutation` and `client`. Pass the request groups to `mutate` or `mutateAsync`.

```typescript
import { useQueryClient } from '@tanstack/react-query'
import { useDeletePet } from './gen/hooks/useDeletePet'

const queryClient = useQueryClient()
const { mutate } = useDeletePet({
  mutation: { onSuccess: () => queryClient.invalidateQueries() },
})

mutate({ path: { petId: 1 } })
```

**Infinite**

Only operations that declare `infinite.queryParam` get an infinite hook. [Infinite queries](https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/infinite-queries) covers `nextParam` and `initialPageParam`.

```typescript
pluginReactQuery({
  hooks: true,
  infinite: { queryParam: 'page', initialPageParam: 0, nextParam: 'pagination.next.cursor' },
})
```

```typescript
import { useFindPetsByTagsInfinite } from './gen/hooks/useFindPetsByTagsInfinite'

const { data, fetchNextPage, hasNextPage } = useFindPetsByTagsInfinite({ query: { tags: ['dog'] } })
```

**Suspense**

Set `suspense: {}` next to `hooks: true`. A suspense hook takes the query hook's arguments.

```typescript
import { useGetPetByIdSuspense } from './gen/hooks/useGetPetByIdSuspense'

const { data } = useGetPetByIdSuspense({ path: { petId: 1 } })
```

### Prefetch and invalidate

The factories work without `hooks`, so you can prefetch or invalidate outside a component:

```typescript
import { getPetByIdQueryKey, getPetByIdQueryOptions } from './gen/hooks/useGetPetById'
import { queryClient } from './queryClient' // the QueryClient you pass to QueryClientProvider

await queryClient.prefetchQuery(getPetByIdQueryOptions({ path: { petId: 1 } }))
queryClient.invalidateQueries({ queryKey: getPetByIdQueryKey({ path: { petId: 1 } }) })
```

[TanStack Query keys](https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/query-keys) shows the default keys, which [`queryKey`](https://kubb.dev/extensions/kubb-labs/plugin-react-query/options#querykey) and [`mutationKey`](https://kubb.dev/extensions/kubb-labs/plugin-react-query/options#mutationkey) change. To share options across hooks, set [`customOptions`](https://kubb.dev/extensions/kubb-labs/plugin-react-query/options#customoptions).

### Handle errors

Each hook calls the client with `throwOnError: true`, so a failed request sets TanStack Query's `error`, typed from the spec's error responses.

Next, set the base URL, auth, and interceptors on your client plugin: [plugin-fetch](https://kubb.dev/extensions/kubb-labs/plugin-fetch), [plugin-axios](https://kubb.dev/extensions/kubb-labs/plugin-axios), [plugin-ky](https://kubb.dev/extensions/kubb-labs/plugin-ky), or your own module with [plugin-client](https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client).

## Notes

- `hooks: true` を付けないと `use*` フックは生成されず、factory（`QueryKey` / `QueryOptions` / `MutationKey` / `MutationOptions`）のみ。上の exports 表のとおり
- Migration (5.5 → 5.10): the `petId` examples changed from `1n` to `1` because the docs set `integerType: 'number'` on the adapter, not because of an API change
- Migration (5.10 → 5.14): generated query hooks no longer write `queryKey` onto the TanStack Query result themselves (5.13.4 CHANGELOG, a `Maximum update depth exceeded` loop on `@tanstack/react-query` 5.107 and later); the 5.14.10 package source returns the key through a `withQueryKey(queryResult, queryKey)` helper. The plugin options `query`, `mutation` and `infinite` are typed `Partial<QueryConfig> | false`, `Partial<MutationConfig> | false` and `Partial<InfiniteConfig> | false` (5.14.7 CHANGELOG; `dist/index.d.ts`). These are `pluginReactQuery` options, not the hook arguments; the deprecated `Transformer` type is now `KeyTransformer` (5.14.0 / 5.12.0 CHANGELOG)
- Distinction: this page covers the React hooks of `@kubb/plugin-react-query`; TanStack Query itself is the `tanstack-query` skill
- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/calling-operations （`@kubb/plugin-react-query@5.14.10`、kubb-labs/plugins タグ `@kubb/plugin-react-query@5.14.10`、取得日 2026-12-10）

## Related

- [plugin-react-query](../plugins/plugin-react-query.md)
- [react-query-infinite-queries](./react-query-infinite-queries.md)
- [react-query-query-keys](./react-query-query-keys.md)
- [vue-query-calling-operations](./vue-query-calling-operations.md)
- [swr-calling-operations](./swr-calling-operations.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-calling-operations](./axios-calling-operations.md)
