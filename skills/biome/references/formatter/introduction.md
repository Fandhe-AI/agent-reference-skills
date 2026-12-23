# Formatter

Source: https://biomejs.dev/guides/formatter/

## 概要

Biome formats code to look the same no matter who wrote it. It covers all supported languages and its output is Prettier-compatible, so migrating does not reformat all of your code. It is an opinionated formatter with intentionally few configuration options (`option-philosophy.md`).

## 対応言語

JavaScript, TypeScript, JSX, TSX, JSON, JSONC, CSS, SCSS, YAML, Markdown, GraphQL, HTML, SVG, Vue / Svelte / Astro(formatting of SVG, HTML and Vue / Svelte / Astro is experimental; see `internals/language-support.md`. The 2.6 official `language-support` table lists CSS, SCSS, YAML, Markdown and GraphQL formatting as supported)

## CLI での使い方

```bash
# フォーマットチェック（変更なし）
biome format ./src

# フォーマット適用
biome format --write ./src
```

`format` shows the diff between unformatted files and their formatted output (it changes nothing without `--write`). Pass files or folders to limit the scope. Globs are expanded by the shell, so use `formatter.includes` instead. To format, lint and organize imports in one pass, use `biome check`. For format-on-save in editors see `guides/editors.md`; for CI see `recipes/continuous-integration.md`.

## デフォルト設定（言語共通）

| オプション | デフォルト | 説明 |
|-----------|-----------|------|
| indentStyle | tab | インデント方式（tab / space） |
| indentWidth | 2 | インデント幅 |
| lineWidth | 80 | 1行の最大文字数 |
| lineEnding | lf | 改行コード（lf / crlf / cr） |

## JavaScript 固有オプション

| オプション | デフォルト |
|-----------|-----------|
| quoteStyle | double |
| jsxQuoteStyle | double |
| trailingCommas | all |
| semicolons | always |
| arrowParentheses | always |
| bracketSpacing | true |
| bracketSameLine | false |
| delimiterSpacing | false（2.5.0 で追加） |

## Configuration

`formatter` in `biome.json` applies to all languages, and each language's section (`javascript.formatter` / `json.formatter`, etc.) overrides the general options:

```json
{
  "formatter": {
    "indentStyle": "space"
  },
  "javascript": {
    "formatter": {
      "quoteStyle": "single",
      "semicolons": "asNeeded"
    }
  },
  "json": {
    "formatter": {
      "indentWidth": 4
    }
  }
}
```

- Load `.editorconfig`: `formatter.useEditorconfig: true`. Settings in `biome.json` always take precedence
- Different settings for some files only: `overrides` (e.g. `includes: ["legacy/**"]` with `indentStyle: "space"` / `indentWidth: 4`; see `guides/configure-biome.md`)
- Skip formatting some files (generated code, etc.): `formatter.includes` (e.g. `["**", "!**/generated/**"]`). The linter and other tools still process them. To exclude from all tools, use `files.includes`
- Disable the formatter (e.g. when you want to use Prettier alongside): `formatter.enabled: false` (stops formatting in both the CLI and editors; the linter and assist keep working)

## 抑制方法

### ファイルレベル
Place at the top of the file:
```javascript
// biome-ignore-all format: reason
```

### 部分的
```javascript
// biome-ignore format: reason
const x = 1;
```

## .editorconfig 統合

v1.9 以降で `.editorconfig` の読み込みをサポート。`formatter.useEditorconfig: true` で有効化。

glob は shell が展開する（`biome format ./src/**/*.test.{js,ts}` は shell 依存）。展開にはコストとファイル数の上限があるため、`includes` 設定を推奨。

## Notes

- In 2.6 the official page moved from `/formatter` to `/guides/formatter` and merged configuration, suppression, "Why Biome has few options" and "Coming from Prettier" (about 97% of the output matches; for migration see `guides/migrate-eslint-prettier.md`). The 2.6 official page has no table of default values (the text states tab indentation, line width 80 and double quotes for JavaScript); the table on this page keeps the previous content. For all options and defaults see `reference/configuration.md`
- For the full suppression comment syntax see `analyzer/suppressions.md`
- 2.6.11 fixed `biome check` reporting formatting diagnostics for files inside a folder excluded by `formatter.includes`, such as `"!**/folder"` ([#13668](https://github.com/biomejs/biome/pull/13668)). Source: https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.12/packages/%40biomejs/biome/CHANGELOG.md (retrieved 2026-12-23)
- Source: https://biomejs.dev/guides/formatter/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
