# @kubb/plugin-faker

## Signature / Usage

The Faker plugin generates one factory per schema. Each factory returns Faker.js mock data, overridden by any partial data you pass. Use them in tests, Storybook, and local development without a backend.

### Setup

- Add `@kubb/plugin-ts` for the factory types. Generation fails without it.
- Install `@faker-js/faker` v10 in the app.
- Install `dayjs`, `moment`, or `randexp` when you pick it in `dateParser` or `regexGenerator`.

### Options worth knowing

| Option                                                                                        | Default      | What it does                                                                           |
| --------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------------------------------------- |
| [`seed`](#seed)                     | None         | Makes every run return the same data.                                                  |
| [`typeMode`](#typemode)             | `'inferred'` | Types factories from the generated values, or from the declared model with `'schema'`. |
| [`dateParser`](#dateparser)         | `'faker'`    | Formats date and time strings with `faker`, `dayjs`, or `moment`.                      |
| [`locale`](#locale)                 | `'en'`       | Sets the Faker locale, such as `'de'`.                                                 |
| [`regexGenerator`](#regexgenerator) | `'faker'`    | Turns a `pattern` into a string with `faker` or `randexp`.                             |

### Example

This config writes `src/gen/mocks/createPet.ts` with a fixed seed:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFaker } from '@kubb/plugin-faker'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginFaker({ seed: [100] })],
})
```

```typescript [src/gen/mocks/createPet.ts]
faker.seed([100])

export function createPet<TData extends Partial<Pet> = object>(data?: TData) {
  const defaultFakeData = { id: faker.number.bigInt(), name: faker.string.alpha() }
  return { ...defaultFakeData, ...(data || {}) } // typed as the defaults merged with TData
}
```

`createPet({ name: 'Rex' })` overrides one field. To serve these mocks from MSW handlers, see [`@kubb/plugin-msw`](./plugin-msw.md).

## Options / Props

Pass these options to `pluginFaker()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                              | Default                                        |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------- |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                                             | `{ path: 'mocks', barrel: { type: 'named' } }` |
| [`typeMode`](#typemode)                                                   | Factory types from the generated values or the declared model.                       | `'inferred'`                                   |
| [`dateParser`](#dateparser)                                               | Library that formats string date and time fields.                                    | `'faker'`                                      |
| [`regexGenerator`](#regexgenerator)                                       | Library that turns a regex `pattern` into a string.                                  | `'faker'`                                      |
| [`locale`](#locale)                                                       | Faker locale of the generated values.                                                | `'en'`                                         |
| [`seed`](#seed)                                                           | Value passed to `faker.seed(...)` for repeatable output.                             | None                                           |
| [`printer`](#printer)                                                     | Replace the handler for a schema type.                                               | None                                           |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. See [resolver members](#resolver-members). | `resolverFaker`                                |

### Option details

#### typeMode

Sets the input and return types of object and intersection factories. Both modes generate the same values and shallow-merge overrides.

|          |                          |
| -------- | ------------------------ |
| Type     | `'inferred' \| 'schema'` |
| Required | `false`                  |
| Default  | `'inferred'`             |

Value `'inferred'`:

Takes any `Partial<Model>` and keeps its literal types. Returns the generated value types merged with the override types, so optional and nullable fields keep concrete types.

Value `'schema'`:

Takes a `Partial<Model>` and returns the declared model type, with its optional and nullable fields. Use it for fixtures you change after creation.

```typescript
const order = createOrder({ quantity: 2, complete: true })

// 'inferred' only: TypeScript error, false is not assignable to true.
order.complete = false

// 'schema': TypeScript error, foo does not exist in Partial<Order>.
createOrder({ quantity: 2, foo: '' })
```

To set a mode for some schemas only, use [`override`](../reference/plugin-options.md#override). A string `pattern` is a regular expression, so `'Order'` also matches `OrderItem`. This sets `typeMode` for `Order` alone:

```typescript [kubb.config.ts]
pluginFaker({
  override: [{ type: 'schemaName', pattern: '^Order$', options: { typeMode: 'schema' } }],
})
```

#### dateParser

Library that formats `date`, `time`, and `date-time` fields typed as strings. Install it in the app.

|          |                                            |
| -------- | ------------------------------------------ |
| Type     | `'faker' \| 'dayjs' \| 'moment' \| string` |
| Required | `false`                                    |
| Default  | `'faker'`                                  |

Value `'faker'`:

Renders a `date` field as `faker.date.anytime().toISOString().substring(0, 10)`.

Value `'dayjs'`:

Renders a `date` field as `dayjs(faker.date.anytime()).format("YYYY-MM-DD")`.

Value `'moment'`:

Renders a `date` field as `moment(faker.date.anytime()).format("YYYY-MM-DD")`.

Any other module works when its default export has the dayjs API. Kubb imports it under its camelCased name, so `'my-date-lib'` becomes `myDateLib`.

> [!WARNING]
> A value other than `'faker'` fails generation when the adapter types dates as `Date`, such as with `dateType: 'date'`.

#### regexGenerator

Library that generates strings matching a regex `pattern` in the spec.

|          |                        |
| -------- | ---------------------- |
| Type     | `'faker' \| 'randexp'` |
| Required | `false`                |
| Default  | `'faker'`              |

Value `'faker'`:

Writes `faker.helpers.fromRegExp(/pattern/)`, with no extra dependency. Faker does not support groups, alternation (`a|b`), or `\s`.

Value `'randexp'`:

Writes `new RandExp(pattern).gen()`, which supports more regex syntax. Install `randexp` in the app.

#### locale

[Faker locale code](https://fakerjs.dev/api/localization.html). Kubb imports the matching export as `faker`, such as `import { fakerDE_AT as faker } from '@faker-js/faker'` for `'de_AT'`.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |
| Default  | `'en'`   |

#### seed

Each generated file starts with `faker.seed(...)` with this value, so every run returns the same data for snapshot tests. A second call to the same factory returns the next values in the sequence.

|          |                      |
| -------- | -------------------- |
| Type     | `number \| number[]` |
| Required | `false`              |

#### printer

Replaces the handler for a schema type, such as `'integer'`. Each handler returns the Faker expression as a string. `this.transform` recurses into nested nodes, and `this.options` holds the printer options. See the [printer guide](../guides/printers.md).

|          |                                 |
| -------- | ------------------------------- |
| Type     | `{ nodes?: PrinterFakerNodes }` |
| Required | `false`                         |

### Resolver members

`resolver` takes one patch or an array of patches, merged over `resolverFaker` from left to right. A patch can add a `Mock` suffix so factories do not clash with imported types. Next to the shared `name`, `file`, and `imports` [members](../reference/plugin-options.md#resolver), `resolverFaker` has these members. Each returns the name as a string. `node` is the `OperationNode`, `param` the `ParameterNode`, and `statusCode` the `StatusCode`.

| Member               | Arguments            | Example name                   |
| -------------------- | -------------------- | ------------------------------ |
| `param.name`         | `(node, param)`      | `'createShowPetByIdPathPetId'` |
| `param.path`         | `(node, param)`      | `'createShowPetByIdPath'`      |
| `param.query`        | `(node, param)`      | `'createListPetsQuery'`        |
| `param.headers`      | `(node, param)`      | `'createDeletePetHeaders'`     |
| `param.cookies`      | `(node, param)`      | `'createGetSessionCookies'`    |
| `response.status`    | `(node, statusCode)` | `'createListPetsStatus200'`    |
| `response.body`      | `(node)`             | `'createCreatePetsBody'`       |
| `response.response`  | `(node)`             | `'createListPetsResponse'`     |
| `response.responses` | `(node)`             | `'createListPetsResponses'`    |

## Notes

- Migration (v4 → v5): `createPet` keeps its name and takes a generic `TData`, keeping the override fields' types in the return value. `paramsCasing` and `mapper` were removed (use a macro or a printer)
- Migration (5.11 → 5.20): `dateParser` now also formats `date-time` (it used to be Faker-only); `seed: 0` is no longer ignored and `seed` is emitted once per generated file rather than at the top of each factory; a `dateParser` module name that is not an identifier (such as `'my-date-lib'` or `'@scope/lib'`) is imported and called under a camelCased name (source: `@kubb/plugin-msw` CHANGELOG 6.2.1 and the plugin-faker options docs)
- Migration (5.4.1 → 5.6.13): in 5.4.4, union factories (response factories for operations with several success statuses, and factories for responses / request bodies with several content types) merge object overrides (`createGetPetResponse({ name: 'Fluffy' })` keeps the other generated fields; array and scalar overrides are returned as is). In 5.4.8, imports declared by `printer.nodes` handlers for nested schemas (such as object properties) are also added to the generated file. In 5.5.0, `resolver` accepts an array of patches. In 5.6.0, `fakerGenerator` was removed and the `fakerSchema` / `fakerOperation` templates are registered with `addTemplate` (the output is the same). In 5.6.2, a `pattern` that JavaScript cannot compile gives `KUBB_INVALID_SPEC` (with the pattern name), a `never` schema gives `undefined`, and an enum whose values are objects is listed as JSON. Kubb `^5.27.1` is required (`@kubb/plugin-faker` CHANGELOG.md)
- Migration (v4 → v5): `mapper` / `paramsCasing` / `contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (5.6.13 → 5.6.16): the CHANGELOG records no option change for this plugin (dependency and Kubb updates, docs).
- Carried over from the previous revision of this page (`@kubb/plugin-faker@5.6.13`), not re-checked against the current docs: `dayjs` / `moment` for `dateParser` make generation fail when the adapter types dates and times as `Date` (for example `dateType: 'date'`)
- Carried over from the previous revision of this page (`@kubb/plugin-faker@5.6.13`), not re-checked against the current docs: The `param.name` / `param.path` / `param.query` / `param.headers` / `response.status` / `response.body` / `response.response` / `response.responses` of `resolver` become names with the `create` prefix (for example `createListPetsStatus200`, `createCreatePetsBody`), and `param.cookies` was added
- Carried over from the previous revision of this page (`@kubb/plugin-faker@5.6.13`), not re-checked against the current docs: `@kubb/plugin-msw` can fill mock responses with these factories
- Source: https://kubb.dev/extensions/kubb-labs/plugin-faker/overview (`packages/plugin-faker/docs/overview.md` of `@kubb/plugin-faker@5.6.16`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-faker/options (`packages/plugin-faker/docs/options.md` of `@kubb/plugin-faker@5.6.16`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-msw](./plugin-msw.md)
- [adapter-oas](../adapters/adapter-oas.md)
