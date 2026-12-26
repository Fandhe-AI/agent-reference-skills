# @kubb/adapter-oas

## Signature / Usage

The OpenAPI adapter reads an OpenAPI 2.0, 3.0, 3.1, or 3.2 spec and converts it into the AST that every plugin generates code from.

- It runs first in every build, so its options apply to all plugins.
- It downloads a remote `input` URL and any remote `$ref` with a plain GET request, without credentials.
- It reads the local files that external `$ref`s point to, even outside the spec's folder, unless the host limits them, as a Kubb Studio runner does. See [External refs](../reference/configuration.md#external-ref-files). It never writes files.

### Setup

No setup is needed. `defineConfig` uses `adapterOas()` by default. Set `adapter` only to change its options.

### Options worth knowing

| Option                                                                                           | Default          | What it does                                                                                                     |
| ------------------------------------------------------------------------------------------------ | ---------------- | ---------------------------------------------------------------------------------------------------------------- |
| [`validate`](#validate)                 | `false`          | `true` checks the spec while generating and reports each problem as a warning.                                   |
| [`dateType`](#datetype)                 | `'string'`       | Types `date-time`, `date`, and `time` as strings or as `Date` objects.                                           |
| [`integerType`](#integertype)           | `'bigint'`       | Types `int64` and `uint64` as `bigint` or `number`. Choose `'number'` for most JSON APIs.                        |
| [`enums`](#enums)                       | `'inline'`       | `'root'` lifts inline enums to top-level schemas, such as `PetStatusEnum`.                                       |
| [`discriminator`](#discriminator)       | `'preserve'`     | `'propagate'` writes the discriminator value into each child schema.                                             |
| [`pathParamsCasing`](#pathparamscasing) | None             | `'camelcase'` renames path parameters, such as `{pet-id}` to `petId`.                                            |
| [`server`](#server)                     | None             | Picks the `servers` entry that becomes the document `baseURL`. It does not change where a client sends requests. |
| [`contentType`](#contenttype)           | Every media type | Keeps one media type when an operation declares several.                                                         |
| [`macros`](#macros)                     | `[]`             | Rewrites the parsed schemas and operations for every plugin.                                                     |

Run [`kubb validate`](../commands/validate.md) to list every spec error.

### Example

This config types dates as `Date` objects and 64-bit integers as numbers, so `@kubb/plugin-ts` writes this `Order` type:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ dateType: 'date', integerType: 'number' }),
  plugins: [pluginTs()],
})
```

```typescript [src/gen/types/Order.ts]
// excerpt, without JSDoc
export type Order = {
  id?: number // int64, `bigint` by default
  petId?: number
  quantity?: number // int32
  shipDate?: Date // date-time, `string` by default
  complete?: boolean
}
```

## Options / Props

Pass these options to `adapterOas()`. All are optional.

| Option                                  | Purpose                              | Default               |
| --------------------------------------- | ------------------------------------ | --------------------- |
| **Reading the spec**                    |                                      |                       |
| [`validate`](#validate)                 | Validate the spec.                   | `false`               |
| [`contentType`](#contenttype)           | Media type to keep.                  | Every media type      |
| [`server`](#server)                     | Server that sets `baseURL`.          | None                  |
| **Schema shape**                        |                                      |                       |
| [`discriminator`](#discriminator)       | How discriminators apply.            | `'preserve'`          |
| [`enums`](#enums)                       | Where inline enums live.             | `'inline'`            |
| [`enumSuffix`](#enumsuffix)             | Suffix of enum names.                | `'enum'`              |
| [`pathParamsCasing`](#pathparamscasing) | Rename path parameters to camelCase. | None                  |
| **Type mapping**                        |                                      |                       |
| [`dateType`](#datetype)                 | Type of date and time fields.        | `'string'`            |
| [`integerType`](#integertype)           | Type of `int64` and `uint64` fields. | `'bigint'`            |
| [`unknownType`](#unknowntype)           | Type of open values.                 | `'unknown'`           |
| [`emptySchemaType`](#emptyschematype)   | Type of empty schemas.               | Same as `unknownType` |
| **Rewriting**                           |                                      |                       |
| [`macros`](#macros)                     | Rewrite nodes for every plugin.      | `[]`                  |

### Option details

#### Reading the spec

##### validate

`true` checks the spec while generating and reports each problem as a [`KUBB_INVALID_SPEC`](../reference/diagnostics.md#kubb_invalid_spec) warning, without stopping the build. It is off by default because it slows down a large spec. [`kubb validate`](../commands/validate.md) lists every error.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

##### contentType

Media type to keep for request bodies and responses, also when an operation declares only one. A request body in another media type is dropped. A response in another media type gets [`emptySchemaType`](#emptyschematype).

|          |                                |
| -------- | ------------------------------ |
| Type     | `'application/json' \| string` |
| Required | `false`                        |
| Default  | Every media type               |

##### server

Picks the `servers` entry that becomes the document `baseURL`, and fills in its `{variable}` placeholders.

|          |                                                          |
| -------- | -------------------------------------------------------- |
| Type     | `{ index?: number, variables?: Record<string, string> }` |
| Required | `false`                                                  |
| Default  | None, so `baseURL` is `null`                             |

- `index`: position in the `servers` array, usually `0`. Plugins read it as `meta.serverIndex` to pick the same position in an operation's or path's own `servers`. `meta.servers` and those lists skip entries without a `url`, so such an entry before the selected one shifts the position.
- `variables`: placeholder values. A variable you leave out uses its spec `default`.

```typescript
// spec server: https://api.{env}.example.com
adapterOas({ server: { index: 0, variables: { env: 'prod' } } })
// baseURL: https://api.prod.example.com
```

> [!WARNING]
> Banners read this `baseURL` as `BannerMeta.baseURL`, but it does not set request URLs. Set `baseURL` on `@kubb/plugin-fetch`, `@kubb/plugin-axios`, or `@kubb/plugin-msw` for those.

#### Schema shape

##### discriminator

How `discriminator` fields on `oneOf` and `anyOf` schemas apply.

|          |                             |
| -------- | --------------------------- |
| Type     | `'preserve' \| 'propagate'` |
| Required | `false`                     |
| Default  | `'preserve'`                |

Value `'preserve'`:

Keeps child schemas as written. The parent union still narrows each branch.

Value `'propagate'`:

Also writes the discriminator literal into each child schema, so a child is narrowed on its own too.

##### enums

Where inline enums live. Names are the same in both modes.

|          |                      |
| -------- | -------------------- |
| Type     | `'inline' \| 'root'` |
| Required | `false`              |
| Default  | `'inline'`           |

Value `'inline'`:

Keeps each enum on the property that declares it.

Value `'root'`:

Lifts every inline enum to a referenced top-level schema, such as `PetStatusEnum`. A plugin that writes one file per schema gives it its own file.

For a `Pet.status` enum, `@kubb/plugin-ts` writes:

```typescript ['inline' (default)]
// types/Pet.ts
export const petStatusEnum = {
  active: 'active',
  inactive: 'inactive',
} as const;

export type PetStatusEnumKey = (typeof petStatusEnum)[keyof typeof petStatusEnum];

export type Pet = {
  status?: PetStatusEnumKey;
};
```

```typescript ['root']
// types/PetStatusEnum.ts
export const petStatusEnum = {
  active: 'active',
  inactive: 'inactive',
} as const;

export type PetStatusEnumKey = (typeof petStatusEnum)[keyof typeof petStatusEnum];

// types/Pet.ts
import type { PetStatusEnumKey } from './PetStatusEnum'

export type Pet = {
  status?: PetStatusEnumKey;
};
```

##### enumSuffix

Suffix of inline enum names. The `status` enum on `Pet` becomes `PetStatusEnum`, or `PetStatusType` with `enumSuffix: 'type'`.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |
| Default  | `'enum'` |

##### pathParamsCasing

Renames `path` parameters and their `{placeholder}` to camelCase, so `{pet-id}`, `{pet_id}`, and `{PetId}` become `petId` in clients, MSW routes, and query keys. The HTTP request and other parameters stay the same.

|          |               |
| -------- | ------------- |
| Type     | `'camelcase'` |
| Required | `false`       |
| Default  | `undefined`   |

For `GET /stores/{store-id}/pets/{pet-id}`, `@kubb/plugin-client` generates:

```typescript [default]
await getPet({ path: { 'store-id': storeId, 'pet-id': petId } })
```

```typescript ['camelcase']
await getPet({ path: { storeId, petId } })
```

An operation with a `matrix` path parameter keeps all its path parameter names, because a matrix value carries the name.

#### Type mapping

##### dateType

How `date-time`, `date`, and `time` schemas are typed. One value sets all three.

|          |                                                                                                 |
| -------- | ----------------------------------------------------------------------------------------------- |
| Type     | `false \| 'string' \| 'stringOffset' \| 'stringLocal' \| 'date' \| { dateTime?, date?, time? }` |
| Required | `false`                                                                                         |
| Default  | `'string'`                                                                                      |

Value `'string'`:

Types all three as ISO 8601 strings.

Value `false`:

Types all three as plain strings, with no format check.

Value `'stringOffset'`:

Like `'string'`, with a timezone offset on `date-time`.

Value `'stringLocal'`:

Like `'string'`, with no timezone on `date-time`.

Value `'date'`:

Types all three as a JavaScript `Date`, which needs parsing to revive from JSON.

To type each format on its own, pass an object. `dateTime` takes every value above. `date` and `time` take `false`, `'string'`, or `'date'`. A key you leave out is `'string'`.

##### integerType

How `format: int64` and `format: uint64` integers are typed. Other integers are always `number`.

|          |                        |
| -------- | ---------------------- |
| Type     | `'number' \| 'bigint'` |
| Required | `false`                |
| Default  | `'bigint'`             |

Value `'bigint'`:

Keeps 64-bit IDs exact. `JSON.stringify` and `JSON.parse` cannot round-trip a bigint, so use it only when the app serializes bigints itself.

Value `'number'`:

Fits most JSON APIs. Loses precision above `Number.MAX_SAFE_INTEGER`.

##### unknownType

Type of a value the spec leaves open, such as the values of `additionalProperties: {}` or a parameter without a `schema`.

|          |                                |
| -------- | ------------------------------ |
| Type     | `'any' \| 'unknown' \| 'void'` |
| Required | `false`                        |
| Default  | `'unknown'`                    |

Value `'unknown'`:

Callers must narrow the value before they use it.

Value `'any'`:

Callers can use the value without type checks.

Value `'void'`:

Marks a value callers should not use, to match a legacy API. Inside `not`, `if`, `then`, `else`, `dependentSchemas` and `contains`, and for a schema that holds only `not`, it reads as `unknown`.

##### emptySchemaType

Type of a schema with nothing to infer a type from, such as `{}` or a response without a schema. Takes the [`unknownType`](#unknowntype) values.

|          |                                          |
| -------- | ---------------------------------------- |
| Type     | `'any' \| 'unknown' \| 'void'`           |
| Required | `false`                                  |
| Default  | `unknownType`, so `'unknown'` by default |

> [!TIP]
> Pair `unknownType: 'unknown'` with `emptySchemaType: 'any'` to keep empty 204 bodies easy to use.

#### Rewriting

##### macros

Rewrites the parsed schemas and operations before any plugin reads them. Each plugin's own `macros` run after these. Keep them free of state, since a config with `shared` is parsed twice.

|          |                |
| -------- | -------------- |
| Type     | `Array<Macro>` |
| Required | `false`        |
| Default  | `[]`           |

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { defineMacro } from 'kubb/kit'

const macroUntagged = defineMacro({
  name: 'untagged',
  operation(node) {
    return node.tags?.length ? undefined : { ...node, tags: ['untagged'] }
  },
})

adapterOas({ macros: [macroUntagged] })
```

Macros run after the other adapter options. A macro that renames an operation does not rename the named enums inside it, because the adapter names them first. Two operations it gives the same name are not reported as [`KUBB_DUPLICATE_OPERATION_ID`](../reference/diagnostics.md#kubb_duplicate_operation_id).

See [Macros](../guides/macros.md) for how to write one.

## Notes

- Migration (5.20 → 5.40): `validate` now defaults to `false` and is no longer described as always on: `adapterOas` checks the spec only with `validate: true`, so `kubb generate` is about 0.5 s faster on a large spec; run `kubb validate` to check a spec on its own (v5.29.3, #4856). The "OpenAPI 3.2 is not validated" warning of 5.20 is gone: `kubb validate` checks OpenAPI 3.2 documents (v5.29.0, #4833). Other 5.20 → 5.40 adapter changes: `type: string, format: byte` is a `string` instead of `Blob` (v5.21.0, #4651); an `enum` with a `format` such as `int32` becomes a named enum when it has `x-enumNames` or `x-enum-varnames`, so with the `@kubb/plugin-ts` defaults its type is named `StatusKey` instead of `Status` (v5.27.0, #4793); `enumSuffix` also applies to inline enums on operation parameters and response headers (#4792); a duplicate `operationId` gets a `_2`, `_3`, … suffix and a `KUBB_DUPLICATE_OPERATION_ID` warning (v5.25.1, #4771); a schema whose name is taken gets the next free suffix, such as `PetSchema2`, and inherited or referenced `readOnly` / `writeOnly` properties stay out of request / response types (v5.29.0, #4833); every `pattern` of an `allOf` is kept (v5.28.1, #4813); a `prefixItems` tuple is closed when `maxItems` is no larger than its length (v5.29.4, #4865); with `discriminator: 'propagate'` a discriminator on a property or on array `items` gives each `$ref` member its discriminant (v5.29.5, #4872); `kubb validate` prints the line and column of each `KUBB_INVALID_SPEC` problem (v5.32.0, #4896); external `$ref`s are bundled with `api-ref-bundler` 1.0.0 (v5.29.2, #4849); URL inputs and `$ref` URLs time out after 30 seconds (v5.25.1, #4766, #4774). The `security` option of `kubb.config.ts` (v5.29.0, #4842) limits which files and hosts external `$ref`s may read.
- Migration (v4 → v5): `dateType`, `integerType`, `unknownType`, `emptySchemaType`, `enumSuffix`, and `contentType` move from plugin options to `adapterOas`; `serverIndex` / `serverVariables` become `server: { index, variables }`; `discriminator: 'strict'` becomes `'preserve'` and `'inherit'` becomes `'propagate'`. Set `integerType: 'number'` to retain the v4 `int64` mapping
- Migration (5.11 → 5.20): added the `pathParamsCasing` option (`'camelcase'`); `meta.securitySchemes` and `InputSecurityScheme` were removed in 5.18.0 and replaced by `meta.auth` and `AuthScheme`, so plugins reading security schemes must read `meta.auth` (changelog v5.18.0, `@kubb/adapter-oas`); the `unknownType` / `emptySchemaType` wording changed to open map values / empty-or-typeless schemas (docs diff 5.11 → 5.20)
- Removed upstream (5.40): the 5.40 `unknownType` / `emptySchemaType` descriptions no longer list these 5.20 details, kept here as 5.20 text: `unknownType` also covers a `patternProperties` entry set to `true` or `{}` and the extra items of an open `prefixItems` tuple; `additionalProperties: true` is not affected, and `@kubb/plugin-ts` always types its values as `unknown`. `emptySchemaType` covers an empty schema (`{}`), a schema without a `type` such as one that holds only a `description`, and a response without a schema, and follows `unknownType` when unset. The 5.20 `pathParamsCasing` text also said colliding names get a counter suffix (`groupId`, `groupId2`) and that query, header, cookie and body names are not changed.
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Stable since Kubb 5.x; the previous `@beta` tag is not needed. It supersedes the v3/v4 `@kubb/plugin-oas` flow (`pluginOas()` inside `plugins: []`), which no longer exists
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: `defineConfig` (imported from `kubb/config`) supplies `adapterOas()`, the TypeScript/TSX/Markdown parsers, and a barrel plugin by default. Configure the adapter through the top-level `adapter: adapterOas({...})` key, not as an entry inside `plugins: []`
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: The resolved `baseURL` (from `server`) reaches banner functions through `BannerMeta.baseURL`; it does not set request URLs. Use the client plugin's own `baseURL` option for that
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Tip: pair `unknownType: 'unknown'` with `emptySchemaType: 'any'` so empty 204 response bodies stay easy to use
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: OpenAPI 3.2 documents are read by the adapter (since 5.18.0 it also reads the 3.0 / 3.1 / 3.2 fields it skipped, such as `summary`, `contact`, `license`, `tags` and `auth`)
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: `dateType` string variants all emit `string` at the TypeScript level; schema plugins such as `@kubb/plugin-zod` validate the offset or local format
- Source: https://kubb.dev/extensions/kubb-labs/adapter-oas/overview (`packages/adapter-oas/docs/overview.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/adapter-oas/options (`packages/adapter-oas/docs/options.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-ts](../plugins/plugin-ts.md)
- [quick-start](../getting-started/quick-start.md)
