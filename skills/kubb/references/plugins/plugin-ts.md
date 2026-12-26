# @kubb/plugin-ts

## Signature / Usage

The TypeScript plugin generates a type for every schema in your OpenAPI spec and the request, response, and parameter types of each operation. Other Kubb plugins import these types, so Kubb runs this plugin before them, whatever the order of `plugins`.

### Setup

No other plugins or packages are needed.

### Options worth knowing

| Option                                                                                 | Default           | What it does                                                                   |
| -------------------------------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------ |
| [`enum.type`](#enumtype)        | `'asConst'`       | Writes enums as an `as const` object, an `enum`, or a literal union.           |
| [`syntaxType`](#syntaxtype)     | `'type'`          | Writes object schemas as `type` or `interface`.                                |
| [`optionalType`](#optionaltype) | `'questionToken'` | Writes `a?: T`, `a: T \| undefined`, or both.                                  |
| [`arrayType`](#arraytype)       | `'array'`         | Writes arrays as `T[]` or `Array<T>`.                                          |
| [`operations`](#operations)     | `'inline'`        | `'export'` writes a types file per operation.                                  |
| [`group`](../reference/plugin-options.md#group)                    | None              | Splits the output into folders by tag or path. Not with `output.mode: 'file'`. |

> [!TIP]
> `int64` and `uint64` print as `bigint` by default. Kubb does not convert the values at runtime, so your JSON parser must turn those values into `bigint`. For most JSON APIs, set [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on `adapterOas` to print them as `number`.

### Example

For a `Pet` schema with a `status` enum, this config writes `src/gen/types/Pet.ts`:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

```typescript [src/gen/types/Pet.ts]
// excerpt, without JSDoc
export const petStatusEnum = {
  available: 'available',
  pending: 'pending',
  sold: 'sold',
} as const

export type PetStatusEnumKey = (typeof petStatusEnum)[keyof typeof petStatusEnum]

export type Pet = {
  id?: bigint
  name: string
  photoUrls: string[]
  status?: PetStatusEnumKey
}
```

Next, [customize the generated types](../plugin-guides/ts-customization.md).

## Options / Props

Pass these options to `pluginTs()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                              | Default                                        |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------- |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                                             | `{ path: 'types', barrel: { type: 'named' } }` |
| [`enum.type`](#enumtype)                                                  | Representation of each enum.                                                         | `'asConst'`                                    |
| [`enum.constCasing`](#enumconstcasing)                                    | Casing of the `as const` object.                                                     | `'camelCase'`                                  |
| [`enum.typeSuffix`](#enumtypesuffix)                                      | Suffix of the companion type.                                                        | `'Key'`                                        |
| [`enum.keyCasing`](#enumkeycasing)                                        | Casing of enum keys.                                                                 | `'none'`                                       |
| [`syntaxType`](#syntaxtype)                                               | Type aliases or interfaces for object schemas.                                       | `'type'`                                       |
| [`optionalType`](#optionaltype)                                           | How optional properties are written.                                                 | `'questionToken'`                              |
| [`arrayType`](#arraytype)                                                 | `Type[]` or `Array<Type>`.                                                           | `'array'`                                      |
| [`operations`](#operations)                                               | Per-operation type files, or inline types in consumers.                              | `'inline'`                                     |
| [`printer`](#printer)                                                     | Replace the handler for a schema type.                                               | None                                           |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. See [resolver members](#resolver-members). | `resolverTs`                                   |

### Option details

#### enum

How enums are generated and named. `constCasing` and `typeSuffix` apply only to `'asConst'`. `keyCasing` also applies to `'enum'` and `'constEnum'`.

|          |                                                                                       |
| -------- | ------------------------------------------------------------------------------------- |
| Type     | `{ type?, constCasing?, typeSuffix?, keyCasing? }`                                    |
| Required | `false`                                                                               |
| Default  | `{ type: 'asConst', constCasing: 'camelCase', typeSuffix: 'Key', keyCasing: 'none' }` |

##### enum.type

How enums are written.

|          |                                                                      |
| -------- | -------------------------------------------------------------------- |
| Type     | `'asConst' \| 'enum' \| 'constEnum' \| 'literal' \| 'inlineLiteral'` |
| Required | `false`                                                              |
| Default  | `'asConst'`                                                          |

Value `'asConst'`:

Writes an `as const` object and a union type of its values. Bundlers drop the object when nothing uses it.

Value `'enum'`:

Writes a TypeScript `enum`, which emits runtime code.

Value `'constEnum'`:

Writes a `const enum`, inlined at compile time. With `--isolatedModules`, code cannot use it through a `.d.ts` file, such as a published package's types.

Value `'literal'`:

Writes a named union type with no runtime value, such as `export type PetStatus = 'available' | 'pending' | 'sold'`.

Value `'inlineLiteral'`:

Inlines the `'literal'` union of an enum declared on a property. A component enum reached through a `$ref` keeps its named type.

```typescript ['asConst' (default)]
export const petStatus = {
  available: 'available',
  // ...
} as const

export type PetStatusKey = (typeof petStatus)[keyof typeof petStatus]
```

##### enum.constCasing

Casing of the const object when `type` is `'asConst'`.

|          |                               |
| -------- | ----------------------------- |
| Type     | `'camelCase' \| 'pascalCase'` |
| Required | `false`                       |
| Default  | `'camelCase'`                 |

Value `'camelCase'`:

Names the const `petStatus`.

Value `'pascalCase'`:

Names the const `PetStatus`, the same as the schema.

##### enum.typeSuffix

Suffix of the companion type, such as `PetStatusValue` with `'Value'`. The const name never changes. Set `''` with `constCasing: 'pascalCase'` to name both `PetStatus`.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |
| Default  | `'Key'`  |

##### enum.keyCasing

Casing of enum key names.

|          |                                                                                |
| -------- | ------------------------------------------------------------------------------ |
| Type     | `'none' \| 'camelCase' \| 'pascalCase' \| 'snakeCase' \| 'screamingSnakeCase'` |
| Required | `false`                                                                        |
| Default  | `'none'`                                                                       |

Value `'none'`:

Keeps the raw value from the spec.

Value `'camelCase'`:

Writes `enumValue`.

Value `'pascalCase'`:

Writes `EnumValue`.

Value `'snakeCase'`:

Writes `enum_value`.

Value `'screamingSnakeCase'`:

Writes `ENUM_VALUE`.

#### syntaxType

How object schemas are declared.

|          |                         |
| -------- | ----------------------- |
| Type     | `'type' \| 'interface'` |
| Required | `false`                 |
| Default  | `'type'`                |

Value `'type'`:

Writes `export type Pet = { name: string }`.

Value `'interface'`:

Writes `export interface Pet { name: string }`, for consumers that need [declaration merging](https://www.totaltypescript.com/type-vs-interface-which-should-you-use).

#### optionalType

How optional properties are written.

|          |                                                                 |
| -------- | --------------------------------------------------------------- |
| Type     | `'questionToken' \| 'undefined' \| 'questionTokenAndUndefined'` |
| Required | `false`                                                         |
| Default  | `'questionToken'`                                               |

Value `'questionToken'`:

Writes `type?: string`. The property may be missing.

Value `'undefined'`:

Writes `type: string | undefined`. The property must exist but may be `undefined`.

Value `'questionTokenAndUndefined'`:

Writes `type?: string | undefined`. The property may be missing or `undefined`. Use it with `"exactOptionalPropertyTypes": true`.

#### arrayType

Syntax for array types.

|          |                        |
| -------- | ---------------------- |
| Type     | `'array' \| 'generic'` |
| Required | `false`                |
| Default  | `'array'`              |

Value `'array'`:

Writes `tags: string[]`.

Value `'generic'`:

Writes `tags: Array<string>`, which reads better for complex elements.

#### operations

Whether each operation gets a types file, with types such as `AddPetOptions` and `AddPetStatus200`.

|          |                        |
| -------- | ---------------------- |
| Type     | `'export' \| 'inline'` |
| Required | `false`                |
| Default  | `'inline'`             |

Value `'export'`:

Writes one file per operation with its aliases and aggregates, such as `export type AddPetStatus200 = Pet`.

Value `'inline'`:

Writes only the schema types. Consumers such as clients and MSW handlers print operation types inline, such as `Options<{ body: Order; path?: never; query?: never; headers?: never }>`. An enum declared inside an operation becomes a literal union. A single output file (`output: { path: 'types.ts' }`) still exports operation types, because it also holds the schemas.

#### printer

Replaces the handler for a schema type such as `'integer'` or `'date'`. Each handler returns the TypeScript type as a string. `this.transform(node)` prints a nested node, and `this.options` holds the printer options. See the [printer guide](../guides/printers.md).

|          |                              |
| -------- | ---------------------------- |
| Type     | `{ nodes?: PrinterTsNodes }` |
| Required | `false`                      |

> [!WARNING]
> Returning a TypeScript compiler node is deprecated. [Map schema types](../plugin-guides/ts-customization.md#map-schema-types) shows a string handler.

### Resolver members

`resolver` takes one patch or an array of patches, merged over `resolverTs` from left to right. Next to the shared `name`, `file`, and `imports` [members](../reference/plugin-options.md#resolver), `resolverTs` has these members. Each returns the name as a string. `node` is the `OperationNode`, `param` the `ParameterNode`, and `statusCode` the `StatusCode`. For `enum.keyName`, `node` is `{ name?: string | null }`.

| Member               | Arguments                 | Example name                 |
| -------------------- | ------------------------- | ---------------------------- |
| `param.name`         | `(node, param)`           | `'DeletePetPathPetId'`       |
| `param.path`         | `(node, param)`           | `'GetPetByIdPath'`           |
| `param.query`        | `(node, param)`           | `'FindPetsByStatusQuery'`    |
| `param.headers`      | `(node, param)`           | `'DeletePetHeaders'`         |
| `param.cookies`      | `(node, param)`           | `'GetCookiesCookies'`        |
| `response.status`    | `(node, statusCode)`      | `'ListPetsStatus200'`        |
| `response.headers`   | `(node, statusCode)`      | `'ListPetsStatus200Headers'` |
| `response.options`   | `(node)`                  | `'ListPetsOptions'`          |
| `response.responses` | `(node)`                  | `'ListPetsResponses'`        |
| `response.response`  | `(node)`                  | `'ListPetsResponse'`         |
| `response.body`      | `(node)`                  | `'CreatePetBody'`            |
| `enum.keyName`       | `(node, enumTypeSuffix?)` | `'PetStatusKey'`             |

## Notes

- Migration (v4 → v5): `enumType` / `enumTypeSuffix` / `enumKeyCasing` become `type` / `typeSuffix` / `keyCasing` of `enum`. `'asPascalConst'` becomes `{ type: 'asConst', constCasing: 'pascalCase' }`
- Migration (5.11 → 5.20): printer handlers that return TypeScript compiler nodes are deprecated and will be removed in the next major. They still work when `@kubb/parser-ts` and `typescript` 5 or 6 (or `@typescript/typescript6` next to TypeScript 7) are installed; without `@kubb/parser-ts` the build stops with an error. The macro helper is imported as `defineMacro` from `kubb/kit` (was `ast.defineMacro`)
- Migration (v5 → v6): `@kubb/plugin-ts` 6.0.0 is a major release. The default of `operations` changed from `'export'` to `'inline'`, so per-operation type files (`types/pet/AddPet.ts`) and operation types such as `AddPetOptions` / `AddPetResponses` / `GetPetByIdStatus200` are no longer output. Clients, hooks and mocks inline them at the use site. To keep the v5 output, use `pluginTs({ operations: 'export' })`. Kubb `^5.27.1` is required
  - Steps: `npm install --save-dev kubb@latest @kubb/plugin-ts@6` → `npx kubb generate` (the per-operation type files disappear) → `npx tsc --noEmit` (imports of the removed operation types become compile errors) → fix using the table below
  - Impact: imports of operation types (such as `AddPetOptions`) → import the schema type (such as `Pet`) or use `operations: 'export'`. The responses type of `isResponseError<GetPetByIdResponses>(error)` → `operations: 'export'` (inline has no named responses type). The `examples` option of a custom printer → remove it (types no longer carry the `@example` of the whole schema)
  - Changes that still compile: the output is schema types only (a single output file also exports the operation types). When an inlined schema collides with an existing name, it is aliased like `Options2` / `Response2`. An enum declared inside an operation is a literal union in inline mode. Response headers identical to the previous status code are aliased like `ListPetsStatus429Headers = ListPetsStatus200Headers`. The trailing `@type` in property comments (such as `@type integer \| undefined`) is gone, and types no longer carry the `@example` of the whole schema or the response body, only properties do
  - Reference: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/migrate-to-v6
- Migration (5.5.1 → 6.0.12): in 5.6.0, `resolver` accepts an array of patches (merged from left to right). In 5.7.0, plugin-ts removed `typeGenerator` and registers the templates (`typeSchema` / `typeOperation`) with `addTemplate` (the output is the same). In 5.7.1, object type keys that are not identifiers are single-quoted (`{ 'content-type': string }`). In 5.7.2, an `| null` is added to the index signature when the value of `additionalProperties` is nullable. In 5.7.3, a nullable union is `Foo | null` (not `Foo | (null | null)`), a union without members is `never`, `this.base(node)` can be used inside `printer.nodes`, and `resolver.enum.keyName(node)` adds `Key` without a suffix. In 5.7.4, `enumSuffix` is added to inline enums (parameters / response headers) (`FindPetsByStatusStatusEnum`), and a value that appears only inside `not` does not output a runtime enum. In 6.0.6, `additionalProperties` of a single-member `allOf` outputs the referenced schema (not `unknown`). The source is the `@kubb/plugin-ts` CHANGELOG.md (up to 6.0.12)
- Migration (v4 → v5): `contentType` / `paramsCasing` / `generators` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (6.0.12 → 6.0.15): prefix `patternProperties` print template literal keys when `additionalProperties` is `false` (6.0.14, #1731), a discriminated union on a shared enum no longer collapses to `never` (6.0.13, #1728), and Kubb `>=5.27.1` is declared (6.0.13, #1723).
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: With `operations: 'export'`, the generated request input is `*Options` with `body` / `path` / `query` / `headers`. Properties keep the OpenAPI names (`pet_id`, `X-Api-Key`, etc.)
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: The default enum is a const-asserted object plus a `*Key` union type. Inline enum names are scoped to the operation. An open string union keeps completion candidates with `(string & {})`
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: Passing an `output` object replaces the default `barrel: { type: 'named' }` (see plugin-barrel.md)
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: Combining `typeSuffix: ''` with `constCasing: 'pascalCase'` merges the const and the type under the same name `PetStatus`
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: With `operations: 'export'` (the v5 default), when an operation file name collides with a schema file name case-insensitively, an `Operation` suffix is added (operation `point` becomes `PointOperation.ts` and coexists with schema `Point.ts`). `plugin-zod` / `plugin-faker` use the same naming. `'inline'` requires Kubb 5.27.1 or later (6.0.0 changelog: aliases inline imports whose names collide). `param.cookies` and `response.headers` were added to `resolver`
- Carried over from the previous revision of this page (`@kubb/plugin-ts@6.0.12`), not re-checked against the current docs: For customization (resolver prefix, printer schema type mapping, removing descriptions), see [ts-customization](../plugin-guides/ts-customization.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/overview (`packages/plugin-ts/docs/overview.md` of `@kubb/plugin-ts@6.0.15`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/options (`packages/plugin-ts/docs/options.md` of `@kubb/plugin-ts@6.0.15`, retrieved 2026-12-26)

## Related

- [ts-customization](../plugin-guides/ts-customization.md)
- [plugin-barrel](./plugin-barrel.md)
