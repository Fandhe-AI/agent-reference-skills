# Kit: AST

## Signature / Usage

`ast` from `kubb/kit` holds the AST API in one namespace, like `ts.factory` for TypeScript: `ast.factory` builds nodes, `ast.node` walks them, and each other group covers one subject. [Architecture](../guides/ast.md) explains why the AST exists.

### Node tree

An adapter returns one `InputNode`. Every node has a `kind`. A `ref` schema points at a schema in `schemas` instead of copying it.

```mermaid
flowchart TD
  input[InputNode]:::core --> schemas["schemas: SchemaNode[]"]
  input --> operations["operations: OperationNode[]"]
  input --> meta["meta: InputMeta"]
  operations --> parameters["parameters: ParameterNode[]"]
  operations --> requestBody["requestBody: RequestBodyNode"]
  operations --> responses["responses: ResponseNode[]"]
  requestBody --> content["content: ContentNode[]"]
  responses --> content
  schemas --> properties["properties: PropertyNode[]"]
  parameters --> schema["schema: SchemaNode"]
  properties --> schema
  content --> schema
```

A template returns `FileNode`s, a second tree with `sources`, `imports`, and `exports`. Each `SourceNode` holds code nodes: `Text`, `Const`, `Type`, `Function`, `ArrowFunction`, `Jsx`, and `Break`.

Input, operation, schema, parameter, request body, response, and content nodes keep vendor extensions (`x-*` keys) in `extensions`.

#### Schema types

A `SchemaNode` narrows by its `type`. `ast.schema.types` lists every value.

| Family     | Types                                                                                         | Notes                                                                              |
| ---------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Structural | `object`, `array`, `tuple`, `union`, `intersection`, `enum`, `not`                            |                                                                                    |
| Scalar     | `string`, `number`, `integer`, `bigint`, `boolean`, `null`, `any`, `unknown`, `void`, `never` | `integer` prints as `number`.                                                      |
| Special    | `ref`, `date`, `datetime`, `time`, `uuid`, `email`, `url`, `ipv4`, `ipv6`, `blob`             | `blob` is binary data, with `contentMediaType` and `contentEncoding` in `content`. |

### Less common cases

#### Schema search cache

A `cache` passed to `ast.schema.find` reuses answers across schemas. Keep one per predicate and `follow` value.

```typescript [find-cache.ts]
import { ast } from 'kubb/kit'

const dateCache = new WeakMap<ast.SchemaNode, ast.SchemaNode | null>()
ast.schema.find(schema, { follow: ['ref'], cache: dateCache, predicate: (node) => node.type === 'date' })
```

## Options / Props

### `ast.factory`

`ast.factory` builds typed nodes with defaults filled in, instead of object literals.

| Tree       | Factories                                                                                                                                                         |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Input      | `createInput`, `createSchema`, `createOperation`, `createOperations`, `createParameter`, `createProperty`, `createResponse`, `createRequestBody`, `createContent` |
| File       | `createFile`, `createSource`, `createImport`, `createExport`                                                                                                      |
| Code nodes | `createText`, `createConst`, `createType`, `createFunction`, `createArrowFunction`, `createJsx`, `createBreak`                                                    |

```typescript [factory.ts]
import { ast } from 'kubb/kit'

ast.factory.createSchema({ type: 'string', format: 'email' })
// { kind: 'Schema', type: 'string', primitive: 'string', format: 'email' }
```

### `ast.node`

`ast.node` walks a tree with a visitor that has a callback per kind: `input`, `operation`, `schema`, `property`, `parameter`, and `response`. In a plugin, use a [macro](#astmacro) instead of `transform`.

| Helper               | Returns                                     |
| -------------------- | ------------------------------------------- |
| `ast.node.transform` | A new tree with the visitor's replacements  |
| `ast.node.collect`   | The visitor's non-null results, depth-first |
| `ast.node.kinds`     | Every node `kind`, such as `'Schema'`       |
| `ast.node.getText`   | Code node text, joined by newlines          |

| `transform` and `collect` option | Effect                                                                                                          |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| `depth: 'shallow'`               | Skips nested schemas.                                                                                           |
| `parent`                         | The parent the subtree root sees, such as the `InputNode` holding a schema. Nested nodes get their real parent. |

```typescript [node.ts]
import { ast } from 'kubb/kit'

const root = ast.factory.createInput({ schemas: [], operations: [] })
const strict = ast.node.transform(root, {
  schema(node) {
    return node.type === 'object' && node.additionalProperties === undefined ? { ...node, additionalProperties: false } : node
  },
})
```

### `ast.macro`

A macro is a named transform that rewrites nodes before printing. `defineMacro` returns it typed as a `Macro`, and [Macros](../guides/macros.md) shows how to register one.

| Helper                   | Returns                                                                |
| ------------------------ | ---------------------------------------------------------------------- |
| `ast.macro.apply`        | The tree after running the macros                                      |
| `ast.macro.compareOrder` | Compares two `enforce` values for a sort: `'pre'` first, `'post'` last |

| Built-in macro from `kubb/kit`    | Does                                                      |
| --------------------------------- | --------------------------------------------------------- |
| `macroDedupeUnion`                | Drops repeated union members, ignoring the source pointer |
| `macroDiscriminatorEnum(options)` | Turns a discriminator property into an enum of its values |
| `macroEnumName(options)`          | Names an inline enum from its parent and property         |

#### Macro options and callbacks

A macro has the callbacks of an [`ast.node`](#astnode) visitor. `match` returning `false` skips a node. Each callback gets the visitor context, with the node's `parent`, as `this` and as its second argument, and returns a replacement node, or `undefined` or `null` to keep the original.

```typescript [Type definition]
type Macro = {
  name: string
  enforce?: 'pre' | 'post'
  match?: (node: Node) => boolean
  schema?(node: SchemaNode, context): SchemaNode | null | undefined
  operation?(node: OperationNode, context): OperationNode | null | undefined
  // input, property, parameter, response
}
```

### `ast.schema`

| Helper                          | Returns                                                                                                                                                                                                            |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `ast.schema.types`              | Every schema `type`, such as `'string'`                                                                                                                                                                            |
| `ast.schema.narrow`             | The schema typed as a given `type`, or `null`                                                                                                                                                                      |
| `ast.schema.find`               | The first matching schema. `follow: ['ref']` also searches resolved refs. See [Schema search cache](#schema-search-cache).                                                                                         |
| `ast.schema.applyOptionality`   | Marks the schema `optional` if not required, `nullish` if also nullable                                                                                                                                            |
| `ast.schema.findProperties`     | The named properties on an object, resolved ref, or intersection, not a union                                                                                                                                      |
| `ast.schema.getLiterals`        | The literals an enum, resolved ref, or literal union allows                                                                                                                                                        |
| `ast.schema.inferDiscriminator` | The property each member pins to its own literal                                                                                                                                                                   |
| `ast.schema.getEmbeddedJson`    | The schema of JSON inside a string (`contentMediaType` with `contentSchema`)                                                                                                                                       |
| `ast.schema.is`                 | Whether a schema is `binary`, `string`, `text`, `scalar`, `const`, `enumLike`, or `untyped`. `follow: ['ref']` jumps to resolved targets and `['array']` matches when some item does, repeating until a ref cycle. |

```typescript twoslash [schema.ts]
import { ast } from 'kubb/kit'

const root = ast.factory.createInput({ schemas: [], operations: [] })
const dateSchema = ast.schema.find(root, { follow: ['ref'], predicate: (schema) => schema.type === 'date' })
```

### `ast.ref`

| Helper                | Returns                                                                  |
| --------------------- | ------------------------------------------------------------------------ |
| `ast.ref.getName`     | The target name, `targetName` first. Pass the node, not `node.ref`.      |
| `ast.ref.getSchema`   | The schema a ref points at, or the node itself                           |
| `ast.ref.isAlias`     | Whether a ref adds nothing and prints as its target name                 |
| `ast.ref.mergeSchema` | The ref merged with its schema, ref fields such as `description` winning |

`kubb/kit` also exports the name builders `childName` and `enumPropName`.

```typescript [ref.ts]
import { ast } from 'kubb/kit'

ast.ref.isAlias(petRef) // false, the ref adds a description
ast.ref.mergeSchema(petRef).description // 'The owner pet', from the ref
```

### `ast.graph`

`ast.graph` finds unused schemas to drop and circular ones to wrap in a lazy getter.

| Helper                       | Returns                                                                                                                |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `ast.graph.getRefNames`      | Every schema name a node refers to, at any depth                                                                       |
| `ast.graph.getImportedNames` | The ref names a printed schema imports. `{ checks: true }` adds refs inside `conditionals`, `contains`, and `content`. |
| `ast.graph.getUsedNames`     | The schema names operations reach, also through other schemas                                                          |
| `ast.graph.getCircularNames` | The schemas in a circular chain                                                                                        |

### `ast.file`

| Helper                     | Returns                                                                                                                                                              |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ast.file.getNames`        | The names an `ImportNode` or `ExportNode` brings across                                                                                                              |
| `ast.file.getSpace`        | Whether a `SourceNode` is a `'type'` or a `'value'`                                                                                                                  |
| `ast.file.isExported`      | Whether a `SourceNode` is an exported declaration                                                                                                                    |
| `ast.file.getRelativePath` | The `./`- or `../`-prefixed module specifier that imports one file path from another                                                                                 |
| `ast.file.inline`          | Deprecated. `{ files, virtualPaths, problems }`, with virtual-file imports inlined. Give the [parser](./parsers.md) an `inline` function instead. |

### `ast.mediaType` and `ast.http`

| Helper                  | Returns                                                                                |
| ----------------------- | -------------------------------------------------------------------------------------- |
| `ast.mediaType.getBase` | The lowercase media type without parameters, from a media type string or content entry |
| `ast.mediaType.isJson`  | Whether it is `application/json`, `text/json`, or `+json`                              |
| `ast.http.isOperation`  | Whether an operation is HTTP, narrowing it to have `method` and `path`                 |

### Printers

`createPrinter` from `kubb/kit` returns a factory from printer options to a `Printer`. Its `overrides` map replaces the handlers of single schema types, and the `printer.nodes` option of the TypeScript, Zod, Valibot, and Faker plugins fills it, as [Printers](../guides/printers.md) and [Import a custom codec](../plugin-guides/zod-customization.md#import-a-custom-codec) show.

> [!WARNING]
> Pass overrides through `overrides`. Overrides spread into `nodes` hide the original handler from `this.base`.

#### Printer handlers and context

Key the map by schema `type`. Unmapped types keep the built-in handler.

```typescript [Type definition]
type PrinterNodes = Partial<{
  [K in SchemaType]: (this: Context, node: SchemaNodeByType[K], ctx?: Context) => Output | null
}>
```

A handler, and the root `print` override, gets the context as `this` and as an optional second argument for arrow functions: `array: (node, ctx) => ctx!.transform(node.items[0])`. That argument types `options` as `object`, so read typed options from `this.options`.

| `this` member                    | Does                                                                      |
| -------------------------------- | ------------------------------------------------------------------------- |
| `this.transform(node, options?)` | Prints a nested schema with every handler, overrides included             |
| `this.base(node, options?)`      | Runs the replaced built-in handler, to wrap its output                    |
| `this.options`                   | The resolved printer options, such as `arrayType` on `@kubb/plugin-ts`    |
| `this.parent`                    | The schema whose handler called `this.transform`, `undefined` at the root |
| `this.import(node)`              | Declares an import, as an `ast.factory.createImport()` node               |

Options passed to `this.transform` or `this.base` apply over `this.options` to that child only. During a build, a handler can take another plugin's names from [`from()`](./templates.md#from-and-code) and pass each `name.import` to `this.import`, so a printer needs no `resolver` option. Outside a build, such as in a test, `from()` reports `KUBB_NO_CONTEXT`, so wrap the call in `withContext` with a mocked context.

> [!IMPORTANT]
> The built-in templates collect those imports. A custom template must call `printer.drainImports()` after printing.

## Notes

- Migration (5.40 → 5.42): the unused `ast.json` namespace and its `@kubb/ast/json` export were removed (5.41.6, #5007). An enum node can name the referenced enum its values belong to through `memberOf`, and `macroDiscriminatorEnum` takes a `memberOf` option (5.41.0, #4985).
- Migration (5.20 → 5.40): the `ast` helpers that only code-generation plugins use are removed: `ast.auth` (`getRequirements`), `ast.server` (`get`, `groupByName`), and most of `ast.http` (`groupParameters`, `getBaseURL`, `requestBody.getSchema`, `responses.*`, `status.*`); only `ast.http.isOperation` remains. Also gone from the 5.40 page and from the `@kubb/ast` 5.40 type definitions: `ast.graph.containsCircular`, `ast.schema.getNumberBounds`, `ast.mediaType.isStream` (v5.23.0, #4687, breaking for plugins that call them). Each `ast.*` namespace can be imported from its own path, such as `@kubb/ast/http` (#4687). `ast.schema.is(node, kind, { follow })` was added and `ast.schema.isString` is deprecated in favor of `ast.schema.is(node, 'string')` (v5.23.0, #4683); the `@kubb/ast` type definitions still export `isString`. `ast.schema.find` takes `follow: ['ref']`; the `followRefs: true` option of 5.20 is deprecated (the type definitions still accept it). `OperationsNode` was added in v5.24.0 (#4748), and `ast.factory.createOperations` is listed on the 5.40 page. Imports and exports use `names` with `space: 'type' | 'value'`; `name`, `isTypeOnly`, `isNameSpace` and `asAlias` are deprecated (v5.23.4, #4732). `SourceNode` takes `export` and `default` (v5.23.3, #4725); `<File inline>` replaces `inline` on `Const`, `Type` and `Function` (#4728); `ast.file.inline` is deprecated in favor of the `Parser.inline(files)` hook (`reference/deprecations.md`). Vendor extensions (`x-*`) are kept as `extensions` and a binary schema becomes a `BlobSchemaNode` with `content` (v5.23.4, #4734). Printer: handlers and the root `print` override get their context as the second argument (v5.23.2, #4708); `printer.print(node)` and `printer.transform(node)` no longer take options, use `printer.with(options).print(node)` (#4701); `this.transform(node, options)` passes options to one child (v5.23.0, #4686).
- Migration (5.11 → 5.20): the top-level helpers moved into groups (`ast.transform` → `ast.node.transform`, `ast.collect` / `ast.collectSync` → `ast.node.collect`, `ast.narrowSchema` → `ast.schema.narrow`, `ast.findSchema` → `ast.schema.find`, `ast.applyMacros` → `ast.macro.apply`, `ast.inlineFiles` → `ast.file.inline`, `ast.isHttpOperationNode` → `ast.http.isOperation`); the old names are deprecated aliases that Kubb v6 removes (changelog v5.18.6, #4583). The full 5.40 list is in `reference/deprecations.md` (for example `findCircularSchemas` → `ast.graph.getCircularNames`, `extractRefName` → `ast.ref.getName`, `nodeKinds` → `ast.node.kinds`). `ast.createPrinter` and `ast.defineMacro` are `createPrinter` and `defineMacro` from `kubb/kit`.
- Source: https://kubb.dev/docs/5.x/reference/kit/ast (`docs/5.x/reference/kit/ast.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Templates](./templates.md)
- [Generators](./generators.md)
- [Adapters](./adapters.md)
- [Parsers](./parsers.md)
