# @kubb/plugin-client

A plugin that turns each operation of an OpenAPI specification into a typed function that calls a client module you write yourself. The generated code does not depend on Fetch, axios or the Kubb runtime.

## Signature / Usage

### Setup

- Set the required `importPath` to your own client module. The module must export a generic `client` and the `Options` / `RequestResult` types. If the spec has server-sent event or JSON Lines operations, `client` also needs a `stream` method, and the module must export the `StreamResult` / `SuccessOf` / `TypedEvent` / `ServerSentEvent` types
- Add `@kubb/plugin-ts`, or `@kubb/plugin-zod` with `inferred: true`, for the operation types
- When you set `validator`, add the schema plugin for the chosen library: `@kubb/plugin-zod` (`zod` v4) or `@kubb/plugin-valibot` (`valibot` 1.2 or later). Generation fails without the plugin. Both are optional peer dependencies, so install the one `validator` points to yourself

Each function takes parameters grouped as `path` / `query` / `headers` / `cookies` / `body` and passes the operation's authentication requirements to the client as `security`. Passing `client` to an individual call replaces the default client. The query plugins and `@kubb/plugin-mcp` can call the generated functions. If you need a ready-made client, use `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-ky`.

### Configuration example

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginClient } from '@kubb/plugin-client'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginClient({
      output: { path: 'clients', mode: 'directory', barrel: { type: 'named' } },
      group: { type: 'tag' },
      // resolved from each generated file: src/gen/clients/<tag>/ to src/client.ts
      importPath: '../../../client',
    }),
  ],
})
```

## Options / Props

| Option | Purpose | Default |
|--------|---------|---------|
| `importPath` | Import specifier of your own client module (`string`) | Required |
| `output` | Output location: `path` / `mode` / `barrel` / `banner` / `footer` | `{ path: 'clients', barrel: { type: 'named' } }` |
| `group` | Split by tag or path: `type` / `name` | None |
| `throwOnErrorDefault` | Default `throwOnError` passed to the client (`boolean`) | `true` |
| `validator` | Pass Zod or Valibot schemas to the client (`false \| 'zod' \| 'valibot' \| { request?; params?; response? }`; the object form uses one library for all slots) | `false` |
| `auth` | How generated functions take the `auth` option (`{ mode?: 'optional' \| 'required' }`) | None (`mode` is `'optional'`) |
| `returnType` | Shape of the value a generated operation resolves (`'plain' \| 'full' \| 'data'`) | `'plain'` |
| `include` | Keep only matching operations | None |
| `exclude` | Skip matching operations | `[]` |
| `override` | Override options per pattern (except `returnType` and `throwOnErrorDefault`) | `[]` |
| `resolver` | Customize generated names and file paths (one patch or an array of patches) | `resolverClient` |
| `macros` | Rewrite AST nodes before output | `[]` (run after the built-in client macro) |

### importPath

It is written as is into every generated import, so it must resolve from the generated files. A relative path, a package name or an alias all work.

```typescript
pluginClient({ importPath: '../../../client' }) // relative to src/gen/clients/<tag>/
pluginClient({ importPath: '@my-org/api-client' }) // a package
```

With `group: { type: 'tag' }` and `output.path: 'clients'`, generated files are placed in `src/gen/clients/<tag>/`, so `../../../client` points to `src/client.ts`. Without `group`, use `../../client`.

### throwOnErrorDefault

The default value of the `throwOnError` field that every generated function passes to the client. A `throwOnError` specified by the caller takes precedence. The meaning of the flag is up to your client implementation (in the official example client, `true` throws on non-2xx and `false` returns the error as a value). It is a plugin-wide setting, so it cannot be set in `override`.

### validator

Passes the Zod schemas of `@kubb/plugin-zod`, or the Valibot schemas of `@kubb/plugin-valibot`, to the client as `config.validator`. The plugin itself does not run the schemas. The client reads `config.validator` and runs them.

- `false`: pass nothing (default)
- `'zod'`: pass the response and error schemas of `@kubb/plugin-zod`
- `'valibot'`: pass the response and error schemas of `@kubb/plugin-valibot`
- `{ request?, params?, response? }`: opt in per slot, using one library, `'zod'` or `'valibot'`, for all slots. `request` passes the request body schema, `params` the path / query / header / cookie parameter schemas, and `response` the response and error schemas

When you set `validator`, add `pluginZod()` for `'zod'` or `pluginValibot()` for `'valibot'` to plugins (without it, generation stops with an error). With `params: 'zod'`, generated calls also import `toHeadersStandardSchema` from the `importPath` module, so that module must export it.

### returnType

The shape of the value a generated operation resolves. It is a plugin-wide setting, so it cannot be set in `override`.

- `'plain'` (default): return what `client` returns as is
- `'full'`: wrap the call in `withUnwrap`, so the caller can `await` it or call `.unwrap()`. The module must export `withUnwrap` / `resolveThrowOnError` and the `Unwrappable` type
- `'data'`: pass the call through `unwrapResult`. It resolves to the body when `throwOnError` is `true` and to the full result when `false`. The module must export `unwrapResult` / `resolveThrowOnError` and the `UnwrappedResult` type

You can re-export these helpers from `@kubb/plugin-client/templates/core.ts`.

```typescript
pluginClient({ importPath: '../../client', returnType: 'full' })
// const pet = await getPetById({ path: { petId: 1 } }).unwrap()
// with integerType: 'number' on the adapter
```

### auth

How generated functions take the `auth` option.

- `mode: 'optional'` (default): every generated function takes `auth` as an optional option. Use it together with the query-hook plugins that pass a partial config
- `mode: 'required'`: a function for an operation that requires a security scheme takes `auth` as a required option, and omitting it is a compile error. Operations without `security`, or that allow `{}` (anonymous access), stay optional. With `mode: 'required'`, the `Options` type of your own module needs an `auth` key and decides the required type

```typescript
// with pluginClient({ importPath: '../client', auth: { mode: 'required' } })
await addPet({ body, auth: () => getToken() })
await addPet({ body }) // Type error: `auth` is missing
```

## Notes

- If you need a ready-made client, use `@kubb/plugin-fetch` or `@kubb/plugin-axios`. The query plugins and `@kubb/plugin-mcp` can also be combined with this plugin, in which case the hooks / handlers call your own client module
- For the details of the shared options `include` / `exclude` / `override` / `resolver` / `macros` / `output` / `group`, see the official Shared plugin options
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids become `number`. The default is `bigint`
- Migration (5.x → 6.0): a generated function now calls `client<TResponses, ThrowOnError>(config)` and streams through `client.stream` (so `toEventStream` and `EventStreamResult` are no longer exported by your client); `RequestConfig` gains `contentType`, `parseAs`, `eventShape`, `cookies`, and `styles`; `returnType` is new and defaults to `'plain'`; status ranges are written in lower case (`ListPetsStatus4xx`); with `group: { type: 'tag' }` a tag whose OpenAPI 3.2 `parent` is `store` writes to `store/payment/`, so one relative `importPath` cannot serve both depths (pass `group.name` or use a package name or alias) (6.0.0 CHANGELOG; client-migrate-to-v6)
- Migration (6.0.1 → 6.7.11): `auth` option added in 6.1.0 (`mode: 'required'`). `validator` accepts `'valibot'` since 6.2.0 (Studio and `kubb add` offer it since 6.7.8). 6.3.0: opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), and `ParseError` is renamed `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is now `'ValidationError'`; it also keeps `status`, `method`, `direction`, `source`). 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key with a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`) instead of `./gen/.kubb/client`. 6.7.7: the generated `.kubb/client.ts` adds `createFetch` / `createAxios` / `createKy`. 6.7.0: options types are named after the plugin (`PluginClientOptions`, `PluginClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6; Source inconsistency: the source wording is kept verbatim although the package is already v6, and the removal version is not stated). Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-client` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/overview and https://kubb.dev/extensions/kubb-labs/plugin-client/options (`@kubb/plugin-client@6.7.11`, `packages/plugin-client/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-client@6.7.11` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [client-migrate-to-v6](../plugin-guides/client-migrate-to-v6.md) / [client-write-your-client](../plugin-guides/client-write-your-client.md) / [client-calling-operations](../plugin-guides/client-calling-operations.md) / [client-authentication](../plugin-guides/client-authentication.md) (merged into write-your-client in 6.0.4) / [client-validate-requests-and-responses](../plugin-guides/client-validate-requests-and-responses.md)
