# Migrate from ESLint & Prettier

Source: https://biomejs.dev/installation/migrate-from-other-tools

ESLint / Prettier / Stylelint の設定を、それぞれ 1 コマンドで同等の `biome.json` に変換する。使っているツールごとに実行する（ページ名は旧称。2.6 の公式ページ名は「Migrate from other tools」）:

```bash
biome migrate eslint --write
biome migrate prettier --write
biome migrate stylelint --write
```

違いの全体像は `introduction/comparison-with-other-tools.md`。

## ESLint からの移行

`biome migrate eslint` は ESLint 設定のルール・globals・overrides・ignore パターンを移行する。

- レガシー設定（`.eslintrc.*`）とフラット設定（`eslint.config.*`）の両方に対応
- `extends` を辿り、共有設定・プラグイン設定を読み込む
- `.eslintignore` のパターンも移行される
- 命名規則の違い: Biome は camelCase、ESLint は kebab-case
- 移行した設定を既存の `biome.json` にマージする。`linter.rules.preset` を `"none"` にし、明示的に有効化されたルールのみ実行される（結果を確認してから使うこと）
- 公式の例: `.eslintrc.json` の `eqeqeq` / `no-var` を `error`、`overrides` の `tests/**` で `eqeqeq` を `off`、`globals` の `Global1: readonly` は、`biome.json` の `suspicious.noDoubleEquals` / `noVar`、`overrides` の `includes: ["tests/**"]`、`javascript.globals: ["Global1"]` に変換される

```json
{
  "linter": {
    "enabled": true,
    "rules": {
      "preset": "none",
      "suspicious": { "noDoubleEquals": "error", "noVar": "error" }
    }
  }
}
```

### Inspired rules

Biome ルールは ESLint ルールと同一か、inspired（着想）のみ。既定では同一ルールのみ移行する。`--include-inspired` で inspired も移行（`--include-nursery` で nursery も）:

```bash
biome migrate eslint --write --include-inspired
```

inspired を含めても ESLint と完全に同じ挙動にはならない（一部オプション未実装、意図的な差異あり）。

### Cyclic references

プラグインや共有設定が循環参照を持つオブジェクトをエクスポートすると Biome は読み込めない。その場合はプラグインと共有設定をコメントアウトして移行し、1 つずつ戻して原因を特定する。移行後、それらのプラグインのルールは `biome.json` に手で設定する。

## Prettier からの移行

```bash
biome migrate prettier --write
```

- Prettier 設定のオプションと `.prettierignore` のパターンを移行
- Biome の既定値は Prettier と異なる（Prettier はスペースインデント、Biome はタブ）ため、現在の出力を保つよう全オプションを明示的に書き出す
- 公式の例: `.prettierrc.json` の `useTabs: false` / `singleQuote: true` / `overrides`（`*.json` の `tabWidth: 2`）から、`formatter.indentStyle: "space"`・`indentWidth: 2`・`lineWidth: 80`・`javascript.formatter.quoteStyle: "single"`・`overrides` の `includes: ["*.json"]` 等、全オプションを明示した `biome.json` が生成される
- 残る出力差は `introduction/comparison-with-other-tools.md` の「Output and compatibility」
- JSON5、TOML、YAML 形式の Prettier 設定ファイルは非対応（旧ページの記載。2.6.10 の公式ページには記載なし）

## Stylelint からの移行

```bash
biome migrate stylelint --write
```

- Stylelint 設定のルール・overrides・ignore パターンを移行する。`extends` を辿り、共有設定・プラグイン設定を読み込み、`ignoreFiles` フィールドと `.stylelintignore` も移行する
- 移行した設定を既存の `biome.json` にマージする（`biome migrate eslint` で先に移行したルールは保持される）。`linter.rules.preset` は `"none"` になり、明示的に有効化されたルールのみ実行される。結果を確認してから使うこと
- Stylelint 設定は JSON または JavaScript のみ対応。YAML は非対応
- 公式の例: `.stylelintrc.json` の `ignoreFiles: ["dist/**"]`、`block-no-empty` / `font-family-no-duplicate-names` / `keyframe-declaration-no-important`、`*.scss` の `block-no-empty: null` は、`linter.includes: ["**", "!dist/**"]`、`suspicious.noEmptyBlock` / `noDuplicateFontNames` / `noImportantInKeyframe` を `error`、`overrides` の `includes: ["*.scss"]` で `noEmptyBlock` を `off` に変換される

### Inspired Stylelint rules

Biome の CSS ルールは Stylelint ルールと同一か inspired のみ（`linter/css-sources.md`）。既定では同一ルールのみ移行し、`--include-inspired` で inspired も移行する（`--include-nursery` で nursery も）。inspired を含めても Stylelint と完全に同じ挙動にはならない。

```bash
biome migrate stylelint --write --include-inspired
```

## After migrating

- Prettier は `.gitignore` のファイルを既定でスキップするが、Biome は VCS 統合が有効なときのみ。同じファイル集合を無視するため VCS 統合を有効化する（`integrate-in-vcs.md`）
- ESLint と Stylelint は `.gitignore` を既定では読まず、独自の ignore パターン・ファイル（`.eslintignore` / `.stylelintignore` 等）を使う。上記コマンドはそれらを移行する
- 結果に満足したら ESLint・Prettier・Stylelint とそのプラグインを依存から削除し、エディタ拡張を Biome のものに置き換える（`editors.md`）
- 完全に同一の動作は期待できない。一部のルールオプションは Biome に実装されていない

## Notes

- 2.6 の公式ページは「ESLint / Prettier は `.gitignore` を既定でスキップ」という旧記述を、Prettier のみスキップ・ESLint / Stylelint は独自の ignore を使う、に訂正した（本ページも追従）。VCS 統合を有効化する前に、移行元の明示的な除外設定と `.gitignore` を照合して対象ファイル集合を確認する
- 公式 URL は `/guides/migrate-eslint-prettier` から `/installation/migrate-eslint-prettier` を経て `/installation/migrate-from-other-tools` へ移動した（ページ名・ファイル名は旧名のまま維持）
- `biome migrate --help` の説明文は `prettier` と `eslint` のみ挙げるが、`migrate stylelint` は 2.6.10 の CLI に実在し `--include-inspired` / `--include-nursery` を受け付ける（`biome migrate stylelint --help` で確認）
- Source: https://biomejs.dev/installation/migrate-from-other-tools/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
