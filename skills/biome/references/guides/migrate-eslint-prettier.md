# Migrate from ESLint & Prettier

Source: https://biomejs.dev/installation/migrate-from-other-tools

Convert ESLint / Prettier / Stylelint configuration to an equivalent `biome.json` with one command each. Run the one for each tool you use (the page name is the old title; the 2.6 official page is titled "Migrate from other tools"):

```bash
biome migrate eslint --write
biome migrate prettier --write
biome migrate stylelint --write
```

For the overall differences see `introduction/comparison-with-other-tools.md`.

## ESLint からの移行

`biome migrate eslint` は ESLint 設定のルール・globals・overrides・ignore パターンを移行する。

- レガシー設定（`.eslintrc.*`）とフラット設定（`eslint.config.*`）の両方に対応
- Follows `extends` and loads shared configurations and plugin configurations
- `.eslintignore` のパターンも移行される
- 命名規則の違い: Biome は camelCase、ESLint は kebab-case
- Merges the migrated configuration into an existing `biome.json`. Sets `linter.rules.preset` to `"none"`, so only explicitly enabled rules run (check the result before use)
- Official example: in `.eslintrc.json`, `eqeqeq` / `no-var` as `error`, `eqeqeq` as `off` for `tests/**` in `overrides`, and `Global1: readonly` in `globals` are converted to `suspicious.noDoubleEquals` / `noVar` in `biome.json`, `includes: ["tests/**"]` in `overrides`, and `javascript.globals: ["Global1"]`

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
- Official example: from `.prettierrc.json` with `useTabs: false` / `singleQuote: true` / `overrides` (`tabWidth: 2` for `*.json`), a `biome.json` is generated that spells out every option, such as `formatter.indentStyle: "space"`, `indentWidth: 2`, `lineWidth: 80`, `javascript.formatter.quoteStyle: "single"`, and `includes: ["*.json"]` in `overrides`
- For the remaining output differences see "Output and compatibility" in `introduction/comparison-with-other-tools.md`
- Prettier configuration files in JSON5, TOML, and YAML formats are not supported (stated on the old page; not stated on the 2.6.10 official page)

## Migrating from Stylelint

```bash
biome migrate stylelint --write
```

- Migrates the rules, overrides, and ignore patterns of the Stylelint configuration. Follows `extends` and loads shared configurations and plugin configurations, and also migrates the `ignoreFiles` field and `.stylelintignore`
- Merges the migrated configuration into an existing `biome.json` (rules already migrated earlier with `biome migrate eslint` are kept). `linter.rules.preset` becomes `"none"`, so only explicitly enabled rules run. Check the result before use
- Only JSON or JavaScript Stylelint configuration is supported. YAML is not supported
- Official example: `ignoreFiles: ["dist/**"]`, `block-no-empty` / `font-family-no-duplicate-names` / `keyframe-declaration-no-important`, and `block-no-empty: null` for `*.scss` in `.stylelintrc.json` are converted to `linter.includes: ["**", "!dist/**"]`, `suspicious.noEmptyBlock` / `noDuplicateFontNames` / `noImportantInKeyframe` as `error`, and `noEmptyBlock` as `off` with `includes: ["*.scss"]` in `overrides`

### Inspired Stylelint rules

Biome's CSS rules are either identical to or only inspired by Stylelint rules (`linter/css-sources.md`). By default only identical rules are migrated; `--include-inspired` also migrates inspired ones (and `--include-nursery` nursery ones). Even with inspired rules included, the behavior is not exactly the same as Stylelint.

```bash
biome migrate stylelint --write --include-inspired
```

## After migrating

- Prettier skips files in `.gitignore` by default, but Biome does so only when VCS integration is enabled. Enable VCS integration to ignore the same set of files (`integrate-in-vcs.md`)
- ESLint and Stylelint do not read `.gitignore` by default and use their own ignore patterns and files (`.eslintignore` / `.stylelintignore`, etc.). The commands above migrate them
- Once satisfied with the result, remove ESLint, Prettier, Stylelint, and their plugins from the dependencies, and replace editor extensions with Biome's (`editors.md`)
- 完全に同一の動作は期待できない。一部のルールオプションは Biome に実装されていない

## Notes

- The 2.6 official page corrected the old statement "ESLint / Prettier skip `.gitignore` by default" to: only Prettier skips it, while ESLint / Stylelint use their own ignore settings (this page follows). Before enabling VCS integration, compare the explicit exclusions of the migration source with `.gitignore` to check the resulting set of target files
- The official URL moved from `/guides/migrate-eslint-prettier` through `/installation/migrate-eslint-prettier` to `/installation/migrate-from-other-tools` (the page name and file name are kept as the old name)
- The description of `biome migrate --help` mentions only `prettier` and `eslint`, but `migrate stylelint` exists in the 2.6.12 CLI and accepts `--include-inspired` / `--include-nursery` (confirmed with `biome migrate stylelint --help`)
- 2.6.11: `biome migrate` loads JavaScript configurations that export a promise (such as those created with `@antfu/eslint-config`) and configurations with cyclic references in read-only properties ([#13596](https://github.com/biomejs/biome/pull/13596)); `biome migrate eslint` no longer ignores the rules of plugins that a flat configuration registers under a custom name ([#13600](https://github.com/biomejs/biome/pull/13600)). Source: https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.12/packages/%40biomejs/biome/CHANGELOG.md (retrieved 2026-12-23)
- Source: https://biomejs.dev/installation/migrate-from-other-tools/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
