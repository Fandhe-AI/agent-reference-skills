# plugin-vue-query: Query keys

## Signature / Usage

See the query key each generated Vue Query composable uses, invalidate or read the cache with it, and add your own prefix to the default key.

### The default query key

Each composable file exports a `<operation>QueryKey` helper that builds `[{ url, params }, query, body]`. Pass its result to `invalidateQueries`, `getQueryData`, or `setQueryData`:

```typescript
getPetByIdQueryKey({ path: { petId: 1 } }) // [{ url: '/pet/:petId', params: { petId: 1 } }]
findPetsByTagsQueryKey({ query: { tags: ['dog'] } }) // [{ url: '/pet/findByTags' }, { tags: ['dog'] }]

const pet = queryClient.getQueryData(getPetByIdQueryKey({ path: { petId: 1 } }))
```

- `url` is the spec path with `:name` placeholders. `params` holds the path parameters, when the path has any.
- `query` and `body` follow when the operation has them and the call passes them.
- Headers and cookies stay out of the default key. A custom `queryKey` can add the `headers` binding.
- Infinite variants add `infinite: true` to the first entry, so they never share a cache entry with the plain query.
- Each composable returns the key it used as `queryKey` on its result.

### Keys with refs and getters

The key holds a ref or getter as passed. Vue Query unwraps refs and getters inside `queryKey`, so a change updates the key and fetches again.

> [!NOTE]
> `getQueryData` and `setQueryData` take the key array itself and do not unwrap getters. Pass plain values or refs to the key helper there.

### Invalidate every call of an operation

Call the key helper without `query`. TanStack Query matches keys by prefix and object entries by the fields you pass, so this matches every cached call of the operation with the same path parameters, infinite ones included:

```typescript
queryClient.invalidateQueries({ queryKey: findPetsByTagsQueryKey() })
```

### Mutation keys

Each mutation gets a `<operation>MutationKey` helper that returns `[{ url }]`, such as `[{ url: '/pet' }]` for `updatePetMutationKey()`. Use it in filters such as `useIsMutating({ mutationKey: updatePetMutationKey() })` or `useMutationState`.

### Extend the default key

To add an entry such as an API version, set [`queryKey`](../plugins/plugin-vue-query.md#querykey) and spread `queryKeyTransformer`. Do not read single entries of its result, because they can change between releases.

> [!WARNING]
> Returned strings are copied into the generated code as written. Wrap a string literal in `JSON.stringify(...)`.

```typescript [kubb.config.ts]
pluginVueQuery({
  queryKey: (props) => [JSON.stringify('v2'), ...queryKeyTransformer(props)],
})
```

```typescript [Result]
getPetByIdQueryKey({ path: { petId: 1 } }) // ["v2", { url: '/pet/:petId', params: { petId: 1 } }]
```

The builder also gets the `variant`, so it can return a different key for infinite composables. [`mutationKey`](../plugins/plugin-vue-query.md#mutationkey) works the same way with `mutationKeyTransformer`.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-vue-query/guides/query-keys (`packages/plugin-vue-query/docs/guides/query-keys.md` of `@kubb/plugin-vue-query@5.14.14`, retrieved 2026-12-26)

## Related

- [vue-query-calling-operations](./vue-query-calling-operations.md)
- [vue-query-infinite-queries](./vue-query-infinite-queries.md)
- [plugin-vue-query](../plugins/plugin-vue-query.md)
