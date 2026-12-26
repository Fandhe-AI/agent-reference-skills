# plugin-react-query: Query keys

## Signature / Usage

See the query key each generated React Query hook uses, invalidate or read the cache with it, and add your own prefix to the default key.

### The default query key

Each hook file exports a `<operation>QueryKey` helper that builds `[{ url, params }, query, body]`. Pass its result to `invalidateQueries`, `getQueryData`, or `setQueryData`:

```typescript
getPetByIdQueryKey({ path: { petId: 1 } }) // [{ url: '/pet/:petId', params: { petId: 1 } }]
findPetsByTagsQueryKey({ query: { tags: ['dog'] } }) // [{ url: '/pet/findByTags' }, { tags: ['dog'] }]

const pet = queryClient.getQueryData(getPetByIdQueryKey({ path: { petId: 1 } }))
```

- `url` is the spec path with `:name` placeholders. `params` holds the path parameters, when the path has any.
- `query` and `body` follow when the operation has them and the call passes them.
- Headers and cookies stay out of the default key. A custom `queryKey` can add the `headers` binding.
- Infinite variants add `infinite: true` to the first entry, so they never share a cache entry with the plain query.
- Each hook returns the key it used as `queryKey` on its result.

### Invalidate every call of an operation

Call the key helper without `query`. TanStack Query matches keys by prefix and object entries by the fields you pass, so this matches every cached call of the operation with the same path parameters, infinite ones included:

```typescript
queryClient.invalidateQueries({ queryKey: findPetsByTagsQueryKey() })
```

### Mutation keys

Each mutation gets a `<operation>MutationKey` helper that returns `[{ url }]`, such as `[{ url: '/pet' }]` for `updatePetMutationKey()`. Use it in filters such as `useIsMutating({ mutationKey: updatePetMutationKey() })` or `useMutationState`.

### Extend the default key

To add an entry such as an API version, set [`queryKey`](../plugins/plugin-react-query.md#querykey) and spread `queryKeyTransformer`. Do not read single entries of its result, because they can change between releases.

> [!WARNING]
> Returned strings are copied into the generated code as written. Wrap a string literal in `JSON.stringify(...)`.

```typescript [kubb.config.ts]
pluginReactQuery({
  queryKey: (props) => [JSON.stringify('v2'), ...queryKeyTransformer(props)],
})
```

```typescript [Result]
getPetByIdQueryKey({ path: { petId: 1 } }) // ["v2", { url: '/pet/:petId', params: { petId: 1 } }]
```

The builder also gets the `variant`, so it can return a different key for suspense or infinite hooks. [`mutationKey`](../plugins/plugin-react-query.md#mutationkey) works the same way with `mutationKeyTransformer`.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/query-keys (`packages/plugin-react-query/docs/guides/query-keys.md` of `@kubb/plugin-react-query@5.14.14`, retrieved 2026-12-26)

## Related

- [react-query-calling-operations](./react-query-calling-operations.md)
- [react-query-infinite-queries](./react-query-infinite-queries.md)
- [plugin-react-query](../plugins/plugin-react-query.md)
