# 言語サポート

## サポート状況一覧

| Language | Parsing | Formatting | Linting | GritQL plugin | JavaScript plugin |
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

Legend: ✅ Supported / 🟡 Experimental / 🚫 Not started (the plugin column was split into GritQL plugin and JavaScript plugin in 2.6)

\* HTML formatting requires an explicit opt-in (`html.formatter.enabled: true`).

## 言語別詳細

- **JavaScript**: ES2024 対応。公式構文のみ（提案が Stage 3 に達した時点で新構文の開発を開始）
- **TypeScript**: v5.9 対応
- **Google Apps Script**: Extension `.gs`. It is parsed as a script, not a module, so top-level `import` / `export` is a parse error. Globals of core built-in services such as `SpreadsheetApp` / `DriveApp` / `Logger` are recognized: `noUndeclaredVariables` does not report them as undeclared, and `noGlobalAssign` reports reassignment. Declare advanced services and project-specific globals in `javascript.globals`

```json
{
  "javascript": {
    "globals": ["MyLibrary", "BigQuery"]
  }
}
```

- **JSONC**: There is no dedicated language setting; it is handled via `json.parser.allowComments` / `json.parser.allowTrailingCommas` / `json.formatter.trailingCommas`. For files with the `.jsonc` extension or language ID `jsonc`, the defaults are allowComments: true / allowTrailingCommas: true / trailingCommas: none. Well-known files such as `tsconfig.json` / `.babelrc` (see "Well-known files" below) are identified by name and have `allowTrailingCommas` adjusted
- **HTML support**: Files with the `.html` / `.htm` extension are treated as HTML. The HTML formatter is experimental and disabled by default. Set `html.formatter.enabled` to `true`
- **HTML superset languages (Vue / Svelte / Astro)**: Formats and lints the HTML / CSS / JavaScript parts of each file. Support is experimental: new features, rare syntax and edge cases may be unsupported, and rules that cross embedded languages can produce false positives. Svelte control-flow syntax (`{#if}{/if}`) and the like are understood and most Svelte 5 projects are covered, but Svelte 4 and earlier are not supported. Full support is experimental and requires an explicit opt-in, and the HTML formatter must be enabled as well:

```json
{
  "html": {
    "experimentalFullSupportEnabled": true,
    "formatter": { "enabled": true }
  }
}
```

When `.svelte` / `.astro` / `.vue` files are linted with full support disabled, they are only partially understood and some rules produce false positives, so turn off `style/useConst`, `style/useImportType`, `correctness/noUnusedVariables` and `correctness/noUnusedImports` via `overrides` (the official example uses `includes: ["**/*.svelte", "**/*.astro", "**/*.vue"]`).

- **Markdown**: CommonMark and GitHub-Flavored Markdown are supported by default. The info string of a fenced code block is treated as an extension and the contents are formatted (blocks with an unrecognized info string are left unchanged). Fenced code blocks inside blockquotes are intentionally left unchanged

### Well-known files

- Parsed as JSON with both `allowComments` and `allowTrailingCommas` set to `false`: `.all-contributorsrc` / `.arcconfig` / `.auto-changelog` / `.bowerrc` / `.c8rc` / `.htmlhintrc` / `.imgbotconfig` / `.jslintrc` / `.nycrc` / `.tern-config` / `.tern-project` / `.vuerc` / `.watchmanconfig` / `mcmod.info`
- `allowComments: true` / `allowTrailingCommas: false` (the consuming tools only strip comments): `.ember-cli` / `.eslintrc.json` / `.jscsrc` / `.jshintrc` / `tslint.json` / `turbo.json`
- Both `true`: `.babelrc` / `.babelrc.json` / `.devcontainer.json` / `.hintrc` / `.hintrc.json` / `.oxlintrc.json` / `.swcrc` / `api-documenter.json` / `api-extractor.json` / `babel.config.json` / `deno.json` / `devcontainer.json` / `dprint.json` / `jsconfig.json` / `jsr.json` / `language-configuration.json` / `nx.json` / `project.json` / `tsconfig.json` / `typedoc.json` / `typescript.json`, and all `.json` files under `$PROJECT/.vscode/*`, `$PROJECT/.zed/*`, `$PROJECT/.cursor/*` and each user settings folder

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

In files that contain multiple languages (for example HTML-family files containing JavaScript and CSS), setting `indentStyle` and similar options differently per language risks mixing tabs and spaces. For example, with full support enabled, setting `javascript.formatter.indentStyle: "tab"` and `css.formatter.indentStyle: "space"` / `indentWidth: 4` makes JavaScript use tabs and CSS use spaces inside Vue / Svelte / Astro files. How to handle this is undecided and under discussion in GitHub discussion #7754. Behavior changes frequently, so check in the playground.

## Notes

- 公式 URL は `/internals/language-support` から `/introduction/language-support` へ移動した（本ディレクトリ名 `internals/` は維持）
- The 2.6 official page added ✅ for SCSS / YAML / Markdown (previously in progress), a Google Apps Script row, and a Well-known files section. `html.experimentalFullSupportEnabled` in the formatting column is the full-support opt-in and exists in the 2.6.10 configuration_schema.json
- Source: https://biomejs.dev/introduction/language-support/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
