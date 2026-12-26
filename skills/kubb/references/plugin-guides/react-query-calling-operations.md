# plugin-react-query: Calling operations

## Signature / Usage

Use the generated TanStack Query hooks and factories in React: queries, mutations, infinite lists, and suspense.

### What each plugin generates

Each hook and its helpers live in one file, such as `src/gen/hooks/useGetPetById.ts`.

| Operation                                   | Exports                                                                                             |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Query (`GET`, `QUERY`)                      | `getPetByIdQueryKey`, `getPetByIdQueryOptions`, plus `useGetPetById` with `hooks`                   |
| Mutation (`POST`, `PUT`, `PATCH`, `DELETE`) | `updatePetMutationKey`, `updatePetMutationOptions`, plus `useUpdatePet` with `hooks`                |
| Infinite, with `infinite` and `hooks`       | `findPetsByTagsInfiniteQueryKey`, `findPetsByTagsInfiniteQueryOptions`, `useFindPetsByTagsInfinite` |
| Suspense, with `suspense` and `hooks`       | `useGetPetByIdSuspense`, plus `useFindPetsByTagsSuspenseInfinite` with `infinite`                   |
| Server-Sent Events or JSON Lines            | Nothing. Call the client function directly.                                                         |

### Call a hook

The examples set `hooks: true` and [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on the adapter so `petId` is a `number`. Path keys keep their spec names unless you set [`pathParamsCasing`](../adapters/adapter-oas.md#pathparamscasing).

Tab `Query`:

The first argument takes the request groups: `path`, `query`, `headers`. The second takes TanStack Query options in `query`, with `query.client` for the `QueryClient`, and request config such as `baseURL` or `signal` in `client`. Infinite and suspense hooks take the same arguments.

```typescript
const { data, error } = useGetPetById(
  { path: { petId: 1 } },
  { query: { staleTime: 60_000 }, client: { baseURL: 'https://api.example.com/v1' } },
)
```

Tab `Mutation`:

A mutation hook takes only the options object, with `mutation` and `client`. Pass the request groups to `mutate` or `mutateAsync`.

```typescript
const queryClient = useQueryClient()
const { mutate } = useDeletePet({ mutation: { onSuccess: () => queryClient.invalidateQueries() } })

mutate({ path: { petId: 1 } })
```

[Infinite queries](./react-query-infinite-queries.md) covers the infinite config.

### Prefetch and invalidate

The factories work without `hooks`, outside a component:

```typescript
await queryClient.prefetchQuery(getPetByIdQueryOptions({ path: { petId: 1 } }))
queryClient.invalidateQueries({ queryKey: getPetByIdQueryKey({ path: { petId: 1 } }) })
```

[TanStack Query keys](./react-query-query-keys.md) shows the default keys. To share options across hooks, set [`customOptions`](../plugins/plugin-react-query.md#customoptions).

### Handle errors

Each hook calls the client with `throwOnError: true`, so a failed request sets TanStack Query's `error`, typed from the spec's error responses. Set the base URL, auth, and interceptors on your client plugin.

## Notes

- Migration (5.5 → 5.10): the `petId` examples changed from `1n` to `1` because the docs set `integerType: 'number'` on the adapter, not because of an API change
- Migration (5.10 → 5.14): generated query hooks no longer write `queryKey` onto the TanStack Query result themselves (5.13.4 CHANGELOG, a `Maximum update depth exceeded` loop on `@tanstack/react-query` 5.107 and later); the 5.14.10 package source returns the key through a `withQueryKey(queryResult, queryKey)` helper. The plugin options `query`, `mutation` and `infinite` are typed `Partial<QueryConfig> | false`, `Partial<MutationConfig> | false` and `Partial<InfiniteConfig> | false` (5.14.7 CHANGELOG; `dist/index.d.ts`). These are `pluginReactQuery` options, not the hook arguments; the deprecated `Transformer` type is now `KeyTransformer` (5.14.0 / 5.12.0 CHANGELOG)
- Distinction: this page covers the React hooks that `@kubb/plugin-react-query` generates; TanStack Query itself is the `tanstack-query` skill.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/calling-operations (`packages/plugin-react-query/docs/guides/calling-operations.md` of `@kubb/plugin-react-query@5.14.14`, retrieved 2026-12-26)

## Related

- [plugin-react-query](../plugins/plugin-react-query.md)
- [react-query-infinite-queries](./react-query-infinite-queries.md)
- [react-query-query-keys](./react-query-query-keys.md)
- [vue-query-calling-operations](./vue-query-calling-operations.md)
- [swr-calling-operations](./swr-calling-operations.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-calling-operations](./axios-calling-operations.md)
