# @kubb/plugin-ts

A plugin that generates TypeScript types and interfaces from OpenAPI schemas.

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-ts
```

### Configuration example

For a `Pet` schema (with a `status` enum), this config writes `src/gen/types/Pet.ts`.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

```typescript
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

## Options / Props

`enumType` / `enumSuffix` / `enumTypeSuffix` / `enumKeyCasing` were merged into a single `enum` object. `dateType` / `integerType` / `unknownType` / `emptySchemaType` moved to `adapterOas`. `contentType` / `paramsCasing` / `generators` were removed, and `transformers.name` was replaced by `resolver` (v4 → v5).

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'types', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path (requires `output.mode: 'directory'`) |
| `enum` | `{ type?, constCasing?, typeSuffix?, keyCasing? }` | `{ type: 'asConst', constCasing: 'camelCase', typeSuffix: 'Key', keyCasing: 'none' }` | Specifies the enum representation and casing together. `type`: `'asConst' \| 'enum' \| 'constEnum' \| 'literal' \| 'inlineLiteral'` (`'inlineLiteral'` inlines an enum on a property at its use site; a component enum referenced by `$ref` stays a named type), `constCasing`: `'camelCase' \| 'pascalCase'` (`asConst` only), `typeSuffix`: suffix of the helper type for `asConst` (`''` omits it), `keyCasing`: `'none' \| 'camelCase' \| 'pascalCase' \| 'snakeCase' \| 'screamingSnakeCase'` |
| `syntaxType` | `'type' \| 'interface'` | `'type'` | Output object schemas as a type alias or an interface |
| `optionalType` | `'questionToken' \| 'undefined' \| 'questionTokenAndUndefined'` | `'questionToken'` | Notation for optional fields |
| `arrayType` | `'array' \| 'generic'` | `'array'` | Array syntax (`Type[]` vs `Array<Type>`) |
| `operations` | `'export' \| 'inline'` | `'inline'` | Whether to output per-operation type files (`AddPetOptions` / `AddPetResponses` / `AddPetStatus200` / `AddPetPath`, etc.; response `headers` are `ListPetsStatus200Headers` and cookies are `ListPetsCookies`) (`'export'`), or only schema types that the consumers inline (`'inline'`, the default since 6.0.0). When the output is a single file (`output: { path: 'types.ts' }`), the schemas are in the same file, so the operation types are also exported |
| `include` | `Array<Include>` | None | Filter to narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Filter to exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverTs>` | `resolverTs` | Customize generated names and file paths (formerly `transformers.name`). One patch or an array of patches (merged into `resolverTs` from left to right). Omitted members keep the default. For the members, see "Resolver members" below |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |
| `printer` | `{ nodes?: PrinterTsNodes }` | None | Replace the handler per schema kind. Each handler returns the TypeScript type as a string (handlers that return compiler nodes are deprecated) |

### Resolver members

In addition to the common `resolver` members `name` / `file` / `imports`, `resolverTs` has the following members (confirmed to match `ResolverTs` in the `.d.ts`).

| Member | Example |
|---------|-----|
| `param.name(node, param)` | `'DeletePetPathPetId'` |
| `param.path(node, param)` | `'GetPetByIdPath'` |
| `param.query(node, param)` | `'FindPetsByStatusQuery'` |
| `param.headers(node, param)` | `'DeletePetHeaders'` |
| `param.cookies(node, param)` | `'GetCookiesCookies'` |
| `response.status(node, statusCode)` | `'ListPetsStatus200'` |
| `response.headers(node, statusCode)` | `'ListPetsStatus200Headers'` |
| `response.options(node)` | `'ListPetsOptions'` |
| `response.responses(node)` | `'ListPetsResponses'` |
| `response.response(node)` | `'ListPetsResponse'` |
| `response.body(node)` | `'CreatePetBody'` |
| `enum.keyName(node, enumTypeSuffix?)` | `'PetStatusKey'` |

## Notes

- Migration (v4 → v5): `enumType` / `enumTypeSuffix` / `enumKeyCasing` become `type` / `typeSuffix` / `keyCasing` of `enum`. `'asPascalConst'` becomes `{ type: 'asConst', constCasing: 'pascalCase' }`
- With `operations: 'export'`, the generated request input is `*Options` with `body` / `path` / `query` / `headers`. Properties keep the OpenAPI names (`pet_id`, `X-Api-Key`, etc.)
- The default enum is a const-asserted object plus a `*Key` union type. Inline enum names are scoped to the operation. An open string union keeps completion candidates with `(string & {})`
- Passing an `output` object replaces the default `barrel: { type: 'named' }` (see plugin-barrel.md)
- Combining `typeSuffix: ''` with `constCasing: 'pascalCase'` merges the const and the type under the same name `PetStatus`
- With `operations: 'export'` (the v5 default), when an operation file name collides with a schema file name case-insensitively, an `Operation` suffix is added (operation `point` becomes `PointOperation.ts` and coexists with schema `Point.ts`). `plugin-zod` / `plugin-faker` use the same naming. `'inline'` requires Kubb 5.27.1 or later (6.0.0 changelog: aliases inline imports whose names collide). `param.cookies` and `response.headers` were added to `resolver`
- Migration (5.11 → 5.20): printer handlers that return TypeScript compiler nodes are deprecated and will be removed in the next major. They still work when `@kubb/parser-ts` and `typescript` 5 or 6 (or `@typescript/typescript6` next to TypeScript 7) are installed; without `@kubb/parser-ts` the build stops with an error. The macro helper is imported as `defineMacro` from `kubb/kit` (was `ast.defineMacro`)
- Migration (v5 → v6): `@kubb/plugin-ts` 6.0.0 is a major release. The default of `operations` changed from `'export'` to `'inline'`, so per-operation type files (`types/pet/AddPet.ts`) and operation types such as `AddPetOptions` / `AddPetResponses` / `GetPetByIdStatus200` are no longer output. Clients, hooks and mocks inline them at the use site. To keep the v5 output, use `pluginTs({ operations: 'export' })`. Kubb `^5.27.1` is required
  - Steps: `npm install --save-dev kubb@latest @kubb/plugin-ts@6` → `npx kubb generate` (the per-operation type files disappear) → `npx tsc --noEmit` (imports of the removed operation types become compile errors) → fix using the table below
  - Impact: imports of operation types (such as `AddPetOptions`) → import the schema type (such as `Pet`) or use `operations: 'export'`. The responses type of `isResponseError<GetPetByIdResponses>(error)` → `operations: 'export'` (inline has no named responses type). The `examples` option of a custom printer → remove it (types no longer carry the `@example` of the whole schema)
  - Changes that still compile: the output is schema types only (a single output file also exports the operation types). When an inlined schema collides with an existing name, it is aliased like `Options2` / `Response2`. An enum declared inside an operation is a literal union in inline mode. Response headers identical to the previous status code are aliased like `ListPetsStatus429Headers = ListPetsStatus200Headers`. The trailing `@type` in property comments (such as `@type integer \| undefined`) is gone, and types no longer carry the `@example` of the whole schema or the response body, only properties do
  - Reference: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/migrate-to-v6
- Migration (5.5.1 → 6.0.12): in 5.6.0, `resolver` accepts an array of patches (merged from left to right). In 5.7.0, plugin-ts removed `typeGenerator` and registers the templates (`typeSchema` / `typeOperation`) with `addTemplate` (the output is the same). In 5.7.1, object type keys that are not identifiers are single-quoted (`{ 'content-type': string }`). In 5.7.2, an `| null` is added to the index signature when the value of `additionalProperties` is nullable. In 5.7.3, a nullable union is `Foo | null` (not `Foo | (null | null)`), a union without members is `never`, `this.base(node)` can be used inside `printer.nodes`, and `resolver.enum.keyName(node)` adds `Key` without a suffix. In 5.7.4, `enumSuffix` is added to inline enums (parameters / response headers) (`FindPetsByStatusStatusEnum`), and a value that appears only inside `not` does not output a runtime enum. In 6.0.6, `additionalProperties` of a single-member `allOf` outputs the referenced schema (not `unknown`). The source is the `@kubb/plugin-ts` CHANGELOG.md (up to 6.0.12)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/options and https://kubb.dev/extensions/kubb-labs/plugin-ts (`@kubb/plugin-ts@6.0.12`, `packages/plugin-ts/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-ts@6.0.12` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- For customization (resolver prefix, printer schema type mapping, removing descriptions), see [ts-customization](../plugin-guides/ts-customization.md)

## Related

- [ts-customization](../plugin-guides/ts-customization.md)
- [plugin-barrel](./plugin-barrel.md)
