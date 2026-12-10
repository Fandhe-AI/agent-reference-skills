# @kubb/plugin-axios

A plugin that generates a type-safe Axios client from an OpenAPI specification. It generates one async function per operation (based on the plugin-axios 6.8.4 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev kubb @kubb/plugin-axios
npm install axios
```

`@kubb/plugin-ts` (or `@kubb/plugin-zod` with `inferred: true`) is required. When you use `validator`, you also need the schema plugin for the chosen library: `@kubb/plugin-zod` (`zod` v4) or `@kubb/plugin-valibot` (`valibot` 1.2 or later). Generation fails without the plugin. Install `axios` v1.20 or later in the consuming app.

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginAxios({ baseURL: 'https://petstore.swagger.io/v2' }),
  ],
})
```

## Options / Props

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'clients', barrel: { type: 'named' } }` | Where generated files are written (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path (`type` / `name`) |
| `baseURL` | `string` | None | Base URL added to each request. When omitted, only the spec's relative paths are used (no fallback to the top-level server URL). If a path or operation declares its own `servers`, that URL is used |
| `importPath` | `string` | `.kubb/client.ts` | Module from which generated operations, SDK classes and query hooks import the client (used as is). Kubb still writes the `.kubb/` runtime, including `config.ts`. The module must export everything `.kubb/client.ts` exports, so start with `export *` |
| `throwOnErrorDefault` | `boolean` | `true` | The `throwOnError` that generated functions and SDK methods use when a call does not specify it. `false` returns documented error responses as values. Cannot be changed by `override` or `client.setConfig({ throwOnError })`. Query hooks always pass `throwOnError: true` |
| `validator` | `false \| 'zod' \| 'valibot' \| { request?; params?; response? }` | `false` | Validate requests and responses with `@kubb/plugin-zod` or `@kubb/plugin-valibot` schemas (the object form uses one library for all parts). An invalid value throws `ValidationError` |
| `auth` | `{ mode?: 'optional' \| 'required' }` | None (`mode` is `'optional'`) | How generated functions take `auth`. With `'required'`, `auth` is required in calls to operations that need a security scheme (operations without `security` or that allow `{}` stay optional, and SDK classes take `auth` in the constructor and ignore this setting) |
| `sdk` | `{ mode?: 'tag' \| 'flat'; name?: string }` | None | Generate classes. `mode: 'tag'` (default) makes one class per tag (setting `name` also generates a root class that shares one client across all tags), and `'flat'` makes a single class named `name` (`Sdk` in `sdk.ts` when `name` is omitted) |
| `returnType` | `'full' \| 'data'` | `'full'` | Shape of the generated call's return value. `'full'` is `{ status, data, error, contentType, headers, request, response }` (`headers` is the response `Headers`), and `'data'` is the success body when `throwOnError: true` |
| `include` | `Array<Include>` | None | Generate only matching operations |
| `exclude` | `Array<Exclude>` | `[]` | Skip matching operations |
| `override` | `Array<Override>` | `[]` | Override options per pattern (except `throwOnErrorDefault`) |
| `resolver` | `ResolverInput<ResolverClient>` | `resolverClient` | Customize generated names and file paths. The common members gain `className(name)` (root / flat / untagged class, such as `PetStore`), `groupName(name)` (tag class, such as `PetClient`) and `propertyName(name)` (tag field on the root class, such as `pet`). An array of patches is merged into `resolverClient` from left to right |
| `macros` | `Array<Macro>` | `[]` (run after the built-in client macro) | Rewrite AST nodes before output |

## Notes

- When you use `group`, `output.mode` must be `'directory'` (combining it with `'file'` is a build error)
- `baseURL` does not use the spec's top-level `servers` URL. A value containing `${...}` is emitted as a template literal (for example `'${process.env.API_URL}'` reads the environment variable at runtime). When omitted, set it at runtime with `client.setConfig({ baseURL })`
- `sdk.mode: 'tag'` needs one file per tag, and throws `KUBB_INVALID_PLUGIN_OPTIONS` for single-file output. Use `mode: 'flat'` for a single file
- React/Vue Query, SWR and `@kubb/plugin-mcp` call standalone functions, so leave `sdk` unset when you use them
- Runtime files are copied to `.kubb/` at the output root. Import the client from `.kubb/client.ts`
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids become `number`. The default is `bigint`, and calls then pass `1n`
- The `params` of `validator` go through the generated `<operation>PathSchema` / `QuerySchema` / `HeadersSchema` / `CookiesSchema` and send the values the schema returns (codec parameters such as `Date` are sent in wire form, and an invalid parameter fails before the request). Values added by `auth` are not validated. Only parameters the spec declares are sent, and undeclared path / query keys are removed (declare them or drop `params`). Client-level `headers` are merged with the call's `headers` before validation, undeclared headers pass through, and declared headers match case-insensitively. When the schema uses codecs, combine it with `pluginZod({ inferred: 'codec' })`
- Each `sdk` class exposes the client as a read-only `client` field. An interceptor added to the root class's `client` applies to all tags, and a tag class can also receive an existing client (`new PetClient(api.client)`). A root class with `sdk.name` set shares one client across all tags
- Migration (5.x → 6.0): `@kubb/plugin-axios` 6 runs on the shared client core from `@kubb/plugin-client` (see axios-migrate-to-v6): `templates/axios.ts` is gone and `AxiosOptions` is now `NativeOptions`, `client.interceptors` handlers receive the core objects (native handlers go on `getAxiosInstance().interceptors`), an axios instance is wrapped with `createAxiosTransport`, `validateStatus` / `AxiosTransport` / `InterceptorFn` / `InterceptorChannel` are removed, `sdk` tag classes are named like `PetClient` instead of `pet`, a `servers` entry on a path or operation becomes that operation's default `baseURL`, and `returnType: 'plain'` is no longer accepted (6.0.0 / 6.0.1 CHANGELOG)
- Migration (6.0.1 → 6.8.4): 6.1.0 adds the `auth` option (`mode: 'required'`). 6.2.0 accepts `'valibot'` in `validator` (`@kubb/plugin-zod` / `@kubb/plugin-valibot` become optional peer dependencies of `@kubb/plugin-client`; Studio and `kubb add` offer it since 6.8.1). 6.3.0 adds an opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), renames `ParseError` to `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is `'ValidationError'`; it carries `status`, `method`, `direction`, `source`). 6.4.0 lets `resolver` take an array of patches. 6.4.1: a resolver `name` override renames TanStack hooks and msw handlers but no longer their files (named from the `operationId`). 6.5.0 adds `importPath`. 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key containing a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names); regenerate to get them. 6.7.0 names options types after the plugin (`PluginAxiosOptions` / `PluginFetchOptions`, `ClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6; Source inconsistency: the source wording is kept verbatim although the package is already v6, and the removal version is not stated). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`), not `./gen/.kubb/client`. 6.8.0 adds `createFetch` / `createAxios` / `createKy` to `.kubb/client.ts`. 6.8.2: `kubb add` / `kubb init` / `kubb update` install the library the generated code imports (such as `zod`) when `package.json` lacks it. Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-axios` CHANGELOG.md)
- v5: `pluginClient({ client: 'axios' })` is replaced by `pluginAxios()` (see migration-guide.md). Distribution under the old `@beta` tag is no longer needed
- For detailed guides, see the axios pages of plugin-guides (calling-operations, and base-url, authentication, interceptors, etc. which correspond to configure-requests)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/overview and https://kubb.dev/extensions/kubb-labs/plugin-axios/options (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [axios-migrate-to-v6](../plugin-guides/axios-migrate-to-v6.md)
- [axios-calling-operations](../plugin-guides/axios-calling-operations.md) / [axios-base-url](../plugin-guides/axios-base-url.md) / [axios-authentication](../plugin-guides/axios-authentication.md) / [axios-error-handling](../plugin-guides/axios-error-handling.md) / [axios-interceptors](../plugin-guides/axios-interceptors.md) / [axios-serialization](../plugin-guides/axios-serialization.md) / [axios-server-sent-events](../plugin-guides/axios-server-sent-events.md) / [axios-transport](../plugin-guides/axios-transport.md)
