# Kit: Adapters

## Signature / Usage

An adapter turns a spec into the [`InputNode`](./ast.md#node-tree) every plugin reads. Define one with [`defineExtension`](./extensions.md#defineextension) and `kind: 'adapter'`.

> [!TIP]
> For OpenAPI 2.0 to 3.2, `defineConfig` sets the official [`@kubb/adapter-oas`](../adapters/adapter-oas.md) when the config has no `adapter`. Write one only for another spec, such as AsyncAPI.

### Adapter definition

`setup` resolves the user's options, and `build` returns the adapter. [`meta`](./extensions.md#meta) and the [factory statics](./extensions.md#factory-statics) work as for every extension.

```typescript [adapterCustom.ts]
import { ast, defineExtension, type AdapterFactoryOptions } from 'kubb/kit'

export const adapterCustom = defineExtension<AdapterFactoryOptions<'custom', { strict?: boolean }, { strict: boolean }>>({
  kind: 'adapter',
  meta: { name: 'custom' },
  setup: (options) => ({ strict: options.strict ?? false }),
  build: () => ({
    document: null,
    async parse(_source) {
      return { node: ast.factory.createInput({ schemas: [], operations: [] }), document: null, sources: [] }
    },
    async validate() {},
  }),
})
```

### Adapter naming

| Surface                       | Pattern                                            | Example             |
| ----------------------------- | -------------------------------------------------- | ------------------- |
| npm package                   | `@<scope>/adapter-<name>` or `kubb-adapter-<name>` | `@kubb/adapter-oas` |
| `meta.name`                   | Spec identifier, lowercase                         | `'oas'`             |
| Factory                       | `adapter<Name>`                                    | `adapterOas`        |
| Name constant                 | `adapter<Name>Name`                                | `adapterOasName`    |
| `AdapterFactoryOptions` alias | `Adapter<Name>`                                    | `AdapterOas`        |

## Options / Props

### Adapter members

| Member     | Type                                                                                                    | Required | Purpose                                                                                                                                                                                                                                                            |
| ---------- | ------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `parse`    | `(source: AdapterSource, options?: { signal?; harness? }) => MaybePromise<{ node, document, sources }>` | Yes      | Returns the AST `node`, the `document`, and the `sources` read. Throw a clear message on invalid input. Read `$ref`s through `harness.read` and `harness.fetch` so the [security rules](../reference/security.md) apply; without `harness`, any file and host. |
| `validate` | `(input: string, options?: { throwOnError?; harness? }) => Promise<void>`                               | Yes      | Validates the document at a path or URL. Throws on invalid input when [`kubb validate`](../commands/validate.md) passes `throwOnError: true`. `harness` works as in `parse`.                                                                         |
| `document` | `TDocument \| null`                                                                                     | Yes      | Deprecated: return it from `parse`. `null` before parsing.                                                                                                                                                                                                         |
| `settle`   | `() => Promise<void>`                                                                                   | No       | Awaits work `parse` left running, such as worker validation, before `kubb:build:end`. Must not reject.                                                                                                                                                             |
| `locate`   | `(source: string, location: DiagnosticLocation) => { start; end } \| undefined`                         | No       | Finds a diagnostic for a CLI code frame, as zero-based UTF-16 offsets, `end` exclusive.                                                                                                                                                                            |
| `macros`   | `ReadonlyArray<Macro>`                                                                                  | No       | [Macros](../guides/macros.md) Kubb runs on the parsed `node`, before any plugin reads it. Return the user's `macros` option here, and do not apply it in `parse`.                                                                                    |
| `sources`  | `Array<string>`                                                                                         | No       | Deprecated: return them from `parse`.                                                                                                                                                                                                                              |

`AdapterSource` is `{ type: 'path'; path }` or `{ type: 'data'; data; root? }`, where relative `$ref`s resolve from `root`.

## Notes

- Migration (5.42 → 5.43): Kubb runs the macros an adapter returns in `macros` on the parsed node before any plugin reads it (5.43.0, #5051).
- `createAdapter` is deprecated and removed in Kubb v6 (see [deprecations](../reference/deprecations.md)). Use `defineExtension` with `kind: 'adapter'`.
- Migration (5.20 → 5.40): the `security` config option was added in v5.29.0 (#4842); the changelog does not link it to `harness` or to the `parse` return shape, so those two changes are taken from the 5.40 docs and `@kubb/core` type definitions. `parse` now returns `{ node, document, sources }` for that one call; `Adapter.document` and `Adapter.sources` (which follow the last `parse()`) are deprecated and removed in v6 (see `reference/deprecations.md`). Kubb still runs an adapter that returns a bare `InputNode` and then reads the deprecated `document` and `sources`. The `fileRefs` option of `parse` is replaced by `harness` (read `$ref` files with `harness.read`, URLs with `harness.fetch`); `validate` also takes `harness`. The old docs listed `fileRefs`; the 5.40 `@kubb/core` type definitions (`AdapterParseOptions`) contain only `signal` and `harness`.
- Source: https://kubb.dev/docs/5.x/reference/kit/adapters (`docs/5.x/reference/kit/adapters.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Extensions](./extensions.md)
- [Resolvers](./resolvers.md)
- [AST](./ast.md)
- [@kubb/adapter-oas](../adapters/adapter-oas.md)
