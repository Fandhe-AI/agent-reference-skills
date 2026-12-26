# plugin-swr: Keys

## Signature / Usage

See the key each generated `useSWR` and `useSWRMutation` hook passes, revalidate with SWR's `mutate`, and add your own prefix to the default key.

### The default key

Each hook file exports a `<operation>QueryKey` helper that builds `[{ url, params }, query, body]`. The hook passes it to `useSWR`, or `null` with `shouldFetch: false`, and you pass it to SWR's `mutate`:

```typescript
getPetByIdQueryKey({ path: { petId: 1 } }) // [{ url: '/pet/:petId', params: { petId: 1 } }]

await mutate(getPetByIdQueryKey({ path: { petId: 1 } }))
```

- `url` is the spec path with `:name` placeholders. `params` holds the path parameters, when the path has any.
- `query` and `body` follow when the operation has them and the call passes them.
- Headers and cookies stay out of the default key. A custom `queryKey` can add the `headers` binding.

### Mutation keys

Each mutation gets a `<operation>MutationKey` helper that returns `[{ url }]`, such as `[{ url: '/pet' }]` for `updatePetMutationKey()`. The hook passes it to `useSWRMutation`, or `null` with `shouldFetch: false`.

### Extend the default key

To add an entry such as an operation ID, set [`queryKey`](../plugins/plugin-swr.md#querykey) and spread `queryKeyTransformer`. Do not read single entries of its result, because they can change between releases.

> [!WARNING]
> Returned strings are copied into the generated code as written. Wrap a string literal in `JSON.stringify(...)`.

```typescript [kubb.config.ts]
pluginSwr({
  queryKey: (props) => [JSON.stringify(props.node.operationId), ...queryKeyTransformer(props)],
})
```

```typescript [Result]
findPetsByTagsQueryKey({ query: { tags: ['dog'] } }) // ["findPetsByTags", { url: '/pet/findByTags' }, { tags: ['dog'] }]
```

[`mutationKey`](../plugins/plugin-swr.md#mutationkey) works the same way with `mutationKeyTransformer`.

### Revalidate every call of an operation

SWR's `mutate` matches the whole key, not a prefix. To revalidate every cached call of an operation, give the keys your own first entry, as above, and pass a filter function:

```typescript
await mutate((key) => Array.isArray(key) && key[0] === 'findPetsByTags')
```

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/query-keys (`packages/plugin-swr/docs/guides/query-keys.md` of `@kubb/plugin-swr@5.12.14`, retrieved 2026-12-26)

## Related

- [swr-calling-operations](./swr-calling-operations.md)
- [plugin-swr](../plugins/plugin-swr.md)
