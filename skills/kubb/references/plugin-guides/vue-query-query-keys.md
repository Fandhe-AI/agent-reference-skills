# plugin-vue-query: Query keys

Shows the query keys used by the generated Vue Query composables, how to invalidate and read the cache with them, and how to add your own prefix to the default key. Refs / getters are kept as-is inside the key.

## Signature / Usage

### The default query key

For `invalidateQueries`, `getQueryData`, or `setQueryData`, take the key from the `<operation>QueryKey` helper in each composable file. It builds `[{ url, params }, query, body]`:

`Generated`:

```typescript
// src/gen/hooks/useGetPetById.ts
export const getPetByIdQueryKey = ({ path }: { path: MaybeRefOrGetter<Omit<GetPetByIdOptions, 'headers'>['path']> }) =>
  [{ url: '/pet/:petId', params: path }] as const

// src/gen/hooks/useFindPetsByTags.ts
export const findPetsByTagsQueryKey = ({ query }: { query?: MaybeRefOrGetter<Omit<FindPetsByTagsOptions, 'headers'>['query']> } = {}) =>
  [{ url: '/pet/findByTags' }, ...(query ? [query] : [])] as const
```

`Usage`:

```typescript
import { getPetByIdQueryKey } from './gen/hooks/useGetPetById'
import { findPetsByTagsQueryKey } from './gen/hooks/useFindPetsByTags'
import { queryClient } from './queryClient'

getPetByIdQueryKey({ path: { petId: 1 } }) // [{ url: '/pet/:petId', params: { petId: 1 } }]
findPetsByTagsQueryKey({ query: { tags: ['dog'] } }) // [{ url: '/pet/findByTags' }, { tags: ['dog'] }]

const pet = queryClient.getQueryData(getPetByIdQueryKey({ path: { petId: 1 } }))
```

- `url` is the spec path with `:name` placeholders, such as `'/pet/:petId'`.
- `params` holds the path parameters, when the path has any.
- `query` and `body` follow when the operation has them and the call passes them.
- Headers and cookies stay out of the default key. A custom `queryKey` can add the `headers` binding.
- Infinite variants add `infinite: true` to the first entry, so they never share a cache entry with the plain query.
- Each composable returns the key it used as `queryKey` on its result.

### Keys with refs and getters

The key holds a ref or getter as passed. Vue Query unwraps refs and getters inside `queryKey`, so a change updates the key and fetches again.

### Invalidate every call of an operation

TanStack Query matches a key by prefix, and an object entry by the fields you pass. A key without `query` matches every cached call of that operation with the same path parameters, infinite ones included:

```typescript
queryClient.invalidateQueries({ queryKey: findPetsByTagsQueryKey() })
```

### Mutation keys

Each mutation gets a `<operation>MutationKey` helper that returns `[{ url }]`, for filters such as `useIsMutating` or `useMutationState`:

`Generated`:

```typescript
// src/gen/hooks/useUpdatePet.ts
export const updatePetMutationKey = () => [{ url: '/pet' }] as const
```

`Usage`:

```typescript
import { useIsMutating } from '@tanstack/vue-query'
import { updatePetMutationKey } from './gen/hooks/useUpdatePet'

const saving = useIsMutating({ mutationKey: updatePetMutationKey() })
```

### Extend the default key

To add your own entry, such as an API version, set [`queryKey`](https://kubb.dev/extensions/kubb-labs/plugin-vue-query/options#querykey) and spread `queryKeyTransformer`. Do not read single entries of its result, because they can change between releases.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginVueQuery, queryKeyTransformer } from '@kubb/plugin-vue-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginFetch(),
    pluginVueQuery({
      queryKey: (props) => [JSON.stringify('v2'), ...queryKeyTransformer(props)],
    }),
  ],
})
```

`Generated`:

```typescript
export const getPetByIdQueryKey = ({ path }: { path: MaybeRefOrGetter<Omit<GetPetByIdOptions, 'headers'>['path']> }) =>
  ["v2", { url: '/pet/:petId', params: path }] as const
```

The builder also gets the `variant`, so it can return a different key for infinite composables. [`mutationKey`](https://kubb.dev/extensions/kubb-labs/plugin-vue-query/options#mutationkey) works the same way with `mutationKeyTransformer`.

Next, [generate infinite queries](https://kubb.dev/extensions/kubb-labs/plugin-vue-query/guides/infinite-queries) for paginated endpoints.

## Notes

- Original NOTE: `getQueryData` and `setQueryData` take the key array itself and do not unwrap getters. Pass plain values or refs to the key helper there.
- Original WARNING: Returned strings are copied into the generated code as written. Wrap a string literal in `JSON.stringify(...)`.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-vue-query/guides/query-keys (`@kubb/plugin-vue-query@5.14.10`, kubb-labs/plugins tag `@kubb/plugin-vue-query@5.14.10`, retrieved 2026-12-10)

## Related

- [vue-query-calling-operations](./vue-query-calling-operations.md)
- [vue-query-infinite-queries](./vue-query-infinite-queries.md)
- [plugin-vue-query](../plugins/plugin-vue-query.md)
