# Linter

## 概要

Biome リンターは複数言語のコードを静的解析し、エラー検出とモダンなコーディングプラクティスを強制する。ルール総数は公式ページで自動生成される値（JS/TS 単独の件数は `javascript-rules.md` 参照）。推奨ルールの一部は既定で有効。組み込みルールが扱わないプロジェクト固有の規約は `plugins.md`（プラグイン）で強制する。

ルールは `use*`（推奨・強制）と `no*`（禁止）の命名規約を持つ。違反時に診断を出し、多くのルールは code fix を提供する。フォーマットを検査するルールは無く、整形は Biome formatter の担当。複数言語で動く language-agnostic ルール（例: `noUselessEscapeInString` は JS / CSS）もある。

## CLI での使い方

```bash
# リント実行
biome lint ./src ./public

# 安全な修正を適用（保存時のエディタ適用は `guides/editors.md`）
biome lint --write ./src

# 危険な修正も適用
biome lint --write --unsafe ./src
```

### CLI オプション
- `--skip=<GROUP|RULE|DOMAIN|PLUGIN>`: 特定ルール/グループ/ドメイン/プラグイン除外
- `--only=<GROUP|RULE|DOMAIN|PLUGIN>`: 特定ルール/グループ/ドメイン/プラグインのみ実行（例: `--only=correctness/noUnusedVariables`）
- `--write`: 安全な修正を適用

glob は shell が展開する（Biome は glob 非対応）。`./src/**/*.test.{js,ts}` のような指定は避け、`linter.includes`（例: `["**", "!**/generated/**"]`）を使う。`linter.includes` は linter だけの除外で、フォーマッタ等は引き続き処理する。全ツールから除外するには `files.includes`。

整形・lint・import 整理を 1 回で行うには `biome check`。診断（what / why / how）の見方は `reference/diagnostics.md`。

## セーフ修正とアンセーフ修正

- **セーフ修正**: コードの意味論を変更しないことが保証。`--write` で自動適用
- **アンセーフ修正**: プログラムの意味を変更する可能性。`--write --unsafe` で適用。エディタは保存時にアンセーフ修正を適用せず、クイックフィックスとして 1 件ずつ適用できる
- 修正が unsafe とされる理由: 一部のプログラムの挙動を変え得る、ルールが調整中、入力中に邪魔になる（例: `noUnusedVariables` の修正は使おうとしている変数の名前を変える）。safe にすべきだと考える場合は issue を起票するか、下記の `fix` で設定を変える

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
- `error` は常に CLI を異常終了させる（マージを止めたい問題向け）。`warn` は `--error-on-warnings` 指定時のみ異常終了。`info` は `--error-on-warnings` 指定時も含め終了コードに影響しない
- ルールを `"on"` にすると既定の重大度で有効化される（推奨でないルールの有効化に使う。例: `"style": { "noShoutyConstants": "on" }`）。少数のルールだけ使うには `"preset": "none"` から始めて必要なものを `"on"` にする

### 重大度のグループ単位変更
- グループ全体の有効/無効・重大度: `"a11y": "off"`

### ルールオプション
- `{ "level": "error", "options": { ... } }` 形式（例: `useNamingConvention` の `strictCase`）

### コード修正制御
- `"none"`（修正を提供しない）, `"safe"`（safe 扱い。`--write` と保存時に適用）, `"unsafe"`（`--write --unsafe` のみ）をルールごとに設定（`{ "level": "warn", "fix": "unsafe" }`）

### グループ管理
- グループ全体の有効/無効: `"a11y": "off"`

### ファイルごとにルールを変える

`overrides` の `includes` で対象ファイルを指定する。例: テスト（`**/*.test.ts`）だけ `suspicious.noExplicitAny` を `"off"`（`guides/configure-biome.md`）。

### ルール / グループのスキップと限定実行
- `biome lint --skip=style --skip=suspicious/noExplicitAny`
- `biome lint --only=style/useNamingConvention --only=a11y`（`--only` 指定ルールが設定で無効なら、推奨ルールは `error`、それ以外は `warn` で実行）

## Rule pillars

ルールは (1) エラーの説明（診断メッセージ）、(2) なぜ発火したか（note）、(3) 何をすべきか（code action、無ければ note）の 3 点を満たすべきとされる。

## ドメイン

`"react"` / `"solid"` / `"test"` 等、技術単位でルールを束ねる。`package.json` の依存から recommended ルールが自動有効化され（例: `vitest` に依存すれば `test` ドメイン）、`linter.domains` で `"recommended"` / `"all"` / `"none"` を指定（例: `"react": "all"`, `"test": "none"`）。詳細は `domains.md`。`project` / `types` ドメインのルールはプロジェクト全体のスキャンを要し lint が遅くなるため、遅い場合は `guides/investigate-slowness.md`（Troubleshooting）。

## 抑制

誤検出などは理由付きの抑制コメントを該当コードの直前に置く（例: `// biome-ignore lint/suspicious/noDebugger: needed to inspect the parser state`）。全書式は `analyzer/suppressions.md`。

## マイグレーション

`biome migrate eslint` で ESLint 設定を移植し（`guides/migrate-eslint-prettier.md`）、`biome lint --suppress --reason "suppressed due to migration"` で新規検出を一括抑制できる。ルールの由来は `*-sources.md` 参照。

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

- 2.5 の公式 linter ページはドメイン無効化例に `"off"` を使っていたが、2.6 の公式ページ（`/guides/linter`、旧 `/linter`）は `"none"` に直った。configuration_schema.json（https://biomejs.dev/schemas/2.6.10/schema.json の RuleDomainValue）が受け付けるのも `"all"` / `"none"` / `"recommended"` のみ
- 公式の `/linter` は `/guides/linter` に移動した
- Source: https://biomejs.dev/guides/linter/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
