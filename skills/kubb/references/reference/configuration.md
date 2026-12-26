# Configuration (kubb.config.ts)

## Signature / Usage

`kubb.config.ts` tells Kubb which spec to read, where to write, and which plugins to run. Its default export is a `defineConfig` call:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  name: 'petStore',
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

### How Kubb loads a config

Kubb loads the `--config` file, or else the first match in the working folder or a parent.

#### Search order

- In each folder, `.kubbrc.*` comes before `kubb.config.*`, and the folder before its `.config/` and `configs/` subfolders.
- Extensions are tried in the order `.ts`, `.mts`, `.cts`, `.js`, `.mjs`, `.cjs`.
- When nothing matches, the CLI stops and suggests `kubb init`.

The extension commands, such as `kubb add`, search the same way. See [Project files](../helpers/cli.md#project-files).

### Config formats

`defineConfig` takes an object, a Promise of one, an array, or a function that returns any of these. Each entry becomes one config with the [defaults](#defaults) filled in.

#### Multiple configurations (array)

An array, or a function that returns one, generates from several specs in one run, and [`shared`](#shared) generates their common schemas once. Kubb stops with `KUBB_INVALID_CONFIG` when the export, or what its function returns, is not a config object or a non-empty array.

```typescript twoslash [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

const shared = { path: './src/gen/common' }

export default defineConfig([
  { input: './animals.json', output: { path: './src/gen/animals' }, shared, plugins: [pluginTs()] },
  { input: './fruits.json', output: { path: './src/gen/fruits' }, shared, plugins: [pluginTs()] },
])
```

### Less common cases

#### External `$ref` files

- A relative `$ref` resolves from the folder of the input file.
- An object or inline input has no file, so its refs resolve from `root`.
- An OpenAPI 3.2 `$self` changes the base.
- Every request for a URL input or a `$ref` URL stops after 30 seconds.

What a `$ref` may read depends on where Kubb runs:

| Run                                                 | Local `$ref` files                              | `$ref` URLs          |
| --------------------------------------------------- | ----------------------------------------------- | -------------------- |
| `kubb generate` without [`security`](#security)     | Any file                                        | Any host             |
| `kubb generate` with `security`                     | What the rules allow                            | What the rules allow |
| A URL input                                         | None, so a fetched spec cannot read local files | As above             |
| A self-hosted Kubb Studio runner without `security` | Files inside the project or the input's folder  | Public hosts only    |
| A hosted (managed) Kubb Studio runner               | Files in the repository of a git input          | Public hosts only    |

[Security](./security.md#net) defines a public host. Kubb checks each redirect against the same rules.

To fix a refused `$ref`, move the file into the project, inline the schema, or, except on a hosted runner, allow its folder with `read` or its host with `net.allow` in [`security`](#security).

#### kubb validate

Beyond [Which adapter runs](../commands/validate.md#which-adapter-runs), `kubb validate`:

- Fails when a config entry has no adapter.
- Resolves a local path from the entry's `root`, or the current folder.
- Validates an adapter and input pair once when an array config repeats it.
- Passes a URL or git input unchanged. A git input is fetched into a temporary folder, validated, and deleted.

## Options / Props

### Config function

A function can read how Kubb runs, such as watch mode:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'

export default defineConfig(({ watch }) => ({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: !watch },
}))
```

| Field       | Type                                           | Value                                                                                                                             |
| ----------- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `input`     | `string \| undefined`                          | The [`kubb generate <input>`](../commands/generate.md#arguments) argument, which overrides [`config.input`](#input) |
| `watch`     | `boolean \| undefined`                         | `true` in [watch mode](../commands/generate.md#watch-mode)                                                          |
| `logLevel`  | `'silent' \| 'info' \| 'verbose' \| undefined` | The current [`--log-level`](../commands/generate.md#options)                                                        |
| `config`    | `string \| undefined`                          | The [`--config`](../commands/generate.md#options) value, or `undefined`                                             |

### Defaults

`defineConfig` from `kubb/config` and `createKubb` from `kubb` fill these in. `createKubb` from `@kubb/core` applies only the rows marked core, with `root` as `process.cwd()` without a config file. [Build tool integrations](../helpers/unplugin.md) apply all, and print only the run summary.

| Option                          | Default                                                                | Core |
| ------------------------------- | ---------------------------------------------------------------------- | ---- |
| `input`, `output.path`          | None. Required (`input` only with an adapter).                         |      |
| `output.clean`, `output.barrel` | `false`                                                                |      |
| `output.format`, `output.lint`  | `false`                                                                | Yes  |
| `output.defaultBanner`          | `'simple'`                                                             | Yes  |
| `plugins`                       | `pluginBarrel()`, appended when missing                                |      |
| `adapter`                       | `adapterOas()`                                                         |      |
| `parsers`                       | `[parserTs(), parserTsx(), parserMd()]`                                |      |
| `storage`                       | `fsStorage()`                                                          | Yes  |
| `root`                          | The config file's folder, or the folder above `.config/` or `configs/` | Yes  |

### Top-level options

#### `name`

Type: `string`

The run heading before the input, such as `petStore ./petStore.yaml`. Default: none, shown as `kubb`.

#### `input`

Type: `string | Record<string, unknown>`

The spec to read. Required when an adapter is set, which `defineConfig` does by default. Default: none. Kubb detects the kind:

| Value                                                                                       | Read as                                  |
| ------------------------------------------------------------------------------------------- | ---------------------------------------- |
| An object                                                                                   | A parsed spec                            |
| A string starting with `{` or `[`, spanning lines, or opening with `openapi:` or `swagger:` | Inline JSON or YAML                      |
| A string starting with `git+`                                                               | A file in a git repository               |
| A URL string                                                                                | A remote spec                            |
| Any other string                                                                            | A file path, relative to [`root`](#root) |

A git input has the form `git+<repo>#<ref>:<path>`:

- `<ref>` is a branch, a tag, or a full commit SHA on hosts that fetch by SHA, such as GitHub and GitLab. Leave out `<ref>:` to use the default branch.
- Kubb runs a shallow `git fetch` into a temporary folder, so it needs `git` on the `PATH`. A private repository uses the local git credentials.

See [Read the spec from a git repository](../guides/recipes.md#read-the-spec-from-a-git-repository), and [External `$ref` files](#external-ref-files).

#### `output`

Where and how Kubb writes files. `output.mode`, `output.banner`, and `output.footer` exist only as [plugin options](./plugin-options.md#output).

##### `output.path`

Type: `string` (required)

The folder for generated files, absolute or relative to `root`. Plugin output paths resolve inside it.

##### `output.clean`

Type: `boolean`

Empties `output.path`, and the [`shared`](#shared) directory when set, before generating. Default: `false`.

> [!WARNING]
> Use `clean: true` only on a generated-code folder. Kubb stops with [`KUBB_CLEAN_ROOT`](./diagnostics.md#kubb_clean_root) when `output.path` is the project root or a parent of it.

##### `output.format`

Type: `'auto' | 'prettier' | 'biome' | 'oxfmt' | 'bun' | false`

The formatter for the generated files. `'auto'` runs the first installed of oxfmt, Biome, and Prettier. A tool name forces that tool, which reads its own config. `'bun'` runs [`bun fmt`](https://bun.com/docs/format), needs Bun 1.4.4 or later, and is never picked by `'auto'`. Default: `false`.

##### `output.lint`

Type: `'auto' | 'eslint' | 'biome' | 'oxlint' | 'bun' | false`

The linter for the generated files. `'auto'` runs the first installed of oxlint, Biome, and ESLint. A tool name forces that tool. `'bun'` runs [`bun lint --fix`](https://bun.com/docs/lint), needs Bun 1.5 or later, and is never picked by `'auto'`. Default: `false`.

##### `output.postGenerate`

Type: `Array<string | { name?: string; command: string }>`

Commands to run in order from `root` after formatting and linting, such as a type check. `{ name, command }` labels a step in the CLI output. Default: none.

```typescript
postGenerate: [{ name: 'types', command: 'npm run typecheck' }, 'biome check --write ./src/gen']
```

Kubb runs each command without a shell. Quotes group an argument, as in `--config="my config.json"`, but `&&`, pipes, `VAR=1 cmd`, and globs are plain text. To chain steps, run a package script with `npm run <script>`.

Format, lint, and `postGenerate` run only after a build without errors. A failing step reports [`KUBB_FORMAT_FAILED`](./diagnostics.md#kubb_format_failed), [`KUBB_LINT_FAILED`](./diagnostics.md#kubb_lint_failed), or [`KUBB_POST_GENERATE_FAILED`](./diagnostics.md#kubb_post_generate_failed).

##### `output.barrel`

Type: `{ type: 'all' | 'named' } | false`

The root `index.ts` at `output.path`, with the values of the plugin-level [`output.barrel`](./plugin-options.md#outputbarrel). A plugin without its own `output.barrel` inherits it. Default: `false`, so no root `index.ts`. See [Add barrel files](../guides/barrel-files.md).

##### `output.defaultBanner`

Type: `'simple' | 'full' | false`

The notice at the top of each generated file. A plugin's [`output.banner`](./plugin-options.md#outputbanner) replaces it. Default: `'simple'`.

Value `'simple'`:

A comment with `Generated by Kubb (https://kubb.dev/).` and `Do not edit manually.`

Value `'full'`:

Adds the `Source`, `Title`, and `OpenAPI spec version` lines, such as `Source: petStore.yaml`.

Value `false`:

Writes no banner.

#### `shared`

Type: `{ path: string }`

Directory for schemas that several configs of an [array](#multiple-configurations-array) define identically. Kubb writes each one once under `path`, resolved against [`root`](#root), and other generated files import it from there. Give every config the same value. Default: none.

When `animals.json` and `fruits.json` in the [array example](#multiple-configurations-array) both define `Name`, Kubb writes `src/gen/common/types/Name.ts` once, and `src/gen/animals/types/Animal.ts` imports it.

- A schema defined differently is shared by the largest matching group. The others keep a copy, and Kubb warns with its name.
- A plugin with `output.mode: 'file'` or a custom `file.path` shares nothing. Neither does a managed Studio runner.
- Barrels re-export the shared schemas a config defines. The shared directory gets no barrels.
- [`output.format`](#outputformat), [`output.lint`](#outputlint) and [`output.clean`](#outputclean) apply to the shared directory too.
- Keep `path` outside every `output.path`, and give the configs the same plugin options, or the last write of a shared file wins, with a warning.

#### `plugins`

Type: `Array<Plugin>`

The plugins to run, in dependency order. A missing required dependency fails with [`KUBB_MISSING_DEPENDENCY`](./diagnostics.md#kubb_missing_dependency). See [Shared plugin options](./plugin-options.md). Default: `[]`, with `pluginBarrel()` appended when missing.

#### `adapter`

Type: `Adapter`

Turns the input into Kubb's AST. For options, such as `adapterOas({ validate: true })`, install and import `@kubb/adapter-oas`, which `kubb` does not re-export. See the [adapter options](../adapters/adapter-oas.md). Default: `adapterOas()`, the [OpenAPI adapter](../adapters/adapter-oas.md) bundled with `kubb`.

#### `parsers`

Type: `Array<Parser>`

Turn file nodes into source text, each for the extensions in its `extNames`. A passed list, such as `[parserTs(), parserTsx()]` from [`@kubb/parser-ts`](../parsers/parser-ts.md), replaces the default. Default: `[parserTs(), parserTsx(), parserMd()]`, bundled with `kubb`.

#### `storage`

Type: `Storage`

Where generated files go, such as `memoryStorage()` from `kubb/kit`. See [Storage](../guides/architecture.md#storage) for a custom backend. Default: `fsStorage()`, which writes to disk.

#### `root`

Type: `string`

The project root that `input` and `output.path` resolve against. Default: the config file's folder, or the folder above `.config/` or `configs/`. A relative `root` resolves from that folder.

#### `diagnostics`

Type: `{ ignore?: Array<ProblemCode> }`

[Diagnostic codes](./diagnostics.md) to hide, such as `diagnostics: { ignore: ['KUBB_UNSUPPORTED_FORMAT'] }`. `ignore` drops listed warnings and info from the terminal, the reports, and `safeBuild().diagnostics`. Errors still show and fail the run. Default: none.

#### `security`

Type: `{ read?: boolean | { allow?: Array<string>; deny?: Array<string>; extensions?: Array<string> }; net?: boolean | { public?: boolean; allow?: Array<string>; deny?: Array<string>; proxy?: boolean; transport?: Transport } }`

Limits which local files (`read`) and hosts (`net`) a `$ref` may read, such as `security: { read: { allow: ['../shared-schemas'] } }`. Once set, Kubb starts from the [built-in rules](./security.md#the-built-in-rules): files inside `root`, public hosts only, and secret files such as `.env` always refused. A refused file or host fails the run with [`KUBB_ACCESS_REFUSED`](./diagnostics.md#kubb_access_refused). Default: none, so `kubb generate` reads every file and host.

[Security](./security.md) lists every setting, and [Limit what a spec may read](../guides/recipes.md#limit-what-a-spec-may-read) has a config for each common case.

## Notes

- Migration (5.42 → 5.43): `output.format` and `output.lint` accept `'bun'` (`bun fmt` / `bun lint --fix`); `'auto'` never picks it (5.43.0, #5057).
- Migration (5.40 → 5.42): the `reporters` option and `--reporter` were removed; drop `reporters` from your config (5.41.6, #5012).
- Migration (5.20 → 5.40): `shared: { path }` was added in 5.22.0 (#4352). `diagnostics: { ignore }` in 5.25.0 (#4759). `security` in 5.29.0 (#4842, and `kubb studio --allow-file-refs` was removed at the same time). A missing config, a missing `output.path`, or an unknown `output.format` / `output.lint` fails with `KUBB_INVALID_CONFIG`, and an invalid `include` / `exclude` / `override` fails with `KUBB_INVALID_PLUGIN_OPTIONS` (5.29.0, #4832). `output.postGenerate` keeps quoted arguments as one argument (5.29.0, #4834). `adapterOas` validates the spec only when `validate: true` (5.29.3, #4856). Plain output for CI / AI agents (5.32.0 / 5.33.0, #4895, #4904). The Config loading section, the `kubb validate` adapter selection, External `$ref` files, and the `input` / `output.path` / `output.clean` rows of Defaults come from the docs diff 5.20 → 5.40 (no individual changelog entry)
- Migration (5.11 → 5.20): the default `root` changed from `process.cwd()` to the folder of the config file; `input` accepts git inputs (`git+<repo>#<ref>:<path>`); the bare `@kubb/core` engine now applies `root`, `storage`, `output.format`, `output.lint`, and `output.defaultBanner`; bundler integrations apply the same defaults as `defineConfig` (docs diff 5.11 → 5.20, see also the Kubb changelog)
- The `input` requirement above applies when an adapter is set. The import integrations describe a config without `input` that only serves `*.openapi.yaml` imports ([openapi-import](../integrations/openapi-import.md)); both statements are kept as published.
- Source: https://kubb.dev/docs/5.x/reference/configuration (`docs/5.x/reference/configuration.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [plugin-options](./plugin-options.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [security](./security.md)
- [permissions](./permissions.md)
