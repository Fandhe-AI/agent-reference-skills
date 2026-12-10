# @kubb/plugin-zod

A plugin that generates Zod validation schemas from OpenAPI schemas. Zod v3 support was dropped in v5, and only `zod@^4` is supported (based on the plugin-zod 5.14.0 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-zod
npm install zod
```

No other plugins are needed. Install `zod` v4 in the consuming app (4.5 or later for `compile`, 4.6 or later for `typeGuards`). `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client` use these schemas when the `validator` option is set. `kubb add` / `kubb init` / `kubb update` add `zod` to `package.json` if missing (5.13.10, only when `kubb` is updated).

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginZod({ inferred: true })],
})
```

## Options / Props

The `version` option was removed (Zod v4 only). `typed` was replaced by `inferred: true` (`inferred: 'codec'` was added in 5.x). `dateType` / `unknownType` / `emptySchemaType` moved to `adapterOas`. `mapper` / `operations` / `wrapOutput` were removed and merged into `resolver` / `macros` / `printer`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'zod', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path |
| `importPath` | `string` | `mini ? 'zod/mini' : 'zod'` | Module that `z` is imported from. `'zod'` / `'zod/mini'` use `import * as z`, and a custom one uses `import { z }` (a named export is required) |
| `inferred` | `boolean \| 'codec' \| 'direction'` | `false` | Export a type alias next to each schema (PascalCase name + `SchemaType`). `true` uses `z.infer<typeof schema>` for all schemas, and `'codec'` uses `z.input<>` for request schemas (body / params) and `z.output<>` for response schemas (so clients / query hooks can get operation types without `@kubb/plugin-ts` when using codecs; `'direction'` is a deprecated name for `'codec'`). It also outputs a `ResponsesSchema` per operation and the inferred types |
| `coercion` | `boolean \| { dates?: boolean, strings?: boolean, numbers?: boolean }` | `false` | Type coercion with `z.coerce`. Even with `false`, `format: int64` (`bigint` type, the adapter default) is `z.coerce.bigint().pipe(z.int64())` (`z.int()` with the adapter's `integerType: 'number'`) |
| `guidType` | `'uuid' \| 'guid'` | `'uuid'` | Validator for `format: uuid` (`z.uuid()` / the looser `z.guid()`) |
| `regexType` | `'literal' \| 'constructor'` | `'literal'` | How an OpenAPI `pattern` is expressed (`.regex(/.../)` / `.regex(new RegExp('...'))`) |
| `oneOfType` | `'union' \| 'xor'` | `'union'` | How a `oneOf` without a discriminator is validated. `'union'` is `z.union([...])` (inline object members are strict objects, and extra keys are errors even if the spec allows them. For `oneOf: [{ required: [a] }, { required: [b] }]`, where every member only lists `required` keys, the members stay open and a `refine` on the raw input requires the keys of exactly one member. When they sit next to inline properties of the same schema or `allOf`, they also stay open and that check is not added), and `'xor'` is `z.xor([...])` (exactly one member matches, Zod 4.2 or later). A `oneOf` with a discriminator whose members are all objects is `z.discriminatedUnion(...)`, and `anyOf` is always `z.union(...)` |
| `compile` | `boolean \| { strict?: boolean }` | `false` | Wrap schemas with `z.compile(...)` to turn them into validation code (Zod 4.5 or later). `true` falls back to the interpreter for parts that cannot be compiled, and `{ strict: true }` makes Zod throw (except for schemas that Kubb leaves uncompiled). Circular references (`z.lazy`) and bare `$ref` response aliases that do not add their own runtime metadata with `meta: 'schema'` are left uncompiled (an alias such as `petSchema.describe('A pet')` is compiled). Coerced fields (including `int64`) run in Zod's interpreter |
| `mini` | `boolean` | `false` | Generate Zod Mini schemas (beta). The default of `importPath` becomes `'zod/mini'` |
| `typeGuards` | `boolean \| { is?: boolean, assert?: boolean }` | `false` | Generate `is*` type guards and `assert*` assertions (Zod 4.6 or later; the object form disables each separately, and both default to `true`, so `{ assert: false }` generates only `is*`). Both narrow to `z.input<typeof schema>` (the value before defaults / transforms run). Call `parse` if you need the output type |
| `meta` | `MetaPlacement \| { title?, description?, deprecated?, examples?: MetaPlacement }` | `'jsdoc'` | Where the `title` / `description` / `deprecated` / `examples` of a schema are output. `MetaPlacement` is `'schema'` (`.meta({ … })`; `.describe('…')` for description only; with `mini`, `.check(z.meta({ … }))` / `.check(z.describe('…'))`, Zod 4.1.13 or later), `'jsdoc'` (JSDoc above the schema const and each object property, with `@deprecated` / `@example`), `['jsdoc', 'schema']` (both), or `false` (output nothing). An object specifies it per field, and omitted fields keep the default. A `$ref` schema const gets only the metadata attached next to the `$ref` (such as the description of a request body) |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverZod>` | `resolverZod` | Customize generated names and file paths (formerly `transformers.name`). One patch or an array of patches (merged into `resolverZod` from left to right). For the members, see "Resolver members" below |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |
| `printer` | `{ nodes?: PrinterZodNodes \| PrinterZodMiniNodes }` | None | Replace the handler per schema kind (formerly `wrapOutput`). `this.base(node)` gives the default output and `this.transform(node)` recurses |

### Resolver members

In addition to the common `resolver` members, `resolverZod` has the following members (confirmed to match the `.d.ts`).

- `schema`: `typeName(name)` / `type(name)` / `inputName(name)` / `inputTypeName(name)` / `isName(name)` / `assertName(name)`
- `param`: `name` / `path` / `query` / `headers` / `cookies` (each is `(node, param) => string`)
- `response`: `status(node, statusCode)` / `headers(node, statusCode)` / `body(node)` / `responses(node)` / `response(node)` / `error(node)` / `options(node)`

### meta example (`meta: 'schema'`)

```typescript
export const petSchema = z.object({
  name: z.string().meta({ description: 'The pet name.', examples: ['Rex'] }),
}).meta({ title: 'Pet', description: 'A pet in the store.', deprecated: true })
```

### coercion example

```typescript
// true: z.coerce.string(), z.coerce.number(), z.coerce.date()
// { numbers: true, strings: false }: z.string(), z.coerce.number()
```

### mini mode example (beta)

```typescript
import { z } from 'zod/mini'
z.optional(z.string())
z.nullable(z.number())
z.array(z.string()).check(z.minLength(1), z.maxLength(10))
```

## Notes

- Migration (v4 → v5): `typed: true` becomes `inferred: true`. Inferred type names end with `Type` (`PetSchema` → `PetSchemaType`)
- Migration (v4 → v5): response schemas get `Status<code>` (`listPets200Schema` → `listPetsStatus200Schema`)
- Migration (v4 → v5): `wrapOutput` is replaced by a printer override. `operations` was removed (a custom plugin is needed to rebuild the operation / path maps)
- Migration (v4 → v5): the output uses Zod 4 chained calls. With `mini: true`, it uses functional wrappers. Getters are used only for circular references
- `coercion.dates` converts only `Date` type fields (the adapter's `dateType: 'date'`). It does not convert ISO string fields or `format: time` (because `new Date()` cannot parse a bare `HH:mm:ss`)
- Printer handlers can read `this.options.direction` (`'decode'` for responses and `'encode'` for request bodies and parameters). When the expression differs per direction, `${name}InputSchema` is also output
- `coercion.numbers` converts number / integer fields and enums that have a numeric `format` (such as `type: integer, format: int32`; other enums are not covered). When such an enum is the discriminator of a `oneOf`, it becomes `z.union` instead of `z.discriminatedUnion`. An integer of `number` type becomes `z.coerce.number().int()` (`z.coerce.number().check(z.int())` in Zod Mini), and `format: int32` / `uint32` keep the range check with `.min()` / `.max()`. An `int64` of `bigint` type stays `z.coerce.bigint().pipe(z.int64())`. `coercion.strings` replaces the validators for `base64` / `base64url` / `jwt` / `ulid` / `iban` / `duration` / `hostname` with `z.coerce.string()` (the validators for `email` / `uri` / `uuid` / `ipv4` / `ipv6` are kept)
- `z.compile` cannot compile `z.coerce` and `z.xor`. With `strict: true`, schemas that contain them (and unions that contain them, and schemas that reach a cycle through `$ref`) are left uncompiled (to avoid `ZodCompileUnsupportedError`). An object / array that contains coerce is compiled, and only the coerced fields run in the interpreter. An `int64` with `bigint` type is always coerced, so to compile an `int64` schema, set the adapter's [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype)
- `param.cookies` and `response.headers` were added to `resolver`
- Migration (5.9.1 → 5.14.0): in 5.10.0, the `description` of each schema is output as JSDoc above the const (with `@deprecated`), and the group schemas for `path` / `query` / `headers` / `cookies` of an operation reference single-parameter schemas. In 5.10.0, `format: int64` / `uint64` become `z.coerce.bigint().pipe(z.int64())` / `.pipe(z.uint64())` (it is a `ZodPipe`, so additional checks are chained inside the pipe), `minimum` / `maximum` become `BigInt('…')`, and `int8` / `int16` / `uint8` / `uint16` also get range checks. In 5.11.0, `resolver` accepts an array of patches. In 5.11.2, custom adapters other than `adapterOas` are allowed, and the printer's `dateType` option was removed (it reads the `offset` / `local` flags of the `datetime` node). In 5.12.0, `zodGenerator` was removed and the `zodSchema` / `zodOperation` templates are registered with `addTemplate`. In 5.13.0, `not` is validated (a `refine` is added; with `mini: true`, `date-time` is `z.iso.datetime()`), a `pattern` that cannot be compiled gives `KUBB_INVALID_SPEC`, and a property in `allOf` with no common enum value is `z.never()`. In 5.13.6, `is*` / `assert*` narrow to `z.input`, a `prefixItems` tuple whose `maxItems` matches its length is closed, and `additionalProperties` of a single-member `allOf` outputs the referenced schema. In 5.14.0, the `meta` option was added (the default `'jsdoc'` outputs `title`, examples move from `.meta({ examples })` to `@example` lines, and JSDoc and `.describe()` are no longer duplicated), required-only `oneOf` members stay open, and inherited keys (such as `toString`) are checked as own keys. Kubb `^5.27.1` is required (5.13.2) (`@kubb/plugin-zod` CHANGELOG.md)
- Migration (5.11 → 5.20): `format: int64` now prints `z.coerce.bigint()` (was `z.bigint()`); `format: byte` / `binary` now print `z.instanceof(Blob)` and `format: base64` stays `z.base64()`; `regexType: 'constructor'` prints `new RegExp("...")` with double quotes; `inferred: 'codec'` is new, and with `inferred: true` a request type is the encoded type (for example a string, not `Temporal.PlainTime`)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/options, https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion and https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/compiled-schemas (`@kubb/plugin-zod@5.14.0`, `packages/plugin-zod/docs/**` and `.d.ts` at tag `@kubb/plugin-zod@5.14.0` (commit `69c46d7`) of `kubb-labs/plugins`, retrieved 2026-12-10). The details of coercion / compile / inferred / format mapping are in the new upstream guides (`guides/coercion` / `compiled-schemas` / `inferred-types` / `format-mappings`), but this skill has no pages for them
- For customization details, see zod-customization (Encode custom types) in plugin-guides

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [zod-customization](../plugin-guides/zod-customization.md)
