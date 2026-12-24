# gcp-run: ディレクトリ構成

SKILL.md から分けた節。原文のまま置いている。同じ階層の補助ファイル（layout.md・coverage.md・freshness.md）は、ツリーの先頭に載せている。

## ディレクトリ構成

```text
skills/gcp-run/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
      README.md
      <group>/
        README.md
        <group>-<sub>.md          # GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）
                                  # 大きいものは <group>-<sub>-<N>.md に分割（例: tasks/tasks-queues-1.md・workstations/workstations-configs-1.md）
    iam/                          # 機械生成: IAM roles-permissions reference、取得日は各ページの Notes
      README.md
      <service>[-<N>].md          # 大きいサービスは分割（例: run-1.md・run-2.md）。サブディレクトリなし
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md
        <api>[-<N>].md            # 大きい API は分割（例: rest/run/run-1.md・run-2.md）
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md
        <api>[-<N>].md            # 大きい API は分割
    cloud-run-overview/           # 公式ガイド由来（手書き）: Cloud Run の概念・リソースモデル・container contract・同時実行・オートスケール・ロケーション・クォータ・課金設定
      README.md
      <page>.md                   # 例: what-is-cloud-run.md / resource-model.md / container-contract.md / billing-settings.md
    cloud-run-deploy/             # クイックスタート・コンテナーデプロイ・イメージのビルド
      README.md
      <page>.md                   # 例: deploy-container.md / deploying.md / containers.md
    cloud-run-services/           # ソースからのデプロイ・サービスとリビジョンの管理・ロールアウト / ロールバック / トラフィック分割
      README.md
      <page>.md                   # 例: deploying-source-code.md / managing-revisions.md / rollouts-rollbacks-traffic-migration.md
    cloud-run-configuration/      # コンテナー・CPU・メモリ・環境変数・実行環境
      README.md
      <page>.md                   # 例: containers.md / cpu.md / memory-limits.md / execution-environments.md
    cloud-run-scaling/            # 同時実行・最小 / 最大インスタンス・手動スケーリング・リクエストタイムアウト・GPU（fractional GPU は Preview）
      README.md
      <page>.md                   # 例: concurrency.md / min-instances.md / max-instances.md / gpu.md
    cloud-run-security/           # セキュリティ設計・Ingress・サービス ID・シークレット
      README.md
      <page>.md                   # 例: security.md / ingress.md / service-identity.md / secrets.md
    cloud-run-auth/               # 認証: 公開・サービス間・エンドユーザー・開発者・IAM アクセス管理
      README.md
      <page>.md                   # 例: public.md / service-to-service.md / managing-access.md
    cloud-run-networking/         # Direct VPC egress・Serverless VPC Access コネクタ・静的送信 IP・プライベートネットワーキング
      README.md
      <page>.md                   # 例: vpc-direct-vpc.md / vpc-connectors.md / static-outbound-ip.md / private-networking.md
    cloud-run-http-serving/       # HTTPS・gRPC・WebSockets・カスタムドメイン・ヘルスチェック
      README.md
      <page>.md                   # 例: https-request.md / grpc.md / mapping-custom-domains.md / healthchecks.md
    cloud-run-triggers/           # Pub/Sub・Eventarc・Cloud Storage・Cloud Scheduler・Cloud Tasks からの起動
      README.md
      <page>.md                   # 例: pubsub-triggers.md / trigger-with-events.md / using-scheduler.md / using-tasks.md
    cloud-run-jobs/               # ジョブの作成・実行・管理・並列度・リトライ・タスクタイムアウト
      README.md
      <page>.md                   # 例: create-jobs.md / execute-jobs.md / parallelism.md / max-retries.md
    cloud-run-worker-pools/       # Worker pools のデプロイ・管理・手動スケーリング・CPU autoscaling（Preview）
      README.md
      <page>.md                   # 例: deploy-worker-pools.md / managing-workerpools.md / manual-scaling.md / cpu-autoscaling.md
    cloud-run-functions/          # Cloud Run functions: 概要・1st gen との比較・関数の記述・デプロイ・トリガー
      README.md
      <page>.md                   # 例: functions-with-run.md / write-functions.md / deploy-functions.md / function-triggers.md
    cloud-run-functions-runtimes/ # ランタイム・サポートスケジュール・Node.js / Python・Static（Preview）・ローカル開発
      README.md
      <page>.md                   # 例: runtime-support.md / nodejs.md / python.md / static-runtime.md / local-dev-functions.md
    cloud-functions-1st-gen/      # Cloud Run functions (1st gen、旧 Cloud Functions 1st gen)・Cloud Functions v2 API 互換・アップグレード
      README.md
      <page>.md                   # 例: concepts-overview.md / deploy-1st-gen.md / upgrade-gen1-functions.md / quotas.md
    cloud-run-operations/         # ログ・モニタリング・ローカルテスト・トラブルシューティング
      README.md
      <page>.md                   # 例: logging.md / monitoring.md / testing-local.md / troubleshooting.md
    app-engine/                   # App Engine: 概要・環境比較・app.yaml・ランタイムライフサイクル・クォータ
      README.md
      <page>.md                   # 例: an-overview-of-app-engine.md / standard-app-yaml.md / flexible-app-yaml.md / standard-quotas.md
    app-engine-migration/         # App Engine から Cloud Run への移行（比較・standard・flexible）
      README.md
      <page>.md                   # 例: compare-gae-with-run.md / migrate-app-engine-standard-to-run.md
    scheduler/                    # Cloud Scheduler: ジョブ作成・cron 形式・リトライ・HTTP ターゲット認証・CMEK・クォータ
      README.md
      <page>.md                   # 例: creating.md / cron-job-schedules.md / http-target-auth.md / cmek.md / jobs-on-schedule.md
    tasks/                        # Cloud Tasks（Google Tasks API ではない）: キュー作成・設定・HTTP ターゲットタスク・クォータ
      README.md
      <page>.md                   # 例: dual-overview.md / creating-queues.md / creating-http-target-tasks.md / quotas.md
    workstations/                 # Cloud Workstations: クラスター・構成・boost・ベースイメージ・アクセス制御・クォータ
      README.md
      <page>.md                   # 例: overview.md / architecture.md / create-configuration.md / boost-workstation.md / customize-container-images.md
  samples/
    README.md
    deploy-service-from-source.md
    deploy-image-from-artifact-registry.md
    service-to-service-id-token.md
    scheduler-oidc-private-service.md
    tasks-http-target-oidc.md
    pubsub-push-and-eventarc-trigger.md
    job-overrides-and-retries.md
    secrets-env-and-volume.md
    gradual-rollout-with-tags.md
    direct-vpc-egress-and-connector.md
    gpu-service.md
    function-http-and-event.md
    upgrade-functions-gen1.md
    migrate-app-engine-standard.md
    worker-pool-deploy-and-scale.md
    workstations-cluster-config-start.md
  scripts/
    README.md
    services.md
    jobs.md
    worker-pools.md
    functions.md
    tasks.md
    scheduler.md
    app-engine.md
    workstations.md
```

`references/gcloud/` が担当する gcloud グループ（6）:

- `run`（compose / deploy / domain-mappings / instances（alpha / beta のみ）/ jobs / multi-region-services / regions / revisions / services / worker-pools）
- `functions`（`local` は alpha のみ）
- `app`（`gen-config` / `repair` / `migrate-config` は beta のみ、`migrate-to-run` は alpha / beta）
- `tasks`（`acknowledge` / `cancel-lease` / `create-pull-task` / `lease` / `renew-lease` は alpha のみ）
- `scheduler`
- `workstations`（`suspend` は alpha / beta のみ）

`references/iam/` のサービス（10 ファイル）: `run`（`run-1.md`・`run-2.md`）/ `cloudfunctions` / `appengine` / `appengineflex` / `cloudscheduler` / `cloudtasks` / `workstations` / `runapps`（Serverless Integrations）/ `appdevelopmentexperience`。

`references/rest/` `references/rest-schemas/` の API（6）: `run`（Cloud Run Admin API v1 / v2）/ `cloudfunctions` / `appengine` / `cloudscheduler` / `cloudtasks` / `workstations`。
