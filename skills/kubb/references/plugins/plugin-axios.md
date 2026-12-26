# @kubb/plugin-axios

## Signature / Usage

Generates one typed function per OpenAPI operation that sends the request with axios and returns a result keyed by status code.

Kubb copies the runtime into `.kubb/`, so the generated code imports no Kubb package.

### Setup

- Add `@kubb/plugin-ts`, or `@kubb/plugin-zod` with `inferred: true`, for the types.
- With `validator`, add `@kubb/plugin-zod` (`zod` v4) or `@kubb/plugin-valibot` (`valibot` 1.2 or later), or generation fails.
- Install `axios` 1.20 or a later 1.x release in your app.

### Options worth knowing

| Option                | Set it to                                                                               |
| --------------------- | --------------------------------------------------------------------------------------- |
| `baseURL`             | The starting host, since the spec's top-level `servers` URL is not used.                |
| `validator`           | `'zod'` or `'valibot'` to check response bodies.                                        |
| `throwOnErrorDefault` | `false` to return non-2xx responses as values.                                          |
| `returnType`          | `'data'` to resolve to the success body.                                                |
| `sdk`                 | Classes instead of functions. Leave unset for the query plugins and `@kubb/plugin-mcp`. |

[Options](#options--props) lists every option.

### Example

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }), // else an int64 petId is a bigint
  plugins: [pluginTs(), pluginAxios({ baseURL: 'https://petstore.swagger.io/v2' })],
})
```

```typescript [src/app.ts]
import { getPetById } from './gen/clients/getPetById'

const { data } = await getPetById({ path: { petId: 1 } })
```

## Options / Props

Options of `pluginAxios()`. Shared options link to [Shared plugin options](../reference/plugin-options.md).

| Option                                                                    | Purpose                                            | Default                                          |
| ------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------------ |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                           | `{ path: 'clients', barrel: { type: 'named' } }` |
| [`group`](../reference/plugin-options.md#group)       | Split output by tag or path.                       | None                                             |
| [`baseURL`](#baseurl)                                                     | Base URL the client starts with.                   | None                                             |
| [`importPath`](#importpath)                                               | Module the operations import the client from.      | `.kubb/client.ts`                                |
| [`throwOnErrorDefault`](#throwonerrordefault)                             | Throw on a non-2xx response by default.            | `true`                                           |
| [`validator`](#validator)                                                 | Validate with Zod or Valibot.                      | `false`                                          |
| [`auth`](#auth)                                                           | How generated functions take `auth`.               | `{ mode: 'optional' }`                           |
| [`returnType`](#returntype)                                               | What a call resolves to.                           | `'full'`                                         |
| [`sdk`](#sdk)                                                             | Generate classes.                                  | None, `mode: 'tag'` when set                     |
| [`sdk.name`](#sdk)                                                        | Root or flat class name.                           | None, or `'sdk'` with `mode: 'flat'`             |
| [`include`](../reference/plugin-options.md#include)   | Keep only operations that match.                   | None                                             |
| [`exclude`](../reference/plugin-options.md#exclude)   | Skip operations that match.                        | `[]`                                             |
| [`override`](../reference/plugin-options.md#override) | Options per pattern, except `throwOnErrorDefault`. | `[]`                                             |
| [`resolver`](../reference/plugin-options.md#resolver) | Names and paths, plus [SDK names](#resolver).      | `resolverClient`                                 |
| [`macros`](../reference/plugin-options.md#macros)     | Rewrite AST nodes.                                 | `[]`, run after the built-in client macros       |

### Option details

#### baseURL

The base URL the client starts with. `client.setConfig({ baseURL })` replaces it at runtime, and the spec's top-level `servers` URL is never used. See [Set the base URL](../plugin-guides/axios-base-url.md).

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |

A `${...}` interpolation becomes a template literal, so it reads the environment at runtime:

```typescript
pluginAxios({ baseURL: '${process.env.API_URL}' })
```

#### importPath

The module the generated operations import the client from, used verbatim. It must resolve from each generated file, such as `'../../client'` from `src/gen/clients/` to `src/client.ts`, a package name, or an alias.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |

With `importPath`, Kubb writes no `.kubb/` runtime for that config, so point it at one that another config writes, or at a module that re-exports it. Your module must export everything `.kubb/client.ts` exports, so start from `export *` and replace only what you need. This one configures the client, narrows `throwOnError` to `true`, and uses its own error type:

```typescript [src/client.ts]
import { createClient as createKubbClient } from './gen/.kubb/client.ts'
import type { DataShape, NativeRequest, NativeResponse, Options as KubbOptions } from './gen/.kubb/client.ts'

export * from './gen/.kubb/client.ts'

export class MyHttpError<TError = unknown> extends Error {
  constructor(readonly data: TError) {
    super('Request failed')
  }
}

export const client = createKubbClient({ baseURL: 'https://api.example.com' })
client.interceptors.error.use((error) => new MyHttpError(error))

// SDK classes call `createClient`
export const createClient: typeof createKubbClient = (config) => client.extend(config)

export type Options<TData extends DataShape, ThrowOnError extends boolean = true, TRequest = NativeRequest, TResponse = NativeResponse> = Omit<
  KubbOptions<TData, ThrowOnError, TRequest, TResponse>,
  'throwOnError'
> & { throwOnError?: ThrowOnError & true }

export type ResponseErrorConfig<TError = unknown> = MyHttpError<TError>
```

- Keep the type parameters of `Options`, and write the narrowed field as `ThrowOnError & true`. A plain `throwOnError?: true` does not compile in the generated functions.
- `ResponseErrorConfig` and `RequestConfig` reach the query hooks only, and the error interceptor converts only thrown errors.

To share one client across several configs, leave `importPath` off one config so it writes `.kubb/`, and point the others at it. Each spec's `servers` and `securitySchemes` go to `spec.ts` in its output folder, so the operations still import their own `securitySchemes`. The `baseURL` option, serializers, and media types of a config with `importPath` do not apply, because they live in the runtime that the other config writes.

```typescript [kubb.config.ts]
export default defineConfig([
  { input: './specs/pets.yaml', output: { path: './src/gen/pets' }, plugins: [pluginTs(), pluginAxios()] },
  { input: './specs/store.yaml', output: { path: './src/gen/store' }, plugins: [pluginTs(), pluginAxios({ importPath: '../../pets/.kubb/client' })] },
])
```

To write the whole client yourself, with no `.kubb/` runtime, use [`@kubb/plugin-client`](./plugin-client.md).

#### throwOnErrorDefault

The `throwOnError` of a call that leaves it out. `override` and `client.setConfig({ throwOnError })` do not change it, and query hooks always pass `true`. See [Set the generated default](../plugin-guides/axios-error-handling.md#set-the-generated-default).

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `true`    |

#### validator

Checks requests and responses against the schemas of `@kubb/plugin-zod` or `@kubb/plugin-valibot`, so add `pluginZod()` or `pluginValibot()`.

|          |                                                                   |
| -------- | ----------------------------------------------------------------- |
| Type     | `false \| 'zod' \| 'valibot' \| { request?; params?; response? }` |
| Required | `false`                                                           |
| Default  | `false`                                                           |

Value `false`:

Default. No validation. The response is cast to the generated type.

Value `'zod'`:

Validates the success body, and an error body against the schema of its status.

Value `'valibot'`:

Works as `'zod'`, with the schemas of `@kubb/plugin-valibot`.

Value `{ request?, params?, response? }`:

Opts in per part, with one library for every part. `request` checks the body and `params` the path, query, header, and cookie params before the send.

```typescript
plugins: [pluginTs(), pluginZod(), pluginAxios({ validator: { request: 'zod', params: 'zod', response: 'zod' } })]
```

See [Validation failures](../plugin-guides/axios-error-handling.md#validation-failures) and [Turn validation off at runtime](../plugin-guides/axios-error-handling.md#turn-validation-off-at-runtime).

#### auth

How generated functions take `auth`. SDK classes take it in their constructor instead.

|          |                                       |
| -------- | ------------------------------------- |
| Type     | `{ mode?: 'optional' \| 'required' }` |
| Required | `false`                               |

Value `mode: 'optional'`:

Default. Every function takes an optional `auth`, for when `client.setConfig({ auth })` supplies the token, and for the query plugins.

Value `mode: 'required'`:

A function whose operation needs a security scheme requires `auth`, so leaving it out fails at compile time. An operation without `security`, or that allows `{}`, keeps it optional.

#### returnType

What a generated function or SDK method resolves to. The query plugins and `@kubb/plugin-mcp` read it too.

|          |                    |
| -------- | ------------------ |
| Type     | `'full' \| 'data'` |
| Required | `false`            |
| Default  | `'full'`           |

Value `'full'`:

Default. The full result: `{ status, data, error, contentType, headers, request, response }`.

Value `'data'`:

The success body. With `throwOnError: false`, the full result, so the caller can tell an error from a success.

See [Read headers with `returnType: 'data'`](../plugin-guides/axios-error-handling.md).

#### sdk

Generates classes whose methods work as the standalone functions. Each instance builds its own client.

|          |                                             |
| -------- | ------------------------------------------- |
| Type     | `{ mode?: 'tag' \| 'flat'; name?: string }` |
| Required | `false`                                     |

Value `mode: 'tag'`:

Default. One class per tag, such as `PetClient`. With `name`, a root class shares one client with every tag. Throws [`KUBB_INVALID_PLUGIN_OPTIONS`](../reference/diagnostics.md#kubb_invalid_plugin_options) with single-file output.

Value `mode: 'flat'`:

One class named by `name`, with every operation as a method. Without `name`, the class is `Sdk` in `sdk.ts`. Works with single-file output.

With `const api = new PetStore(config)`, call `api.pet.getPetById(...)`. Interceptors on `api.client` reach every tag, and `new PetClient(api.client)` reuses that client.

> [!WARNING]
> The query plugins and `@kubb/plugin-mcp` call the standalone functions, so leave `sdk` unset for them.

#### resolver

Adds three members to the shared [`resolver`](../reference/plugin-options.md#resolver). Members you leave out keep `resolverClient`, and an array merges several patches over it, left to right.

|          |                                 |
| -------- | ------------------------------- |
| Type     | `ResolverInput<ResolverClient>` |
| Required | `false`                         |

| Member               | Names                                                                 | Example                              |
| -------------------- | --------------------------------------------------------------------- | ------------------------------------ |
| `className(name)`    | The root class, the flat class, and the class of untagged operations. | `className('petStore')` → `PetStore` |
| `groupName(name)`    | A tag class.                                                          | `groupName('pet')` → `PetClient`     |
| `propertyName(name)` | The field a tag class has on the root class.                          | `propertyName('pet')` → `pet`        |

## Notes

- Migration (5.x → 6.0): `@kubb/plugin-axios` 6 runs on the shared client core from `@kubb/plugin-client` (see axios-migrate-to-v6): `templates/axios.ts` is gone and `AxiosOptions` is now `NativeOptions`, `client.interceptors` handlers receive the core objects (native handlers go on `getAxiosInstance().interceptors`), an axios instance is wrapped with `createAxiosTransport`, `validateStatus` / `AxiosTransport` / `InterceptorFn` / `InterceptorChannel` are removed, `sdk` tag classes are named like `PetClient` instead of `pet`, a `servers` entry on a path or operation becomes that operation's default `baseURL`, and `returnType: 'plain'` is no longer accepted (6.0.0 / 6.0.1 CHANGELOG)
- Migration (6.0.1 → 6.8.4): 6.1.0 adds the `auth` option (`mode: 'required'`). 6.2.0 accepts `'valibot'` in `validator` (`@kubb/plugin-zod` / `@kubb/plugin-valibot` become optional peer dependencies of `@kubb/plugin-client`; Studio and `kubb add` offer it since 6.8.1). 6.3.0 adds an opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), renames `ParseError` to `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is `'ValidationError'`; it carries `status`, `method`, `direction`, `source`). 6.4.0 lets `resolver` take an array of patches. 6.4.1: a resolver `name` override renames TanStack hooks and msw handlers but no longer their files (named from the `operationId`). 6.5.0 adds `importPath`. 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key containing a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names); regenerate to get them. 6.7.0 names options types after the plugin (`PluginAxiosOptions` / `PluginFetchOptions`, `ClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6; Source inconsistency: the source wording is kept verbatim although the package is already v6, and the removal version is not stated). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`), not `./gen/.kubb/client`. 6.8.0 adds `createFetch` / `createAxios` / `createKy` to `.kubb/client.ts`. 6.8.2: `kubb add` / `kubb init` / `kubb update` install the library the generated code imports (such as `zod`) when `package.json` lacks it. Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-axios` CHANGELOG.md)
- Migration (6.8.4 → 6.10.1): `pluginFetch` / `pluginAxios` / `pluginKy` write no `.kubb/` files when `importPath` is set, #1726 (6.9.0); `extend()` follows the parent client's current config and `setConfig()` matches header names case-insensitively (#1734; regenerate to get the new `.kubb/core.ts`) (6.10.0).
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: When you use `group`, `output.mode` must be `'directory'` (combining it with `'file'` is a build error)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `baseURL` does not use the spec's top-level `servers` URL. A value containing `${...}` is emitted as a template literal (for example `'${process.env.API_URL}'` reads the environment variable at runtime). When omitted, set it at runtime with `client.setConfig({ baseURL })`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `sdk.mode: 'tag'` needs one file per tag, and throws `KUBB_INVALID_PLUGIN_OPTIONS` for single-file output. Use `mode: 'flat'` for a single file
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: React/Vue Query, SWR and `@kubb/plugin-mcp` call standalone functions, so leave `sdk` unset when you use them
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Runtime files are copied to `.kubb/` at the output root. Import the client from `.kubb/client.ts`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: The `params` of `validator` go through the generated `<operation>PathSchema` / `QuerySchema` / `HeadersSchema` / `CookiesSchema` and send the values the schema returns (codec parameters such as `Date` are sent in wire form, and an invalid parameter fails before the request). Values added by `auth` are not validated. Only parameters the spec declares are sent, and undeclared path / query keys are removed (declare them or drop `params`). Client-level `headers` are merged with the call's `headers` before validation, undeclared headers pass through, and declared headers match case-insensitively. When the schema uses codecs, combine it with `pluginZod({ inferred: 'codec' })`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Each `sdk` class exposes the client as a read-only `client` field. An interceptor added to the root class's `client` applies to all tags, and a tag class can also receive an existing client (`new PetClient(api.client)`). A root class with `sdk.name` set shares one client across all tags
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: v5: `pluginClient({ client: 'axios' })` is replaced by `pluginAxios()` (see migration-guide.md). Distribution under the old `@beta` tag is no longer needed
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: For detailed guides, see the axios pages of plugin-guides (calling-operations, and base-url, authentication, interceptors, etc. which correspond to configure-requests)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/overview (`packages/plugin-axios/docs/overview.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/options (`packages/plugin-axios/docs/options.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [axios-migrate-to-v6](../plugin-guides/axios-migrate-to-v6.md)
- [axios-calling-operations](../plugin-guides/axios-calling-operations.md) / [axios-base-url](../plugin-guides/axios-base-url.md) / [axios-authentication](../plugin-guides/axios-authentication.md) / [axios-error-handling](../plugin-guides/axios-error-handling.md) / [axios-interceptors](../plugin-guides/axios-interceptors.md) / [axios-serialization](../plugin-guides/axios-serialization.md) / [axios-server-sent-events](../plugin-guides/axios-server-sent-events.md) / [axios-transport](../plugin-guides/axios-transport.md)
