# Diagnostics

ビルド失敗時に Kubb が表示する診断メッセージの仕様（docs 5.x reference/diagnostics）。安定したコード、メッセージ、ドキュメント該当箇所、推奨される修正方法を含む。

## メッセージ形式

ターミナルではコードが右側に表示され、下にリンクが付く。プラグインが報告した問題はそのプラグイン名の下に並ぶ。

```text
  ✖ Could not find a definition for #/components/schemas/Owner.     KUBB_REF_NOT_FOUND
    at   petStore.yaml:336:17
    fix  Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
    ↳ Learn more  kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found
```

In an interactive terminal, this Terminal format is used. When CI, a pipe, or an AI coding agent reads the output, the Plain format (the plain output of `kubb generate`) is used, which prints labeled plain lines including the cause (`why:`) and the fix (`fix:`). Issues that come from a plugin carry the plugin name in square brackets after the code. On a crash, `caused by:` and the first `stack:` frame are added. The exit code is 1 (2 with `--check`). Use `--reporter json` for machine-readable output.

```text
✗ kubb generate failed · 1 error · 202ms
output: ./src/gen

error KUBB_REF_NOT_FOUND: Could not find a definition for #/components/schemas/Owner.
  at: petStore.yaml:336:17 (#/components/schemas/Owner)
  why: A `$ref` could not be resolved in the source document.
  fix: Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
  docs: https://kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found

next: fix the errors above, then run `kubb generate` again
```

## Severity（深刻度）

| Severity | 効果 |
|----------|------|
| error | 非ゼロ終了コードで実行を失敗させる |
| warning | 報告され、実行は継続する |
| info | 助言的。実行を失敗させない |

Warning / info codes can be hidden by listing them in the config `diagnostics.ignore` ([configuration](./configuration.md)). Errors cannot be hidden.

### Crashes

`KUBB_ADAPTER_FAILED` / `KUBB_PARSER_FAILED` / `KUBB_PLUGIN_FAILED` / `KUBB_INTERNAL_ERROR` / `KUBB_UNKNOWN` indicate a crash. The Plain format, `--verbose`, and `--reporter json` print the stack. Report it with the stack and a fragment of the spec that reproduces it. If the extension sets `meta.issues`, Kubb prints a `report:` link.

## 診断コード一覧

### Errors

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_ADAPTER_FAILED` | adapter が入力のパース中に予期しないエラーを throw。意図して報告されるエラー（`KUBB_REF_NOT_FOUND` など）は固有コードを持つ。入力と adapter オプションを確認。バグなら stack を添えて報告（`--reporter json` の `stack`、adapter が `meta.issues` を設定していれば `report:` リンク） |
| `KUBB_ADAPTER_REQUIRED` | `@kubb/plugin-redoc` ran without an OpenAPI adapter, or `kubb validate` loaded a config entry that has no adapter. Set `adapter: adapterOas()` in `kubb.config.ts`. `defineConfig` supplies the OpenAPI adapter when `adapter` is omitted, so this code appears only with a custom adapter, a config that does not use `defineConfig`, or `createKubb` from `@kubb/core` |
| `KUBB_BARREL_DUPLICATE_EXPORT` | 同じ barrel ディレクトリの 2 ファイルが同名を export。barrel は最初の export を残し他を落とす（生成コードはパース可能だが実行は失敗扱い）。宣言名・resolver・出力ディレクトリを変更。型と値は同名可 |
| `KUBB_CLEAN_ROOT` | `output.path` or `shared.path` resolves to the project root or its parent, so `output.clean` would delete `kubb.config` and the sources. Use a generated-only subdirectory such as `./src/gen`. If there are hand-written files, disable `output.clean` |
| `KUBB_CONFIG_EDIT_FAILED` | Kubb cannot safely edit the config file (adding, removing, or disabling a plugin, etc.). The message shows the edit and the reason it was refused; edit the file by hand |
| `KUBB_CONFIG_FAILED` | The config file threw while loading, or does not export a configuration. Fix the error in `caused by:` and export a config or a list of configs |
| `KUBB_CONFIG_NOT_FOUND` | There is no `--config`, and no `kubb.config.*` / `.kubbrc.*` exists in the folder, its `.config/` / `configs/` subfolders, or any parent folder. Run `kubb init` or pass the path with `--config` |
| `KUBB_FORMAT_FAILED` | 生成ファイルへのフォーマッター処理が失敗（ファイルは書かれるが実行は失敗扱い）。フォーマッターのインストールと設定を確認、または `output.format` を変更 |
| `KUBB_GIT_INPUT_FAILED` | git `input`（`git+<repo>#<ref>:<path>`）の形式が不正、または `git` が fetch できない（git 未インストール・リポジトリや ref が無い・認証拒否）。`git+<repo>#<ref>:<path>` 形式で書き、`git fetch --depth 1 <repo> <ref>` を自分で実行して git のエラーを確認し、private リポジトリは credential helper か SSH key を設定 |
| `KUBB_INCOMPATIBLE_DEPENDENCY` | プラグインの `dependencies` の `version` 範囲に対し、設定済みプラグインの `meta.version` が範囲外（`meta.version` が無ければチェックしない）。範囲内の依存を入れるか、インストール済み依存に対応するプラグイン版を入れる |
| `KUBB_INCOMPATIBLE_EXTENSION` | プラグインの `meta.compatibility.kubb` / `meta.compatibility.node` が実行中の Kubb / Node.js を満たさない（プラグイン実行前に検査）。Kubb / Node.js を範囲内へ更新、または対応するプラグイン版を入れる |
| `KUBB_INLINE_FAILED` | inline ソースのみのファイルから import した名前を Kubb が置換できない（inline 定義が無い・自己参照・拡張子の parser が inline 非対応）。1 件の診断が全問題を列挙。その inline ファイルは書かれず実行は失敗扱い。import する全名に inline 定義を与える、inline 対応 parser を登録する、またはソースの inline 指定をやめる |
| `KUBB_INPUT_NOT_FOUND` | `input`（または `kubb generate PATH`）のファイルが読み込めない。ファイルの存在と可読性を確認。`kubb.config.ts` からの相対パス・絶対パス・リモート仕様の完全な URL を使う |
| `KUBB_INPUT_REQUEST_FAILED` | The `input` URL or a `$ref` returned 4xx / 5xx (the server was reached). Open the URL and check the response. Kubb does not send credentials, so for 401 / 403 use a local copy. 404 means a wrong path; 5xx is a server-side failure. Extension commands also report this when the registry index is invalid |
| `KUBB_INPUT_REQUIRED` | adapter があるが `input` が無い。`input` にファイルパス・URL・インライン JSON/YAML 仕様・パース済みドキュメントを設定。ドキュメントをマージする場合は少なくとも 1 つの input を渡す |
| `KUBB_INPUT_UNREACHABLE` | The `input` URL, a `$ref` URL, or the registry did not respond (failed before a status was obtained). Check that the host is up and reachable from this machine, including through a VPN / proxy. The message shows the cause (connection refused, unknown host, expired certificate, timeout). For a local server, check the port |
| `KUBB_INSECURE_URL` | A URL that sends credentials or installs a package is plain `http://` on another machine, or is an IP address where a hostname is required. Use `https://`. Plain `http://` is allowed only for `localhost` / `127.0.0.1` / `[::1]` |
| `KUBB_INTERNAL_ERROR` | Kubb が想定しない状態に到達（設定や仕様ではなく Kubb のバグ）。`--reporter json` か `--verbose` で stack を取得し、再現する仕様と設定で issue を作成 |
| `KUBB_INVALID_ARGUMENT` | A command flag, argument, or environment variable is missing, or the command cannot use the value. The command exits with exit code 2. Pass the value the message asks for. See `--help` for the list of flags |
| `KUBB_INVALID_DOCUMENT` | `input` から解決したドキュメントを OpenAPI / Swagger として読めない（JSON / YAML 構文エラー、`openapi` も `swagger` も無い、OpenAPI 3.1 へアップグレード不可）。メッセージの行の構文を直し、`input` が HTML ページでなく仕様を指しているか確認。Swagger 2.0 / OpenAPI 3.0 / 3.1 / 3.2 のドキュメントを使い、ラッパーでなくドキュメント自体を渡す。バージョン欠落は validation 無効でも失敗する |
| `KUBB_INVALID_CONFIG` | Kubb stops before generation: the config does not export a config object or a non-empty array (for example a config function returns `null`; the message names the file), `output.path` is missing, or `output.format` / `output.lint` is an unknown tool name such as `'prettierr'`. Export `defineConfig({ ... })` (or a function that returns it), set `output.path`, and set `output.format` / `output.lint` to `'auto'` / `false` / a tool the message lists |
| `KUBB_INVALID_PLUGIN_OPTIONS` | Plugin options that cannot hold at the same time. Examples: `group` with file output (`output.mode: 'file'`, or an `output.path` with an extension); `sdk.mode: 'tag'` with `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`; a value the plugin does not accept; a `plugins` entry passed without calling it, such as `pluginTs`; a duplicate of the same plugin or a cycle in plugin `dependencies`; an extension without `meta.name` / `name`; a `dateParser` of `@kubb/plugin-faker` that cannot format the adapter's `dateType: 'date'`; an invalid regular expression in `include` / `exclude` / `override` (such as `'('`). Fix the place the message names. A single file has neither grouping nor splitting, so remove `group`, use `sdk.mode: 'flat'`, or write to a directory |
| `KUBB_INVALID_SERVER_VARIABLE` | server variable の値が `enum` で許可されない。enum が許す値を選ぶ、default を直す、enum をサーバーに合わせる |
| `KUBB_LEGACY_INPUT` | `input` が `{ path }` / `{ data }` ラッパー（v4 の形式）。`input: { path: './spec.yaml' }` を `input: './spec.yaml'`、`input: { data: spec }` を `input: spec` に置換 |
| `KUBB_LINT_FAILED` | 生成ファイルへのリンター処理が失敗（ファイルは書かれるが実行は失敗扱い）。リンターのインストールと設定を確認、生成ファイル向けにルールを調整、または `output.lint` を変更 |
| `KUBB_MISSING_DEPENDENCY` | プラグインが `dependencies` レコードで `optional: true` なしに別プラグインを挙げ、config に無い（`dependencies` 配列は順序付けのみでこのコードを出さない）。不足プラグインをインストールし `kubb.config.ts` の `plugins` に追加 |
| `KUBB_MODULE_NOT_FOUND` | A package that Kubb or an extension loads at run time is missing, or the installed version does not work. Install the package the message names. `caused by:` shows the load error |
| `KUBB_MOVED_TO_KIT` | A resolver, generator, or macro helper such as `defineResolver` / `addGenerator` was called from `@kubb/core`. These have moved to `@kubb/kit` (see deprecations). `@kubb/kit` 5.23.1 still imports from core, so pairing it with a newer `@kubb/core` causes this error. The deprecated `ctx.driver.getResolver(name)` is also reported for a plugin that has no resolver set with `setResolver`. Import the helpers from `kubb/kit`, and replace `ctx.driver.getResolver(name)` with `ctx.getResolver(name)` in templates and with `getResolver(name)` from `kubb/kit` in other hooks. If a plugin is the cause, run `pnpm update "@kubb/*"` to align all @kubb packages to the same version |
| `KUBB_NO_CONTEXT` | A `kubb/kit` composable such as `useKubb()` ran outside a plugin hook (`setup`, `kubb:plugin:setup`, a hook in the plugin's `hooks` map, or a visit hook). For a plugin defined with `defineExtension` from `@kubb/core`, `addTemplate()` / `setResolver()` / `addMacro()` / `setMacros()` are also reported. `setOptions()` / `useOptions()` / `injectFile()` are reported in hooks other than `setup` and `kubb:plugin:setup`. Call it inside a hook (or in code the hook awaits), and define the plugin with `defineExtension` from `kubb/kit` |
| `KUBB_PARSER_FAILED` | パーサーが生成ファイルの出力中に予期しないエラーを throw。パーサーオプションを確認。バグなら stack を添えて報告（`meta.issues` があれば `report:` リンク） |
| `KUBB_PATH_TRAVERSAL` | 解決した出力パスが出力ディレクトリの外に出る。生成パスを `output.path` 内、resolver の `file.path` を出力ディレクトリ内に保つ。仕様や `group.name` 由来の名前の `..` とパス区切りを拒否 |
| `KUBB_PLUGIN_FAILED` | プラグインが生成中に throw、または `ctx.error` で error を報告。プラグインオプションと `at:` ポインタのノードを確認。バグなら stack と再現する仕様断片を添えて報告。構造化エラーは `Diagnostics.Error` / `Diagnostics.report` |
| `KUBB_PLUGIN_NOT_FOUND` | A required plugin is missing from the config, or `getResolver` was given a name that is neither a configured plugin nor a provided one. Add the needed plugin to `plugins` (order does not matter), or remove the plugin that depends on it. For `getResolver`, fix the name. In v5 the adapter reads OpenAPI, so do not add `@kubb/plugin-oas`. `kubb init --plugins` also reports ids that are not in the registry |
| `KUBB_POST_GENERATE_FAILED` | `output.postGenerate` のコマンドが非ゼロ終了（フォーマット・lint の後に実行。ファイルは書かれるが実行は失敗扱い）。プロジェクトルートから手動実行し、バイナリ・綴り・設定を確認 |
| `KUBB_REF_NOT_FOUND` | A `$ref` points to a definition that does not exist, or to a file / URL that Kubb cannot read. Add the definition or file, or fix the `$ref`, and run [`kubb validate`](../commands/validate.md). Kubb rejects some local `$ref` files, such as a `$ref` from a URL input to a local file (for the Studio runner rules, see "External `$ref` files" in configuration). An unreadable `$ref` inside an `x-` vendor extension is only a warning, because Kubb does not read the extension and the output does not change |
| `KUBB_ACCESS_REFUSED` | The run's `security` rules refused a local file or host. This is mostly what a `$ref` points to, but it is also reported for a URL / git `input` and for the CLI's own requests. Secret files such as `.env` and keys are always refused. Files outside the project and non-public hosts are refused unless `security` allows them. Move the file into the project, inline the schema, or serve it from a public URL. When the message names a host, add it to `net.allow` in [security](./security.md) |
| `KUBB_REGISTRY_FAILED` | The extension registry did not return a usable list of extensions. Point `KUBB_REGISTRY` at the Kubb registry, or unset it |
| `KUBB_RENDER_FAILED` | A JSX template returned something the renderer cannot handle: text outside `<Code>` / `<Raw>`, a Promise from an `async` component, or a React element. Keep components synchronous, set `jsxImportSource` to `@kubb/renderer-jsx`, and wrap text in `<Code>` / `<Raw>` |
| `KUBB_STUDIO_BUILD_FAILED` | `kubb studio build` cannot package the output: the size limit was exceeded, two files have the same path, a path is too long, or the `dist` build failed. Follow the fix in the message (for example reduce the generated files with `include` / `exclude`) |
| `KUBB_STUDIO_COMMAND_REFUSED` | The runner refused a Kubb Studio command: there is no permission, another command is running, or the request is invalid. Grant the permission with `kubb studio permissions`, or wait for the running command |
| `KUBB_STUDIO_INCOMPATIBLE` | Kubb Studio needs a runner newer than this Kubb version. Update `kubb` in the project, or pull the latest `kubblabs/kubb-runner` image |
| `KUBB_STUDIO_NOT_PAIRED` | This machine has no runner token for the Studio URL, and it cannot be paired here, as in CI. Run `kubb studio pair` on a machine with a browser. In CI, use `kubb studio build` or `KUBB_STUDIO_PAIRING_CODE` |
| `KUBB_STUDIO_PROTOCOL` | Kubb Studio answered a pairing or token request without the fields the runner needs. Retry later, and if it persists, update `@kubb/cli` |
| `KUBB_STUDIO_REFUSED` | Kubb Studio refused the pairing code or the runner token. A code is valid once for 5 minutes, and a token becomes unusable when it expires or is revoked. For a runner paired by an MCP client, get a new code with the `kubb_pair_runner` tool; otherwise pair again with [`kubb studio pair`](../commands/studio.md) |
| `KUBB_STUDIO_WORKER_FAILED` | The `kubb studio start` worker cannot start, stop, or be verified, or is already running for this project. Read the `worker.log` that `kubb studio start` prints. Run `kubb studio stop` before `kubb studio run`. If another program is using the port, set `KUBB_STUDIO_CONTROL_PORT` |
| `KUBB_UNKNOWN` | 固有コードを持たない未分類エラーのフォールバック。`kubb generate --reporter file` で `.kubb/` 配下のログを取得、または `--verbose`。メッセージと stack を確認し、不明なものは `Environment:` ブロックと共に報告（CLI 出力では未分類エラーに汎用の fix が出て docs URL は無い） |

### Warnings

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_INVALID_SPEC` | The document fails OpenAPI schema validation. The output may be incomplete or invalid. `kubb generate` reports this only when the adapter has `validate: true` (the default of `validate` in `@kubb/adapter-oas` is `false`). List all problems with `kubb validate`, or skip the check with `validate: false` on the adapter. `kubb validate` reports every problem as an error and exits with exit code 1. `kubb validate` also prints the line and column of the problem (for example `at: openapi.yaml:8:9`) |
| `KUBB_DUPLICATE_OPERATION_ID` | Two operations share an `operationId`, so the later ones get a `_2` / `_3` ... suffix. Generated ids also collide (`/a-b` and `/a/b` both give `get_a-b`). Ids that produce the same generated name, such as `get-pets` and `getPets`, are treated as identical. The suffix never takes an id that another operation declares. Give each operation a unique `operationId` |
| `KUBB_OUTPUT_PASSES_SKIPPED` | `output.format` / `output.lint` / `output.postGenerate` is set but the `storage` name is not `fs`, so Kubb cannot tell that the files are on disk and skips those passes and the output manifest. Run the tools yourself after the build, or remove the options. A custom storage that writes `output.path` to disk can use the name `fs` |
| `KUBB_OUTSIDE_OUTPUT` | A plugin wrote a file outside `output.path` and `shared.path`. Kubb writes it, but `output.clean` does not delete it. Keep every path built from the plugin's `output.path` and `group.name` inside `output.path` |
| `KUBB_SHARED_FILE_MISMATCH` | Configs that use the same `shared.path` generate different content for one shared file, and the config that writes last wins. Give those configs the same plugin options and banner |
| `KUBB_ALIAS_CYCLE` | 互いを `$ref` するだけのスキーマがループを作り、生成する形が無い。Kubb は `unknown` に解決する。いずれかのスキーマに実際の定義を与えるか、ループを閉じる `$ref` を外す |
| `KUBB_DUPLICATE_DISCRIMINATOR` | 複数の `oneOf` / `anyOf` メンバーが `discriminator` プロパティを同じ値に固定し、値で分岐を選べない。Zod の `z.discriminatedUnion` は最初の parse で throw する。各メンバーに固有の値を与えるか、`discriminator` を外して形で照合する |
| `KUBB_PLUGIN_WARNING` | プラグインが `ctx.warn` で致命的でない警告を報告。メッセージを読み入力かプラグインオプションを調整。プラグイン作者は `Diagnostics.report` で安定コードと位置を付けられる |
| `KUBB_UNSUPPORTED_FORMAT` | A schema `format` that has no type mapping (falls back to the base type). Use a supported format, omit it if the base type is enough, or map it with a custom parser / plugin. If a plugin already handles that format, add the code to `diagnostics.ignore`. Each format is reported once, at the first schema that uses it, with a count |

### Info

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_DEPRECATED` | 参照先のスキーマ・operation が `deprecated`。可能なら移行。生成は変わらず、通知は毎回出うる |
| `KUBB_PERFORMANCE` | プラグインの経過時間（ビルド中にプラグインごとに 1 つ）。ターミナル診断としては表示されない。`kubb generate --verbose` でタイミングを確認。合計は生成時間で、config 読み込み・format・lint・post-generate は含まない |
| `KUBB_PLUGIN_INFO` | プラグインが `ctx.info` で情報メッセージを報告。対応不要。サマリーと JSON レポートに現れる |
| `KUBB_UPDATE_AVAILABLE` | A Kubb version newer than the one running has been published to npm. Run [`kubb self-update`](../commands/self-update.md), then run [`kubb update`](../commands/update.md) for extensions. npm is queried at most once per 24 hours and the result is stored in `KUBB_HOME` (default `~/.kubb`), so the notice also appears on runs that do not query. `kubb generate` reports this code. Every command other than `generate` and `self-update`, as well as `kubb --version` / `kubb --help`, prints `Update available: v5.14.2 → v5.34.0. Run kubb self-update to update.` to stderr (not when stderr is not a terminal, when an AI coding agent is running it, or with `--json` / `--reporter json`). The check is not made in CI (detected by variables such as `CI` / `GITHUB_ACTIONS`). If npm does not respond, it is not queried again until the next interval |

## マシン可読出力

```bash
kubb generate --reporter json
```

安定したレポートを stdout に JSON 配列で出力する（config ごとに 1 レポート。単一 config でも `[ ... ]`）。CI がターミナル出力のスクレイピングなしで診断を読める。

| フィールド | 内容 |
|-----------|------|
| `name` | config 名（無名なら空） |
| `status` | 実行結果（例: `"failed"`） |
| `plugins` | `{ passed, failed: [...], total }` |
| `counts` | `problem` 診断の severity 別合計 `{ errors, warnings, infos }` |
| `filesCreated` / `filesUnchanged` / `filesFromLockfile` / `dryRun` / `durationMs` / `output` | Number of generated files, number of unchanged files, number of files taken from the lockfile, whether it was a dry run, elapsed time, and output destination |
| `versions` | The Kubb version and the installed version of each package that ships `kubb-extension.json` (Kubb Studio returns the same list for a run as well) |
| `timings` | プラグイン別所要時間（遅い順） |
| `fileChanges` | File and line changes, when collected |
| `files` | When collected, each added, changed, or deleted file as `{ path, status, additions, deletions }` (sorted by path; `path` is relative to `root`). With `--check`, see `check.files` |
| `check.changed` | With `--check`: `true` if the output on disk is out of date |
| `check.files` | With `--check`: each out-of-date file in the same shape as `files`. `status` is `added` / `modified` / `deleted` |
| `check.lockfile` | With `--check`: the reason formatted files cannot be compared. `missing`, or `disabled` by `--no-lockfile` |
| `diagnostics` | `code` / `severity` / `message` / `title` / `cause` / `location` / `help` (the diagnostic's own fix, otherwise the catalog fix) / `docsUrl`. In addition: `position` (`{ file, line, column }` in a local spec file, when the adapter can locate it), `plugin` (the plugin that reported it), `issues` (the issue tracker of the crashed extension), `causes` (messages of wrapped errors), and `stack` (the crash stack). `docsUrl` points to the entry on this page and is absent for `KUBB_UNKNOWN` |

If the config cannot be loaded, the array has a single entry with `name` / `status: "failed"` / `counts` / `diagnostics`. The crash codes are `KUBB_UNKNOWN` / `KUBB_INTERNAL_ERROR` / `KUBB_PLUGIN_FAILED` / `KUBB_ADAPTER_FAILED` / `KUBB_PARSER_FAILED`. If there are errors, the exit code is 1 (2 with `--check`). For other reporters, see `kubb generate --reporter`.

## Notes

- Source: https://kubb.dev/docs/5.x/reference/diagnostics (docs/5.x/reference/diagnostics.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): New codes `KUBB_ACCESS_REFUSED` (`security` option, 5.29.0, #4842), `KUBB_INVALID_CONFIG` (5.29.0, #4832), `KUBB_DUPLICATE_OPERATION_ID` (5.25.1, #4771), `KUBB_SHARED_FILE_MISMATCH` / `KUBB_OUTPUT_PASSES_SKIPPED` / `KUBB_OUTSIDE_OUTPUT` (5.25.1, #4774, #4778), `KUBB_MOVED_TO_KIT` (5.23.2, #4698), `KUBB_RENDER_FAILED` (5.29.0, #4834). `KUBB_CONFIG_*` / `KUBB_INSECURE_URL` / `KUBB_INVALID_ARGUMENT` (exit code 2, 5.33.0, #4905) / `KUBB_MODULE_NOT_FOUND` / `KUBB_REGISTRY_FAILED` / `KUBB_STUDIO_*` (`KUBB_STUDIO_REFUSED` is 5.28.5, #4824) come from the docs diff 5.20 → 5.40 and the `diagnosticCatalog` of `@kubb/core` 5.40.0 (including some with no individual introduction record in the changelog)
- Migration (5.20 → 5.40): The default of `validate` in `@kubb/adapter-oas` became `false` (5.29.3, #4856). `KUBB_INVALID_SPEC` is reported only with `validate: true`, and `kubb validate` also checks 3.2 documents (5.29.0, #4833). `kubb studio --allow-file-refs` was removed and replaced by `security` (5.29.0, #4842). The sandbox / global agent kinds were removed (5.29.4, #4862). The Studio agent was renamed to runner (5.34.0, #4918)
- Source inconsistency: The official page says `KUBB_INVALID_SPEC` is reported only with `validate: true`, while `diagnosticCatalog.invalidSpec.fix` in `@kubb/core` 5.40.0 says `set validate: false on the adapter to skip the check` (which reads as if the default were `true`). This page follows the official page and the changelog (#4856)
- Added since 5.11: `KUBB_GIT_INPUT_FAILED`, `KUBB_INLINE_FAILED`, `KUBB_ALIAS_CYCLE`, `KUBB_DUPLICATE_DISCRIMINATOR` (docs diff 5.11 → 5.20)
- v5 の移行で変わったコード: `KUBB_HOOK_FAILED` は `KUBB_POST_GENERATE_FAILED` に、`input: { path }` は `KUBB_LEGACY_INPUT`
- プラグイン開発者が独自の診断エラーを構築するための `Diagnostics` 名前空間（`Diagnostics.Error`、`Diagnostics.hasError` 等）は Kit API 側のトピック（[kit-api.md](./kit-api.md)）で扱う。本ページはビルド時に発生しうる診断コードの一覧

## Related

- [kit-api](./kit-api.md)
- [security](./security.md)
- [deprecations](./deprecations.md)
