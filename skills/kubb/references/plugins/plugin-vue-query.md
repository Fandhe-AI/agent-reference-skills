# @kubb/plugin-vue-query

A plugin that generates Vue Query (TanStack Query) helpers from an OpenAPI specification. By default it generates only `queryOptions` factories and keys, and `hooks: true` also generates `useQuery` / `useMutation` composables with reactive parameters (based on the plugin-vue-query 5.14.10 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-vue-query
npm install @tanstack/vue-query vue
```

No HTTP client is bundled. You need `@kubb/plugin-ts` (or `pluginZod({ inferred: 'codec' })` when using codec types) and a client plugin (`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`), and you leave `sdk` unset on the client. Install `@tanstack/vue-query` v5 (5.41 or later) and `vue` v3 (3.3 or later) in the consuming app. Configure validation on the client plugin.

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginVueQuery } from '@kubb/plugin-vue-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginFetch(),
    pluginVueQuery({ hooks: true }),
  ],
})
```

## Options / Props

The v5 structure is the same as `@kubb/plugin-react-query`. `parser` / `paramsType` / `paramsCasing` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'hooks', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path |
| `client` | `'fetch' \| 'axios' \| 'ky' \| 'client'` | Auto-detected | The registered client plugin the composables call. `'ky'` is `@kubb/plugin-ky`. Generation fails when there is no client plugin. `'client'` is `@kubb/plugin-client` (the client module must also export the `RequestConfig` / `ResponseErrorConfig` types) |
| `returnType` | `'full' \| 'data'` | `'data'` | Shape of the value the composables resolve. `'full'` returns the client's whole `RequestResult` (`{ status, data, error, contentType, headers, request, response }`), so you can read the status and response headers (`result.value?.response.headers.get('ETag')`). Infinite queries read the cursor from `lastPage.data`. The client plugin's `returnType` must be `'full'` or `'plain'`, and generation stops with an error if the client uses `'data'` |
| `infinite` | `Partial<Infinite> \| false` | `false` | Generate `infiniteQueryOptions` / `useInfiniteQuery`. Requires `hooks: true`. The sub-options (`queryParam` default `'id'`, `initialPageParam` default `0`, `nextParam` / `previousParam` / `cursorParam` (deprecated) / `getNextPageParam` / `getPreviousPageParam` default `null`) are the same as in plugin-react-query. `getNextPageParam` / `getPreviousPageParam` are a string or a function (import `definePageParam` from `@kubb/plugin-vue-query`) |
| `query` | `Partial<Query> \| false` | `{ methods: ['GET', 'QUERY'], importPath: '@tanstack/vue-query' }` | Configure or disable queries. If you override `methods`, keep `'QUERY'`, or QUERY operations are skipped |
| `queryKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `queryKeyTransformer` | Build the `queryKey` of each query (`variant` is `'query'` / `'infiniteQuery'`). Wrap strings in `JSON.stringify(...)`. The default key adds `infinite: true` for infinite queries. The key helper of an operation with header parameters takes an optional `headers` (not included in the default key). To add it to the key, include the string `'...(headers ? [headers] : [])'` in the returned array (only headers that change the response and are safe to keep in the cache and devtools) |
| `mutation` | `Partial<Mutation> \| false` | `{ methods: ['POST', 'PUT', 'PATCH', 'DELETE'], importPath: '@tanstack/vue-query' }` | Configure or disable mutations. It is the import source of `useMutation` when `hooks` is set |
| `mutationKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `mutationKeyTransformer` | Build the `mutationKey` of each mutation (`variant: 'mutation'`) |
| `hooks` | `boolean` | `false` | Generate `use*` composables (`useQuery` / `useInfiniteQuery` / `useMutation`) on top of the factories |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverVueQuery>` | `resolverVueQuery` | Customize generated names and file paths (formerly `transformers.name`) |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |

## Notes

- Migration (v4 → v5): in addition to the React Query changes (`hooks` defaults to `false`, grouped `*Options`, the automatic `enabled` guard removed, and `client` auto-detected from `'axios' | 'fetch'`), each parameter group accepts `MaybeRefOrGetter` and is unwrapped with `toValue()` in the generated client call. Set `hooks: true` to keep the composables
- Migration (5.5 → 5.10): `returnType` was added in 5.9.0 (default `'data'` keeps the previous output); `resolver.query.clientName` and `resolver.mutation.typeName` were removed in 5.8.0 (delete them from a custom `resolver`); the default `queryKeyTransformer` / `mutationKeyTransformer` are exported since 5.5.4 (`import { queryKeyTransformer } from '@kubb/plugin-vue-query'`, spread its result to extend the default key); `inferred: 'direction'` was renamed `inferred: 'codec'` in 5.6.1
- Migration (5.5 → 5.10): 5.10.0 removes `throwOnError` from the composables' `client` option, nests a tag group in the folders of its OpenAPI 3.2 `parent` tags (`group.name` keeps one folder per tag) and writes a status range in lower case (`'2XX'` becomes `'2xx'`). Composables are skipped for `text/event-stream` (5.7.0) and JSON Lines (5.10.0) operations. Node.js 22.22 or newer is required since 5.6.0
- Migration (5.10.1 → 5.14.10): 5.11.0 added `@kubb/plugin-ky`, so `client` can be `'ky'`. In 5.13.0, a custom `queryKey` can include header parameters in the key (the key helper takes an optional `headers`). With `returnType: 'full'`, the unused success status types are no longer imported (this broke under `noUnusedLocals`). The resolver accepts an array of patches (merged from left to right). A query hook that uses the generated client's `importPath` also imports the client from that module. In 5.13.3, the type arguments of `UseInfiniteQueryOptions` in infinite composables are passed in the declaration order of `@tanstack/vue-query` (the `select` of the `query` option and the page parameter had been typed as the response body). `kubb add` / `kubb init` / `kubb update` add the libraries the generated code imports (such as `zod`) to `package.json` if missing (only when `kubb` is updated). Kubb `^5.27.1` is required (`@kubb/plugin-vue-query` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-vue-query/options and https://kubb.dev/extensions/kubb-labs/plugin-vue-query/overview (`@kubb/plugin-vue-query@5.14.10`, `packages/plugin-vue-query/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-vue-query@5.14.10` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- Source inconsistency: the 5.14 / 5.12 docs describe the `queryKey` / `mutationKey` props as the operation `node` and the `variant`; the published `.d.ts` also passes `casing` (kept in the type column above)
- The Suspense hook options are not in this plugin's options (`useSuspenseQuery` is a React Query option)
- For how to call operations, see [vue-query-calling-operations](../plugin-guides/vue-query-calling-operations.md)

## Related

- [@kubb/plugin-react-query](./plugin-react-query.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
