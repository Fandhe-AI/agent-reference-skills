# Kit: Engine (createKubb)

## Signature / Usage

`createKubb` from `kubb` runs Kubb from code with the same defaults as `defineConfig`, so a [config](../reference/configuration.md) generates the same files as the CLI.

### `createKubb`

```typescript [Signature]
function createKubb(userConfig: UserConfig, options?: KubbOptions): Kubb
```

| Option    | Type                  | Does                                                                                                                        |
| --------- | --------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `hooks`   | `Hookable<KubbHooks>` | Shares one [hook](./hooks.md) emitter between builds.                                                    |
| `signal`  | `AbortSignal`         | Stops the build at the next safe checkpoint.                                                                                |
| `harness` | `Harness`             | What the input may make Kubb read, from `createHarness`. Wins over the config's [`security`](../reference/security.md). |

```typescript [build.ts]
import { createKubb } from 'kubb'
import { Diagnostics } from 'kubb/kit'
import { pluginTs } from '@kubb/plugin-ts'

const kubb = createKubb({ input: './petStore.yaml', output: { path: './gen' }, plugins: [pluginTs()] })
const { files, diagnostics } = await kubb.safeBuild()

if (Diagnostics.hasError(diagnostics)) process.exit(1)
```

> [!WARNING]
> `safeBuild()` does not throw when the pipeline fails, so check `Diagnostics.hasError` before using the files. Setup can still reject, such as when a plugin's `dependencies` callback throws or the signal aborts, so wrap it in `try`/`catch`.

`createKubb` from `@kubb/core` skips the `defineConfig` defaults, including the adapter, so only it runs without one, in plugin-only mode. A config with an adapter without `input` stops with [`KUBB_INPUT_REQUIRED`](../reference/diagnostics.md#kubb_input_required).

#### `Kubb.generate(configs)`

The static `Kubb.generate` from `@kubb/core` runs `.generate()` for every config in a [`defineConfig([...])` array](../reference/configuration.md#multiple-configurations-array), as `kubb generate` does. Its second argument takes `hooks`, `signal`, `harness`, `only`, and the `.generate()` options.

It builds and holds one config at a time and yields each `GenerateResult` with its `kubb` instance, for `for await`. A failing config has `success: false` and `error`, what it threw outside its diagnostics, and the others still run. Only an aborted `signal` rejects. Configs with the same [`shared`](../reference/configuration.md#shared) path are compared first, and each build writes its shared schemas there. `{ only: index }` builds one config, still compared with the others, and never empties the shared directory.

## Options / Props

### `Kubb` instance members

| Member                          | Type                                       | Description                                                                                                                                                                               |
| ------------------------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.safeBuild()`                  | `() => Promise<BuildOutput>`               | Runs the pipeline, collecting problems in `diagnostics`.                                                                                                                                  |
| `.build()`                      | `() => Promise<BuildOutput>`               | Runs `safeBuild()`, then throws an `AggregateError` of every error diagnostic.                                                                                                            |
| `.generate()`                   | `(options?) => Promise<GenerateResult>`    | Runs the `kubb:generation:*` and `kubb:setup:*` hooks, `safeBuild()`, and the output passes. Returns `{ success, files, diagnostics, input, document }` without throwing on build errors. |
| `.setup()`                      | `(options?) => Promise<void>`              | Sets up the driver and storage when a build method needs it. `{ lockfile: false }` skips `kubb-lock.json`.                                                                                |
| `.dispose()`                    | `() => void`                               | Releases the driver, like `using kubb = createKubb(config)`.                                                                                                                              |
| `.hooks`, `.config`, `.storage` | `Hookable<KubbHooks>`, `Config`, `Storage` | Read-only. The hook emitter (call `.hook(name, handler)` before a build), the resolved config, and the [storage](./storage.md) backend, keyed by absolute path.        |
| `.driver`                       | driver handle                              | The plugin driver from `setup()` to build end. Throws outside it.                                                                                                                         |

`.generate()` options: `processOutput` replaces the output passes, `force` runs `output.format` and `output.lint` even when no file changed, and `lockfile: false` skips `kubb-lock.json`. `.setup()` and `.generate()` run `assertValidConfig(config)` from `kubb/kit`, which throws [`KUBB_INVALID_CONFIG`](../reference/diagnostics.md#kubb_invalid_config) for a config without `output.path` or with an unknown `output.format` or `output.lint` tool.

### `BuildOutput` fields

| Field              | Type                         | Description                                                                             |
| ------------------ | ---------------------------- | --------------------------------------------------------------------------------------- |
| `files`, `storage` | `Array<FileNode>`, `Storage` | The generated files and the storage backend.                                            |
| `diagnostics`      | `Array<Diagnostic>`          | Problems from the build, plus a `performance` diagnostic per plugin.                    |
| `input`            | `InputNode \| null`          | The parsed spec, or `null`.                                                             |
| `document`         | `unknown`                    | The source document the adapter parsed, such as bundled OpenAPI, or `null`.             |
| `sources`          | `Array<string>`              | The files and URLs the adapter read, or `undefined` if untracked or nothing was parsed. |
| `driver`           | driver handle                | Deprecated. The disposed plugin driver: only `plugins` and `config` keep their values.  |

### `Diagnostics`

`Diagnostics` from `kubb/kit` creates and narrows build problems. A problem has a `code`, a `severity` (`error`, `warning`, or `info`), a `message`, and the `plugin` that produced it, and optionally a `location`, `help`, `issues` URL, and the thrown error as `cause`. [Diagnostics](../reference/diagnostics.md) lists every code.

| Member                                               | Does                                                                                                                                              |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Diagnostics.Error`, `code`                          | Error class that carries a problem diagnostic, and the code catalog, such as `Diagnostics.code.refNotFound`.                                      |
| `Diagnostics.report`                                 | Adds a diagnostic to the running build, or returns `false` outside one.                                                                           |
| `Diagnostics.from`                                   | Turns a thrown value into a problem, `KUBB_UNKNOWN` unless it is a `Diagnostics.Error`.                                                           |
| `Diagnostics.hasError`                               | `true` when any diagnostic has `severity: 'error'`.                                                                                               |
| `Diagnostics.isProblem`, `isPerformance`, `isUpdate` | Narrow to the `problem` kind, the `performance` kind with a per-plugin `duration` in milliseconds, or the `update` kind for a newer Kubb version. |
| `Diagnostics.count`                                  | Counts errors, warnings, and infos.                                                                                                               |
| `Diagnostics.explain`, `docsUrl`                     | Return a code's catalog entry (`title`, `cause`, and `fix`) or its kubb.dev URL.                                                                  |

Throw a `Diagnostics.Error` instead of an `Error` to give a stable code, severity, and location:

```typescript [adapter.ts]
throw new Diagnostics.Error({
  code: Diagnostics.code.refNotFound,
  severity: 'error',
  message: 'Could not find a definition for #/components/schemas/Pet.',
  location: { kind: 'schema', pointer: '#/components/schemas/Pet' },
})
```

## Notes

- Migration (5.20 → 5.40): the `fileRefs` option of `createKubb` (the folders a `$ref` may read from, v5.19.1) is replaced by `harness`, built with `createHarness`, which wins over the config's new `security` option (v5.29.0, #4842). `BuildOutput.driver` is deprecated: use `files`, `input`, `storage` on the same result and `kubb.config` for the plugins (`reference/deprecations.md`). `BuildOutput.sources` is new. `Kubb.generate` compares configs that share a `shared` path (v5.22.0, #4352). Renamed types: `CreateKubbOptions` → `KubbOptions`, `KubbDriver` → `Driver` (v5.27.0, #4801; old names removed in v6). `Diagnostics.code` and `Diagnostics.docsUrl` are listed on the 5.40 page. A plugin that throws fails only itself with `KUBB_PLUGIN_FAILED` (v5.29.0, #4834).
- Source: https://kubb.dev/docs/5.x/reference/kit/engine (`docs/5.x/reference/kit/engine.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Lifecycle hooks](./hooks.md)
- [Storage](./storage.md)
- [Diagnostics](../reference/diagnostics.md)
