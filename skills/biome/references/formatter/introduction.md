# Formatter

Source: https://biomejs.dev/guides/formatter/

## 概要

Biome はコードを誰が書いても同じ見た目に整形する。サポート言語すべてに対応し、出力は Prettier と互換のため、移行で全コードが再整形されることはない。オピニオン型フォーマッターで、設定オプションは意図的に少ない（`option-philosophy.md`）。

## 対応言語

JavaScript, TypeScript, JSX, TSX, JSON, JSONC, CSS, SCSS, YAML, Markdown, GraphQL, HTML, SVG, Vue / Svelte / Astro（SVG・HTML・Vue / Svelte / Astro のフォーマットは実験的。`internals/language-support.md` 参照。2.6 の公式 `language-support` 表では CSS・SCSS・YAML・Markdown・GraphQL のフォーマットがサポート扱い）

## CLI での使い方

```bash
# フォーマットチェック（変更なし）
biome format ./src

# フォーマット適用
biome format --write ./src
```

`format` は未整形のファイルと、整形後との差分を表示する（`--write` なしでは変更しない）。ファイル・フォルダを渡して範囲を限定できる。グロブでの指定は shell が展開するため、`formatter.includes` を使う。整形・lint・import 整理を 1 回で行うには `biome check`。エディタの保存時フォーマットは `guides/editors.md`、CI は `recipes/continuous-integration.md`。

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

## 設定

`biome.json` の `formatter` はすべての言語に適用され、各言語のセクション（`javascript.formatter` / `json.formatter` 等）が一般オプションを上書きする:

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

- `.editorconfig` の読み込み: `formatter.useEditorconfig: true`。`biome.json` の設定が常に優先される
- 一部のファイルだけ別設定: `overrides`（例: `includes: ["legacy/**"]` で `indentStyle: "space"` / `indentWidth: 4`。`guides/configure-biome.md`）
- 一部のファイルを整形しない（生成コード等）: `formatter.includes`（例: `["**", "!**/generated/**"]`）。linter 等は引き続き処理する。全ツールから除外するには `files.includes`
- フォーマッタを無効化（Prettier を併用したい場合など）: `formatter.enabled: false`（CLI・エディタとも整形を止め、linter と assist は動作する）

## 抑制方法

### ファイルレベル
ファイル先頭に置く:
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

- 2.6 で公式ページは `/formatter` から `/guides/formatter` に移動し、設定・抑制・「Why Biome has few options」・「Coming from Prettier」（約 97% の出力が一致。移行は `guides/migrate-eslint-prettier.md`）を統合した。デフォルト値の表は 2.6 の公式ページには無く（本文は indent はタブ・行幅 80・JavaScript の引用符は double と記載）、本ページの表は従来の記載を維持している。全オプションと既定値は `reference/configuration.md`
- 抑制コメントの全書式は `analyzer/suppressions.md`
- Source: https://biomejs.dev/guides/formatter/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
