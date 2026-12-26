---
name: knip
description: >
  Knip (TypeScript / JavaScript 未使用コード検出ツール) リファレンス。未使用ファイル・export・依存関係・型・列挙メンバー・循環依存 (circular dependencies / cycles) 検出、
  suppressions (--suppress-all)、auto-fix、unused subpaths (--include-subpath-exports)、--output-file、monorepo (workspaces)、catalog (pnpm / Yarn / Bun catalogs)、knip.json / knip.config.ts、プラグイン、ignore、reporter (SARIF)、
  初回クリーンアップ (first cleanup)、段階導入 (adopt gradually)、how Knip works。
user-invocable: false
---

# Knip リファレンス

Knip の公式ドキュメント全コアページを網羅したスキル。
対象: Knip v6（6.58.0 時点の docs、2026-12-26 取得。npm latest 6.58.0、docs 原本は `webpro-nl/knip` のタグ `knip@6.58.0` の `packages/docs`）。6.57.0 → 6.58.0 の docs 差分（production / strict mode の説明、cycles の最短経路と `cycles.allow`、configuration hint の Unused allowed cycle、known issues の ambient modules / type-only workspace dependencies / watch mode、auto-fix の enum メンバー、`process.execPath`、Steiger プラグイン追加で一覧 227 件）を反映済み。6.55.0 → 6.57.0 の変更（gitignore 対象ファイルの entry 例外、VS Code の `knip.suppressions.enabled`、scripts / plugins の source mapping、プラグイン `isEnabled` の任意化、stale cache の対象拡大、プラグイン一覧 226 件 = 公式 docs の 223 件とタグのソースにある 3 件）を反映済み。6.45.1 → 6.55.0 の変更（bulk suppressions・`--suppress-all` / `--check-suppressions`、公式 docs の一覧 223 件のプラグイン、plugin inputs の `toModule` / `toEntryPath` 化ほか）も反映済み。変更の無かったページの `Source:` は旧取得日（knip@6.45.1 / 2026-11-14、knip@6.55.0 / 2026-12-10、knip@6.57.0 / 2026-12-23）のまま。6.57.0 で CLI の変更は無く（設定はプラグインキー `cloudflare` / `babel-node` の追加のみ）、samples は 6.58.0 で production mode の説明 1 行のみ更新。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

## ディレクトリ構成

```text
skills/knip/
  SKILL.md
  references/
    overview/
      README.md
      configuration.md
      features.md
      first-cleanup.md
      getting-started.md
      screenshots-videos.md
    explanations/
      README.md
      comparison-and-migration.md
      entry-files.md
      how-knip-works.md
      plugins.md
      why-use-knip.md
    features/
      README.md
      auto-fix.md
      bulk-suppressions.md
      catalogs.md
      compilers.md
      custom-elements.md
      integrated-monorepos.md
      monorepos-and-workspaces.md
      production-mode.md
      reporters.md
      rules-and-filters.md
      script-parser.md
      source-mapping.md
    guides/
      README.md
      adopt-gradually.md
      configuring-project-files.md
      contributing.md
      handling-issues.md
      issue-reproduction.md
      namespace-imports.md
      performance.md
      reject-new-suppressions.md
      troubleshooting.md
      using-knip-in-ci.md
      working-with-commonjs.md
    reference/
      README.md
      cli.md
      configuration.md
      configuration-hints.md
      dynamic-configuration.md
      faq.md
      integrations.md
      issue-types.md
      jsdoc-tsdoc-tags.md
      known-issues.md
      plugins.md
      related-tooling.md
    typescript/
      README.md
      unused-dependencies.md
      unused-exports.md
    writing-a-plugin/
      README.md
      argument-parsing.md
      inputs.md
      writing-a-plugin.md
  samples/
    README.md
    auto-fix.md
    basic-configuration.md
    ci-integration.md
    getting-started.md
    ignore-patterns.md
    jsdoc-tags.md
    monorepo-workspaces.md
    output-formats.md
    production-mode.md
    rules-and-filters.md
  scripts/
    README.md
    ci.md
    cli.md
    debug.md
    fix.md
    install.md
    lint.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール・初期設定・基本的な使い方・コーディングエージェント (MCP) 連携・スクリーンショット / 動画の要点を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| 機能一覧・ゼロ設定の仕組み・初回クリーンアップ後の対応を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| エントリーファイル・プラグインの仕組み・内部動作を理解したい | explanations | [references/explanations/README.md](references/explanations/README.md) |
| 導入理由・他ツールとの比較・移行手順を知りたい | explanations | [references/explanations/README.md](references/explanations/README.md) |
| auto-fix・bulk suppressions (`--suppress-all`)・production mode・monorepo・catalogs・reporters (cycles / SARIF 出力を含む) を使いたい | features | [references/features/README.md](references/features/README.md) |
| rules / filters・compilers・script parser を設定したい | features | [references/features/README.md](references/features/README.md) |
| 段階導入 (adopt gradually)・既存 issue の抑制と CI での新規抑制拒否・プロジェクトファイル設定・トラブルシューティング・CI 統合 | guides | [references/guides/README.md](references/guides/README.md) |
| パフォーマンス最適化・CommonJS 対応・namespace imports | guides | [references/guides/README.md](references/guides/README.md) |
| CLI フラグ・設定オプション・issue types・JSDoc タグ | reference | [references/reference/README.md](references/reference/README.md) |
| FAQ・プラグイン一覧・統合ツール・既知の問題を調べたい | reference | [references/reference/README.md](references/reference/README.md) |
| 未使用 exports / dependencies の検出詳細を理解したい | typescript | [references/typescript/README.md](references/typescript/README.md) |
| カスタムプラグインを作成したい | writing-a-plugin | [references/writing-a-plugin/README.md](references/writing-a-plugin/README.md) |
| 典型的な使い方・実例を確認したい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド・CI 実行コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
