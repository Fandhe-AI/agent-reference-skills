# @kubb/plugin-zod

## Signature / Usage

The Zod plugin generates a Zod v4 schema for every schema in your OpenAPI spec, plus the parameter, request, and response schemas of each operation. Client plugins such as `@kubb/plugin-fetch` validate with these schemas when you set their `validator` option to `'zod'`.

### Setup

- No other plugins are needed.
- Install `zod` v4 in the app that uses the generated code. Some options need a later minor:

| Option                       | Needs               |
| ---------------------------- | ------------------- |
| `meta: 'schema'` with `mini` | Zod 4.1.13 or later |
| `oneOfType: 'xor'`           | Zod 4.2 or later    |
| `compile`                    | Zod 4.5 or later    |
| `typeGuards`                 | Zod 4.6 or later    |

### Options worth knowing

| Option                                                                              | Default   | What it does                                                                  |
| ----------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------------------- |
| [`inferred`](#inferred)     | `false`   | Adds a `z.infer` type next to each schema, so you can skip `@kubb/plugin-ts`. |
| [`mini`](#mini)             | `false`   | Beta. Generates Zod Mini schemas for smaller bundles.                         |
| [`coercion`](#coercion)     | `false`   | Coerces input, such as query strings, before validation.                      |
| [`oneOfType`](#oneoftype)   | `'union'` | Validates a `oneOf` with `z.union` or `z.xor`.                                |
| [`typeGuards`](#typeguards) | `false`   | Adds `is*` type guards and `assert*` assertions.                              |
| [`compile`](#compile)       | `false`   | Wraps schemas in `z.compile` for faster validation.                           |

### Example

This config writes `src/gen/zod/petSchema.ts` for the `Pet` schema:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginZod({ inferred: true })],
})
```

```typescript [src/gen/zod/petSchema.ts]
export const petSchema = z.object({
  id: z.int(),
  name: z.string(),
  // ...
})

export type PetSchemaType = z.infer<typeof petSchema>
```

Next, [customize the generated schemas](../plugin-guides/zod-customization.md).

## Options / Props

Pass these options to `pluginZod()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                              | Default                                      |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------- |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                                             | `{ path: 'zod', barrel: { type: 'named' } }` |
| [`importPath`](#importpath)                                               | Module the generated files import `z` from.                                          | `'zod'`, or `'zod/mini'` with `mini`         |
| [`inferred`](#inferred)                                                   | Export a type next to each schema.                                                   | `false`                                      |
| [`coercion`](#coercion)                                                   | Coerce input before validation.                                                      | `false`                                      |
| [`guidType`](#guidtype)                                                   | Validator for `format: uuid`.                                                        | `'uuid'`                                     |
| [`regexType`](#regextype)                                                 | How an OpenAPI `pattern` is written.                                                 | `'literal'`                                  |
| [`oneOfType`](#oneoftype)                                                 | How a `oneOf` is validated.                                                          | `'union'`                                    |
| [`compile`](#compile)                                                     | Wrap schemas in `z.compile` for fast-path validation.                                | `false`                                      |
| [`meta`](#meta)                                                           | Print `title`, `description`, `deprecated`, `examples` as JSDoc, `.meta()`, or both. | `'jsdoc'`                                    |
| [`mini`](#mini)                                                           | Generate Zod Mini schemas.                                                           | `false`                                      |
| [`typeGuards`](#typeguards)                                               | Generate `is*` type guards and `assert*` assertions.                                 | `false`                                      |
| [`printer`](#printer)                                                     | Replace the handler for a schema type.                                               | None                                         |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. See [resolver members](#resolver-members). | `resolverZod`                                |

### Option details

#### importPath

Module the generated files import `z` from, such as your own module that re-exports Zod. `'zod'` and `'zod/mini'` are imported as `import * as z`. Any other module is imported as `import { z }`, so export `z` by name.

|          |                                 |
| -------- | ------------------------------- |
| Type     | `'zod' \| 'zod/mini' \| string` |
| Required | `false`                         |
| Default  | `mini ? 'zod/mini' : 'zod'`     |

#### inferred

Exports a type next to each schema, so you can skip `@kubb/plugin-ts`.

|          |                                     |
| -------- | ----------------------------------- |
| Type     | `boolean \| 'codec' \| 'direction'` |
| Required | `false`                             |
| Default  | `false`                             |

Value `true`:

Writes `z.infer<typeof schema>` for every schema.

Value `'codec'`:

Writes `z.input` for request schemas and `z.output` for response schemas, for codecs. See [Type codecs on each side](../plugin-guides/zod-inferred-types.md#type-codecs-on-each-side).

Value `'direction'`:

Deprecated name for `'codec'`.

> [!WARNING]
> With `'codec'`, set `validator: { request: 'zod', params: 'zod' }` in [`@kubb/plugin-fetch`](./plugin-fetch.md#validator) or [`@kubb/plugin-axios`](./plugin-axios.md#validator), or the client sends the domain value unencoded.

#### coercion

Wraps schemas in `z.coerce` to convert input, such as form data and query params, before validation. Coerced fields lose some format checks, such as `jwt`. See [Coerce input with Zod](../plugin-guides/zod-coercion.md).

|          |                                                                        |
| -------- | ---------------------------------------------------------------------- |
| Type     | `boolean \| { dates?: boolean, strings?: boolean, numbers?: boolean }` |
| Required | `false`                                                                |
| Default  | `false`                                                                |

Value `false`:

No coercion, except `format: int64` fields, which use `z.coerce.bigint().pipe(z.int64())` with the adapter's default `integerType: 'bigint'`.

Value `true`:

Coerces strings, numbers, and dates.

Value `{ dates?, strings?, numbers? }`:

Coerces only the primitives you pick.

#### guidType

Validator for `format: uuid`.

|          |                    |
| -------- | ------------------ |
| Type     | `'uuid' \| 'guid'` |
| Required | `false`            |
| Default  | `'uuid'`           |

Value `'uuid'`:

Writes `z.uuid()`, for an RFC 4122 UUID.

Value `'guid'`:

Writes `z.guid()`, which also accepts Microsoft-style GUIDs.

#### regexType

How an OpenAPI `pattern` is written inside `.regex(...)`. Use `'constructor'` when a regex literal breaks your build or you need a string pattern.

|          |                              |
| -------- | ---------------------------- |
| Type     | `'literal' \| 'constructor'` |
| Required | `false`                      |
| Default  | `'literal'`                  |

Value `'literal'`:

Writes `.regex(/^[a-z]+$/)`.

Value `'constructor'`:

Writes `.regex(new RegExp("^[a-z]+$"))`.

#### oneOfType

How a `oneOf` without a discriminator is validated.

|          |                    |
| -------- | ------------------ |
| Type     | `'union' \| 'xor'` |
| Required | `false`            |
| Default  | `'union'`          |

Value `'union'`:

Writes `z.union([...])` with strict object members, so extra keys fail, even keys the spec allows. When every member only lists `required` keys, such as `oneOf: [{ required: [a] }, { required: [b] }]`, the members stay open and a `refine` on the raw input requires the keys of exactly one. Next to inline properties, in the same schema or an `allOf`, the members stay open without that check.

Value `'xor'`:

Writes `z.xor([...])`, which passes only when exactly one member matches, so values may carry extra keys. Needs Zod 4.2 or later.

#### compile

Wraps schemas in `z.compile(...)`, which generates validation code instead of interpreting the schema on each call. Needs Zod 4.5 or later. Circular schemas and coerced fields, `int64` included, stay on the interpreter. See [Compile Zod schemas](../plugin-guides/zod-compiled-schemas.md).

|          |                                   |
| -------- | --------------------------------- |
| Type     | `boolean \| { strict?: boolean }` |
| Required | `false`                           |
| Default  | `false`                           |

Value `true`:

Compiles schemas. Parts that cannot compile fall back to the interpreter.

Value `{ strict: true }`:

Zod throws when a part cannot be compiled, except in schemas Kubb leaves uncompiled.

#### meta

Where a schema's `title`, `description`, `deprecated` and `examples` are printed. Pass one placement for every field, or an object such as `{ description: ['jsdoc', 'schema'] }` with a placement per field. A field the object leaves out keeps its default.

|          |                                                                                    |
| -------- | ---------------------------------------------------------------------------------- |
| Type     | `MetaPlacement \| { title?, description?, deprecated?, examples?: MetaPlacement }` |
| Required | `false`                                                                            |
| Default  | `'jsdoc'`                                                                          |

Value `'schema'`:

Zod metadata, `.meta({ … })`, which `z.toJSONSchema()` and `schema.description` read at runtime. All `'schema'` fields of a schema share one `.meta()` call, and a description on its own prints as the shorter `.describe('…')`. With `mini`, it prints `.check(z.meta({ … }))` or `.check(z.describe('…'))`, which need Zod 4.1.13 or later.

Value `'jsdoc'`:

A JSDoc comment above the schema const and above each object property, which editors show on hover. `title` and `description` print as text lines, `deprecated` as `@deprecated`, and each example as an `@example` line.

Value `['jsdoc', 'schema']`:

Both.

Value `false`:

Neither. `meta: false` leaves out all metadata.

| Placement             | Prints                                                                                                                                                                                                                                                                         |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `'jsdoc'`             | A JSDoc comment above the schema const and each object property, which editors show on hover: text lines, `@deprecated`, and one `@example` per example.                                                                                                                       |
| `'schema'`            | Zod metadata that `z.toJSONSchema()` and `schema.description` read at runtime, in one `.meta({ … })` call per schema, or `.describe('…')` for a lone description. With `mini`, it prints `.check(z.meta({ … }))` or `.check(z.describe('…'))`, which need Zod 4.1.13 or later. |
| `['jsdoc', 'schema']` | Both.                                                                                                                                                                                                                                                                          |
| `false`               | Nothing.                                                                                                                                                                                                                                                                       |

A `$ref` schema const prints only the metadata set beside the `$ref`, such as a request body's description. The referenced schema keeps its own metadata.

#### mini

Beta. Generates [Zod Mini](https://zod.dev/packages/mini) schemas, which use functions instead of method chains so bundlers can drop unused validators: `z.string().optional()` becomes `z.optional(z.string())`. Sets the `importPath` default to `'zod/mini'`.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

#### typeGuards

Generates `is<Schema>` type guards and `assert<Schema>` assertions with Zod's `validate` API. Needs Zod 4.6 or later. Both narrow to `z.input`, the value before defaults and transforms run, so call `parse` for the output type.

|          |                                                 |
| -------- | ----------------------------------------------- |
| Type     | `boolean \| { is?: boolean, assert?: boolean }` |
| Required | `false`                                         |
| Default  | `false`                                         |

Value `true`:

Writes both `is<Schema>` and `assert<Schema>`.

Value `{ is?, assert? }`:

Both default to `true`, so `{ assert: false }` writes only the `is*` guards.

```typescript
export const isPet = (data: unknown): data is z.input<typeof petSchema> => petSchema.validate(data)
```

#### printer

Replaces the handler for a schema type such as `'integer'`. Each handler returns the Zod expression as a string, in Zod Mini syntax when `mini` is `true`. `this.base(node)` returns the built-in output, and `this.transform(node)` recurses into nested nodes. See the [printer guide](../guides/printers.md).

|          |                                                      |
| -------- | ---------------------------------------------------- |
| Type     | `{ nodes?: PrinterZodNodes \| PrinterZodMiniNodes }` |
| Required | `false`                                              |

To convert requests and responses differently, branch on `this.options.direction`, as in [Encode custom types](../plugin-guides/zod-customization.md#encode-custom-types).

### Resolver members

`resolver` takes one patch or an array of patches, merged over `resolverZod` from left to right. Besides the shared members of [`resolver`](../reference/plugin-options.md#resolver), `resolverZod` has these:

```text
type ResolverZodPatch = {
  // (name: string) => string
  schema?: { typeName?, type?, inputName?, inputTypeName?, isName?, assertName? }
  // (node: OperationNode, param: ParameterNode) => string
  param?: { name?, path?, query?, headers?, cookies? }
  // (node: OperationNode, statusCode: StatusCode) => string for status and headers,
  // (node: OperationNode) => string for the rest
  response?: { status?, headers?, body?, responses?, response?, error?, options? }
}
```

### Format and type mappings

Each OpenAPI format maps to a Zod v4 call, such as `format: email` to `z.email()`. See [Zod validators for OpenAPI formats](../plugin-guides/zod-format-mappings.md).

## Notes

- Migration (v4 → v5): `typed: true` becomes `inferred: true`. Inferred type names end with `Type` (`PetSchema` → `PetSchemaType`)
- Migration (v4 → v5): response schemas get `Status<code>` (`listPets200Schema` → `listPetsStatus200Schema`)
- Migration (v4 → v5): `wrapOutput` is replaced by a printer override. `operations` was removed (a custom plugin is needed to rebuild the operation / path maps)
- Migration (v4 → v5): the output uses Zod 4 chained calls. With `mini: true`, it uses functional wrappers. Getters are used only for circular references
- Migration (5.9.1 → 5.14.0): in 5.10.0, the `description` of each schema is output as JSDoc above the const (with `@deprecated`), and the group schemas for `path` / `query` / `headers` / `cookies` of an operation reference single-parameter schemas. In 5.10.0, `format: int64` / `uint64` become `z.coerce.bigint().pipe(z.int64())` / `.pipe(z.uint64())` (it is a `ZodPipe`, so additional checks are chained inside the pipe), `minimum` / `maximum` become `BigInt('…')`, and `int8` / `int16` / `uint8` / `uint16` also get range checks. In 5.11.0, `resolver` accepts an array of patches. In 5.11.2, custom adapters other than `adapterOas` are allowed, and the printer's `dateType` option was removed (it reads the `offset` / `local` flags of the `datetime` node). In 5.12.0, `zodGenerator` was removed and the `zodSchema` / `zodOperation` templates are registered with `addTemplate`. In 5.13.0, `not` is validated (a `refine` is added; with `mini: true`, `date-time` is `z.iso.datetime()`), a `pattern` that cannot be compiled gives `KUBB_INVALID_SPEC`, and a property in `allOf` with no common enum value is `z.never()`. In 5.13.6, `is*` / `assert*` narrow to `z.input`, a `prefixItems` tuple whose `maxItems` matches its length is closed, and `additionalProperties` of a single-member `allOf` outputs the referenced schema. In 5.14.0, the `meta` option was added (the default `'jsdoc'` outputs `title`, examples move from `.meta({ examples })` to `@example` lines, and JSDoc and `.describe()` are no longer duplicated), required-only `oneOf` members stay open, and inherited keys (such as `toString`) are checked as own keys. Kubb `^5.27.1` is required (5.13.2) (`@kubb/plugin-zod` CHANGELOG.md)
- Migration (5.11 → 5.20): `format: int64` now prints `z.coerce.bigint()` (was `z.bigint()`); `format: byte` / `binary` now print `z.instanceof(Blob)` and `format: base64` stays `z.base64()`; `regexType: 'constructor'` prints `new RegExp("...")` with double quotes; `inferred: 'codec'` is new, and with `inferred: true` a request type is the encoded type (for example a string, not `Temporal.PlainTime`)
- Migration (v4 → v5): The `version` option was removed (Zod v4 only). `mapper` / `operations` / `wrapOutput` were removed and merged into `resolver` / `macros` / `printer`.
- Migration (5.14.0 → 5.14.4): the CHANGELOG records no option change for this plugin (dependency and Kubb updates, docs).
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: `coercion.dates` converts only `Date` type fields (the adapter's `dateType: 'date'`). It does not convert ISO string fields or `format: time` (because `new Date()` cannot parse a bare `HH:mm:ss`)
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: Printer handlers can read `this.options.direction` (`'decode'` for responses and `'encode'` for request bodies and parameters). When the expression differs per direction, `${name}InputSchema` is also output
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: `coercion.numbers` converts number / integer fields and enums that have a numeric `format` (such as `type: integer, format: int32`; other enums are not covered). When such an enum is the discriminator of a `oneOf`, it becomes `z.union` instead of `z.discriminatedUnion`. An integer of `number` type becomes `z.coerce.number().int()` (`z.coerce.number().check(z.int())` in Zod Mini), and `format: int32` / `uint32` keep the range check with `.min()` / `.max()`. An `int64` of `bigint` type stays `z.coerce.bigint().pipe(z.int64())`. `coercion.strings` replaces the validators for `base64` / `base64url` / `jwt` / `ulid` / `iban` / `duration` / `hostname` with `z.coerce.string()` (the validators for `email` / `uri` / `uuid` / `ipv4` / `ipv6` are kept)
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: `z.compile` cannot compile `z.coerce` and `z.xor`. With `strict: true`, schemas that contain them (and unions that contain them, and schemas that reach a cycle through `$ref`) are left uncompiled (to avoid `ZodCompileUnsupportedError`). An object / array that contains coerce is compiled, and only the coerced fields run in the interpreter. An `int64` with `bigint` type is always coerced, so to compile an `int64` schema, set the adapter's [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype)
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: `param.cookies` and `response.headers` were added to `resolver`
- Carried over from the previous revision of this page (`@kubb/plugin-zod@5.14.0`), not re-checked against the current docs: For customization details, see zod-customization (Encode custom types) in plugin-guides
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/overview (`packages/plugin-zod/docs/overview.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/options (`packages/plugin-zod/docs/options.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [zod-customization](../plugin-guides/zod-customization.md)
