---
name: vercel
description: >
  Vercel リファレンス。Vercel CLI、vercel.json / vercel.ts / vercel.toml、
  Vercel Functions（Node.js / Python / Bun / Edge / Fluid Compute / ISR / Middleware）、
  @vercel/functions、Vercel Blob、Global Config（旧 Edge Config）、
  Marketplace Storage（Neon / Upstash / Supabase）、OIDC、
  デプロイメント（Git 連携 / rollback / rolling release）、環境変数、ドメイン、DNS、ログ、キャッシュ、CDN、
  vercel billing / monitors / drains / ci / templates / board。
user-invocable: false
---

対象バージョン: vercel.com/docs Markdown twins (各ページの取得日は Notes の Source。取得日の記載がない限り 2026-11-14、`references/cli/` は 2026-12-10、差分反映箇所は 2026-12-24 と 2026-12-26) / Vercel CLI 69.10.0 / @vercel/blob 3.0.1 / @vercel/global-config 1.5.1 / @vercel/functions 4.0.8

2026-12-24 の追従範囲は CLI のリリースノート差分と一部の CLI ページ（各ページの Source に記載）・Schedules 移行告知・SDK / ランタイム版のみ。2026-12-26 の追従で `references/functions/`・`deployment/`・`storage/`・`cli/` と `scripts/` は、取得日より後に更新された公式ページを本文まで照合して反映（`storage/marketplace/` の `neon.md`・`upstash.md`・`supabase.md` は、各社の公式ドキュメント（neon.com / upstash.com / supabase.com）と Vercel docs を出典に別途照合）。CLI は 69.7.0 の `ai-gateway access-policies`（公式ドキュメントの無い非公開コマンド。`api-keys` の `--access-policy` のみ収録）、69.8.0・69.9.0 の `ai` 系（`ai traces` / `ai setup` / `ai gateway`、alpha）も未反映。69.10.0 の `vercel reviews` は公式ページが無く、`overview.md` にリリースノートの 1 行だけを収録。

## ディレクトリ構成

```text
skills/vercel/
  SKILL.md
  references/
    cli/
      README.md
      overview.md
      global-options.md
      activity.md
      agent.md
      agent-runs.md
      ai-gateway.md
      alerts.md
      alias.md
      api.md
      billing.md
      bisect.md
      blob.md
      board.md
      budgets.md
      build.md
      buy.md
      cache.md
      certs.md
      changelog.md
      ci.md
      comments.md
      connect.md
      contract.md
      crons.md
      curl.md
      daemons.md
      deploy.md
      deploy-hooks.md
      dev.md
      dns.md
      docs.md
      doctor.md
      domains.md
      drains.md
      env.md
      feedback.md
      firewall.md
      flags.md
      git.md
      global-config.md
      guidance.md
      health.md
      help.md
      httpstat.md
      init.md
      inspect.md
      install.md
      integration.md
      kb.md
      kms.md
      link.md
      list.md
      login.md
      logout.md
      logs.md
      mcp.md
      metrics.md
      microfrontends.md
      monitors.md
      networking.md
      oauth-apps.md
      oidc.md
      oidc-policies.md
      open.md
      organizations.md
      page-integrity.md
      pricing.md
      project.md
      promote.md
      pull.md
      redeploy.md
      redirects.md
      remove.md
      rollback.md
      rolling-release.md
      routes.md
      sandbox.md
      schedules.md
      security.md
      setup.md
      signup.md
      skills-cmd.md
      storage.md
      switch.md
      target.md
      teams.md
      telemetry.md
      templates.md
      token-pass.md
      tokens.md
      traces.md
      upgrade.md
      usage.md
      vcr.md
      version.md
      webhooks.md
      whoami.md
    configuration/
      README.md
      vercel-json.md
      vercel-ts.md
      vercel-toml.md
      git-configuration.md
      build-output-api.md
    functions/
      README.md
      overview.md
      fluid-compute.md
      node-js-runtime.md
      edge-runtime.md
      python-runtime.md
      bun-runtime.md
      go-runtime.md
      rust-runtime.md
      ruby-runtime.md
      wasm-runtime.md
      container-runtime.md
      runtimes.md
      functions-api-reference.md
      vercel-sdk-python.md
      concurrency-scaling.md
      websockets.md
      configuring-functions.md
      regions.md
      max-duration.md
      memory.md
      limitations.md
      routing-middleware.md
      isr.md
      image-optimization.md
      streaming.md
      usage-and-pricing.md
    storage/
      README.md
      overview.md
      vercel-blob/
        README.md
        overview.md
        blob-sdk.md
        private-storage.md
        public-storage.md
        server-upload.md
        client-upload.md
        pricing.md
        signed-urls.md
        python-sdk.md
        security.md
      edge-config/
        README.md
        overview.md
        edge-config-sdk.md
        vercel-api.md
        using-edge-config.md
        limits.md
        migration-guide.md
      marketplace/
        README.md
        overview.md
        neon.md
        upstash.md
        supabase.md
    deployment/
      README.md
      overview.md
      environments.md
      git-integration.md
      vercel-for-github.md
      vercel-for-gitlab.md
      vercel-for-bitbucket.md
      vercel-for-azure-pipelines.md
      generated-urls.md
      claim-deployments.md
      sharing-deployments.md
      preview-deployment-suffix.md
      deployment-policy.md
      deployment-retention.md
      deployment-storage.md
      deploy-hooks.md
      managing-deployments.md
      promoting-deployments.md
      instant-rollback.md
      rolling-releases.md
      rolling-release-deployment.md
  samples/
    README.md
    deploy-cli.md
    deploy-git-integration.md
    vercel-json-config.md
    env-vars.md
    blob-storage.md
  scripts/
    README.md
    ai-gateway.md
    auth.md
    billing.md
    ci.md
    connect.md
    crons.md
    deploy-hooks.md
    deploy.md
    domains.md
    drains.md
    env.md
    global-config.md
    install.md
    logs.md
    monitors.md
    oauth-apps.md
    ops.md
    promote-rollback.md
    setup.md
    templates.md
    tokens.md
    upgrade.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CLI コマンドの使い方を知りたい（deploy, dev, env, rollback など） | cli | [references/cli/README.md](references/cli/README.md) |
| CLI のグローバルオプション（--token, --scope, --debug）を確認したい | cli | [references/cli/README.md](references/cli/README.md) |
| board・networking（PrivateLink）・page-integrity・oidc-policies・ai-gateway・security scans の CLI、66〜69 のリリースノート由来の変更（`--confirm-name`、ネイティブバイナリ化）を知りたい | cli | [references/cli/README.md](references/cli/README.md) |
| CLI のバージョン確認・切り替え（version）、CI での OIDC 認証（oidc）を知りたい | cli | [references/cli/README.md](references/cli/README.md) |
| Cron Jobs から Schedules（`vercel.json` の `schedules`、public beta）への移行を知りたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| 請求・予算・請求書（billing / budgets / usage。contract は 66.6.0 で削除済み）、モニター・ドレイン・CI・テンプレート・Schedules の CLI を知りたい | cli | [references/cli/README.md](references/cli/README.md) |
| Blob の TTL（ttlDays / setTtl）を知りたい | storage/vercel-blob | [references/storage/vercel-blob/README.md](references/storage/vercel-blob/README.md) |
| vercel.json / vercel.ts の設定項目を確認したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Build Output API の仕様を確認したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Vercel Functions の概要・ランタイムを知りたい | functions | [references/functions/README.md](references/functions/README.md) |
| Fluid Compute / Edge Runtime / Node.js Runtime の違いを確認したい | functions | [references/functions/README.md](references/functions/README.md) |
| ISR・Middleware・ストリーミング・画像最適化を知りたい | functions | [references/functions/README.md](references/functions/README.md) |
| Functions のリージョン・最大実行時間・メモリ制限を確認したい | functions | [references/functions/README.md](references/functions/README.md) |
| vercel.toml の設定項目を確認したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Python / Bun / Go / Rust / Ruby / Wasm / Container ランタイムを知りたい | functions | [references/functions/README.md](references/functions/README.md) |
| @vercel/functions の API（waitUntil / geolocation / getEnv など）を確認したい | functions | [references/functions/README.md](references/functions/README.md) |
| Vercel Blob の使い方（アップロード・一覧・削除）を知りたい | storage/vercel-blob | [references/storage/vercel-blob/README.md](references/storage/vercel-blob/README.md) |
| Blob の signed URL（presignUrl）・Python SDK を知りたい | storage/vercel-blob | [references/storage/vercel-blob/README.md](references/storage/vercel-blob/README.md) |
| Global Config (旧 Edge Config) の読み取り・更新 API を確認したい | storage/edge-config | [references/storage/edge-config/README.md](references/storage/edge-config/README.md) |
| Edge Config から Global Config への移行手順を知りたい | storage/edge-config | [references/storage/edge-config/README.md](references/storage/edge-config/README.md) |
| Neon / Upstash / Supabase の接続方法を知りたい | storage/marketplace | [references/storage/marketplace/README.md](references/storage/marketplace/README.md) |
| ストレージ製品の比較・選定をしたい | storage | [references/storage/README.md](references/storage/README.md) |
| Git 連携・自動デプロイの設定を知りたい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| デプロイ環境（Preview / Production / Custom）を理解したい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| rollback・rolling release・promote の手順を確認したい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| Deploy Hooks・生成 URL・デプロイ管理を知りたい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| デプロイメント保持期間（retention）・Deployment Storage・共有・claim を知りたい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| Azure Pipelines 連携を設定したい | deployment | [references/deployment/README.md](references/deployment/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを実行したい | scripts | [scripts/README.md](scripts/README.md) |
