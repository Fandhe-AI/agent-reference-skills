# @kubb/plugin-react-query

A plugin that generates React Query (TanStack Query) helpers from an OpenAPI specification. By default it generates only `queryOptions` / `mutationOptions` factories and keys, and `hooks: true` also generates `useQuery` / `useMutation` (based on the plugin-react-query 5.14.10 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-react-query
npm install @tanstack/react-query
```

No HTTP client is bundled. You need `@kubb/plugin-ts` (or `pluginZod({ inferred: 'codec' })` when using codec types) and a client plugin (`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`), and you leave `sdk` unset on the client. Install `@tanstack/react-query` v5 (5.82 or later) in the consuming app. Configure validation on the client plugin.

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginFetch(),
    pluginReactQuery({ hooks: true }),
  ],
})
```

## Options / Props

The structure changed substantially in v5. `parser` / `paramsType` / `pathParamsType` / `paramsCasing` / `contentType` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'hooks', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path |
| `client` | `'fetch' \| 'axios' \| 'ky' \| 'client'` | Auto-detected | The registered client plugin the hooks call. A single one is auto-detected, and you specify it when several are registered. `'ky'` is `@kubb/plugin-ky`. Generation fails when there is no client plugin. `'client'` is `@kubb/plugin-client` (the client module must also export the `RequestConfig` / `ResponseErrorConfig` types) |
| `returnType` | `'full' \| 'data'` | `'data'` | Shape of the value the hooks resolve. `'full'` returns the client's whole `RequestResult` (`{ status, data, error, contentType, headers, request, response }`), so you can read the status and response headers. Infinite queries read the cursor from `lastPage.data`. The client plugin's `returnType` must be `'full'` or `'plain'`, and generation stops with an error if the client uses `'data'` |
| `infinite` | `Partial<Infinite> \| false` | `false` | Generate `infiniteQueryOptions` / `useInfiniteQuery`. Requires `hooks: true` |
| `suspense` | `Partial<object> \| false` | `false` | Generate `useSuspenseQuery` (enable with `{}`). Requires TanStack Query v5 or later and `hooks: true` |
| `query` | `Partial<Query> \| false` | `{ methods: ['GET', 'QUERY'], importPath: '@tanstack/react-query' }` | Configure or disable queries. If you override `methods`, keep `'QUERY'`, or QUERY operations are skipped |
| `queryKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `queryKeyTransformer` | Build the `queryKey` of each query. Strings are embedded in the code as is, so wrap string literals in `JSON.stringify(...)`. `variant` is `'query'` / `'suspenseQuery'` / `'infiniteQuery'` / `'suspenseInfiniteQuery'`. The key helper of an operation with header parameters takes an optional `headers` (not included in the default key). To add it to the key, include the string `'...(headers ? [headers] : [])'` in the returned array (only headers that change the response and are safe to keep in the cache and devtools) |
| `mutation` | `Partial<Mutation> \| false` | `{ methods: ['POST', 'PUT', 'PATCH', 'DELETE'], importPath: '@tanstack/react-query' }` | Configure or disable mutations |
| `mutationKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `mutationKeyTransformer` | Build the `mutationKey` of each mutation (`variant` is `'mutation'`) |
| `customOptions` | `{ importPath: string, name?: string }` | None | Route every hook through your own options function. `name` defaults to `'useCustomHookOptions'`. Requires `hooks: true`. If `importPath` does not exist yet inside the output folder, Kubb generates a scaffold |
| `hooks` | `boolean` | `false` | Generate `use*` hooks (`useQuery` / `useSuspenseQuery` / `useInfiniteQuery` / `useSuspenseInfiniteQuery` / `useMutation`) on top of the factories |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverReactQuery>` | `resolverReactQuery` | Customize generated names and file paths (formerly `transformers.name`) |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |

### Sub-options of infinite

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `infinite.queryParam` | `string` | `'id'` | Query parameter that carries the page cursor |
| `infinite.initialPageParam` | `unknown` | `0` | Initial `pageParam` of the first fetch |
| `infinite.nextParam` | `string \| Array<string> \| null` | `null` | Path of the next-page cursor in the response (`'pagination.next.id'` or an array) |
| `infinite.previousParam` | `string \| Array<string> \| null` | `null` | Path of the previous-page cursor |
| `infinite.cursorParam` | `string \| null` | `null` | Deprecated. Name of the top-level response field that holds the cursor (no dot paths). Use `nextParam` / `previousParam` |
| `infinite.getNextPageParam` | `string \| PageParamFn \| null` | `null` | Embeds the source of `getNextPageParam` as is (a string or a function). Takes precedence over `nextParam` / `cursorParam` |
| `infinite.getPreviousPageParam` | `string \| PageParamFn \| null` | `null` | Source of `getPreviousPageParam` (a string or a function). Takes precedence over `previousParam` / `cursorParam` |

When none of `getNextPageParam` / `nextParam` / `cursorParam` is set, the hook counts up from `initialPageParam` until an empty page arrives (array responses only; for other responses, generation warns).

`definePageParam` types the page and the page parameter and returns the function's source. A regular function also works. Only the source is copied, so the function cannot reference variables from the config file:

```typescript
import { definePageParam, pluginReactQuery } from '@kubb/plugin-react-query'

type PetsPage = { hasNext: boolean; number: number }

pluginReactQuery({
  hooks: true,
  infinite: {
    queryParam: 'page',
    getNextPageParam: definePageParam<PetsPage, number>((lastPage) => (lastPage.hasNext ? lastPage.number + 1 : undefined)),
  },
})
```

`queryKey` / `mutationKey` can extend the default key instead of replacing it. Import `queryKeyTransformer` / `mutationKeyTransformer` and spread the result (do not read individual elements, because the default segments can change between releases):

```typescript
import { queryKeyTransformer } from '@kubb/plugin-react-query'

queryKey: (props) => [JSON.stringify(props.node.operationId), ...queryKeyTransformer(props)]
```

```typescript
import { mutationKeyTransformer } from '@kubb/plugin-react-query'

mutationKey: (props) => [JSON.stringify(props.node.operationId), ...mutationKeyTransformer(props)]
```

## Notes

- Migration (v4 → v5): the default of `hooks` changed from `true` to `false`. Set `hooks: true` to keep `use*` (with `false`, the keys and option factories are still output)
- Migration (v4 → v5): queries and mutations take the grouped `*Options` (`body` / `path` / `query` / `headers`), and the trailing client config excludes `path` / `query` / `body` / `headers` / `url`. `TData` covers 2xx responses only, and errors are `TError`. The import of the `*MutationKey` type alias was removed, so use the runtime key helper
- The automatic `enabled` guard was removed. To defer a request, use TanStack Query's `enabled` or `skipToken`. Suspense hooks always run
- `baseURL` and validation moved to the client plugin, and this plugin's `parser` was removed
- Migration (5.5 → 5.10): `returnType` was added in 5.9.0 (default `'data'` keeps the previous output); `resolver.query.clientName` and `resolver.mutation.typeName` were removed in 5.8.0 (they were never called, so delete them from a custom `resolver`); the default `queryKeyTransformer` / `mutationKeyTransformer` are exported since 5.5.4; `inferred: 'direction'` was renamed `inferred: 'codec'` in 5.6.1 (`'direction'` is a deprecated alias)
- Migration (5.5 → 5.10): 5.10.0 removes `throwOnError` from the hooks' `client` option (always `true`; pass `contentType` for a multi-media-type mutation on the mutation variables instead), nests a tag group in the folders of its OpenAPI 3.2 `parent` tags (`group: { type: 'tag', name: ({ group }) => group }` keeps one folder per tag), and writes a status range in lower case (`ListPetsStatus2XX` becomes `ListPetsStatus2xx`, `'2XX'` becomes `'2xx'`). Hooks are skipped for `text/event-stream` (5.7.0) and JSON Lines (5.10.0) operations. Node.js 22.22 or newer is required since 5.6.0
- Migration (5.10.1 → 5.14.10): 5.11.0 added `@kubb/plugin-ky`, so `client` can be `'ky'`. In 5.13.0, a custom `queryKey` can include header parameters in the key (the key helper takes an optional `headers`). With `returnType: 'full'`, the unused success status types are no longer imported (this broke under `noUnusedLocals`). The resolver accepts an array of patches (merged from left to right). A query hook that uses the generated client's `importPath` also imports the client from that module. In 5.13.4, generated query hooks no longer write `queryKey` into the TanStack Query result (this could cause `Maximum update depth exceeded` with `@tanstack/react-query` 5.107 or later). In 5.13.3, operations excluded by the client plugin are removed from the `HookOptions` type. `kubb add` / `kubb init` / `kubb update` add the libraries the generated code imports (such as `zod`) to `package.json` if missing (only when `kubb` is updated). Kubb `^5.27.1` is required (`@kubb/plugin-react-query` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/options and https://kubb.dev/extensions/kubb-labs/plugin-react-query/overview (`@kubb/plugin-react-query@5.14.10`, `packages/plugin-react-query/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-react-query@5.14.10` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- Source inconsistency: the 5.14 / 5.12 docs describe the `queryKey` / `mutationKey` props as the operation `node` and the `variant`; the published `.d.ts` also passes `casing` (kept in the type column above)
- For how to call operations, see [react-query-calling-operations](../plugin-guides/react-query-calling-operations.md)

## Related

- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-vue-query](./plugin-vue-query.md)
- [@kubb/plugin-swr](./plugin-swr.md)
