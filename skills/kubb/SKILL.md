---
name: kubb
description: >
  Kubb v5 (OpenAPI / Swagger コードジェネレーター, kubb 5.42)。
  kubb.config.ts、plugin-ts v6 TypeScript 型、plugin-client、Fetch / Axios / SWR / React Query
  クライアント (ValidationError・SSE streaming)、TanStack Query・Zod・Faker・MSW 生成。
  CLI (remove、旧 search / self-update)、kubb add レジストリ、openapi-import、Kubb Studio、
  Kit (kubb/kit)、parser-ts / parser-md、adapter-oas、diagnostics、モノレポ対応。
  TanStack Query 本体は tanstack-query。
user-invocable: false
---

# Kubb リファレンス

Kubb（kubb.dev）の `/docs/5.x` と `/extensions/kubb-labs/*` のドキュメントを網羅したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象 Kubb v5 stable 5.43.0（kubb-labs/kubb タグ `kubb@5.43.0`、取得日 2026-12-26）。ページごとの追従版は下の「追従状況」を参照（5.43.0 / 5.42.0 / 5.40.0 が混在）。`@kubb/mcp` は 5.31.0 で止まり、`kubb mcp` コマンドと @kubb/mcp パッケージは 5.32.0 で削除（changelog #4895）。プラグインは kubb-labs/plugins からパッケージ単位でタグ pin（commit `a20bfa6`、取得日 2026-12-26）: plugin-ts 6.0.15、plugin-client 6.9.2、plugin-fetch / plugin-axios 6.10.1、plugin-zod 5.14.4、plugin-react-query 5.14.14、plugin-vue-query 5.14.14、plugin-swr 5.12.14、plugin-msw 6.4.7、plugin-faker 5.6.16、plugin-mcp 5.9.15、plugin-cypress 5.5.15、plugin-redoc 5.2.22。examples は未追従で、タグ `@kubb/plugin-client@6.7.11`（commit `6ad1803`）。

追従状況（2026-12-26 時点）:

- **5.43.0 に追従済み**（公式原文から再生成、取得日 2026-12-26）: `commands/` の add / generate / init / remove / studio / update / validate、`helpers/`、`integrations/` の overview / gitlab / openapi-import、`ai/` の overview / docs / context7 / llmstxt、`kit/` の generators 以外、`reference/` の kit-api / configuration / deprecations / diagnostics / jsx / plugin-options / security、`getting-started/`、`guides/`（`migrate-from-hey-api.md` を除く）、`adapters/adapter-oas.md`、`plugins/plugin-barrel.md`。
- **プラグインの新しい pin に追従済み**（取得日 2026-12-26、commit `a20bfa6`）: `plugins/` の plugin-ts 6.0.15 / plugin-client 6.9.2 / plugin-axios・plugin-fetch 6.10.1 / plugin-react-query・plugin-vue-query 5.14.14 / plugin-zod 5.14.4 / plugin-faker 5.6.16 / plugin-msw 6.4.7 / plugin-swr 5.12.14 / plugin-mcp 5.9.15 / plugin-cypress 5.5.15 / plugin-redoc 5.2.22。`plugin-guides/zod-compiled-schemas.md`（plugin-zod 5.14.4）も追従済み。`plugin-guides/` の `axios-*` は `axios-authentication.md` を除き plugin-axios 6.10.1 に追従済み。`fetch-*` は `fetch-authentication.md` を除き plugin-fetch 6.10.1 に追従済み。残りの `plugin-guides/` も、`client-authentication.md` / `client-write-your-client.md` を除き各プラグインの新しい pin に追従済み。
- **kubb.studio のページに追従**（版 pin なし、取得日 2026-12-26）: `integrations/` の studio / github-actions、`reference/github-actions.md`。
- **5.42.0 に追従済み**: `ai/studio.md` と `reference/permissions.md`（出典は版 pin の無い kubb.studio）、`scripts/` の cli / generate / mcp。
- **一部のみ反映（各ページの Notes の "Partial update" 参照）**: `plugins/core.md`。
- **5.40.0 のまま**: 上記以外の `references/`（`plugin-guides/` の authentication 3 ページと `client-write-your-client.md`、`guides/migrate-from-hey-api.md` を含む）。

**未追従 / 未収録**:

- 本文が旧 pin（kubb 5.20.0）のままのページ: `kit/generators.md`（公式は Templates へ移行済みのため `kit/templates.md` を優先）。
- 収録を終えたページ: 公式が機能ごと削除した Claude Code プラグイン / 同梱 MCP サーバー / `kubb mcp` / `@kubb/mcp`（5.32.0、移行先は CLI と `ai/studio.md` のホスト型コネクタ）、削除された拡張レジストリの仕様ページと troubleshooting。Claude Desktop の手順は `plugin-guides/mcp-server.md`、extension model の概要は `guides/architecture.md` へ移設。
- `samples/`（`programmatic-build.md` の出典は kubb@5.20.0）と `scripts/install.md`（kubb 5.20.0 基準、plugin-swr 5.9.1 を含む）は旧 pin のまま。
- `@kubb/plugin-solid-query` / `@kubb/plugin-svelte-query` は v4 系（最終 4.39.3）のみで v5 リリースなし（`examples/solid-query.md` / `examples/svelte-query.md` は v4 専用）。
- `@kubb/plugin-ky`（0.7.4）と `@kubb/plugin-valibot`（0.4.13）は kubb-labs/plugins に存在するが専用ページは無い（`plugin-client` / `plugin-react-query` 等の `client: 'ky'` / `validator: 'valibot'` の記述内でのみ言及）。
- 公式に新規ガイドがあっても `plugin-guides/` の 41 ページに無い領域は未収録（ky / valibot 関連、`kubb-labs/plugins` の他ガイド）。

## ディレクトリ構成

```text
skills/kubb/
  SKILL.md
  references/
    getting-started/
      README.md
      installation.md
      introduction.md
      quick-start.md
      telemetry.md
    plugins/
      README.md
      core.md
      plugin-axios.md
      plugin-barrel.md
      plugin-client.md
      plugin-cypress.md
      plugin-faker.md
      plugin-fetch.md
      plugin-mcp.md
      plugin-msw.md
      plugin-react-query.md
      plugin-redoc.md
      plugin-swr.md
      plugin-ts.md
      plugin-vue-query.md
      plugin-zod.md
    plugin-guides/            # 41 ページ（プラグイン別 how-to）
      README.md
      fetch-*.md              # authentication / base-url / calling-operations / error-handling / interceptors / migrate-to-v6 / serialization / server-sent-events / transport（9 ページ）
      axios-*.md              # 同上 9 ページ
      client-*.md             # authentication / calling-operations / migrate-to-v6 / streaming / validate-requests-and-responses / write-your-client（6 ページ）
      react-query-*.md        # calling-operations / infinite-queries / query-keys（3 ページ）
      vue-query-*.md          # calling-operations / infinite-queries / query-keys（3 ページ）
      swr-*.md                # calling-operations / query-keys（2 ページ）
      zod-*.md                # coercion / compiled-schemas / customization / format-mappings / inferred-types（5 ページ）
      ts-*.md                 # customization / migrate-to-v6（2 ページ）
      msw-mock-api.md
      mcp-server.md
    adapters/
      README.md
      adapter-oas.md
    parsers/
      README.md
      parser-md.md
      parser-ts.md
    kit/                      # 14 ページ（kubb/kit API 概念別）
      README.md
      adapters.md
      ast.md
      context.md
      engine.md
      extension-docs.md
      extensions.md
      generators.md
      hooks.md
      manifest.md
      parsers.md
      plugins.md
      resolvers.md
      storage.md
      templates.md
    commands/                 # CLI 7 ページ
      README.md
      init.md
      generate.md
      validate.md
      studio.md
      add.md
      update.md
      remove.md
    integrations/
      README.md
      overview.md
      studio.md
      ci.md
      github-actions.md
      gitlab.md
      openapi-import.md
    reference/
      README.md
      configuration.md
      plugin-options.md
      diagnostics.md
      kit-api.md
      jsx.md
      github-actions.md
      deprecations.md
      permissions.md
      security.md
    helpers/
      README.md
      cli.md
      unplugin.md
    ai/
      README.md
      context7.md
      llmstxt.md
      docs.md
      overview.md
      studio.md
    examples/
      README.md
      simple.md
      typescript.md
      client.md
      axios.md
      fetch.md
      sdk.md
      cypress.md
      react-query.md
      vue-query.md
      svelte-query.md    # v4 専用（v5 で削除）
      solid-query.md     # v4 専用（v5 で削除）
      swr.md
      zod.md
      zod-codec.md
      faker.md
      msw.md
      mcp.md
      generators.md
      advanced.md
    guides/
      README.md
      architecture.md
      ast.md
      customize.md
      migrate-from-hey-api.md
      migrate-from-openapi-typescript.md
      migrate-from-orval.md
      barrel-files.md
      concepts-plugins.md
      creating-plugins.md
      generators.md
      macros.md
      migration-guide.md
      printers.md
      publish-a-plugin.md
      recipes.md
      renderers.md
      resolver-customization.md
      resolvers.md
      submit-to-the-registry.md
      tutorial.md
  samples/
    README.md
    basic-typescript-generation.md
    react-query-hooks.md
    zod-schema-generation.md
    api-client-generation.md
    msw-mock-handlers.md
    multi-plugin-workflow.md
    multiple-specs.md
    programmatic-build.md
    filtering-and-grouping.md
  scripts/
    README.md
    cli.md
    generate.md
    install.md
    mcp.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール、初期設定、クイックスタート | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| テレメトリー設定 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| kubb.config.ts のトップレベルオプション・デフォルト値（`security` を含む） | reference | [references/reference/README.md](references/reference/README.md)（configuration） |
| 複数プラグイン共通のオプション | reference | [references/reference/README.md](references/reference/README.md)（plugin-options） |
| TypeScript 型・API クライアント（plugin-client 自前クライアント / Fetch / Axios）生成 | plugins | [references/plugins/README.md](references/plugins/README.md) |
| Zod スキーマ・Faker モック・MSW ハンドラー生成 | plugins | [references/plugins/README.md](references/plugins/README.md) |
| React Query / Vue Query / SWR hooks 生成（Solid Query / Svelte Query は v5 で削除） | plugins | [references/plugins/README.md](references/plugins/README.md) |
| barrel（index.ts）出力、Cypress テスト定義・MCP サーバー・Redoc ドキュメント生成 | plugins | [references/plugins/README.md](references/plugins/README.md) |
| プラグイン別 how-to（認証・baseURL・interceptors・SSE / client streaming・transport・エラー処理・ValidationError・シリアライズ・バリデーション・v6 移行・infinite query / query key・Zod の coercion / compiled schemas / format mappings・plugin-ts v6 移行） | plugin-guides | [references/plugin-guides/README.md](references/plugin-guides/README.md) |
| OpenAPI 仕様のパース・アダプター（@kubb/adapter-oas） | adapters | [references/adapters/README.md](references/adapters/README.md) |
| Kubb の AST から TypeScript / Markdown ソースへの変換（parser-ts / parser-md） | parsers | [references/parsers/README.md](references/parsers/README.md) |
| Kit API（`kubb/kit`）の概念別リファレンス（plugins / generators / templates / context / resolvers / hooks / storage） | kit | [references/kit/README.md](references/kit/README.md) |
| ビルド失敗時の診断メッセージ、JSX 仕様（シリアライズ契約は plugin-guides の fetch- / axios-serialization） | reference | [references/reference/README.md](references/reference/README.md) |
| CLI 各コマンド（init / generate / validate / studio / add / update / remove） | commands | [references/commands/README.md](references/commands/README.md) |
| Kubb Studio、CI build、GitHub Actions / GitLab 連携、`*.openapi.yaml` の import（openapi-import） | integrations | [references/integrations/README.md](references/integrations/README.md) |
| 拡張レジストリ（`kubb add`）の利用・拡張の登録申請 | guides | [references/guides/README.md](references/guides/README.md)（submit-to-the-registry） |
| CLI ヘルパー概要、Vite / webpack / Rollup / esbuild / Rolldown / Rspack / Farm / Nuxt / Astro 統合 | helpers | [references/helpers/README.md](references/helpers/README.md) |
| AI アシスタント連携（Kubb Studio コネクタ / MCP）、Context7、llms.txt | ai | [references/ai/README.md](references/ai/README.md) |
| 各プラグインの kubb.config.ts 設定例、カスタムジェネレーター | examples | [references/examples/README.md](references/examples/README.md) |
| アーキテクチャ、AST・Resolver・Renderer・Printer 概念の理解 | guides | [references/guides/README.md](references/guides/README.md) |
| カスタムプラグインの作成・公開、Macro・Resolver のカスタマイズ、barrel files、レシピ | guides | [references/guides/README.md](references/guides/README.md) |
| v4→v5 マイグレーション、Orval / Hey API / openapi-typescript からの移行 | guides | [references/guides/README.md](references/guides/README.md) |
| v6 で削除される v5 API（deprecations）、Studio runner の権限（permissions）、`security` オプション（security） | reference | [references/reference/README.md](references/reference/README.md) |
| 典型的な使い方・ワークフローを知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド・generate コマンドを実行したい | scripts | [scripts/README.md](scripts/README.md) |
