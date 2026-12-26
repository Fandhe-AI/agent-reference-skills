---
name: cloudflare-wrangler
description: >
  Cloudflare Workers 開発ツール (Wrangler CLI v4 / @cloudflare/vite-plugin v2 / Miniflare / test server) の
  リファレンス。wrangler dev / deploy / versions / rollback / tail / secret / types 全フラグ、wrangler.jsonc、.dev.vars、remote bindings /
  @cloudflare/vitest-plugin (旧 vitest-pool-workers)、gradual deployments / version skew、
  Workers Builds / source maps。
  ランタイムは cloudflare-workers、KV / D1 / R2 は cloudflare-storage。
user-invocable: false
---

# Cloudflare Workers 開発ツール リファレンス

Wrangler CLI・設定ファイル (wrangler.jsonc / wrangler.toml)・ローカル開発・Vite プラグイン・Vitest 統合・Miniflare・CI/CD・オブザーバビリティを扱う。Workers の開発・テスト・デプロイ・運用を設計・実装するときに参照する。

## 対象バージョン

- 出典: developers.cloudflare.com（公式 Markdown twin）。docs にタグが無いため `cloudflare/cloudflare-docs` production SHA `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466` と取得日 2026-12-24 で pin（旧 pin `e254aca` / 2026-12-10、`34d908a` / 2026-11-14。今回更新・再確認していないページの Source は旧 pin のまま（全ページの逐語再照合はしていない）。例中の `compatibility_date: 2026-11-03` は公式例の値のまま）
- 2026-12-26 追従: production `f49b5fc508f04a2397764b2a5e27b3d723f01464` との差分（`71961e3c3` 起点）のうち収録範囲を反映（`Unstable_DevWorker` / MSW の `SetupServer` / `globalSetup` の `TestProject` の型名訂正、flagship の `rollout` / `split` の説明、ローカル開発の `cf dev` と gRPC-Web・TCP listener）。該当ページの `Source:` 行に記載し、他のページは再取得していない
- wrangler 4.177.0（npm latest、旧 pin 4.172.1。Node.js 22.19.0 以上。miniflare 依存 5.20261217.1＝miniflare の npm latest と一致）。公式 docs に載っていないリリースノートのみ根拠の差分（`ratelimits` の `scope`、Containers の image `jurisdictions`、`wrangler init` の挙動等）は該当ページの Notes に記載
- @cloudflare/vite-plugin 2.2.3（v2。v1 から v2 への移行は `vite-plugin/v2-migration.md`、既存 Worker への導入は `existing-worker.md`。他の vite-plugin ページは v1 記述のまま＝一部未追従。peer の vite は ^7 または ^8）
- @cloudflare/vitest-plugin 1.13.2（Vitest 4.1 以降と 5 に対応。公式移行ガイドに「`@cloudflare/vitest-plugin` replaces `@cloudflare/vitest-pool-workers`」と明記。旧パッケージ 0.23.0。`/config` サブパスは無く、ヘルパーはパッケージルートから import）
- 統合テストは公式で test harness から test server に改称（`/workers/testing/test-server/`）。`createTestHarness()`（wrangler）は 4.177.0 でも提供され `test-harness-*` ページが対応、`createTestServer()`（`@cloudflare/test-server` 0.3.2、experimental）は `miniflare/test-server-cf.md` と `miniflare/test-server-migrate-from-create-test-harness.md`
- `cf` コマンド（npm `cf`、`cloudflare.config.ts`）は別スキル `cloudflare-cli` が担当し、本スキルは `wrangler` コマンドと `wrangler.jsonc` / `wrangler.toml` を扱う。`cf` のコマンド表は公式サイトで生成されるため、Builds / observability tail / Previews 等の周辺で触れる箇所だけ該当ページの Notes に記載

## 他スキルとの使い分け

- cloudflare-workers: ランタイム API（handlers / bindings 概念 / RPC / Web API / Node.js 互換）と、compatibility flags・cron・routes などランタイム側の挙動。本スキルの `configuration` カテゴリは設定ファイルのキー仕様を扱う
- cloudflare-storage: KV / D1 / R2 / Hyperdrive の API と、`wrangler kv|d1|r2|hyperdrive` のタスク別コマンド。全フラグ表は本スキルの `commands` にもある
- vite / vitest / github-docs: 各ツール本体の設定 API・構文。本スキルは Cloudflare 連携部分（`@cloudflare/vite-plugin`、`@cloudflare/vitest-plugin`、Workers 向け GitHub Actions）に限る
- 同ファミリーの他製品: Durable Objects / Queues / Workflows は cloudflare-stateful、Pages / Pages Functions は cloudflare-pages、Sandbox SDK / Containers は cloudflare-sandbox-containers、Workers AI / AI Gateway / Vectorize / AI Search は cloudflare-ai、Agents SDK は cloudflare-agents。製品スキルは API・概念とタスク別コマンド、`wrangler` の全フラグ表は本スキルの `commands`

## ディレクトリ構成

```text
skills/cloudflare-wrangler/
  SKILL.md
  references/
    commands/
      README.md
      overview.md
      global-flags.md
      general.md
      workers.md
      workers-versions.md
      workers-for-platforms.md
      api.md
      kv.md
      d1.md
      r2.md
      hyperdrive.md
      queues.md
      vectorize.md
      pipelines.md
      workflows.md
      secrets-store.md
      containers.md
      browser.md
      vpc.md
      tunnel.md
      certificates.md
      artifacts.md
      flagship.md
      pages.md
    configuration/
      README.md
      overview.md
      top-level-keys.md
      environments.md
      source-of-truth.md
      generated-config.md
      profiles.md
      install-and-update.md
      system-environment-variables.md
      proxy-support.md
      dev-settings.md
      routes.md
      triggers.md
      limits.md
      observability.md
      source-maps.md
      assets.md
      workers-sites.md
      secrets.md
      automatic-provisioning.md
      bindings-storage.md
      bindings-durable-objects.md
      bindings-workflows.md
      bindings-queues.md
      bindings-services-dispatch.md
      bindings-misc.md
      bindings-identity.md
      containers.md
      containers-durable-object-policy.md
      custom-builds.md
      bundling.md
      bundling-rules.md
      module-aliasing.md
      deprecations.md
      migration-v3-to-v4.md
      migration-v2-to-v3.md
      migration-v1-to-v2.md
      legacy-wrangler-v1.md
    local-development/
      README.md
      overview.md
      wrangler-vs-vite.md
      environment-variables.md
      bindings-per-env.md
      local-data.md
      local-explorer.md
      local-dev-tunnels.md
      multi-workers.md
    vite-plugin/
      README.md
      overview.md
      get-started.md
      vite-plus.md
      tutorial.md
      api.md
      v2-migration.md
      existing-worker.md
      programmatic-configuration.md
      cloudflare-environments.md
      vite-environments.md
      static-assets.md
      secrets.md
      non-javascript-modules.md
      debugging.md
      migrating-from-wrangler-dev.md
    vitest-integration/
      README.md
      vitest-overview.md
      testing-overview.md
      write-your-first-test.md
      configuration.md
      test-apis.md
      isolation-and-concurrency.md
      mock-outbound-requests.md
      recipes.md
      debugging.md
      known-issues.md
      migrate-to-vitest-plugin.md
      migrate-from-vitest-3-to-vitest-4.md
      migrate-from-unstable-dev.md
      migrate-from-miniflare-2.md
    miniflare/
      README.md
      overview.md
      get-started.md
      writing-tests.md
      compatibility.md
      fetch-events.md
      scheduled-events.md
      queues.md
      modules.md
      multiple-workers.md
      web-standards.md
      websockets.md
      variables-secrets.md
      cache.md
      kv.md
      d1.md
      r2.md
      durable-objects.md
      debugger.md
      live-reload.md
      migrating-from-v2.md
      unstable-startworker.md
      test-harness-overview.md
      test-harness-get-started.md
      test-harness-configure.md
      test-harness-prepare-test-state.md
      test-harness-interact-with-workers.md
      test-harness-integrations.md
      test-server-cf.md
      test-server-migrate-from-create-test-harness.md
    ci-cd-deployments/
      README.md
      builds-overview.md
      builds-configuration.md
      builds-branches-and-paths.md
      builds-build-image.md
      builds-git-integration.md
      builds-api-reference.md
      builds-deploy-hooks.md
      builds-event-subscriptions.md
      builds-troubleshoot.md
      external-ci-github-actions.md
      external-ci-gitlab-cicd.md
      versions-overview.md
      versions-gradual-deployments.md
      versions-version-affinity.md
      versions-version-overrides.md
      versions-version-skew.md
      versions-version-urls.md
      previews-overview.md
      previews-compare-workflows.md
      previews-configuration.md
      previews-custom-domains.md
      previews-test-and-debug.md
      previews-examples.md
      previews-resources.md
    observability/
      README.md
      overview.md
      workers-logs.md
      real-time-logs.md
      tail-workers.md
      logpush.md
      traces.md
      custom-spans.md
      spans-and-attributes.md
      opentelemetry-export.md
      metrics-and-analytics.md
      query-builder.md
      errors.md
      issues.md
      issues-investigate.md
      source-maps.md
      devtools.md
      cpu-profiling.md
      memory-profiling.md
      profiling-in-production.md
  samples/
    README.md
    dev-vars-secrets.md
    remote-bindings.md
    vite-react-spa-api.md
    vite-cloudflare-environments.md
    vitest-first-test.md
    vitest-mock-outbound-requests.md
    vitest-d1-migrations.md
    vitest-scheduled-queue-durable-objects.md
    vitest-workflow-introspection.md
    miniflare-node-test.md
    miniflare-dispatch-events.md
    test-harness-first-test.md
    test-harness-prepare-state.md
    github-actions-deploy.md
    gradual-deployment.md
  scripts/
    README.md
    install-auth.md
    dev.md
    environments.md
    secrets-env.md
    deploy-versions.md
    vite-plugin.md
    testing.md
    ci.md
    observability.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 動く実例は `samples/README.md`、コピペ実行できるコマンドは `scripts/README.md` を併せて引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| `wrangler deploy` / `dev` / `tail` / `secret` / `types` のフラグを調べたい | commands | [references/commands/README.md](references/commands/README.md) |
| `wrangler versions` / `rollback` のコマンドを知りたい | commands | [references/commands/README.md](references/commands/README.md) |
| `wrangler kv` / `d1` / `r2` / `queues` / `vectorize` 等のサブコマンド全フラグを調べたい | commands | [references/commands/README.md](references/commands/README.md) |
| 全コマンド共通のグローバルフラグを知りたい | commands | [references/commands/README.md](references/commands/README.md) |
| wrangler.jsonc / wrangler.toml のトップレベルキーを調べたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| environments (`env.<name>`) の継承・上書きルールを知りたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| bindings 設定（KV / D1 / R2 / DO / Queues / Workflows / services）の記述形式を知りたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Federated credentials / OIDC tokens（`federated_credentials` / `oidc_tokens`）を設定したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| routes / triggers / assets / limits / observability（logs / traces / `redact_query_string`）設定キーを調べたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| bundling・custom build・module aliasing・Containers 設定を知りたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Wrangler のインストール・更新、v1 / v2 / v3 からの移行、非推奨項目を確認したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| `wrangler dev` のローカル実行・ローカルデータ・remote bindings を扱いたい | local-development | [references/local-development/README.md](references/local-development/README.md) |
| `.dev.vars` / `.env` と環境別 bindings を設定したい | local-development | [references/local-development/README.md](references/local-development/README.md) |
| 複数 Worker のローカル連携・ローカル tunnel・Local Explorer を使いたい | local-development | [references/local-development/README.md](references/local-development/README.md) |
| wrangler dev と Vite 開発サーバーのどちらを使うか決めたい | local-development | [references/local-development/README.md](references/local-development/README.md) |
| `@cloudflare/vite-plugin` / Vite+ (`vp`) を導入・設定したい | vite-plugin | [references/vite-plugin/README.md](references/vite-plugin/README.md) |
| Vite の Cloudflare environments・静的アセット・secrets を扱いたい | vite-plugin | [references/vite-plugin/README.md](references/vite-plugin/README.md) |
| `@cloudflare/vite-plugin` v1 から v2 へ移行・既存 Worker に導入したい | vite-plugin | [references/vite-plugin/README.md](references/vite-plugin/README.md) |
| `wrangler dev` から Vite プラグインへ移行したい | vite-plugin | [references/vite-plugin/README.md](references/vite-plugin/README.md) |
| `@cloudflare/vitest-plugin` で Workers のテストを書きたい | vitest-integration | [references/vitest-integration/README.md](references/vitest-integration/README.md) |
| テスト API（`cloudflare:test`）・分離と並行実行・外部リクエストのモックを知りたい | vitest-integration | [references/vitest-integration/README.md](references/vitest-integration/README.md) |
| `vitest-pool-workers` や `unstable_dev` からの移行手順を知りたい | vitest-integration | [references/vitest-integration/README.md](references/vitest-integration/README.md) |
| Miniflare を Node.js から起動して Worker をテストしたい | miniflare | [references/miniflare/README.md](references/miniflare/README.md) |
| test harness / test server (`createTestHarness` / `createTestServer`) / `unstable_startWorker` の使い方を知りたい | miniflare | [references/miniflare/README.md](references/miniflare/README.md) |
| Miniflare の KV / D1 / R2 / DO / Queues シミュレーションを調べたい | miniflare | [references/miniflare/README.md](references/miniflare/README.md) |
| Workers Builds（Git 連携ビルド）を設定・トラブルシュートしたい | ci-cd-deployments | [references/ci-cd-deployments/README.md](references/ci-cd-deployments/README.md) |
| GitHub Actions / GitLab CI/CD から Worker をデプロイしたい | ci-cd-deployments | [references/ci-cd-deployments/README.md](references/ci-cd-deployments/README.md) |
| gradual deployments・version affinity・version overrides・version skew（静的アセットの不整合）を扱いたい | ci-cd-deployments | [references/ci-cd-deployments/README.md](references/ci-cd-deployments/README.md) |
| preview URLs・Preview 環境の設定とカスタムドメインを知りたい | ci-cd-deployments | [references/ci-cd-deployments/README.md](references/ci-cd-deployments/README.md) |
| Workers Logs / Real-time logs / Logpush / Tail Workers を設定したい | observability | [references/observability/README.md](references/observability/README.md) |
| traces・custom spans・OpenTelemetry エクスポートを設定したい | observability | [references/observability/README.md](references/observability/README.md) |
| source maps・CPU / メモリプロファイリング・DevTools でデバッグしたい | observability | [references/observability/README.md](references/observability/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
