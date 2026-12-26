# plugin-vue-query: Calling operations

## Signature / Usage

Use the generated TanStack Query composables and factories in Vue: queries, mutations, and infinite lists.

### What each plugin generates

Each composable and its helpers live in one file, such as `src/gen/hooks/useGetPetById.ts`.

| Operation                                   | Exports                                                                                             |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Query (`GET`, `QUERY`)                      | `getPetByIdQueryKey`, `getPetByIdQueryOptions`, plus `useGetPetById` with `hooks`                   |
| Mutation (`POST`, `PUT`, `PATCH`, `DELETE`) | `updatePetMutationKey`, plus `useUpdatePet` with `hooks`                                            |
| Infinite, with `infinite` and `hooks`       | `findPetsByTagsInfiniteQueryKey`, `findPetsByTagsInfiniteQueryOptions`, `useFindPetsByTagsInfinite` |
| Server-Sent Events or JSON Lines            | Nothing. Call the client function directly.                                                         |

### Call a composable

The examples set `hooks: true` and [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on the adapter so `petId` is a `number`. Path keys keep their spec names unless you set [`pathParamsCasing`](../adapters/adapter-oas.md#pathparamscasing).

Tab `Query`:

The first argument takes the request groups (`path`, `query`, `headers`), each as a value, a ref, or a getter. The second takes TanStack Query options in `query`, with `query.client` for the `QueryClient`, and request config such as `baseURL` in `client`. Infinite composables take the same arguments.

```typescript
const { data, error } = useFindPetsByTags(
  { query: { tags: ['dog'] } },
  { query: { staleTime: 60_000 }, client: { baseURL: 'https://api.example.com/v1' } },
)
```

Tab `Mutation`:

A mutation composable takes only the options object, with `mutation` and `client`. Pass the request groups to `mutate` or `mutateAsync`.

```typescript
const queryClient = useQueryClient()
const { mutate } = useUpdatePetWithForm({ mutation: { onSuccess: () => queryClient.invalidateQueries() } })

mutate({ path: { petId: 1 }, query: { name: 'Fluffy' } })
```

[Infinite queries](./vue-query-infinite-queries.md) covers the infinite config.

### Refetch when parameters change

When a ref or getter changes, the query key updates and the composable fetches again.

```typescript
const tags = ref(['dog'])
const { data } = useFindPetsByTags({ query: () => ({ tags: tags.value }) })

tags.value = ['cat'] // fetches the cat list
```

### Prefetch and invalidate

The factories work without `hooks`, outside a component:

```typescript
await queryClient.prefetchQuery(findPetsByTagsQueryOptions({ query: { tags: ['dog'] } }))
queryClient.invalidateQueries({ queryKey: findPetsByTagsQueryKey({ query: { tags: ['dog'] } }) })
```

[TanStack Query keys](./vue-query-query-keys.md) shows the default keys.

### Handle errors

Each composable calls the client with `throwOnError: true`, so a failed request sets TanStack Query's `error`, typed from the spec's error responses. Set the base URL, auth, and interceptors on your client plugin.

## Notes

- Migration (5.5 → 5.10): the infinite example now calls the generated `useFindPetsByTagsInfinite` composable instead of `useInfiniteQuery(findPetsByTagsInfiniteQueryOptions(...))`; the resolver's infinite composable name is `useGetPetsInfinite` (no `Query` suffix) per the 5.10.1 options docs
- Migration (5.10 → 5.14): the type arguments of `UseInfiniteQueryOptions` follow the order `@tanstack/vue-query` declares (5.13.3 CHANGELOG); the plugin options `query`, `mutation` and `infinite` are typed `Partial<QueryConfig> | false`, `Partial<MutationConfig> | false` and `Partial<InfiniteConfig> | false` (5.14.7 CHANGELOG; `dist/index.d.ts`), which are `pluginVueQuery` options, not the composable arguments; the deprecated `Transformer` type is now `KeyTransformer` (5.14.0 / 5.12.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-vue-query/guides/calling-operations (`packages/plugin-vue-query/docs/guides/calling-operations.md` of `@kubb/plugin-vue-query@5.14.14`, retrieved 2026-12-26)

## Related

- [plugin-vue-query](../plugins/plugin-vue-query.md)
- [vue-query-infinite-queries](./vue-query-infinite-queries.md)
- [vue-query-query-keys](./vue-query-query-keys.md)
- [react-query-calling-operations](./react-query-calling-operations.md)
- [swr-calling-operations](./swr-calling-operations.md)
