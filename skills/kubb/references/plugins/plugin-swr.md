# @kubb/plugin-swr

A plugin that generates SWR hooks (`useSWR` per query and `useSWRMutation` per mutation) from an OpenAPI specification (based on the plugin-swr 5.12.10 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-swr
npm install swr
```

No HTTP client is bundled. You need `@kubb/plugin-ts` (or `pluginZod({ inferred: 'codec' })` when using codec types) and a client plugin (`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`), and you leave `sdk` unset on the client. Install `swr` v2 (2.2 or later) in the consuming app. Configure validation on the client plugin.

### Configuration example

```typescript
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

## Options / Props

`parser` / `paramsType` / `pathParamsType` / `paramsCasing` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'hooks', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path |
| `client` | `'fetch' \| 'axios' \| 'ky' \| 'client'` | Auto-detected | The registered client plugin the hooks call. Specify it when several are registered. `'ky'` is `@kubb/plugin-ky`. Generation fails when there is no client plugin. `'client'` is `@kubb/plugin-client` (the client module must also export the `RequestConfig` / `ResponseErrorConfig` types) |
| `returnType` | `'full' \| 'data'` | `'data'` | Shape of the value the hooks resolve. `'full'` returns the client's whole `RequestResult` (`{ status, data, error, contentType, headers, request, response }`), so you can read the status and response headers. The client plugin's `returnType` must be `'full'` or `'plain'`, and generation stops with an error if the client uses `'data'` |
| `query` | `Partial<Query> \| false` | `{ methods: ['GET', 'QUERY'], importPath: 'swr' }` | Configure or disable the `useSWR` hooks. If you override `methods`, keep `'QUERY'`, or QUERY operations are skipped. `importPath` is output as `import useSWR from '${importPath}'` |
| `queryKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `queryKeyTransformer` | Build the SWR key of each query hook (`variant: 'query'`). Wrap strings in `JSON.stringify(...)`. The key helper of an operation with header parameters takes an optional `headers` (not included in the default key). To add it to the key, include the string `'...(headers ? [headers] : [])'` in the returned array (5.12.10 docs; the changelog does not record the version that introduced it). The default key is `[{ url, params }, query, body]` (only the parts the operation has) |
| `mutation` | `Partial<Mutation> \| false` | `{ methods: ['POST', 'PUT', 'PATCH', 'DELETE'], importPath: 'swr/mutation' }` | Configure or disable the `useSWRMutation` hooks |
| `mutationKey` | `(props: { node, casing, variant }) => Array<unknown>` | Exported `mutationKeyTransformer` | Build the SWR key of each mutation hook (`variant: 'mutation'`) |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverSwr>` | `resolverSwr` | Customize generated names and file paths (formerly `transformers.name`) |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |

## Notes

- No `useSWRInfinite` hooks are generated
- Migration (v4 → v5): the same client selector, grouped parameters and client-side validation are used. `mutation.paramsToTrigger` was removed, and mutation parameters are always passed through `trigger()` (for example `useUpdatePet().trigger({ path: { petId }, body: pet })`)
- Migration (v4 → v5): the guard on whether parameters are present was removed, and the request key is decided by `shouldFetch`. Setting it to `false` disables the request
- Migration (5.4 → 5.9): `returnType` was added in 5.8.0 (default `'data'` keeps the previous output); `resolver.query.clientName` and `resolver.mutation.typeName` were removed in 5.7.0 (delete them from a custom `resolver`); the default `queryKeyTransformer` / `mutationKeyTransformer` are exported since 5.4.4 (spread `queryKeyTransformer(props)` to extend the default key); `inferred: 'direction'` was renamed `inferred: 'codec'` in 5.5.1
- Migration (5.4 → 5.9): 5.9.0 removes `throwOnError` from the hooks' `client` option, nests a tag group in the folders of its OpenAPI 3.2 `parent` tags (`group.name` keeps one folder per tag) and writes a status range in lower case (`'2XX'` becomes `'2xx'`). Hooks are skipped for `text/event-stream` and JSON Lines operations. Node.js 22.22 or newer is required since 5.5.0
- Migration (5.9.1 → 5.12.10): 5.10.0 added `@kubb/plugin-ky`, so `client` can be `'ky'`. The resolver accepts an array of patches (merged from left to right). A query hook that uses the generated client's `importPath` also imports the client from that module. In 5.10.1, the resolved `group` option is `null` instead of `undefined` when unset (this affects only custom generators that read `ctx.options.group`). `kubb add` / `kubb init` / `kubb update` add the libraries the generated code imports (such as `zod`) to `package.json` if missing (only when `kubb` is updated). Kubb `^5.27.1` is required (`@kubb/plugin-swr` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-swr/options and https://kubb.dev/extensions/kubb-labs/plugin-swr/overview (`@kubb/plugin-swr@5.12.10`, `packages/plugin-swr/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-swr@5.12.10` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- Source inconsistency: the 5.14 / 5.12 docs describe the `queryKey` / `mutationKey` props as the operation `node` and the `variant`; the published `.d.ts` also passes `casing` (kept in the type column above)
- For how to call operations, see [swr-calling-operations](../plugin-guides/swr-calling-operations.md)

## Related

- [@kubb/plugin-react-query](./plugin-react-query.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
