# @kubb/plugin-react-query

## Signature / Usage

The React Query plugin generates TanStack Query `queryOptions` and `mutationOptions` factories and cache keys from your OpenAPI spec, plus optional `useQuery` and `useMutation` hooks with suspense and infinite variants.

### Setup

- Add `@kubb/plugin-ts`, or `pluginZod({ inferred: 'codec' })` with `zod` v4.
- Add one client plugin: `@kubb/plugin-fetch`, `@kubb/plugin-axios`, `@kubb/plugin-ky`, or `@kubb/plugin-client`. Leave `sdk` unset on it so the hooks can call its standalone functions.
- Install `@tanstack/react-query` 5.82 or a later v5 release in the app.
- Set the base URL, auth, and `validator` on the client plugin.

### Options worth knowing

| Option          | What it does                                                               |
| --------------- | -------------------------------------------------------------------------- |
| `client`        | Picks the client plugin when several are registered.                       |
| `hooks`         | Adds `use*` hooks, which `infinite`, `suspense`, and `customOptions` need. |
| `infinite`      | Infinite queries for operations with the `infinite.queryParam` parameter.  |
| `suspense`      | `{}` adds `useSuspenseQuery` hooks.                                        |
| `customOptions` | Shares options across hooks through your function.                         |

### Example

This config generates hooks that call the Fetch client:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginFetch(), pluginReactQuery({ hooks: true })],
})
```

Next, [call operations](../plugin-guides/react-query-calling-operations.md).

## Options / Props

Pass these options to `pluginReactQuery()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                | Purpose                                    | Default                                        |
| --------------------------------------------------------------------- | ------------------------------------------ | ---------------------------------------------- |
| [`client`](#client)                                                   | Client plugin the hooks call.              | Auto-detected                                  |
| [`returnType`](#returntype)                                           | What the hooks resolve to.                 | `'data'`                                       |
| [`hooks`](#hooks)                                                     | Emit `use*` hooks on top of the factories. | `false`                                        |
| [`query`](#query)                                                     | Query settings.                            | `{ methods, importPath }`                      |
| [`query.methods`](#querymethods)                                      | Methods that become queries.               | `['GET', 'QUERY']`                             |
| [`query.importPath`](#queryimportpath)                                | Import path of the query helpers.          | `'@tanstack/react-query'`                      |
| [`queryKey`](#querykey)                                               | Build the `queryKey` of each query.        | `queryKeyTransformer`                          |
| [`mutation`](#mutation)                                               | Mutation settings.                         | `{ methods, importPath }`                      |
| [`mutation.methods`](#mutationmethods)                                | Methods that become mutations.             | `['POST', 'PUT', 'PATCH', 'DELETE']`           |
| [`mutation.importPath`](#mutationimportpath)                          | Import path of the mutation helpers.       | `'@tanstack/react-query'`                      |
| [`mutationKey`](#mutationkey)                                         | Build the `mutationKey` of each mutation.  | `mutationKeyTransformer`                       |
| [`infinite`](#infinite)                                               | Generate infinite queries for pagination.  | `false`                                        |
| [`infinite.queryParam`](#infinitequeryparam)                          | Query parameter for the page cursor.       | `'id'`                                         |
| [`infinite.initialPageParam`](#infiniteinitialpageparam)              | First `pageParam`.                         | `0`                                            |
| [`infinite.nextParam`](#infinitenextparam)                            | Path to the next cursor.                   | `null`                                         |
| [`infinite.previousParam`](#infinitepreviousparam)                    | Path to the previous cursor.               | `null`                                         |
| [`infinite.getNextPageParam`](#infinitegetnextpageparam)              | Compute the next page param.               | `null`                                         |
| [`infinite.getPreviousPageParam`](#infinitegetpreviouspageparam)      | Compute the previous page param.           | `null`                                         |
| [`infinite.cursorParam`](#infinitecursorparam)                        | Deprecated cursor field.                   | `null`                                         |
| [`suspense`](#suspense)                                               | Generate `useSuspenseQuery` hooks.         | `false`                                        |
| [`customOptions`](#customoptions)                                     | Your options function for every hook.      | None                                           |
| [`customOptions.importPath`](#customoptionsimportpath)                | Module of your function.                   | None, required                                 |
| [`customOptions.name`](#customoptionsname)                            | Name of your function.                     | `'useCustomHookOptions'`                       |
| [`output`](../reference/plugin-options.md#output) | Where files are written.                   | `{ path: 'hooks', barrel: { type: 'named' } }` |
| [`resolver`](#resolver)                                               | Customize generated names and file paths.  | `resolverReactQuery`                           |

### Option details

#### client

The client plugin the hooks call. Set it only with several client plugins. Kubb detects a lone one and fails with none.

|          |                                          |
| -------- | ---------------------------------------- |
| Type     | `'fetch' \| 'axios' \| 'ky' \| 'client'` |
| Required | `false`                                  |

Value `'fetch'`:

Calls [`@kubb/plugin-fetch`](./plugin-fetch.md).

Value `'axios'`:

Calls [`@kubb/plugin-axios`](./plugin-axios.md).

Value `'ky'`:

Calls [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky).

Value `'client'`:

Calls [`@kubb/plugin-client`](./plugin-client.md). Your client module must also export `RequestConfig` and `ResponseErrorConfig`.

#### returnType

What the hooks resolve to.

|          |                    |
| -------- | ------------------ |
| Type     | `'data' \| 'full'` |
| Required | `false`            |
| Default  | `'data'`           |

Value `'data'`:

Resolves to the success body.

Value `'full'`:

Resolves to the client's whole `RequestResult`, so a hook can read the status and headers. Needs a client plugin with `returnType` `'full'` or `'plain'`, or generation fails.

```typescript
// with integerType: 'number' on the adapter
const { data: result } = useGetPetById({ path: { petId: 1 } })
const etag = result?.response.headers.get('ETag')
```

#### hooks

Adds `useQuery` and `useMutation` hooks on top of the `queryOptions`, `mutationOptions`, and key helpers. [Call operations](../plugin-guides/react-query-calling-operations.md#what-each-plugin-generates) lists every export.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

#### query

`false` skips query output.

|          |                                                                      |
| -------- | -------------------------------------------------------------------- |
| Type     | `Partial<QueryConfig> \| false`                                      |
| Required | `false`                                                              |
| Default  | `{ methods: ['GET', 'QUERY'], importPath: '@tanstack/react-query' }` |

##### query.methods

A method in neither this list nor `mutation.methods` gets no helper, so keep `'QUERY'` in a custom list.

|          |                    |
| -------- | ------------------ |
| Type     | `Array<string>`    |
| Required | `false`            |
| Default  | `['GET', 'QUERY']` |

##### query.importPath

Module for `queryOptions`, `useQuery`, and their variants, such as a wrapper that sets a default `QueryClient`.

|          |                           |
| -------- | ------------------------- |
| Type     | `string`                  |
| Required | `false`                   |
| Default  | `'@tanstack/react-query'` |

#### queryKey

Builds each query's `queryKey` from the operation `node` and the `variant`: `'query'`, `'suspenseQuery'`, `'infiniteQuery'`, or `'suspenseInfiniteQuery'`. The default key is `[{ url, params }, query, body]`.

|          |                                                        |
| -------- | ------------------------------------------------------ |
| Type     | `(props: { node, casing, variant }) => Array<unknown>` |
| Required | `false`                                                |
| Default  | `queryKeyTransformer`                                  |

> [!WARNING]
> Returned strings are copied into the generated code as written, so wrap a string literal in `JSON.stringify(...)`.

[TanStack Query keys](../plugin-guides/react-query-query-keys.md) shows how to extend the default.

To key on an operation's optional `headers`, reference the `headers` binding:

```typescript
queryKey: (props) => [
  ...queryKeyTransformer(props),
  ...(props.node.parameters?.some((param) => param.in === 'header') ? ['...(headers ? [headers] : [])'] : []),
]
```

Include only headers that change the response and are safe to keep in caches and devtools.

#### mutation

`false` skips mutation output.

|          |                                                                                        |
| -------- | -------------------------------------------------------------------------------------- |
| Type     | `Partial<MutationConfig> \| false`                                                     |
| Required | `false`                                                                                |
| Default  | `{ methods: ['POST', 'PUT', 'PATCH', 'DELETE'], importPath: '@tanstack/react-query' }` |

##### mutation.methods

A method also in `query.methods` stays a query.

|          |                                      |
| -------- | ------------------------------------ |
| Type     | `Array<string>`                      |
| Required | `false`                              |
| Default  | `['POST', 'PUT', 'PATCH', 'DELETE']` |

##### mutation.importPath

Module for `mutationOptions` and `useMutation`.

|          |                           |
| -------- | ------------------------- |
| Type     | `string`                  |
| Required | `false`                   |
| Default  | `'@tanstack/react-query'` |

#### mutationKey

Builds each mutation's `mutationKey`, for batched invalidations or `useMutationState`. The builder works like [`queryKey`](#querykey), with `mutationKeyTransformer` and `variant: 'mutation'`. The default key is `[{ url }]`.

|          |                                                        |
| -------- | ------------------------------------------------------ |
| Type     | `(props: { node, casing, variant }) => Array<unknown>` |
| Required | `false`                                                |
| Default  | `mutationKeyTransformer`                               |

#### infinite

Adds `infiniteQueryOptions` and `useInfiniteQuery` to each query operation that takes the [`infinite.queryParam`](#infinitequeryparam) parameter. Needs [`hooks: true`](#hooks).

|          |                                    |
| -------- | ---------------------------------- |
| Type     | `Partial<InfiniteConfig> \| false` |
| Required | `false`                            |
| Default  | `false`                            |

> [!WARNING]
> Set `nextParam` or `getNextPageParam`. Otherwise `hasNextPage` never turns false for a non-array response. See [Infinite queries](../plugin-guides/react-query-infinite-queries.md#hasnextpage-never-turns-false).

##### infinite.queryParam

Query parameter that carries the page cursor.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |
| Default  | `'id'`   |

##### infinite.initialPageParam

`pageParam` of the first fetch, of the query parameter's type.

|          |           |
| -------- | --------- |
| Type     | `unknown` |
| Required | `false`   |
| Default  | `0`       |

##### infinite.nextParam

Path to the next cursor on the response, such as `'pagination.next.id'` or `['pagination', 'next', 'id']`.

|          |                                   |
| -------- | --------------------------------- |
| Type     | `string \| Array<string> \| null` |
| Required | `false`                           |
| Default  | `null`                            |

##### infinite.previousParam

Path to the previous cursor, in the same forms as `nextParam`.

|          |                                   |
| -------- | --------------------------------- |
| Type     | `string \| Array<string> \| null` |
| Required | `false`                           |
| Default  | `null`                            |

##### infinite.getNextPageParam

Source of TanStack Query's `getNextPageParam`. Pass a string, a function, or `definePageParam`, which types the page and the page parameter.

|          |                                 |
| -------- | ------------------------------- |
| Type     | `string \| PageParamFn \| null` |
| Required | `false`                         |
| Default  | `null`                          |

> [!NOTE]
> Only the function's source is copied, so it cannot use variables from the config file.

```typescript [kubb.config.ts]
import { definePageParam } from '@kubb/plugin-react-query'

getNextPageParam: definePageParam<{ next?: number }, number>((lastPage) => lastPage.next)
```

##### infinite.getPreviousPageParam

Same as `getNextPageParam`, for TanStack Query's `getPreviousPageParam`.

|          |                                 |
| -------- | ------------------------------- |
| Type     | `string \| PageParamFn \| null` |
| Required | `false`                         |
| Default  | `null`                          |

##### infinite.cursorParam

Deprecated: use `nextParam` and `previousParam`. A top-level response field (not a dot path) with both cursors.

|          |                  |
| -------- | ---------------- |
| Type     | `string \| null` |
| Required | `false`          |
| Default  | `null`           |

#### suspense

Pass `{}` to add `useSuspenseQuery` hooks, plus `useSuspenseInfiniteQuery` when [`infinite`](#infinite) is set. Needs [`hooks: true`](#hooks).

|          |                   |
| -------- | ----------------- |
| Type     | `object \| false` |
| Required | `false`           |
| Default  | `false`           |

#### customOptions

Every hook calls your function with `{ hookName, operationId }` to share options such as `staleTime`. Per-call options win over its result. Kubb also writes a `HookOptions` type keyed by hook name. Needs [`hooks: true`](#hooks).

|          |                                         |
| -------- | --------------------------------------- |
| Type     | `{ importPath: string; name?: string }` |
| Required | `false`                                 |

```typescript [src/gen/hooks/useCustomHookOptions.ts]
import type { HookOptions } from './HookOptions'

export function useCustomHookOptions({ hookName }: { hookName: keyof HookOptions }) {
  return hookName === 'useGetPetById' ? { staleTime: 60_000 } : {}
}
```

##### customOptions.importPath

Module of the function, resolved from the generated hooks folder. If it is inside the output folder and missing, Kubb writes a starter file.

|          |                                    |
| -------- | ---------------------------------- |
| Type     | `string`                           |
| Required | `true` when `customOptions` is set |

##### customOptions.name

Exported name of your function.

|          |                          |
| -------- | ------------------------ |
| Type     | `string`                 |
| Required | `false`                  |
| Default  | `'useCustomHookOptions'` |

#### resolver

Members you leave out keep `resolverReactQuery`. An array merges its patches over it from left to right. [`resolver`](../reference/plugin-options.md#resolver) lists the shared members.

|          |                                     |
| -------- | ----------------------------------- |
| Type     | `ResolverInput<ResolverReactQuery>` |
| Required | `false`                             |

```typescript
type ResolverReactQueryPatch = {
  query?: {
    name?(node: OperationNode): string // 'useGetPetById'
    optionsName?(node: OperationNode): string // 'getPetByIdQueryOptions'
    keyName?(node: OperationNode): string // 'getPetByIdQueryKey'
    keyTypeName?(node: OperationNode): string // 'GetPetByIdQueryKey'
  }
  // same members, with a Suspense, Infinite, or SuspenseInfinite suffix
  suspenseQuery?: ResolverReactQueryPatch['query']
  infiniteQuery?: ResolverReactQueryPatch['query']
  suspenseInfiniteQuery?: ResolverReactQueryPatch['query']
  mutation?: {
    name?(node: OperationNode): string // 'useUpdatePet'
    optionsName?(node: OperationNode): string // 'updatePetMutationOptions'
    keyName?(node: OperationNode): string // 'updatePetMutationKey'
  }
  hook?: {
    optionsName?(): string // 'HookOptions'
    customOptionsName?(): string // 'getCustomHookOptions'
  }
}
```

## Notes

- Source inconsistency: the docs describe the `queryKey` / `mutationKey` builder input as the operation `node` and the `variant`; the source also passes `casing` (`internals/tanstack-query/src/components/QueryKey.tsx`).
- Migration (v4 → v5): the default of `hooks` changed from `true` to `false`. Set `hooks: true` to keep `use*` (with `false`, the keys and option factories are still output)
- Migration (v4 → v5): queries and mutations take the grouped `*Options` (`body` / `path` / `query` / `headers`), and the trailing client config excludes `path` / `query` / `body` / `headers` / `url`. `TData` covers 2xx responses only, and errors are `TError`. The import of the `*MutationKey` type alias was removed, so use the runtime key helper
- Migration (5.5 → 5.10): `returnType` was added in 5.9.0 (default `'data'` keeps the previous output); `resolver.query.clientName` and `resolver.mutation.typeName` were removed in 5.8.0 (they were never called, so delete them from a custom `resolver`); the default `queryKeyTransformer` / `mutationKeyTransformer` are exported since 5.5.4; `inferred: 'direction'` was renamed `inferred: 'codec'` in 5.6.1 (`'direction'` is a deprecated alias)
- Migration (5.5 → 5.10): 5.10.0 removes `throwOnError` from the hooks' `client` option (always `true`; pass `contentType` for a multi-media-type mutation on the mutation variables instead), nests a tag group in the folders of its OpenAPI 3.2 `parent` tags (`group: { type: 'tag', name: ({ group }) => group }` keeps one folder per tag), and writes a status range in lower case (`ListPetsStatus2XX` becomes `ListPetsStatus2xx`, `'2XX'` becomes `'2xx'`). Hooks are skipped for `text/event-stream` (5.7.0) and JSON Lines (5.10.0) operations. Node.js 22.22 or newer is required since 5.6.0
- Migration (5.10.1 → 5.14.10): 5.11.0 added `@kubb/plugin-ky`, so `client` can be `'ky'`. In 5.13.0, a custom `queryKey` can include header parameters in the key (the key helper takes an optional `headers`). With `returnType: 'full'`, the unused success status types are no longer imported (this broke under `noUnusedLocals`). The resolver accepts an array of patches (merged from left to right). A query hook that uses the generated client's `importPath` also imports the client from that module. In 5.13.4, generated query hooks no longer write `queryKey` into the TanStack Query result (this could cause `Maximum update depth exceeded` with `@tanstack/react-query` 5.107 or later). In 5.13.3, operations excluded by the client plugin are removed from the `HookOptions` type. `kubb add` / `kubb init` / `kubb update` add the libraries the generated code imports (such as `zod`) to `package.json` if missing (only when `kubb` is updated). Kubb `^5.27.1` is required (`@kubb/plugin-react-query` CHANGELOG.md)
- Migration (v4 → v5): `parser` / `paramsType` / `pathParamsType` / `paramsCasing` / `contentType` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (5.14.10 → 5.14.14): the query key type, such as `GetPetByIdQueryKey`, is exported (5.14.11, #1724); the client plugins write no `.kubb/` files when `importPath` is set (5.14.11, #1726); `pluginValibot({ inferred: true })` provides operation types, so `pluginFetch`, `pluginAxios`, `pluginKy` and the query plugins work without `pluginTs()` (#1753) (5.14.14).
- Migration (v4 → v5): The automatic `enabled` guard was removed. To defer a request, use TanStack Query's `enabled` or `skipToken`. Suspense hooks always run
- Migration (v4 → v5): `baseURL` and validation moved to the client plugin, and this plugin's `parser` was removed
- Carried over from the previous revision of this page (`@kubb/plugin-react-query@5.14.10`), not re-checked against the current docs: For how to call operations, see [react-query-calling-operations](../plugin-guides/react-query-calling-operations.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/overview (`packages/plugin-react-query/docs/overview.md` of `@kubb/plugin-react-query@5.14.14`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/options (`packages/plugin-react-query/docs/options.md` of `@kubb/plugin-react-query@5.14.14`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-vue-query](./plugin-vue-query.md)
- [@kubb/plugin-swr](./plugin-swr.md)
