# Linter

## 概要

The Biome linter statically analyzes code in multiple languages, detects errors, and enforces modern coding practices. The total number of rules is a value generated automatically on the official page (for the JS/TS-only count see `javascript-rules.md`). Some of the recommended rules are enabled by default. Project-specific conventions that built-in rules do not cover are enforced with `plugins.md` (plugins).

ルールは `use*`（推奨・強制）と `no*`（禁止）の命名規約を持つ。違反時に診断を出し、多くのルールは code fix を提供する。フォーマットを検査するルールは無く、整形は Biome formatter の担当。複数言語で動く language-agnostic ルール（例: `noUselessEscapeInString` は JS / CSS）もある。

## CLI での使い方

```bash
# リント実行
biome lint ./src ./public

# Apply safe fixes (for applying them on save in the editor see `guides/editors.md`)
biome lint --write ./src

# 危険な修正も適用
biome lint --write --unsafe ./src
```

### CLI オプション
- `--skip=<GROUP|RULE|DOMAIN|PLUGIN>`: 特定ルール/グループ/ドメイン/プラグイン除外
- `--only=<GROUP|RULE|DOMAIN|PLUGIN>`: 特定ルール/グループ/ドメイン/プラグインのみ実行（例: `--only=correctness/noUnusedVariables`）
- `--write`: 安全な修正を適用

Globs are expanded by the shell (Biome does not support globs). Avoid arguments like `./src/**/*.test.{js,ts}` and use `linter.includes` (for example `["**", "!**/generated/**"]`). `linter.includes` excludes files for the linter only; the formatter and others still process them. To exclude files from all tools, use `files.includes`.

To format, lint, and organize imports in one go, use `biome check`. For how to read diagnostics (what / why / how) see `reference/diagnostics.md`.

## セーフ修正とアンセーフ修正

- **セーフ修正**: コードの意味論を変更しないことが保証。`--write` で自動適用
- **Unsafe fixes**: may change the meaning of the program. Applied with `--write --unsafe`. Editors do not apply unsafe fixes on save, but you can apply them one at a time as quick fixes
- Reasons a fix is considered unsafe: it may change the behavior of some programs, the rule is still being tuned, or it gets in the way while typing (for example, the fix of `noUnusedVariables` renames a variable you are about to use). If you think it should be safe, file an issue, or change the setting with `fix` below

## 設定

```json
{
  "linter": {
    "enabled": true,
    "rules": {
      "preset": "recommended",
      "suspicious": {
        "noDebugger": "off"
      }
    }
  }
}
```

`linter.rules.preset`（`"recommended"` | `"all"` | `"none"`、既定 `"recommended"`、2.5.0 で追加）が `recommended: true` の後継。`recommended` は非推奨で次期メジャーで削除予定（`biome migrate` で移行）。グループ単位でも `linter.rules.[group].preset` を指定でき、明示的なルール設定が最優先。推奨ルールを無効化するには `"preset": "none"`（旧 `"recommended": false`）。

### 重大度レベル
- `"error"`, `"warn"`, `"info"`, `"on"`（ルール既定の重大度）, `"off"`
- `error` always makes the CLI exit with a failure (for problems that should block a merge). `warn` makes it fail only when `--error-on-warnings` is given. `info` does not affect the exit code, even with `--error-on-warnings`
- Setting a rule to `"on"` enables it with its default severity (used to enable non-recommended rules, for example `"style": { "noShoutyConstants": "on" }`). To use only a few rules, start from `"preset": "none"` and set the ones you need to `"on"`

### 重大度のグループ単位変更
- グループ全体の有効/無効・重大度: `"a11y": "off"`

### ルールオプション
- `{ "level": "error", "options": { ... } }` 形式（例: `useNamingConvention` の `strictCase`）

### コード修正制御
- Set per rule: `"none"` (provides no fix), `"safe"` (treated as safe; applied with `--write` and on save), `"unsafe"` (only with `--write --unsafe`) (`{ "level": "warn", "fix": "unsafe" }`)

### グループ管理
- グループ全体の有効/無効: `"a11y": "off"`

### Changing rules per file

Specify the target files with `includes` in `overrides`. Example: set `suspicious.noExplicitAny` to `"off"` only for tests (`**/*.test.ts`) (`guides/configure-biome.md`).

### ルール / グループのスキップと限定実行
- `biome lint --skip=style --skip=suspicious/noExplicitAny`
- `biome lint --only=style/useNamingConvention --only=a11y`（`--only` 指定ルールが設定で無効なら、推奨ルールは `error`、それ以外は `warn` で実行）

## Rule pillars

ルールは (1) エラーの説明（診断メッセージ）、(2) なぜ発火したか（note）、(3) 何をすべきか（code action、無ければ note）の 3 点を満たすべきとされる。

## ドメイン

Bundle rules by technology, such as `"react"` / `"solid"` / `"test"`. Recommended rules are enabled automatically from the dependencies in `package.json` (for example, depending on `vitest` enables the `test` domain), and `linter.domains` accepts `"recommended"` / `"all"` / `"none"` (for example `"react": "all"`, `"test": "none"`). See `domains.md` for details. Rules in the `project` / `types` domains require scanning the whole project and make lint slower; if it is slow, see `guides/investigate-slowness.md` (Troubleshooting).

## Suppression

For false positives and the like, put a suppression comment with a reason right before the relevant code (for example `// biome-ignore lint/suspicious/noDebugger: needed to inspect the parser state`). For all formats see `analyzer/suppressions.md`.

## マイグレーション

Migrate ESLint configuration with `biome migrate eslint` (`guides/migrate-eslint-prettier.md`), and suppress new findings in bulk with `biome lint --suppress --reason "suppressed due to migration"`. For the origin of each rule see `*-sources.md`.

## ルールカテゴリ（8 グループ）

| カテゴリ | 説明 |
|---------|------|
| accessibility (a11y) | アクセシビリティ問題を防止 |
| complexity | 複雑なコードを検出・単純化 |
| correctness | 確実に不正確または無用なコードを検出 |
| nursery | 開発中の実験的ルール |
| performance | パフォーマンス最適化の機会を検出 |
| security | セキュリティ脆弱性を検出 |
| style | 一貫したスタイルを強制 |
| suspicious | 不正確である可能性が高いコードを検出 |

## エディタ統合

保存時のセーフ修正: `source.fixAll.biome` コードアクション

エディタの抑制コードアクション表示の制御:
- `source.suppressRule.inline.biome`: インライン抑制アクションの表示可否
- `source.suppressRule.topLevel.biome`: トップレベル抑制アクションの表示可否

nursery グループは stable では明示的 opt-in が必要で、セマンティックバージョニングの対象外（nightly では既定で有効）。style グループは既定で警告のみ。

## Scanner（v2+）

プロジェクトドメインルールが有効な場合、モジュールグラフ分析と型推論を実行する Scanner が起動。
- 約 2,000 ファイルで ~2s のオーバーヘッド
- TypeScript 型スキャン時は node_modules の依存関係も含むためメモリ使用量が増加

## Notes

- The 2.5 official linter page used `"off"` in the domain-disabling example, but the 2.6 official page (`/guides/linter`, formerly `/linter`) fixed it to `"none"`. The configuration_schema.json (RuleDomainValue in https://biomejs.dev/schemas/2.6.10/schema.json) also accepts only `"all"` / `"none"` / `"recommended"`
- The official `/linter` moved to `/guides/linter`
- Source: https://biomejs.dev/guides/linter/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
