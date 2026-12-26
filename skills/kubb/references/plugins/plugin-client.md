# @kubb/plugin-client

## Signature / Usage

The Client plugin turns each OpenAPI operation into a typed function that calls your own client module, with no Fetch, axios, or Kubb runtime dependency.

- Each function takes grouped `path`, `query`, `headers`, `cookies`, and `body` parameters, and passes the operation's auth requirements as `security`.
- A call can pass its own `client` to replace the default.
- The query plugins and `@kubb/plugin-mcp` call these functions.
- For a ready-made client, use [`@kubb/plugin-fetch`](./plugin-fetch.md), [`@kubb/plugin-axios`](./plugin-axios.md), or [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky).

### Setup

- Set the required `importPath` to your client module.
- Add `@kubb/plugin-ts` for the operation types, or `@kubb/plugin-zod` with `inferred: true`.
- With `validator`, add the schema plugin it names: `@kubb/plugin-zod` with `zod` v4, or `@kubb/plugin-valibot` with `valibot` 1.2 or later. Generation fails without the plugin.

### Options worth knowing

| Option                | What it does                                                                                            |
| --------------------- | ------------------------------------------------------------------------------------------------------- |
| `importPath`          | Your client module, resolved from each generated file.                                                  |
| `returnType`          | `'plain'` returns what your `client` returns. `'full'` adds `.unwrap()`. `'data'` resolves to the body. |
| `validator`           | Passes Zod or Valibot schemas to your client.                                                           |
| `throwOnErrorDefault` | The `throwOnError` value each call passes. Defaults to `true`.                                          |

[Options](#options--props) lists every option. Next, [write your client](../plugin-guides/client-write-your-client.md).

### Example

This config groups the functions by tag and points them at `src/client.ts`.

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

Pass these options to `pluginClient()`. Shared options link to [Shared plugin options](../reference/plugin-options.md).

| Option                                                                    | Purpose                                                             | Default                                          |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------ |
| [`importPath`](#importpath)                                               | Your client module.                                                 | Required                                         |
| [`returnType`](#returntype)                                               | What a generated function resolves to.                              | `'plain'`                                        |
| [`throwOnErrorDefault`](#throwonerrordefault)                             | `throwOnError` each call passes.                                    | `true`                                           |
| [`validator`](#validator)                                                 | Schemas passed to your client.                                      | `false`                                          |
| [`auth`](#auth)                                                           | How generated functions take `auth`.                                | `{ mode: 'optional' }`                           |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                            | `{ path: 'clients', barrel: { type: 'named' } }` |
| [`group`](../reference/plugin-options.md#group)       | Split output by tag or path.                                        | None                                             |
| [`include`](../reference/plugin-options.md#include)   | Keep only operations that match.                                    | None                                             |
| [`exclude`](../reference/plugin-options.md#exclude)   | Skip operations that match.                                         | `[]`                                             |
| [`override`](../reference/plugin-options.md#override) | Options per pattern, except `returnType` and `throwOnErrorDefault`. | `[]`                                             |
| [`resolver`](../reference/plugin-options.md#resolver) | Generated names and paths.                                          | `resolverClient`                                 |
| [`macros`](../reference/plugin-options.md#macros)     | Rewrite AST nodes.                                                  | `[]`, run after the built-in client macros       |

### Option details

#### importPath

Your client module, written into every generated import as given. It must resolve from each generated file: a relative path, a package name, or an alias. [Write your client](../plugin-guides/client-write-your-client.md) lists the exports the module needs.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `true`   |

```typescript
pluginClient({ importPath: '../../../client' }) // from src/gen/clients/<tag>/ to src/client.ts. Without `group`: '../../client'
```

#### returnType

What a generated function resolves to. Your module exports each value's helpers, or re-exports them from `@kubb/plugin-client/templates/core.ts`.

|          |                               |
| -------- | ----------------------------- |
| Type     | `'plain' \| 'full' \| 'data'` |
| Required | `false`                       |
| Default  | `'plain'`                     |

Value `'plain'`:

Default. Returns what your `client` returns.

Value `'full'`:

Adds `.unwrap()` to the result. Your module must export `withUnwrap`, `resolveThrowOnError`, and `Unwrappable`.

Value `'data'`:

The body when `throwOnError` is `true`, the full result when `false`. Your module must export `unwrapResult`, `resolveThrowOnError`, and `UnwrappedResult`.

#### throwOnErrorDefault

The `throwOnError` a generated function passes when the call sets none. Your client decides what it does.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `true`    |

#### validator

Passes the schemas of `@kubb/plugin-zod` or `@kubb/plugin-valibot` to your client on `config.validator`, where your client [runs them](../plugin-guides/client-validate-requests-and-responses.md).

|          |                                                                   |
| -------- | ----------------------------------------------------------------- |
| Type     | `false \| 'zod' \| 'valibot' \| { request?; params?; response? }` |
| Required | `false`                                                           |
| Default  | `false`                                                           |

Value `false`:

Default. Passes nothing.

Value `'zod'`:

The response and error schemas.

Value `'valibot'`:

As `'zod'`, with Valibot.

Value `{ request?, params?, response? }`:

Per slot, one library for all: `request` the body schema, `params` the path, query, header, and cookie schemas, `response` the response and error schemas. With `params`, an operation with header parameters also imports `toHeadersStandardSchema`.

> [!IMPORTANT]
> Add `pluginZod()` for `'zod'` or `pluginValibot()` for `'valibot'` to `plugins`, or generation stops with an error.

#### auth

How generated functions take the `auth` option.

|          |                                       |
| -------- | ------------------------------------- |
| Type     | `{ mode?: 'optional' \| 'required' }` |
| Required | `false`                               |

Value `mode: 'optional'`:

Default. `auth` is optional. Use it with the query plugins, which pass a partial config.

Value `mode: 'required'`:

`auth` is required when the operation needs a security scheme, so leaving it out fails at compile time. An operation without `security`, or one that allows `{}` (anonymous access), keeps it optional. Your `Options` type must have an `auth` key.

```ts
await addPet({ body, auth: () => getToken() }) // with mode: 'required'
await addPet({ body }) // Type error: `auth` is missing
```

## Notes

- Migration (5.x → 6.0): a generated function now calls `client<TResponses, ThrowOnError>(config)` and streams through `client.stream` (so `toEventStream` and `EventStreamResult` are no longer exported by your client); `RequestConfig` gains `contentType`, `parseAs`, `eventShape`, `cookies`, and `styles`; `returnType` is new and defaults to `'plain'`; status ranges are written in lower case (`ListPetsStatus4xx`); with `group: { type: 'tag' }` a tag whose OpenAPI 3.2 `parent` is `store` writes to `store/payment/`, so one relative `importPath` cannot serve both depths (pass `group.name` or use a package name or alias) (6.0.0 CHANGELOG; client-migrate-to-v6)
- Migration (6.0.1 → 6.7.11): `auth` option added in 6.1.0 (`mode: 'required'`). `validator` accepts `'valibot'` since 6.2.0 (Studio and `kubb add` offer it since 6.7.8). 6.3.0: opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), and `ParseError` is renamed `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is now `'ValidationError'`; it also keeps `status`, `method`, `direction`, `source`). 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key with a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`) instead of `./gen/.kubb/client`. 6.7.7: the generated `.kubb/client.ts` adds `createFetch` / `createAxios` / `createKy`. 6.7.0: options types are named after the plugin (`PluginClientOptions`, `PluginClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6; Source inconsistency: the source wording is kept verbatim although the package is already v6, and the removal version is not stated). Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-client` CHANGELOG.md)
- Migration (6.7.11 → 6.9.2): `pluginFetch` / `pluginAxios` / `pluginKy` write no `.kubb/` files when `importPath` is set, #1726 (6.8.0); `extend()` follows the parent client's current config and `setConfig()` matches header names case-insensitively (#1734; regenerate to get the new `.kubb/core.ts`) (6.9.0); `signal` is left out of `toRequestInit` when the request has none (6.9.1, #1751); `pluginValibot({ inferred: true })` provides operation types, so `pluginFetch`, `pluginAxios`, `pluginKy` and the query plugins work without `pluginTs()` (#1753) (6.9.2).
- Carried over from the previous revision of this page (`@kubb/plugin-client@6.7.11`), not re-checked against the current docs: If you need a ready-made client, use `@kubb/plugin-fetch` or `@kubb/plugin-axios`. The query plugins and `@kubb/plugin-mcp` can also be combined with this plugin, in which case the hooks / handlers call your own client module
- Carried over from the previous revision of this page (`@kubb/plugin-client@6.7.11`), not re-checked against the current docs: For the details of the shared options `include` / `exclude` / `override` / `resolver` / `macros` / `output` / `group`, see the official Shared plugin options
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/overview (`packages/plugin-client/docs/overview.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/options (`packages/plugin-client/docs/options.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [client-migrate-to-v6](../plugin-guides/client-migrate-to-v6.md) / [client-write-your-client](../plugin-guides/client-write-your-client.md) / [client-calling-operations](../plugin-guides/client-calling-operations.md) / [client-authentication](../plugin-guides/client-authentication.md) (merged into write-your-client in 6.0.4) / [client-validate-requests-and-responses](../plugin-guides/client-validate-requests-and-responses.md)
