# plugin-swr: Calling operations

## Signature / Usage

Use the generated `useSWR` and `useSWRMutation` hooks, and skip or freeze a request.

### What each plugin generates

Each hook and its helpers live in one file, such as `src/gen/hooks/useGetPetById.ts`.

| Operation                                   | Exports                                                         |
| ------------------------------------------- | --------------------------------------------------------------- |
| Query (`GET`, `QUERY`)                      | `getPetByIdQueryKey`, `getPetByIdQueryOptions`, `useGetPetById` |
| Mutation (`POST`, `PUT`, `PATCH`, `DELETE`) | `updatePetMutationKey`, `useUpdatePet`                          |
| Server-Sent Events or JSON Lines            | Nothing. Call the client function directly.                     |

### Call a hook

The examples set [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on the adapter so `petId` is a `number`. Path keys keep their spec names unless you set [`pathParamsCasing`](../adapters/adapter-oas.md#pathparamscasing).

Tab `Query`:

The first argument takes the request groups: `path`, `query`, `headers`. The second takes SWR options (`SWRConfiguration`) in `query`, request config such as `baseURL` in `client`, and the Kubb options `shouldFetch` and `immutable`. `immutable: true` sets `revalidateIfStale`, `revalidateOnFocus`, and `revalidateOnReconnect` to `false`, though options in `query` still win.

```typescript
const { data, error } = useGetPetById({ path: { petId: 1 } }, { query: { refreshInterval: 30_000 } })
```

Tab `Mutation`:

A mutation hook takes only the options object, with `mutation`, `client`, and `shouldFetch`. Pass the request groups to `trigger`. To revalidate an entry, pass its `queryKey` helper to SWR's `mutate`, as [SWR keys](./swr-query-keys.md) explains.

```typescript
const { trigger } = useAddPet({ mutation: { onSuccess: () => mutate(findPetsByStatusQueryKey({ query: { status: 'available' } })) } })

await trigger({ body: { name: 'Fluffy', photoUrls: [] } })
```

### Skip requests until ready

`shouldFetch: false` gives SWR a `null` key, so SWR waits until it is `true`. On a mutation hook, it makes `trigger` throw a missing-key error.

```typescript
useGetPetById({ path: { petId: petId ?? 0 } }, { shouldFetch: petId != null })
```

### Handle errors

Each hook calls the client with `throwOnError: true`, so a failed request sets SWR's `error`, typed from the spec's error responses. Set the base URL, auth, and interceptors on your client plugin.

## Notes

- Migration (5.4 → 5.9): with `shouldFetch: false` (`null` key), calling a mutation's `trigger` now throws a missing-key error (the earlier docs said a `null` key only stops `trigger` from firing); the page's `petId` examples changed from `bigint` to `number` because the docs now set `integerType: 'number'`
- Migration (5.9 → 5.12): the plugin options `query` and `mutation` are typed `Partial<QueryConfig> | false` and `Partial<MutationConfig> | false` (5.12.7 CHANGELOG; `dist/index.d.ts`), which are `pluginSwr` options, not the hook arguments; the deprecated `Transformer` type is now `KeyTransformer` (5.12.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/calling-operations (`packages/plugin-swr/docs/guides/calling-operations.md` of `@kubb/plugin-swr@5.12.14`, retrieved 2026-12-26)

## Related

- [plugin-swr](../plugins/plugin-swr.md)
- [swr-query-keys](./swr-query-keys.md)
- [react-query-calling-operations](./react-query-calling-operations.md)
- [vue-query-calling-operations](./vue-query-calling-operations.md)
