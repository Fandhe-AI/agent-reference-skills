# Kit: Adapters

An adapter converts an input specification into the shared AST. Define one with `defineExtension` and `kind: 'adapter'`.

## Signature / Usage

```typescript
import { ast, defineExtension } from 'kubb/kit'
import type { AdapterFactoryOptions } from 'kubb/kit'

type AdapterCustom = AdapterFactoryOptions<'custom', { strict?: boolean }, { strict: boolean }>

export const adapterCustom = defineExtension<AdapterCustom>({
  kind: 'adapter',
  meta: { name: 'custom' },
  setup: (options) => ({ strict: options.strict ?? false }),
  build: () => ({
    document: null,
    async parse(_source) {
      // Fill schemas and operations from the spec.
      const node = ast.factory.createInput({ schemas: [], operations: [] })

      return { node, document: null, sources: [] }
    },
    async validate() {
      // Throw here when the spec is invalid.
    },
  }),
})
```

Pass the adapter to the config:

```typescript
import { defineConfig } from 'kubb/config'
import { adapterCustom } from './adapterCustom.ts'

export default defineConfig({
  input: './my-spec.json',
  output: { path: './src/gen' },
  adapter: adapterCustom({ strict: true }),
  plugins: [],
})
```

`setup` turns the user's options into the resolved options. `build` receives the resolved options and returns the adapter's `document`, `parse`, and `validate`. Without `setup`, the user's options are the resolved options.

## Adapter anatomy

| Property | Type | Required | Purpose |
| --- | --- | --- | --- |
| `name` | `string` | Yes | Unique adapter identifier, filled from `meta.name`. Use the spec identifier, such as `'oas'`. |
| `meta` | `ExtensionMeta` | No | The `meta` object from the definition, filled by the factory. |
| `options` | `TOptions` | Yes | The options the factory was called with, before `setup` applies defaults. |
| `document` | `TDocument \| null` | Yes | Deprecated. The parsed source document of the last `parse()`, `null` before parsing. Return it from `parse` instead. |
| `parse` | `(source: AdapterSource, options?: { signal?: AbortSignal; harness?: Harness }) => { node, document, sources } \| Promise<{ node, document, sources }>` | Yes | Converts the spec into the AST and returns it as `node`, with the `document` and the `sources` that call read. With `harness`, read every `$ref` file with `harness.read` and every URL with `harness.fetch`, so the security rules of the run apply. Unset, a `$ref` reads any file and host. |
| `validate` | `(input: string, options?: { throwOnError?: boolean; harness?: Harness }) => Promise<void>` | Yes | Validates the document at a path or URL. `kubb validate` passes `throwOnError: true`, so throw on invalid input. `harness` limits `$ref` reads as in `parse`. |
| `settle` | `() => Promise<void>` | No | Waits for work `parse` left running, such as validation in a worker. Kubb awaits it before `kubb:build:end`. Must not reject. |
| `locate` | `(source: string, location: DiagnosticLocation) => { start: number; end: number } \| undefined` | No | Finds a diagnostic in the source text for a CLI code frame, as zero-based UTF-16 offsets with `end` exclusive. |
| `sources` | `Array<string>` | No | Deprecated. The files and URLs the last `parse()` read. Return them from `parse` instead. |

`AdapterSource` is `{ type: 'path'; path }` or `{ type: 'data'; data; root? }`, where `root` is the folder relative `$ref`s resolve from.

When the input is invalid, throw from `parse()` with a clear message.

## Adapter naming convention

| Surface | Pattern | Example |
| --- | --- | --- |
| npm package | `@<scope>/adapter-<name>` or `kubb-adapter-<name>` | `@kubb/adapter-oas` |
| `meta.name` | The spec identifier, in lowercase | `'oas'` |
| Factory export | `adapter<Name>` | `adapterOas` |
| Name constant | `adapter<Name>Name` | `adapterOasName` |
| `AdapterFactoryOptions` alias | `Adapter<Name>` | `AdapterOas` |

## Notes

- Source: https://kubb.dev/docs/5.x/reference/kit/adapters (kubb@5.40.0, docs/5.x/reference/kit/adapters.md, retrieved 2026-12-10)
- For OpenAPI 2.0, 3.0, 3.1, and 3.2 use the official `@kubb/adapter-oas`; `defineConfig` from `kubb/config` sets it when the config has no `adapter`. Write a custom adapter only for other specs (AsyncAPI, GraphQL, JSON Schema, gRPC).
- `createAdapter` is deprecated (removed in Kubb v6). Use `defineExtension` with `kind: 'adapter'`: rename the call and add `kind: 'adapter'`.
- Cross-references need no adapter hook: every plugin resolves `$ref` imports through `resolver.imports`, which defaults each ref to its pointer's last segment. An adapter that renames a schema stamps `targetName` on every ref node pointing at it.
- Throw from `parse()` with a clear, user-facing message when the input is invalid.
- Export a `satisfies`-typed name constant so consumers can reuse the runtime name.
- Migration (5.20 → 5.40): the `security` config option was added in v5.29.0 (#4842); the changelog does not link it to `harness` or to the `parse` return shape, so those two changes are taken from the 5.40 docs and `@kubb/core` type definitions. `parse` now returns `{ node, document, sources }` for that one call; `Adapter.document` and `Adapter.sources` (which follow the last `parse()`) are deprecated and removed in v6 (see `reference/deprecations.md`). Kubb still runs an adapter that returns a bare `InputNode` and then reads the deprecated `document` and `sources`. The `fileRefs` option of `parse` is replaced by `harness` (read `$ref` files with `harness.read`, URLs with `harness.fetch`); `validate` also takes `harness`. The old docs listed `fileRefs`; the 5.40 `@kubb/core` type definitions (`AdapterParseOptions`) contain only `signal` and `harness`.

## Related

- [Extensions](./extensions.md)
- [Resolvers](./resolvers.md)
- [AST](./ast.md)
- [@kubb/adapter-oas](../adapters/adapter-oas.md)
