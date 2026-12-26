# @kubb/plugin-swr

## Signature / Usage

The SWR plugin generates a `useSWR` hook for each query and a `useSWRMutation` hook for each mutation in your OpenAPI spec, with their cache keys. It does not generate `useSWRInfinite` or suspense hooks.

### Setup

- Add `@kubb/plugin-ts`, or `pluginZod({ inferred: 'codec' })` with `zod` v4.
- Add one client plugin: `@kubb/plugin-fetch`, `@kubb/plugin-axios`, `@kubb/plugin-ky`, or `@kubb/plugin-client`. Leave `sdk` unset on it so the hooks can call its standalone functions.
- Install `swr` 2.2 or a later v2 release in the app.
- Set the base URL, auth, and `validator` on the client plugin.

### Options worth knowing

| Option              | What it does                                         |
| ------------------- | ---------------------------------------------------- |
| `client`            | Picks the client plugin when several are registered. |
| `query`, `mutation` | HTTP methods of each kind. `false` skips the kind.   |

### Example

This config generates hooks that call the Fetch client:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginSwr } from '@kubb/plugin-swr'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginFetch(), pluginSwr()],
})
```

Next, [call operations](../plugin-guides/swr-calling-operations.md).

## Options / Props

Pass these options to `pluginSwr()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                | Purpose                                     | Default                                        |
| --------------------------------------------------------------------- | ------------------------------------------- | ---------------------------------------------- |
| [`client`](#client)                                                   | Client plugin the hooks call.               | Auto-detected                                  |
| [`returnType`](#returntype)                                           | What the hooks resolve to.                  | `'data'`                                       |
| [`query`](#query)                                                     | Query settings.                             | `{ methods, importPath }`                      |
| [`query.methods`](#querymethods)                                      | Methods that become `useSWR` hooks.         | `['GET', 'QUERY']`                             |
| [`query.importPath`](#queryimportpath)                                | Import path of `useSWR`.                    | `'swr'`                                        |
| [`queryKey`](#querykey)                                               | Build the SWR key of each query.            | `queryKeyTransformer`                          |
| [`mutation`](#mutation)                                               | Mutation settings.                          | `{ methods, importPath }`                      |
| [`mutation.methods`](#mutationmethods)                                | Methods that become `useSWRMutation` hooks. | `['POST', 'PUT', 'PATCH', 'DELETE']`           |
| [`mutation.importPath`](#mutationimportpath)                          | Import path of `useSWRMutation`.            | `'swr/mutation'`                               |
| [`mutationKey`](#mutationkey)                                         | Build the SWR key of each mutation.         | `mutationKeyTransformer`                       |
| [`output`](../reference/plugin-options.md#output) | Where files are written.                    | `{ path: 'hooks', barrel: { type: 'named' } }` |
| [`resolver`](#resolver)                                               | Customize generated names and file paths.   | `resolverSwr`                                  |

> [!NOTE]
> The plugin always generates hooks, so it has no `hooks` option. It does not generate `useSWRInfinite` or suspense hooks.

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

#### query

`false` skips query output.

|          |                                                    |
| -------- | -------------------------------------------------- |
| Type     | `Partial<QueryConfig> \| false`                    |
| Required | `false`                                            |
| Default  | `{ methods: ['GET', 'QUERY'], importPath: 'swr' }` |

##### query.methods

A method in neither this list nor `mutation.methods` gets no hook, so keep `'QUERY'` when you replace it.

|          |                    |
| -------- | ------------------ |
| Type     | `Array<string>`    |
| Required | `false`            |
| Default  | `['GET', 'QUERY']` |

##### query.importPath

Module of the default `useSWR` import: `import useSWR from '<importPath>'`. Kubb writes the path as given, so a relative path resolves from the generated file.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |
| Default  | `'swr'`  |

#### queryKey

Builds each query's SWR key from the operation `node` and `variant: 'query'`. The default key is `[{ url, params }, query, body]`, with only the parts the operation has.

|          |                                                        |
| -------- | ------------------------------------------------------ |
| Type     | `(props: { node, casing, variant }) => Array<unknown>` |
| Required | `false`                                                |
| Default  | `queryKeyTransformer`                                  |

> [!WARNING]
> Returned strings are copied into the generated code as written, so wrap a string literal in `JSON.stringify(...)`.

[SWR keys](../plugin-guides/swr-query-keys.md) shows how to extend the default.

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

|          |                                                                               |
| -------- | ----------------------------------------------------------------------------- |
| Type     | `Partial<MutationConfig> \| false`                                            |
| Required | `false`                                                                       |
| Default  | `{ methods: ['POST', 'PUT', 'PATCH', 'DELETE'], importPath: 'swr/mutation' }` |

##### mutation.methods

A method also in `query.methods` stays a query.

|          |                                      |
| -------- | ------------------------------------ |
| Type     | `Array<string>`                      |
| Required | `false`                              |
| Default  | `['POST', 'PUT', 'PATCH', 'DELETE']` |

##### mutation.importPath

Module of the default `useSWRMutation` import: `import useSWRMutation from '<importPath>'`. Kubb writes the path as given, so a relative path resolves from the generated file.

|          |                  |
| -------- | ---------------- |
| Type     | `string`         |
| Required | `false`          |
| Default  | `'swr/mutation'` |

#### mutationKey

Builds each mutation's SWR key, for matching keys in SWR's global `mutate`. The builder works like [`queryKey`](#querykey), with `mutationKeyTransformer` and `variant: 'mutation'`. The default key is `[{ url }]`.

|          |                                                        |
| -------- | ------------------------------------------------------ |
| Type     | `(props: { node, casing, variant }) => Array<unknown>` |
| Required | `false`                                                |
| Default  | `mutationKeyTransformer`                               |

#### resolver

Members you leave out keep `resolverSwr`. An array merges its patches over it from left to right. [`resolver`](../reference/plugin-options.md#resolver) lists the shared members.

|          |                              |
| -------- | ---------------------------- |
| Type     | `ResolverInput<ResolverSwr>` |
| Required | `false`                      |

```typescript
type ResolverSwrPatch = {
  query?: {
    name?(node: OperationNode): string // 'useGetPetById'
    optionsName?(node: OperationNode): string // 'getPetByIdQueryOptions'
    keyName?(node: OperationNode): string // 'getPetByIdQueryKey'
    keyTypeName?(node: OperationNode): string // 'GetPetByIdQueryKey'
  }
  mutation?: {
    name?(node: OperationNode): string // 'useUpdatePet'
    keyName?(node: OperationNode): string // 'updatePetMutationKey'
    keyTypeName?(node: OperationNode): string // 'UpdatePetMutationKey'
    argTypeName?(node: OperationNode): string // 'UpdatePetMutationArg'
  }
}
```

## Notes

- Source inconsistency: the docs describe the `queryKey` / `mutationKey` builder input as the operation `node` and the `variant`; the source also passes `casing` (`internals/tanstack-query/src/components/QueryKey.tsx`).
- Migration (v4 → v5): the same client selector, grouped parameters and client-side validation are used. `mutation.paramsToTrigger` was removed, and mutation parameters are always passed through `trigger()` (for example `useUpdatePet().trigger({ path: { petId }, body: pet })`)
- Migration (v4 → v5): the guard on whether parameters are present was removed, and the request key is decided by `shouldFetch`. Setting it to `false` disables the request
- Migration (5.4 → 5.9): `returnType` was added in 5.8.0 (default `'data'` keeps the previous output); `resolver.query.clientName` and `resolver.mutation.typeName` were removed in 5.7.0 (delete them from a custom `resolver`); the default `queryKeyTransformer` / `mutationKeyTransformer` are exported since 5.4.4 (spread `queryKeyTransformer(props)` to extend the default key); `inferred: 'direction'` was renamed `inferred: 'codec'` in 5.5.1
- Migration (5.4 → 5.9): 5.9.0 removes `throwOnError` from the hooks' `client` option, nests a tag group in the folders of its OpenAPI 3.2 `parent` tags (`group.name` keeps one folder per tag) and writes a status range in lower case (`'2XX'` becomes `'2xx'`). Hooks are skipped for `text/event-stream` and JSON Lines operations. Node.js 22.22 or newer is required since 5.5.0
- Migration (5.9.1 → 5.12.10): 5.10.0 added `@kubb/plugin-ky`, so `client` can be `'ky'`. The resolver accepts an array of patches (merged from left to right). A query hook that uses the generated client's `importPath` also imports the client from that module. In 5.10.1, the resolved `group` option is `null` instead of `undefined` when unset (this affects only custom generators that read `ctx.options.group`). `kubb add` / `kubb init` / `kubb update` add the libraries the generated code imports (such as `zod`) to `package.json` if missing (only when `kubb` is updated). Kubb `^5.27.1` is required (`@kubb/plugin-swr` CHANGELOG.md)
- Migration (v4 → v5): `parser` / `paramsType` / `pathParamsType` / `paramsCasing` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (5.12.10 → 5.12.14): `pluginValibot({ inferred: true })` provides operation types, so `pluginFetch`, `pluginAxios`, `pluginKy` and the query plugins work without `pluginTs()` (#1753) (5.12.14).
- Carried over from the previous revision of this page (`@kubb/plugin-swr@5.12.10`), not re-checked against the current docs: For how to call operations, see [swr-calling-operations](../plugin-guides/swr-calling-operations.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/overview (`packages/plugin-swr/docs/overview.md` of `@kubb/plugin-swr@5.12.14`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/options (`packages/plugin-swr/docs/options.md` of `@kubb/plugin-swr@5.12.14`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-react-query](./plugin-react-query.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
