# Migration from v4

## Signature / Usage

### Who this is for

Projects on Kubb v4. v5 needs Node.js 22.22 or later, also in CI and Docker.

### Update the packages

Update `kubb` and your plugins to v5. Package names stay, except:

| v4 package                                                | v5                                                             |
| --------------------------------------------------------- | -------------------------------------------------------------- |
| `@kubb/plugin-oas`                                        | Remove. `kubb` includes the [OpenAPI adapter](#openapi-adapter)    |
| `@kubb/plugin-client` with `client: 'axios'` or `'fetch'` | [`@kubb/plugin-axios` or `@kubb/plugin-fetch`](#http-clients) |
| `@kubb/plugin-client` with your own client module         | Keep                                                           |
| `@kubb/plugin-solid-query`, `@kubb/plugin-svelte-query`   | Remove                                                         |

### Migrate the config

Move each option with the [option mapping](#option-mapping), and set the old value where you rely on a [changed default](#defaults-that-changed).

### Update the call sites

Calls take one `{ body, path, query, headers }` object. A group with a required parameter is required. An unused one is `never`. Client calls return the full result: read `data`, call `.unwrap()`, or set `returnType: 'data'`.

```typescript [v4]
const pet = await getPet(1)
useUpdatePet().mutate({ petId, data: pet })
```

```typescript [v5]
const { data: pet } = await getPet({ path: { petId: 1 } })
useUpdatePet().mutate({ path: { petId }, body: pet })
```

### Verify the upgrade

Run `kubb generate` and type-check. Fix [renamed imports](#renamed-output) first.

### Option mapping

#### Config

| v4                                     | v5                                                                                                     |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `defineConfig` from `@kubb/core`       | From `kubb/config`                                                                                     |
| `input: { path }` or `input: { data }` | The path, URL, spec string, or object itself. The wrapper fails with `KUBB_LEGACY_INPUT`               |
| `output.storage`                       | Top-level `storage`, with helpers from `kubb/kit`                                                      |
| `hooks.done`, `KUBB_HOOK_FAILED`       | `output.postGenerate` (strings or `{ name, command }` objects), `KUBB_POST_GENERATE_FAILED`            |
| `--debug`, `--log-level debug`         | `--log-level verbose`                                                                                  |

#### OpenAPI adapter

`defineConfig` adds `adapterOas()`. To pass options, install `@kubb/adapter-oas` and set `adapter`.

| v4                                                                                                  | v5 on `adapterOas`                    |
| --------------------------------------------------------------------------------------------------- | ------------------------------------- |
| `dateType`, `integerType`, `unknownType`, `emptySchemaType`, `enumSuffix`, `contentType` on plugins | The same names, set once              |
| `serverIndex`, `serverVariables`                                                                    | `server: { index, variables }`        |
| `discriminator: 'strict'`, `'inherit'`                                                              | `'preserve'` (default), `'propagate'` |
| `validate`                                                                                          | Now `false` by default                |

#### Output layout

| v4 `output.barrelType`      | v5 `output.barrel`                |
| --------------------------- | --------------------------------- |
| `'named'`                   | `{ type: 'named' }`               |
| `'all'`                     | `{ type: 'all' }`                 |
| `'propagate'` (plugin only) | `{ type: 'named', nested: true }` |
| `false`                     | `false`                           |

- An `output` you pass to a plugin replaces its default named barrel, so repeat `barrel` in it.
- `output.mode` follows `output.path`: a file extension means one file, otherwise a directory. `group` with file mode fails with `KUBB_INVALID_PLUGIN_OPTIONS`.
- Tag folders drop `Controller`, or `Requests` for Cypress and MCP. To keep it, set ``group: { type: 'tag', name: ({ group }) => `${group}Controller` }``.

#### Shared plugin options

| v4                                             | v5                                                                                                                                                                              |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `transformers.name`                            | [`resolver.name`](./resolver-customization.md). Input casing can differ, so call the exported resolver for the default                                                 |
| `transformers.schema`, `mapper`                | `macros`. A `mapper` can also become a `printer.nodes` override                                                                                                                 |
| `generators`                                   | A custom plugin with [templates](../kit/templates.md)                                                                                                             |
| `paramsType`, `pathParamsType`, `paramsCasing` | The grouped object with spec names. For camelCase path params, set [`pathParamsCasing: 'camelcase'`](../adapters/adapter-oas.md) on the adapter |

#### HTTP clients

| v4                                     | v5                                                                                                                                      |
| -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `pluginClient({ client: 'axios' })`    | `pluginAxios()`, or `pluginFetch()` for `'fetch'`                                                                                       |
| `clientType`, `wrapper`                | [`sdk`](../plugins/plugin-axios.md), a class per tag. Leave it unset for the standalone functions query plugins use |
| `dataReturnType`                       | `returnType`, default `'full'`                                                                                                          |
| `parser: 'zod'`, `parser: 'client'`    | `validator: 'zod'`, `validator: false` (default)                                                                                        |
| `importPath` to your own client module | `pluginClient({ importPath })`, without `sdk` or `baseURL`                                                                              |

#### Other plugins

| Plugin                                                                                                                       | Change                                                                                                                                                                                                                    |
| ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [TypeScript](../plugins/plugin-ts.md)                                                                        | `enumType`, `enumTypeSuffix`, `enumKeyCasing` become `enum.type`, `.typeSuffix`, `.keyCasing`. `'asPascalConst'` becomes `{ type: 'asConst', constCasing: 'pascalCase' }`                                                 |
| [Zod](../plugins/plugin-zod.md)                                                                              | Upgrade `zod` to v4. Remove `version`. `typed` becomes `inferred: true`, `wrapOutput` a `printer.nodes` override decorating `this.base(node)`                                                                             |
| [React Query](../plugins/plugin-react-query.md), [Vue Query](../plugins/plugin-vue-query.md) | Register a client plugin (Axios, Fetch, Ky, or `@kubb/plugin-client`) and move `baseURL` and validation to it. Remove `parser`. Use the runtime key helper, not `*MutationKey` types. Defer with `enabled` or `skipToken` |
| [SWR](../plugins/plugin-swr.md)                                                                              | React Query's client changes. Remove `mutation.paramsToTrigger`. Skip with `shouldFetch: false`                                                                                                                           |
| [Faker](../plugins/plugin-faker.md)                                                                          | Remove `paramsCasing` and `mapper`                                                                                                                                                                                        |
| [Cypress](../plugins/plugin-cypress.md)                                                                      | Remove `dataReturnType`. Helpers take `*Options`, then `Partial<Cypress.RequestOptions>`, and yield `Cypress.Chainable<T>`                                                                                                |
| [MCP](../plugins/plugin-mcp.md)                                                                              | Register TypeScript, Zod, and a client plugin (`client` selects it). Move `baseURL` to it. Remove `paramsCasing`                                                                                                          |

### What changes in generated code

#### Defaults that changed

| Behavior                  | v4                   | v5                                             | Keep v4 behavior with                                           |
| ------------------------- | -------------------- | ---------------------------------------------- | --------------------------------------------------------------- |
| `output.format`           | `'prettier'`         | `false`                                        | `format: 'prettier'`                                            |
| `output.lint`             | `'auto'`             | `false`                                        | `lint: 'auto'`                                                  |
| Root barrel               | `'named'`            | `false`                                        | `output.barrel: { type: 'named' }`                              |
| Tag folder                | `<tag>Controller`    | `<tag>`                                        | [`group.name`](#output-layout)                                  |
| React and Vue Query hooks | Generated            | `hooks: false`: keys and option factories only | `hooks: true`                                                   |
| Client errors             | Returned             | Thrown, `throwOnErrorDefault: true`            | `throwOnErrorDefault: false`, or `throwOnError: false` per call |
| OpenAPI `int64`           | `number`             | `bigint`                                       | `integerType: 'number'` on the adapter                          |
| SWR mutation arguments    | Trigger shape opt-in | Always passed through `trigger()`              | No option                                                       |

#### Renamed output

- TypeScript request types are `*Options`, with spec names such as `pet_id`. Enums default to an `as const` object plus a `*Key` union. Inline enum names are scoped to their operation.
- Zod response schemas include the status, such as `listPetsStatus200Schema` for `listPets200Schema`, and the inferred alias `PetSchema` is now `PetSchemaType`.
- React Query `TData` holds only 2xx responses, and errors use `TError`.
- Cypress imports use `*Options` and `*Response` names.

Less common changes:

| Area        | Change                                                                                                                                                                                                       |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Output      | `format: 'auto'` and `lint: 'auto'` try oxc first                                                                                                                                                            |
| Clients     | The `auth` resolver follows the spec's security schemes                                                                                                                                                      |
| TypeScript  | Open string unions use `(string & {})`. Shared discriminated-union fields move into a common intersection. JSDoc drops `@type`, adds a `Format:` line and the spec's examples                                |
| Zod         | Chained Zod 4 calls, functional wrappers with `mini: true`, getters only for circular references                                                                                                             |
| React Query | `client` (`'axios' \| 'fetch' \| 'ky' \| 'client'`) is detected when exactly one is registered. The trailing client config excludes the request groups, `url`, and `throwOnError`. Suspense hooks always run |
| Vue Query   | Parameter groups accept `MaybeRefOrGetter`, unwrapped with `toValue()`                                                                                                                                       |
| Faker       | Factories take a generic `TData`, so overrides keep their types                                                                                                                                              |
| MSW         | Handlers for an operation with a body accept a typed `HttpResponseResolver`                                                                                                                                  |
| Cypress     | HTTP methods are uppercase                                                                                                                                                                                   |
| MCP         | Handlers get `*Options` plus the `ServerContext` and read `res.data`                                                                                                                                         |

### Known gaps

No v5 option replaces:

- `output.override`. Use a storage driver to control writes.
- `kubb:debug` hooks and `createDebugger`.
- Client `operations`, `clientType: 'staticClass'`, `bundle`, `urlType`. The client goes to `.kubb/client.ts`. URL-only helpers need a custom plugin.
- Zod `operations`. Its operation and path maps need a custom plugin.
- A Cypress validator.

## Notes

- Migration (5.20 → 5.40): the page moved from `how-to/migration` to `migrate/from-v4`. It adds the v4 → v5 package table, a "Keep v4 behavior with" column in "Defaults that changed", a side-by-side v4 / v5 config example, a v4 / v5 pair for the client call (`getPet(1)` → `getPet({ path: { petId: 1 } })`), and a "Less common changes" table. `adapterOas` `validate` is now `false` by default (v5.29.3, #4856) where 5.20 said it "still defaults to `true`"; `--log-level debug` maps to `--log-level verbose`; the React Query `client` union adds `'ky'`; the trailing client config excludes `cookies` and `throwOnError`; `generators` is replaced by a custom plugin with templates. The 5.40 verify step names `SchemaType` for renamed Zod type imports, while the Zod table above shows `PetSchema` → `PetSchemaType`.
- Migration (5.11 → 5.20): the v4 → v5 guide now requires Node.js 22.22 or higher (changelog v5.13.0 "Require Node.js 22.22+"), uses `throwOnErrorDefault: true` for the client error-handling default, and maps `dataReturnType` to `returnType`; `@kubb/plugin-client` stays for projects that use their own client module (`pluginClient({ importPath })`) and the query plugins accept `client: 'client'` (docs diff 5.11 → 5.20)
- Source: https://kubb.dev/docs/5.x/migrate/from-v4 (`docs/5.x/migrate/from-v4.md` of `kubb@5.43.0`, retrieved 2026-12-26)
