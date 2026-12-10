# kubb add

Kubb registry が pin したバージョンで extension（plugin / adapter / parser）をインストールするコマンド。id 省略時は registry を検索して選ぶ。Kubb と Node.js のバージョン対応を確認し、インストールするパッケージと config に追加する行を表示して、確認後に devDependency としてインストールする。plugin と parser は `kubb.config.ts` に書き込み、adapter は追加すべきコードを表示する。config に `parsers` が無い状態で parser を追加すると、デフォルトの `parserTs()` / `parserTsx()` / `parserMd()` も書き込む。

## Signature / Usage

```shell
# registry を検索して選択
kubb add

# 公式プラグインを slug で追加
kubb add plugin-zod

# コミュニティプラグインを完全な id で、確認無しで追加
kubb add acme/plugin-graphql --yes

# パッケージはインストールせず config のみ編集
kubb add plugin-zod --no-install

# 追加されるパッケージと config 行を表示するだけ（インストール・書き込みなし）
kubb add plugin-zod --dry-run
```

パッケージマネージャー（`npm` / `pnpm` / `yarn` / `bun`）はプロジェクトから自動検出する。npm 上の extension は `<package>@<version>`、GitHub release に pin された extension は `github:<owner>/<repo>#<commit>` としてインストールされる。

```shell
npx kubb add plugin-zod                 # @kubb/plugin-zod@<version>
npx kubb add acme/kubb-plugin-example   # github:acme/kubb-plugin-example#<commit>
```

```shell
kubb add plugin-zod plugin-faker     # two plugins, one after the other
```

When several ids are passed, they are added in order, with the plugins each id needs first. Each has its own preview, questions, installation, and summary. Answering No skips that id and does not ask again even if a later id needs it. Ctrl+C / Esc stops everything.

## Arguments

| Name | Required | Description |
| --- | --- | --- |
| `[ids...]` | `false` | Registry id (`<owner>/<slug>`, e.g. `kubb-labs/plugin-react-query`). A bare `<slug>` means `kubb-labs/<slug>`. Both parts are lowercase letters and digits joined by single hyphens. When omitted, the CLI asks you to pick several from a searchable list |

### Pick extensions

Without an id, it lists the registry extensions not yet installed in the project (official first, then community, each ordered by id). Each row shows the id, `(community)` for community extensions, and the first sentence of the description; installed ones and those bundled with `kubb` are excluded. If everything is installed, it prints `No extensions to add` and asks nothing. Type to filter by id, display name, and description, select with Tab, and press Enter to add the selected ones in order. If nothing is selected, it prints `Add canceled` and changes nothing. The list needs a terminal; `--yes` without an id, or running outside a terminal (such as CI), exits with code 2.

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--config <path>`, `-c` | | Path of the Kubb config to edit. Targets plugins and parsers. When omitted, it looks for the same config file as `kubb generate` in the current directory, then in each parent directory. If the config has several entries, the first one is edited |
| `--yes`, `-y` | `false` | Skip confirmation and also add the required plugins. Requires an id |
| `--no-install` | | パッケージをインストールしない。plugin / parser は config に追加される |
| `--dry-run` | `false` | 追加されるパッケージと config 行を表示して終了。インストールも書き込みも行わない |

## Config changes

plugin の場合、import と `plugins` 配列末尾への呼び出しを追加する。parser は `parsers` 配列に同様に追加する。既に配列にある extension は変更しない。config を編集できない場合（`plugins` が配列リテラルでない、export 名が別モジュールから import 済み等）は `Could not edit <file>: <reason>` と手動追加用スニペットを表示し、終了コード 1 で終わる。

### Required plugins

manifest の `dependencies` が `kubb.config.ts` に無い場合、CLI は一緒に追加するか尋ねる。`Yes, add both` は extension と並べてインストール・追加し、`Only <id>` は extension のみ追加する（残りを足すまで `kubb generate` は失敗する）。`--yes` では依存も追加する。

### Runtime libraries

Some plugins declare, in the manifest's `runtimeDependencies`, the libraries that the generated code imports (`zod` for `@kubb/plugin-zod`). After installing the plugin, `kubb add` installs declared libraries missing from the project's `dependencies` / `devDependencies` as regular dependencies, since they ship with the app (excluded with `--no-install`). A library the project already has keeps its version, and a warning is shown if it is outside the plugin's range. If two plugins declare the same library, the narrower range is used; if the ranges partially overlap, a version both allow is used, and if they do not overlap, the specified plugin's range is used with a warning. If installation fails, the plugin is still set in the config, and a warning is shown and it exits with code 1. This step is skipped for plugins without `runtimeDependencies`.

### Unknown ids

For an id not in the registry, it prints `No extension named <id>`, the `kubb add <id>` commands for close ids (up to 3), and a link to https://kubb.dev/extensions.

## Environment variables

| Name | Default | Description |
| --- | --- | --- |
| `KUBB_REGISTRY` | `https://kubb.dev/registry` | 読み込む registry のベース URL。`http://` または `https://` で始まる必要がある。末尾スラッシュは除去される |

## Notes

- スクリプトや CI では `--yes` を付ける（プロンプトに答えられないため）。
- Exit code 1: id not registered, registry unreadable, extension unsupported by the running Kubb / Node.js, plugin / parser config not found, installation failed, config edit failed (the config is still edited when runtime library installation fails). Exit code 2: id not of the form `owner/slug` / `slug` (nothing is added), `--yes` without an id or outside a terminal, unknown flag. Exit code 0: added successfully, prompt canceled, adapter not written to the config. With several ids, the failed id determines the exit code, and later ids are still processed.
- The completion summary title is `Plugin ready` / `Plugin configured` (`--no-install`) / `Plugin already configured` / `Plugin needs configuration` (the config must be changed manually) / `Plugin configured; dependencies missing` (a required plugin was declined) / `Plugin configured; runtime libraries missing` (runtime library installation failed) / `Adapter needs configuration; runtime libraries missing`, and for adapters and parsers it is `Adapter` / `Parser` (`dependencies missing` is common to all kinds).
- Migration (5.20 → 5.40): multiple ids, and a searchable multi-select list when no id is given (5.33.1, #4909). Installation of `runtimeDependencies` (5.33.0, #4902). camelCase flags were removed in 5.34.0 (#4921).
- Migration (5.11 → 5.20): `kubb add` writes parsers into `kubb.config.ts` (5.13.1 changelog, @kubb/cli, #4431) and gains `--dry-run`; since 5.13.1 it stops before installing a parser when there is no config (#4435). The registry-search prompt now shows the id and filters on id, display name and description.
- Source: https://kubb.dev/docs/5.x/reference/commands/add (kubb@5.40.0 docs/5.x/reference/commands/add.md, retrieved 2026-12-10)

## Related

- [update](./update.md)
- [list](./list.md)
- [init](./init.md)
