# plugin-swr: Calling operations

`@kubb/plugin-swr` が生成する `useSWR` / `useSWRMutation` フックを使い、Kubb のオプションでリクエストをスキップまたは固定する。各フックは `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-ky` / `@kubb/plugin-client` のクライアント関数を呼ぶ。

## Signature / Usage

### What each plugin generates

Each hook and its helpers live in a file named after the hook, such as `src/gen/hooks/useGetPetById.ts`.

| Operation                                   | Exports                                                         |
| ------------------------------------------- | --------------------------------------------------------------- |
| Query (`GET`, `QUERY`)                      | `getPetByIdQueryKey`, `getPetByIdQueryOptions`, `useGetPetById` |
| Mutation (`POST`, `PUT`, `PATCH`, `DELETE`) | `updatePetMutationKey`, `useUpdatePet`                          |
| Infinite or suspense                        | Not generated                                                   |
| Server-Sent Events or JSON Lines            | Nothing. Call the client function directly.                     |

### Call a hook

The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter so `petId` is a `number`. Path keys keep their spec names unless you set [`pathParamsCasing`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing).

**Query**

The first argument takes the request groups: `path`, `query`, `headers`. The second takes SWR options (`SWRConfiguration`) in `query`, request config such as `baseURL` in `client`, and the Kubb options `shouldFetch` and `immutable`.

```typescript
import { useGetPetById } from './gen/hooks/useGetPetById'

const { data, error, isLoading } = useGetPetById(
  { path: { petId: 1 } },
  { query: { refreshInterval: 30_000 }, client: { baseURL: 'https://api.example.com/v1' } },
)
```

**Mutation**

A mutation hook takes only the options object, with `mutation`, `client`, and `shouldFetch`. Pass the request groups to `trigger`.

```typescript
import { mutate } from 'swr'
import { useCreatePet } from './gen/hooks/useCreatePet'
import { getPetsQueryKey } from './gen/hooks/useGetPets'

const { trigger, isMutating } = useCreatePet({
  mutation: { onSuccess: () => mutate(getPetsQueryKey()) },
})

await trigger({ body: { name: 'Fluffy' } })
```

Pass a `queryKey` helper to SWR's `mutate` to update or revalidate that entry. [SWR keys](https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/query-keys) shows the default keys, which [`queryKey`](https://kubb.dev/extensions/kubb-labs/plugin-swr/options#querykey) and [`mutationKey`](https://kubb.dev/extensions/kubb-labs/plugin-swr/options#mutationkey) change.

### Skip requests until ready

`shouldFetch: false` gives SWR a `null` key, so the request waits until you pass `true`. On a mutation hook, it makes `trigger` throw a missing-key error.

```typescript
import { useGetPetById } from './gen/hooks/useGetPetById'

export function useSelectedPet(petId: number | undefined) {
  return useGetPetById({ path: { petId: petId ?? 0 } }, { shouldFetch: petId != null })
}
```

### Fetch immutable data

`immutable: true` on a query hook sets `revalidateIfStale`, `revalidateOnFocus`, and `revalidateOnReconnect` to `false`. Options in `query` still win.

```typescript
const { data } = useGetPetById({ path: { petId: 1 } }, { immutable: true })
```

### Handle errors

Each hook calls the client with `throwOnError: true`, so a failed request sets SWR's `error`, typed from the spec's error responses.

Next, set the base URL, auth, and interceptors on your client plugin: [plugin-fetch](https://kubb.dev/extensions/kubb-labs/plugin-fetch), [plugin-axios](https://kubb.dev/extensions/kubb-labs/plugin-axios), [plugin-ky](https://kubb.dev/extensions/kubb-labs/plugin-ky), or your own module with [plugin-client](https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client).

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `query` | `SWRConfiguration` | SWR オプション。`immutable` の再検証既定より優先される |
| `mutation` | — | mutation フックのオプション |
| `client` | request config | この呼び出し用のリクエスト設定（`baseURL` 等） |
| `shouldFetch` | `boolean` | `false` で `null` キーを与えてリクエストをスキップ。mutation フックでは `trigger` が missing-key エラーを投げる |
| `immutable` | `boolean` | query フックで `true` にすると `revalidateIfStale` / `revalidateOnFocus` / `revalidateOnReconnect` を `false` にする |

## Notes

- Infinite と suspense のフックは生成されない（上の exports 表のとおり）
- Migration (5.4 → 5.9): with `shouldFetch: false` (`null` key), calling a mutation's `trigger` now throws a missing-key error (the earlier docs said a `null` key only stops `trigger` from firing); the page's `petId` examples changed from `bigint` to `number` because the docs now set `integerType: 'number'`
- Migration (5.9 → 5.12): the plugin options `query` and `mutation` are typed `Partial<QueryConfig> | false` and `Partial<MutationConfig> | false` (5.12.7 CHANGELOG; `dist/index.d.ts`), which are `pluginSwr` options, not the hook arguments; the deprecated `Transformer` type is now `KeyTransformer` (5.14.0 / 5.12.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/guides/calling-operations （`@kubb/plugin-swr@5.12.10`、kubb-labs/plugins タグ `@kubb/plugin-swr@5.12.10`、取得日 2026-12-10）

## Related

- [plugin-swr](../plugins/plugin-swr.md)
- [swr-query-keys](./swr-query-keys.md)
- [react-query-calling-operations](./react-query-calling-operations.md)
- [vue-query-calling-operations](./vue-query-calling-operations.md)
