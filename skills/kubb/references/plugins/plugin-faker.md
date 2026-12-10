# @kubb/plugin-faker

A plugin that generates Faker.js mock data factory functions from OpenAPI schemas. It generates one factory per schema, and partial data can override the generated values (based on the plugin-faker 5.6.13 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-faker
```

`@kubb/plugin-ts` is required (generation fails without it). Install `@faker-js/faker` v10 in the consuming app. If you choose them with `dateParser` / `regexGenerator`, also install `dayjs` / `moment` / `randexp`.

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFaker } from '@kubb/plugin-faker'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginFaker({ seed: [100] })],
})
```

## Options / Props

`dateType` / `unknownType` / `emptySchemaType` moved to `adapterOas`. `mapper` / `paramsCasing` / `contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'mocks', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path |
| `typeMode` | `'inferred' \| 'schema'` | `'inferred'` | Input and return types of object / intersection factories. `'inferred'` derives the types from the generated value and the overrides you pass (keeping literal types; for a factory inside a schema cycle, the declared model is the base return type to avoid circular inference, and the types of the overrides you pass are kept). `'schema'` takes `Partial<Model>` and returns the declared model type |
| `dateParser` | `'faker' \| 'dayjs' \| 'moment' \| string` | `'faker'` | Library that formats string `date` / `time` / `date-time` fields. A custom one is a module name whose default export has the dayjs API (the generated code calls `name(faker.date.anytime()).format('YYYY-MM-DD')`, and the default export is imported under the camelCased module name: `'my-date-lib'` becomes `myDateLib` and `'@scope/lib'` becomes `scopeLib`). `date` / `time` use `YYYY-MM-DD` / `HH:mm:ss`, and `date-time` uses `toISOString()` with `'faker'` and `YYYY-MM-DDTHH:mm:ss[Z]` with other parsers (a local date-time has no `Z`, and gets a numeric offset when the schema declares one) |
| `regexGenerator` | `'faker' \| 'randexp'` | `'faker'` | Library that generates strings from a regular expression `pattern`. `'faker'` rewrites escapes such as `\d` / `\w` / `\+` and open counts such as `{1,}` into a form faker can read, but does not support groups, alternation (`a\|b`) or `\s`, so use `'randexp'` (which needs `randexp` in the consuming app) when they appear |
| `locale` | `string` | `'en'` | Faker locale code (`'en'` imports `fakerEN`, `'de_AT'` imports `fakerDE_AT`) |
| `seed` | `number \| number[]` | None | Fixed seed passed once to `faker.seed(...)` at the top of each generated file (calling the same factory twice returns the next values of the same sequence) |
| `include` | `Array<Include>` | None | Generate only matching operations / schemas |
| `exclude` | `Array<Exclude>` | `[]` | Skip matching ones |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverFaker>` | `resolverFaker` | Customize generated names and file paths (formerly `transformers.name`). One patch or an array of patches (merged into `resolverFaker` from left to right). Adding a `Mock` suffix in a patch keeps a factory from colliding with the type it imports. For the members, see "Resolver members" below |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |
| `printer` | `{ nodes?: PrinterFakerNodes }` | None | Replace the handler per schema kind (`'integer'` / `'date'` / `'string'`, etc.) |

### Resolver members

In addition to the common members (`name` / `file` / `imports`), `resolverFaker` has the following members.

- `param`: `name` (`'createShowPetByIdPathPetId'`) / `path` (`'createShowPetByIdPath'`) / `query` (`'createListPetsQuery'`) / `headers` (`'createDeletePetHeaders'`) / `cookies` (`'createGetSessionCookies'`). The signature is `(node, param) => string`
- `response`: `status(node, statusCode)`（`'createListPetsStatus200'`）/ `body(node)`（`'createCreatePetsBody'`）/ `response(node)`（`'createListPetsResponse'`）/ `responses(node)`（`'createListPetsResponses'`）

### printer example

```typescript
import { pluginFaker } from '@kubb/plugin-faker'

pluginFaker({
  printer: {
    nodes: {
      integer() {
        return 'faker.number.float()'
      },
    },
  },
})
```

### typeMode example

```typescript
// 'inferred' (default)
// export function createOrder<TData extends Partial<Order> = object>(data?: TData)
// 'schema'
// export function createOrder(data?: Partial<Order>): Order
pluginFaker({
  override: [{ type: 'schemaName', pattern: '^Order$', options: { typeMode: 'schema' } }],
})
```

## Notes

- `dayjs` / `moment` for `dateParser` make generation fail when the adapter types dates and times as `Date` (for example `dateType: 'date'`)
- The `param.name` / `param.path` / `param.query` / `param.headers` / `response.status` / `response.body` / `response.response` / `response.responses` of `resolver` become names with the `create` prefix (for example `createListPetsStatus200`, `createCreatePetsBody`), and `param.cookies` was added
- Migration (v4 → v5): `createPet` keeps its name and takes a generic `TData`, keeping the override fields' types in the return value. `paramsCasing` and `mapper` were removed (use a macro or a printer)
- Migration (5.11 → 5.20): `dateParser` now also formats `date-time` (it used to be Faker-only); `seed: 0` is no longer ignored and `seed` is emitted once per generated file rather than at the top of each factory; a `dateParser` module name that is not an identifier (such as `'my-date-lib'` or `'@scope/lib'`) is imported and called under a camelCased name (source: `@kubb/plugin-msw` CHANGELOG 6.2.1 and the plugin-faker options docs)
- Migration (5.4.1 → 5.6.13): in 5.4.4, union factories (response factories for operations with several success statuses, and factories for responses / request bodies with several content types) merge object overrides (`createGetPetResponse({ name: 'Fluffy' })` keeps the other generated fields; array and scalar overrides are returned as is). In 5.4.8, imports declared by `printer.nodes` handlers for nested schemas (such as object properties) are also added to the generated file. In 5.5.0, `resolver` accepts an array of patches. In 5.6.0, `fakerGenerator` was removed and the `fakerSchema` / `fakerOperation` templates are registered with `addTemplate` (the output is the same). In 5.6.2, a `pattern` that JavaScript cannot compile gives `KUBB_INVALID_SPEC` (with the pattern name), a `never` schema gives `undefined`, and an enum whose values are objects is listed as JSON. Kubb `^5.27.1` is required (`@kubb/plugin-faker` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-faker/options and https://kubb.dev/extensions/kubb-labs/plugin-faker/overview (`@kubb/plugin-faker@5.6.13`, `packages/plugin-faker/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-faker@5.6.13` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- `@kubb/plugin-msw` can fill mock responses with these factories

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-msw](./plugin-msw.md)
- [adapter-oas](../adapters/adapter-oas.md)
