# Configuration (kubb.config.ts)

`kubb.config.ts` controls how Kubb runs (which spec to read, where to write, which plugins to run). Default-export a call to `defineConfig`. The argument is an object, a Promise of one, an array, or a function that returns any of these.

## Signature / Usage

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  name: 'petStore',
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

Kubb loads the file given by `--config`; otherwise it loads the first `kubb.config.ts` (or a variant such as `.kubbrc.ts`) in the working folder or a parent. See Config loading below.

## Config formats

- 単一オブジェクト: 上記の形。`defineConfig` は config の Promise も受け付ける
- Function: when the config depends on how Kubb is run (watch mode, etc.)

```typescript
import { defineConfig } from 'kubb/config'

export default defineConfig(({ watch }) => ({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: !watch },
}))
```

CLI context the function receives:

| Name | Type | Description |
|------|------|-------------|
| `input` | `string \| undefined` | `kubb generate <input>` の位置引数。指定時は `config.input` を上書き |
| `watch` | `boolean \| undefined` | `true` in watch mode |
| `logLevel` | `'silent' \| 'info' \| 'verbose' \| undefined` | The current `--log-level` |
| `reporters` | `Array<ReporterName> \| undefined` | `--reporter` の reporter 名（例 `['json']`）。フラグなしでは `undefined` |
| `config` | `string \| undefined` | The value of the `--config` flag, or `undefined` (when the CLI auto-detected the config file) |

- Array: generate multiple specs with one command. A function may also return an array. Kubb stops with `KUBB_INVALID_CONFIG` if the export (or the function's return value) is neither a config object nor a non-empty array. When the specs define the same schemas, set `shared` to generate them only once

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig([
  { name: 'petStore', input: './petStore.yaml', output: { path: './src/gen/petStore' }, plugins: [pluginTs()] },
  { name: 'stripe', input: './stripe.yaml', output: { path: './src/gen/stripe' }, plugins: [pluginTs()] },
])
```

## Defaults

`kubb/config` の `defineConfig` と `kubb` の `createKubb` が省略時に補う値。素の `@kubb/core` エンジンが補うのは `root` / `storage` / `output.format` / `output.lint` / `output.defaultBanner` のみ。

| Field | Default |
|-------|---------|
| `input` | None. Required when there is an adapter |
| `output.path` | None. Required |
| `output.clean` | `false` |
| `root` | The folder of the config file (one level up for a config inside `.config/` / `configs/`). `process.cwd()` when you call `createKubb` yourself |
| `adapter` | `adapterOas()`（同梱 OpenAPI adapter） |
| `parsers` | `[parserTs(), parserTsx(), parserMd()]` |
| `reporters` | `[cli, json, file, html]` |
| `plugins` | 未指定時に `pluginBarrel()` を末尾に追加 |
| `storage` | `fsStorage()` |
| `output.barrel` | `false`（root の `index.ts` は書かれない。各 plugin は自身の既定 `output.barrel` で自前の barrel を書く） |
| `output.format` | `false` |
| `output.lint` | `false` |
| `output.defaultBanner` | `'simple'` |

bundler 連携は `defineConfig` と同じ既定を適用する。実行サマリーは出力するが `json` / `file` / `html` reporter は実行しない。

## Options / Props

### Top-level

| Name | Type | Description |
|------|------|-------------|
| `name` | `string` | この config の名前。CLI が実行の見出しとして入力とともに表示（例 `petStore ./petStore.yaml`）。未指定は `kubb` と表示 |
| `input` | `string \| Record<string, unknown>` | spec の場所: ローカルパス / URL / git リポジトリ内のファイル / インライン OpenAPI（JSON・YAML 文字列）/ パース済みオブジェクト。adapter 設定時は必須。`defineConfig` は常に adapter を設定するため `input` なしは `KUBB_INPUT_REQUIRED` で停止。`adapter` なしの plugin-only モードは `@kubb/core` の `createKubb` のみ |
| `output` | `object` | 出力先と書き込み方法（下表） |
| `plugins` | `Array<Plugin>` | プラグイン配列。依存先が先に実行される。必須の依存が欠けると `KUBB_MISSING_DEPENDENCY` で失敗 |
| `shared` | `{ path: string }` | Output directory for schemas that multiple configs in `defineConfig([...])` define identically. Each schema is written once under `path` (relative to `root`), and the other generated files import it from there. Pass the same value to every config that shares (see shared below) |
| `adapter` | `Adapter` | Converts the input into the universal AST (e.g. `adapterOas()`). The `defineConfig` default is the `adapterOas()` bundled with `kubb`. To pass options such as `adapterOas({ validate: true })`, install and import `@kubb/adapter-oas`, which `kubb` does not re-export |
| `parsers` | `Array<Parser>` | Convert file nodes into source text. Each parser declares the extensions it handles with `extNames`. The list you pass replaces the default |
| `storage` | `Storage` | Where generated files are persisted. Default `fsStorage()` (disk). `memoryStorage()` from `kubb/kit` keeps them in memory |
| `root` | `string` | プロジェクトルート（絶対、または config ファイル基準の相対）。`input` と `output.path` はこれを基準に解決。既定は config ファイルのフォルダー（`.config/` や `configs/` 内の config ならその 1 つ上） |
| `reporters` | `Array<Reporter>` | The available reporters. Default `[cli, json, file, html]`. `--reporter` selects which to run, and the default is `cli` (outside an interactive terminal, such as in CI or when run by an AI agent, it prints plain text). HTML runs only when selected with `--reporter html` |
| `diagnostics` | `{ ignore?: Array<string> }` | Diagnostic codes to hide. Warnings / infos with a code listed in `ignore` are dropped from the terminal, the reports, and `safeBuild().diagnostics`. Errors are still shown and still fail the run |
| `security` | `{ read?: boolean \| { allow?: string[]; deny?: string[] }; net?: boolean \| { allow?: string[]; deny?: string[] } }` | Restricts the local files (`read`) and hosts (`net`) that `$ref` can read. When unset, `kubb generate` reads all files and all hosts. When set, it starts from the built-in rules (only files inside `root`, only public hosts, and secrets such as `.env` are always denied). A refusal fails with `KUBB_ACCESS_REFUSED` ([security](./security.md)) |

入力文字列が `{` / `[` で始まる、複数行、または YAML の `openapi:` / `swagger:` で始まる場合はインライン内容として扱う。`git+` で始まる文字列は git 入力。それ以外はファイルパスまたは URL（相対パスは `root` 基準で、インライン内容・パース済みオブジェクト内の相対 `$ref` ファイルも `root` 基準。URL 入力の `$ref` はローカルファイルを読まない）。

git 入力は `git+<repo>#<ref>:<path>` 形式。`<ref>` はブランチ・タグ、またはホストが SHA 指定 fetch を許す場合は完全なコミット SHA（GitHub / GitLab は可）。`<ref>:` を省略すると既定ブランチ。Kubb は一時フォルダーへ shallow `git fetch` するため `PATH` 上の `git` が必要で、private リポジトリは自身の git 認証情報を使う。

```typescript
import { defineConfig } from 'kubb/config'

export default defineConfig({
  input: 'git+https://github.com/org/api.git#v2:specs/openapi.yaml',
  output: { path: './src/gen' },
})
```

### output

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `output.path` | `string` | — (required) | 生成ファイルのディレクトリ。絶対または `root` 基準 |
| `output.mode` | `'file' \| 'directory'` | `output.path` の形に従う | plugin の `output` に設定する（root の `output` ではない）。`'file'` は単一ファイル（`output.path` に拡張子が必要）、`'directory'` は operation / schema ごとに 1 ファイル |
| `output.clean` | `boolean` | `false` | Empties `output.path` (and the shared directory too when `shared` is set) before regenerating. Stops with `KUBB_CLEAN_ROOT` if `output.path` is the project root or its parent |
| `output.format` | `'auto' \| 'prettier' \| 'biome' \| 'oxfmt' \| false` | `false` | 各生成ファイルに適用する formatter。`'auto'` は oxfmt → Biome → Prettier の順に検出 |
| `output.lint` | `'auto' \| 'eslint' \| 'biome' \| 'oxlint' \| false` | `false` | 生成後の linter。`'auto'` は oxlint → Biome → ESLint の順に検出 |
| `output.postGenerate` | `Array<string \| { name?: string; command: string }>` | — | Commands run in order from `root` after format / lint (type checks, etc.). `{ name, command }` labels the step in the CLI output. Commands run without a shell; quotes are kept as one argument, as in `--config="my config.json"`, but `&&`, pipes, `VAR=1 cmd`, and globs are treated as plain text. Use `npm run <script>` to chain steps. Format, lint, and `postGenerate` run only after an error-free build, and failures are `KUBB_FORMAT_FAILED` / `KUBB_LINT_FAILED` / `KUBB_POST_GENERATE_FAILED` |
| `output.barrel` | `{ type: 'all' \| 'named' } \| false` | `false` | `output.path` の root `index.ts`。plugin は自身の `output` に `barrel` が無いときのみこの値を継承 |
| `output.defaultBanner` | `'simple' \| 'full' \| false` | `'simple'` | 各ファイル先頭の自動生成バナー。`'full'` は `Source` / `Title` / `OpenAPI spec version` を追加 |
| `output.banner` | `string \| ((meta: BannerMeta) => string)` | — | 個別 plugin に設定。root の `output` は `defaultBanner` のみ |
| `output.footer` | `string \| ((meta: BannerMeta) => string)` | — | `banner` と同型で末尾に追加 |

`BannerMeta` は document の `InputMeta`（`title` / `description` / `version` 等）を拡張し、次を持つ:

| Name | Type | Description |
|------|------|-------------|
| `filePath` | `string` | 生成中ファイルの完全な出力パス |
| `baseName` | `string` | ファイル名のみ（例 `stocks.ts`） |
| `isBarrel` | `boolean` | `index.ts` barrel なら `true` |
| `isAggregation` | `boolean` | group の `[dir]/[dir].ts` 集約ファイルなら `true` |

```typescript
pluginTs({ output: { path: 'types.ts' } }),
pluginAxios({ output: { path: 'clients', mode: 'directory' }, group: { type: 'tag' } }),
```

```typescript
output: {
  path: './src/gen',
  postGenerate: [{ name: 'types', command: 'npm run typecheck' }, 'biome check --write ./src/gen'],
},
```

## Notes

- `clean: true` は出力ディレクトリ全体を削除する。専用の出力フォルダでのみ使うこと
- `mode` は通常指定不要（拡張子ありのパス = 単一ファイル、なし = ディレクトリ）。generator plugin の既定は拡張子なし（例 `'types'`）だが `@kubb/plugin-redoc` のみ単一ファイル `'docs.html'`。`group` は推論されたディレクトリモードで動く。ファイルモード（明示・拡張子からの推論とも）と `group` の併用は `KUBB_INVALID_PLUGIN_OPTIONS` でビルド停止
- barrel の `index.ts` はデフォルトでは banner なし。plugin が `output.banner` を設定すると `isBarrel: true` で関数が実行される
- adapter / parser / storage をカスタムする例: `adapterOas({ validate: true })`、`parsers: [parserTs(), parserTsx()]`、`storage: memoryStorage()`（`kubb/kit` から import）
- Source: https://kubb.dev/docs/5.x/reference/configuration (kubb@5.40.0, docs/5.x/reference/configuration.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `shared: { path }` was added in 5.22.0 (#4352). `diagnostics: { ignore }` in 5.25.0 (#4759). `security` in 5.29.0 (#4842, and `kubb studio --allow-file-refs` was removed at the same time). A missing config, a missing `output.path`, or an unknown `output.format` / `output.lint` fails with `KUBB_INVALID_CONFIG`, and an invalid `include` / `exclude` / `override` fails with `KUBB_INVALID_PLUGIN_OPTIONS` (5.29.0, #4832). `output.postGenerate` keeps quoted arguments as one argument (5.29.0, #4834). `adapterOas` validates the spec only when `validate: true` (5.29.3, #4856). `versions` / `files` in `--reporter json` (5.32.0, #4895). Plain output of `reporters` for CI / AI agents (5.32.0 / 5.33.0, #4895, #4904). The Config loading section, the `kubb validate` adapter selection, External `$ref` files, and the `input` / `output.path` / `output.clean` rows of Defaults come from the docs diff 5.20 → 5.40 (no individual changelog entry)
- Source inconsistency: the official `security` type shows `read` / `net` as `{ allow?, deny? }` only, but the [security](./security.md) page and the `@kubb/core` 5.40.0 type definitions (`SecurityRead` / `SecurityNet` in `dist/index.d.ts`) also have `read.extensions`, `net.public`, `net.proxy`, and `net.transport`. The type in the table above is as written on the official page
- Source inconsistency: the official page makes the default of `root` the folder of the config file, but the doc comment of `UserConfig.root` in the `@kubb/core` 5.40.0 type definitions still says `@default process.cwd()`. The official page states that `createKubb` without a config file uses `process.cwd()`. The Defaults table above follows the official page
- Migration (5.11 → 5.20): the default `root` changed from `process.cwd()` to the folder of the config file; `input` accepts git inputs (`git+<repo>#<ref>:<path>`); the bare `@kubb/core` engine now applies `root`, `storage`, `output.format`, `output.lint`, and `output.defaultBanner`; bundler integrations apply the same defaults as `defineConfig` (docs diff 5.11 → 5.20, see also the Kubb changelog)
- The `input` requirement above is stated for `kubb generate` / `createKubb`. The import integrations say a config without `input` only serves `*.openapi.yaml` imports (integrations/overview "Import a spec", openapi-import: "Leave `input` out to import specs only"). Both statements are kept as published; omit `input` only for import-only configs and keep it for `kubb generate` (Source: https://kubb.dev/docs/5.x/integrations/openapi-import, kubb@5.40.0, retrieved 2026-12-10)

### shared

`shared` is the output location for schemas that multiple entries of an array config define identically. Pass the same value to every config:

```ts
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

const shared = { path: './src/gen/common' }

export default defineConfig([
  {
    input: './animals.json',
    output: { path: './src/gen/animals' },
    shared,
    plugins: [pluginTs(), pluginZod()],
  },
  {
    input: './fruits.json',
    output: { path: './src/gen/fruits' },
    shared,
    plugins: [pluginTs(), pluginZod()],
  },
])
```

If `animals.json` and `fruits.json` both define `Name`, Kubb writes `src/gen/common/types/Name.ts` only once, and `src/gen/animals/types/Animal.ts` imports it.

- Schemas whose definitions differ between configs are shared by the largest group of matches, the others keep their own copies, and Kubb warns by name
- A plugin with `output.mode: 'file'` or its own `file.path` shares nothing. The same applies to the managed Studio runner
- A barrel re-exports the shared schemas that the config defines. The shared directory gets no barrel
- `output.format` / `output.lint` / `output.clean` also apply to the shared directory
- Put `path` outside every `output.path`, and keep plugin options aligned across configs. If two configs write a shared file with different content, Kubb warns (`KUBB_SHARED_FILE_MISMATCH`) and the last config wins

### Config loading

`kubb generate` without `--config` looks for a config file and uses its default export as the config for each entry.

- In each folder, `.kubbrc.*` comes before `kubb.config.*`, and the folder itself comes before its `.config/` and `configs/` subfolders
- Extensions are tried in the order `.ts`, `.mts`, `.cts`, `.js`, `.mjs`, `.cjs`
- If nothing matches, the CLI stops and suggests `kubb init` (`KUBB_CONFIG_NOT_FOUND`)
- Without `root`, the root is the folder of the config file (its parent for a config inside `.config/` / `configs/`). A relative `root` is resolved from that folder. `createKubb` without a config file uses `process.cwd()`
- Without `kubb generate`, only some of the Defaults apply: `createKubb` from `@kubb/core` applies only the defaults for `root` / `storage` / `output.format` / `output.lint` / `output.defaultBanner`. Build tool integrations apply the `defineConfig` defaults but run only the summary reporter
- `kubb add` / `kubb update` / `kubb list` / `kubb remove` look for the config the same way as `kubb generate`

`kubb validate` selects the adapter from the config it finds:

| Situation | Adapter |
|-----------|---------|
| A config was found or passed | The adapter of each entry. A local path is resolved from the entry's `root`, otherwise from the current folder |
| A config entry has no adapter | None. The command fails |
| There is no config, or the found config cannot be loaded | `@kubb/adapter-oas`. If the `--config` file cannot be loaded, the command fails |

An array config that repeats the same adapter and input validates that pair only once. URL and git inputs are passed through as they are (a git input is fetched into a temporary folder, validated, and deleted).

### External `$ref` files

- A relative `$ref` is resolved from the folder of the input file
- An object / inline input has no file, so it is resolved from `root`
- OpenAPI 3.2 `$self` changes the base
- Each request for a URL input and for a `$ref` URL stops after 30 seconds

What a `$ref` can read depends on where Kubb runs:

| Run | Local `$ref` files | `$ref` URLs |
|-----|--------------------|-------------|
| `kubb generate` (without `security`) | Any file | Any host |
| `kubb generate` (with `security`) | What the rules allow | What the rules allow |
| URL input | None (a fetched spec cannot read local files) | Same as above |
| Self-hosted Kubb Studio runner without `security` | Files inside the project or input folder | Public hosts only |
| Hosted (managed) Kubb Studio runner | Files inside the git input's repository | Public hosts only |

See [security](./security.md) for the definition of a public host. Kubb checks redirects with the same rules. To fix a refused `$ref`, move the file into the project, inline the schema, or (except on a hosted runner) allow the folder with `read` and the host with `net.allow` in `security`.

## Related

- [plugin-options](./plugin-options.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [security](./security.md)
- [permissions](./permissions.md)
