# @kubb/adapter-oas

The OpenAPI adapter reads an OpenAPI 2.0, 3.0, 3.1, or 3.2 spec and converts it into the AST that every plugin generates code from. It runs first in every build, so its options apply to all plugins.

It downloads a remote `input` URL and any remote `$ref` with a plain GET request, without credentials. It reads the local files that external `$ref`s point to, even outside the spec's folder, unless the host limits them, as a Kubb Studio runner does (see External refs in the configuration reference). It never writes files.

## Installation

`kubb` ships the adapter and `defineConfig` uses `adapterOas()` by default, so no setup is needed. Set `adapter` only to change its options. The standalone package is `@kubb/adapter-oas`:

```bash
npm install --save-dev @kubb/adapter-oas
```

## Signature / Usage

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({
    validate: true,
    server: { index: 0, variables: { env: 'prod' } },
    discriminator: 'propagate',
    enums: 'root',
    pathParamsCasing: 'camelcase',
    dateType: 'date',
    integerType: 'number',
    unknownType: 'unknown',
    emptySchemaType: 'unknown',
    enumSuffix: 'enum',
  }),
  plugins: [pluginTs()],
})
```

## Options / Props

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `validate` | `boolean` | `false` | `true` checks the spec while generating and reports each problem as a `KUBB_INVALID_SPEC` warning, without stopping the build. It is off by default because it slows down a large spec. `kubb validate` lists every error |
| `contentType` | `'application/json' \| string` | Every media type | Media type to keep for request bodies and responses, also when an operation declares only one. A request body in another media type is dropped. A response in another media type gets `emptySchemaType` |
| `server` | `{ index?: number, variables?: Record<string, string> }` | — | Which entry of the spec's `servers` array resolves into the document `baseURL`. `index` is the position in the `servers` array, usually `0`. Plugins read it as `meta.serverIndex` to pick the same position in an operation's or path's own `servers`. `meta.servers` and those lists skip entries without a `url`, so such an entry before the selected one shifts the position. `variables` fills `{variable}` placeholders; a variable left out uses its spec `default`. Without `server`, `baseURL` is `null` |
| `discriminator` | `'preserve' \| 'propagate'` | `'preserve'` | `'preserve'` keeps child schemas as written; the parent union still narrows each branch by its discriminator value. `'propagate'` also writes the discriminator property with its literal value into each child schema, so `Cat` and `Dog` are narrowed when used on their own |
| `enums` | `'inline' \| 'root'` | `'inline'` | `'inline'` keeps each enum on its property. `'root'` lifts every inline enum to a top-level schema (for example `PetStatusEnum`); the names are the same in both modes, and with `'root'` a plugin that writes one file per schema gives the enum its own file |
| `pathParamsCasing` | `'camelcase'` | `undefined` | Renames `path` parameters and their `{placeholder}` to camelCase, so `{pet-id}`, `{pet_id}`, and `{PetId}` become `petId` in clients, MSW routes, and query keys. The HTTP request and other parameters stay the same. An operation with a `matrix` path parameter keeps all its path parameter names, because a matrix value carries the name. Omit it to keep the spec names |
| `dateType` | `false \| 'string' \| 'stringOffset' \| 'stringLocal' \| 'date' \| { dateTime?, date?, time? }` | `'string'` | How `date-time`, `date`, and `time` schemas are typed; one value sets all three. `'string'` types all three as ISO 8601 strings, `false` as plain strings with no format check, `'stringOffset'` is like `'string'` with a timezone offset on `date-time`, `'stringLocal'` with no timezone on `date-time`, and `'date'` types all three as a JavaScript `Date`, which needs parsing to revive from JSON. To type each format on its own, pass an object: `dateTime` takes every value above, `date` and `time` take `false`, `'string'`, or `'date'`; a key left out is `'string'` |
| `integerType` | `'number' \| 'bigint'` | `'bigint'` | How `format: int64` and `format: uint64` integers are typed. Other integers are always `number`. `'bigint'` keeps 64-bit IDs exact, but `JSON.stringify` and `JSON.parse` cannot round-trip a bigint, so use it only when the app serializes bigints itself. `'number'` fits most JSON APIs and loses precision above `Number.MAX_SAFE_INTEGER` |
| `unknownType` | `'any' \| 'unknown' \| 'void'` | `'unknown'` | Type of a value the spec leaves open, such as the values of `additionalProperties: {}` or a parameter without a `schema`. `'unknown'`: callers must narrow the value before they use it. `'any'`: callers can use the value without type checks. `'void'`: marks a value callers should not use, to match a legacy API; inside `not`, `if`, `then`, `else`, `dependentSchemas` and `contains`, and for a schema that holds only `not`, it reads as `unknown` |
| `emptySchemaType` | `'any' \| 'unknown' \| 'void'` | `unknownType` (`'unknown'` by default) | Type for a schema with nothing to infer a type from: an empty schema (`{}`), a schema without a `type` such as one that holds only a `description`, and a response without a schema. Follows `unknownType` when unset |
| `enumSuffix` | `string` | `'enum'` | Suffix for derived inline enum names (`PetStatusEnum`, or `PetStatusType` with `'type'`). Plugins derive their own names from it, such as `petStatusEnum` and `PetStatusEnumKey` in `@kubb/plugin-ts` |

## Dependencies

`@kubb/adapter-oas` has no plugin dependencies. Every other Kubb plugin depends on it, not the other way around.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/adapter-oas (packages/adapter-oas/docs/{overview,options}.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `validate` now defaults to `false` and is no longer described as always on: `adapterOas` checks the spec only with `validate: true`, so `kubb generate` is about 0.5 s faster on a large spec; run `kubb validate` to check a spec on its own (v5.29.3, #4856; the Usage example above sets `validate: true`). The "OpenAPI 3.2 is not validated" warning of 5.20 is gone: `kubb validate` checks OpenAPI 3.2 documents (v5.29.0, #4833). Other 5.20 → 5.40 adapter changes: `type: string, format: byte` is a `string` instead of `Blob` (v5.21.0, #4651); an `enum` with a `format` such as `int32` becomes a named enum when it has `x-enumNames` or `x-enum-varnames`, so with the `@kubb/plugin-ts` defaults its type is named `StatusKey` instead of `Status` (v5.27.0, #4793); `enumSuffix` also applies to inline enums on operation parameters and response headers (#4792); a duplicate `operationId` gets a `_2`, `_3`, … suffix and a `KUBB_DUPLICATE_OPERATION_ID` warning (v5.25.1, #4771); a schema whose name is taken gets the next free suffix, such as `PetSchema2`, and inherited or referenced `readOnly` / `writeOnly` properties stay out of request / response types (v5.29.0, #4833); every `pattern` of an `allOf` is kept (v5.28.1, #4813); a `prefixItems` tuple is closed when `maxItems` is no larger than its length (v5.29.4, #4865); with `discriminator: 'propagate'` a discriminator on a property or on array `items` gives each `$ref` member its discriminant (v5.29.5, #4872); `kubb validate` prints the line and column of each `KUBB_INVALID_SPEC` problem (v5.32.0, #4896); external `$ref`s are bundled with `api-ref-bundler` 1.0.0 (v5.29.2, #4849); URL inputs and `$ref` URLs time out after 30 seconds (v5.25.1, #4766, #4774). The `security` option of `kubb.config.ts` (v5.29.0, #4842) limits which files and hosts external `$ref`s may read.
- Removed upstream (5.40): the 5.40 `unknownType` / `emptySchemaType` descriptions no longer list these 5.20 details, kept here as 5.20 text: `unknownType` also covers a `patternProperties` entry set to `true` or `{}` and the extra items of an open `prefixItems` tuple; `additionalProperties: true` is not affected, and `@kubb/plugin-ts` always types its values as `unknown`. `emptySchemaType` covers an empty schema (`{}`), a schema without a `type` such as one that holds only a `description`, and a response without a schema, and follows `unknownType` when unset. The 5.20 `pathParamsCasing` text also said colliding names get a counter suffix (`groupId`, `groupId2`) and that query, header, cookie and body names are not changed.
- Stable since Kubb 5.x; the previous `@beta` tag is not needed. It supersedes the v3/v4 `@kubb/plugin-oas` flow (`pluginOas()` inside `plugins: []`), which no longer exists
- `defineConfig` (imported from `kubb/config`) supplies `adapterOas()`, the TypeScript/TSX/Markdown parsers, and a barrel plugin by default. Configure the adapter through the top-level `adapter: adapterOas({...})` key, not as an entry inside `plugins: []`
- Migration (v4 → v5): `dateType`, `integerType`, `unknownType`, `emptySchemaType`, `enumSuffix`, and `contentType` move from plugin options to `adapterOas`; `serverIndex` / `serverVariables` become `server: { index, variables }`; `discriminator: 'strict'` becomes `'preserve'` and `'inherit'` becomes `'propagate'`. Set `integerType: 'number'` to retain the v4 `int64` mapping
- The resolved `baseURL` (from `server`) reaches banner functions through `BannerMeta.baseURL`; it does not set request URLs. Use the client plugin's own `baseURL` option for that
- Tip: pair `unknownType: 'unknown'` with `emptySchemaType: 'any'` so empty 204 response bodies stay easy to use
- OpenAPI 3.2 documents are read by the adapter (since 5.18.0 it also reads the 3.0 / 3.1 / 3.2 fields it skipped, such as `summary`, `contact`, `license`, `tags` and `auth`)
- Migration (5.11 → 5.20): added the `pathParamsCasing` option (`'camelcase'`); `meta.securitySchemes` and `InputSecurityScheme` were removed in 5.18.0 and replaced by `meta.auth` and `AuthScheme`, so plugins reading security schemes must read `meta.auth` (changelog v5.18.0, `@kubb/adapter-oas`); the `unknownType` / `emptySchemaType` wording changed to open map values / empty-or-typeless schemas (docs diff 5.11 → 5.20)
- `dateType` string variants all emit `string` at the TypeScript level; schema plugins such as `@kubb/plugin-zod` validate the offset or local format

## Related

- [@kubb/plugin-ts](../plugins/plugin-ts.md)
- [quick-start](../getting-started/quick-start.md)
