# 言語サポート

## サポート状況一覧

| 言語 | 解析 | フォーマット | リント | GritQL プラグイン | JavaScript プラグイン |
|------|------|-----------|--------|----------|----------|
| JavaScript | ✅ | ✅ | ✅ | ✅ | ✅ |
| TypeScript | ✅ | ✅ | ✅ | ✅ | ✅ |
| JSX | ✅ | ✅ | ✅ | ✅ | ✅ |
| TSX | ✅ | ✅ | ✅ | ✅ | ✅ |
| Google Apps Script | ✅ | ✅ | ✅ | ✅ | ✅ |
| JSON | ✅ | ✅ | ✅ | ✅ | 🚫 |
| JSONC | ✅ | ✅ | ✅ | ✅ | 🚫 |
| HTML* | ✅ | 🟡 | ✅ | 🚫 | 🚫 |
| SVG | ✅ | 🟡 | ✅ | 🚫 | 🚫 |
| Vue | 🟡 | 🟡 | 🟡 | 🚫 | 🚫 |
| Svelte | 🟡 | 🟡 | 🟡 | 🚫 | 🚫 |
| Astro | 🟡 | 🟡 | 🟡 | 🚫 | 🚫 |
| CSS | ✅ | ✅ | ✅ | ✅ | 🚫 |
| SCSS | ✅ | ✅ | ✅ | 🚫 | 🚫 |
| YAML | ✅ | ✅ | ✅ | 🚫 | 🚫 |
| GraphQL | ✅ | ✅ | ✅ | 🚫 | 🚫 |
| Markdown | ✅ | ✅ | ✅ | 🚫 | 🚫 |
| GritQL | ✅ | ✅ | 🚫 | 🚫 | 🚫 |

凡例: ✅ サポート / 🟡 実験的 / 🚫 未着手（プラグイン列は 2.6 で GritQL プラグインと JavaScript プラグインに分割）

\* HTML のフォーマットは明示的なオプトインが必要（`html.formatter.enabled: true`）。

## 言語別詳細

- **JavaScript**: ES2024 対応。公式構文のみ（提案が Stage 3 に達した時点で新構文の開発を開始）
- **TypeScript**: v5.9 対応
- **Google Apps Script**: 拡張子 `.gs`。モジュールではなくスクリプトとして解析するため、トップレベルの `import` / `export` は parse error になる。`SpreadsheetApp` / `DriveApp` / `Logger` 等のコア組み込みサービスのグローバルは認識され、`noUndeclaredVariables` は未宣言として報告せず、`noGlobalAssign` は再代入を報告する。advanced services やプロジェクト固有のグローバルは `javascript.globals` で宣言する

```json
{
  "javascript": {
    "globals": ["MyLibrary", "BigQuery"]
  }
}
```

- **JSONC**: 専用の言語設定は無く、`json.parser.allowComments` / `json.parser.allowTrailingCommas` / `json.formatter.trailingCommas` で扱う。拡張子 `.jsonc` または言語 ID が `jsonc` のファイルでは allowComments: true / allowTrailingCommas: true / trailingCommas: none が既定。`tsconfig.json` / `.babelrc` 等の well-known ファイル（下の「Well-known ファイル」）は名前で識別され `allowTrailingCommas` が調整される
- **HTML サポート**: 拡張子 `.html` / `.htm` を HTML として扱う。HTML フォーマッタは実験的で既定無効。`html.formatter.enabled` を `true` にする
- **HTML スーパー言語（Vue / Svelte / Astro）**: 各ファイルの HTML / CSS / JavaScript 部分をフォーマット・lint。実験的サポートで、新しい機能・稀な構文・エッジケースは未対応の可能性があり、埋め込み言語をまたぐルールは誤検知することがある。Svelte は制御フロー構文（`{#if}{/if}`）等を理解し Svelte 5 の大半のプロジェクトをカバーするが、Svelte 4 以前は非対応。フルサポートは実験的なため明示的な opt-in が必要で、HTML フォーマッタも併せて有効化する:

```json
{
  "html": {
    "experimentalFullSupportEnabled": true,
    "formatter": { "enabled": true }
  }
}
```

フルサポートを無効のまま `.svelte` / `.astro` / `.vue` を lint すると部分的にしか理解されず誤検知するルールがあるため、`overrides` で `style/useConst`・`style/useImportType`・`correctness/noUnusedVariables`・`correctness/noUnusedImports` を off にする（公式の例は `includes: ["**/*.svelte", "**/*.astro", "**/*.vue"]`）。

- **Markdown**: CommonMark と GitHub-Flavored Markdown を既定でサポート。フェンスコードブロックの info string を拡張子として扱い、中身をフォーマットする（認識できない info string のブロックは変更しない）。引用ブロック内のフェンスコードブロックは意図的に変更しない

### Well-known ファイル

- 以下は JSON として解析し `allowComments` / `allowTrailingCommas` を共に `false`: `.all-contributorsrc` / `.arcconfig` / `.auto-changelog` / `.bowerrc` / `.c8rc` / `.htmlhintrc` / `.imgbotconfig` / `.jslintrc` / `.nycrc` / `.tern-config` / `.tern-project` / `.vuerc` / `.watchmanconfig` / `mcmod.info`
- 以下は `allowComments: true` / `allowTrailingCommas: false`（読み込み側がコメント除去のみ対応）: `.ember-cli` / `.eslintrc.json` / `.jscsrc` / `.jshintrc` / `tslint.json` / `turbo.json`
- 以下は両方 `true`: `.babelrc` / `.babelrc.json` / `.devcontainer.json` / `.hintrc` / `.hintrc.json` / `.oxlintrc.json` / `.swcrc` / `api-documenter.json` / `api-extractor.json` / `babel.config.json` / `deno.json` / `devcontainer.json` / `dprint.json` / `jsconfig.json` / `jsr.json` / `language-configuration.json` / `nx.json` / `project.json` / `tsconfig.json` / `typedoc.json` / `typescript.json`、および `$PROJECT/.vscode/*`・`$PROJECT/.zed/*`・`$PROJECT/.cursor/*` と各ユーザー設定フォルダ配下の全 `.json`

## 埋め込み言語のサポート（実験的）

JavaScript のテンプレートリテラル内の CSS（`css` / `styled` タグ）と GraphQL（`gql` / `graphql` タグ）をサポート。既定で無効。

```json
{
  "javascript": {
    "experimentalEmbeddedSnippetsEnabled": true
  }
}
```

## 言語ごとに異なる設定でのフォーマット

複数言語を含むファイル（HTML 系で JavaScript と CSS を含む場合等）で、言語ごとに `indentStyle` 等が異なる設定だと、タブとスペースが混在するリスクがある。例えばフルサポート有効時に `javascript.formatter.indentStyle: "tab"` と `css.formatter.indentStyle: "space"` / `indentWidth: 4` を設定すると、Vue / Svelte / Astro ファイル内で JavaScript はタブ・CSS はスペースになる。扱いは未決で GitHub discussion #7754 で議論中。挙動は頻繁に変わるため playground で確認すること。

## Notes

- 公式 URL は `/internals/language-support` から `/introduction/language-support` へ移動した（本ディレクトリ名 `internals/` は維持）
- 2.6 の公式ページは ✅ の SCSS / YAML / Markdown（旧: 進行中）と Google Apps Script 行・Well-known files 節を追加した。フォーマット列の `html.experimentalFullSupportEnabled` はフルサポートのオプトインで、2.6.10 の configuration_schema.json に存在する
- Source: https://biomejs.dev/introduction/language-support/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
