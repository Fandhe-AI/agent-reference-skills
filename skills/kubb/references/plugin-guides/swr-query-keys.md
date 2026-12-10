# plugin-swr: Keys

Shows the keys passed by the generated `useSWR` / `useSWRMutation` hooks, how to revalidate with SWR's `mutate`, and how to add your own prefix to the default key.

## Signature / Usage

### The default key

For SWR's `mutate`, take the key from the `<operation>QueryKey` helper in each hook file. It builds `[{ url, params }, query, body]`, and the hook passes it to `useSWR`:

`Generated`:

```typescript
// src/gen/hooks/useGetPetById.ts
export const getPetByIdQueryKey = ({ path }: Omit<GetPetByIdOptions, 'headers'>) => [{ url: '/pet/:petId', params: path }] as const

// inside useGetPetById(), shortened
const queryKey = getPetByIdQueryKey({ path })
return useSWR(shouldFetch ? queryKey : null, { ...getPetByIdQueryOptions({ path }, config), ...queryOptions })
```

`Usage`:

```typescript
import { mutate } from 'swr'
import { getPetByIdQueryKey } from './gen/hooks/useGetPetById'

getPetByIdQueryKey({ path: { petId: 1 } }) // [{ url: '/pet/:petId', params: { petId: 1 } }]

await mutate(getPetByIdQueryKey({ path: { petId: 1 } }))
```

- `url` is the spec path with `:name` placeholders, such as `'/pet/:petId'`.
- `params` holds the path parameters, when the path has any.
- `query` and `body` follow when the operation has them and the call passes them.
- Headers and cookies stay out of the default key. A custom `queryKey` can add the `headers` binding.
- `shouldFetch: false` passes `null` instead of the key, so SWR skips the request.

### Mutation keys

Each mutation gets a `<operation>MutationKey` helper that returns `[{ url }]`. The hook passes it to `useSWRMutation`, or `null` with `shouldFetch: false`:

`src/gen/hooks/useUpdatePet.ts`:

```typescript
export const updatePetMutationKey = () => [{ url: '/pet' }] as const
```

### Extend the default key

To add your own entry, such as an API version, set [`queryKey`](https://kubb.dev/extensions/kubb-labs/plugin-swr/options#querykey) and spread `queryKeyTransformer`. Do not read single entries of its result, because they can change between releases.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginSwr, queryKeyTransformer } from '@kubb/plugin-swr'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginFetch(),
    pluginSwr({
      queryKey: (props) => [JSON.stringify(props.node.operationId), ...queryKeyTransformer(props)],
    }),
  ],
})
```

`Generated`:

```typescript
export const findPetsByTagsQueryKey = ({ query }: Omit<FindPetsByTagsOptions, 'headers'> = {}) =>
  ["findPetsByTags", { url: '/pet/findByTags' }, ...(query ? [query] : [])] as const
```

[`mutationKey`](https://kubb.dev/extensions/kubb-labs/plugin-swr/options#mutationkey) works the same way with `mutationKeyTransformer`.

### Revalidate every call of an operation

SWR's `mutate` matches the whole key, not a prefix. To revalidate every cached call of an operation, give the keys your own first entry, as above, and pass a filter function:

```typescript
import { mutate } from 'swr'

await mutate((key) => Array.isArray(key) && key[0] === 'findPetsByTags')
```

Next, [skip requests until ready](https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/calling-operations#skip-requests-until-ready) with `shouldFetch`.

## Notes

- Original WARNING: Returned strings are copied into the generated code as written. Wrap a string literal in `JSON.stringify(...)`.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/query-keys (`@kubb/plugin-swr@5.12.10`, kubb-labs/plugins tag `@kubb/plugin-swr@5.12.10`, retrieved 2026-12-10)

## Related

- [swr-calling-operations](./swr-calling-operations.md)
- [plugin-swr](../plugins/plugin-swr.md)
