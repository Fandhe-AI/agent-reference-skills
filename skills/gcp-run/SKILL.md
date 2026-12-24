---
name: gcp-run
description: >
  Google Cloud (GCP) の Cloud Run (services・jobs・worker pools)・Cloud Run functions (旧 Cloud Functions)・App Engine・Cloud Tasks・Cloud Scheduler・Cloud Workstations の gcloud・REST・IAM。
  container contract・revisions・traffic・IAM invoker・Eventarc trigger・Direct VPC egress・GPU・secrets、gcloud run・functions・app・tasks・scheduler。
  Cloudflare Workers・Vercel Functions とは別、gcloud 全般は gcp-cli、IAM 基盤は gcp-foundation。
user-invocable: false
---

# gcp-run

Google Cloud (GCP) のサーバーレス実行基盤・ジョブ基盤・開発環境スキル。Cloud Run（services / jobs / worker pools）、Cloud Run functions（旧 Cloud Functions。1st gen を含む）、App Engine（standard / flexible と Cloud Run への移行）、Cloud Tasks、Cloud Scheduler、Cloud Workstations を扱う。コンテナーのランタイム契約・リビジョンとトラフィック分割・スケーリング・GPU・シークレット・Ingress・認証（IAM invoker / ID トークン）・Direct VPC egress・Eventarc / Pub/Sub トリガー・ログとモニタリング・トラブルシューティングに加え、gcloud 6 グループ・IAM ロール・REST（Discovery）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 補助ファイル（SKILL.md から分けた節）

次のファイルは SKILL.md から分けた節で、原文のまま置いている。読む条件に当てはまるときだけ開く。

| 読む条件 | ファイル |
| --- | --- |
| `references/` 配下の全カテゴリの配置、各カテゴリの担当範囲、gcloud グループ・REST API・IAM サービスの一覧を確認するとき | [layout.md](layout.md) |
| 「収録していない」と答える前に、収録しなかった主なガイド群を確認するとき | [coverage.md](coverage.md) |
| 取得日・gcloud の版・ライセンス・非推奨 / サポート終了の日付・既知の制約を確認するとき | [freshness.md](freshness.md) |

## ディレクトリ構成

カテゴリ単位の短い一覧。各 `references/<カテゴリ>/README.md` が索引。下位ディレクトリ・ページ名・gcloud グループ・REST API・IAM サービスの全一覧は [layout.md](layout.md) を読む。

```text
skills/gcp-run/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
    iam/                          # 機械生成: IAM roles-permissions reference、取得日は各ページの Notes
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
    cloud-run-overview/
    cloud-run-deploy/
    cloud-run-services/
    cloud-run-configuration/
    cloud-run-scaling/
    cloud-run-security/
    cloud-run-auth/
    cloud-run-networking/
    cloud-run-http-serving/
    cloud-run-triggers/
    cloud-run-jobs/
    cloud-run-worker-pools/
    cloud-run-functions/
    cloud-run-functions-runtimes/
    cloud-functions-1st-gen/
    cloud-run-operations/
    app-engine/
    app-engine-migration/
    scheduler/
    tasks/
    workstations/
  samples/                        # 典型タスクのサンプル（README + 16 ページ）
  scripts/                        # サービス別のコマンド集（README + 8 ページ）
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/<group>/README.md` からページ（GA は全文）を引く。GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。Cloud Tasks は `cloudtasks`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く（Cloud Run は `run-1.md`・`run-2.md` に分割。ロール ID・権限名のサービス接頭辞で引く。例: `roles/run.invoker` → `run-1.md`）
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. 作業例 → `samples/README.md`、コマンド集 → `scripts/README.md`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（run / functions / app / tasks / scheduler / workstations の 6 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud run`（deploy / services / jobs / worker-pools / revisions / domain-mappings / multi-region-services）のフラグを調べたい | gcloud/run | [references/gcloud/run/README.md](references/gcloud/run/README.md) |
| `gcloud functions`（deploy / call / logs / runtimes / event-types / upgrade / invoker policy）のフラグを調べたい | gcloud/functions | [references/gcloud/functions/README.md](references/gcloud/functions/README.md) |
| `gcloud app`（deploy / versions / services / instances / firewall-rules / domain-mappings / migrate-to-run）のフラグを調べたい | gcloud/app | [references/gcloud/app/README.md](references/gcloud/app/README.md) |
| `gcloud tasks`（queues / create-http-task / create-app-engine-task / run / buffer / cmek-config）のフラグを調べたい | gcloud/tasks | [references/gcloud/tasks/README.md](references/gcloud/tasks/README.md) |
| `gcloud scheduler`（jobs create / update / run / pause / resume / locations / cmek-config / operations）のフラグを調べたい | gcloud/scheduler | [references/gcloud/scheduler/README.md](references/gcloud/scheduler/README.md) |
| `gcloud workstations`（clusters / configs / create / start / stop / ssh / start-tcp-tunnel / suspend）のフラグを調べたい | gcloud/workstations | [references/gcloud/workstations/README.md](references/gcloud/workstations/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/run.invoker` / `roles/run.admin` / `cloudfunctions.*` / `cloudtasks.*` / `cloudscheduler.*` / `workstations.*` / `appengine.*` / `runapps.*`） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい（Cloud Run Admin API v1 / v2・Cloud Functions API・App Engine Admin API・Cloud Scheduler API・Cloud Tasks API・Cloud Workstations API） | rest | [references/rest/README.md](references/rest/README.md) |
| Cloud Run Admin API のメソッド（services / jobs / workerPools / executions / revisions） | rest/run | [references/rest/run/README.md](references/rest/run/README.md) |
| Cloud Functions API・Cloud Tasks API・Cloud Scheduler API・Cloud Workstations API・App Engine Admin API のメソッド | rest/cloudfunctions、rest/cloudtasks、rest/cloudscheduler、rest/workstations、rest/appengine | [references/rest/cloudfunctions/README.md](references/rest/cloudfunctions/README.md)、[references/rest/cloudtasks/README.md](references/rest/cloudtasks/README.md)、[references/rest/cloudscheduler/README.md](references/rest/cloudscheduler/README.md)、[references/rest/workstations/README.md](references/rest/workstations/README.md)、[references/rest/appengine/README.md](references/rest/appengine/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| Cloud Run Admin API のメッセージ型（v1 の Service / Job、v2 の GoogleCloudRunV2WorkerPool / GoogleCloudRunV2RevisionTemplate / GoogleCloudRunV2Container ほか） | rest-schemas/run | [references/rest-schemas/run/README.md](references/rest-schemas/run/README.md) |
| 他 API のメッセージ型（Cloud Functions / Cloud Tasks / Cloud Scheduler / Cloud Workstations / App Engine） | rest-schemas/cloudfunctions、rest-schemas/cloudtasks、rest-schemas/cloudscheduler、rest-schemas/workstations、rest-schemas/appengine | [references/rest-schemas/cloudfunctions/README.md](references/rest-schemas/cloudfunctions/README.md)、[references/rest-schemas/cloudtasks/README.md](references/rest-schemas/cloudtasks/README.md)、[references/rest-schemas/cloudscheduler/README.md](references/rest-schemas/cloudscheduler/README.md)、[references/rest-schemas/workstations/README.md](references/rest-schemas/workstations/README.md)、[references/rest-schemas/appengine/README.md](references/rest-schemas/appengine/README.md) |
| Cloud Run の概念（services / jobs / worker pools / instances）・リソースモデル・向き不向きを知りたい | cloud-run-overview | [references/cloud-run-overview/README.md](references/cloud-run-overview/README.md) |
| container contract（ポート・環境変数・ライフサイクル・シグナル）・ロケーション・クォータ・課金設定（リクエストベース / インスタンスベース） | cloud-run-overview | [references/cloud-run-overview/README.md](references/cloud-run-overview/README.md) |
| コンテナーイメージをデプロイしたい・クイックスタート・イメージのビルド（Cloud Build / buildpacks / Artifact Registry） | cloud-run-deploy | [references/cloud-run-deploy/README.md](references/cloud-run-deploy/README.md) |
| ソースコードからデプロイしたい（`--source`）・サービスとリビジョンを管理したい | cloud-run-services | [references/cloud-run-services/README.md](references/cloud-run-services/README.md) |
| ロールアウト・ロールバック・トラフィック分割・リビジョンタグ | cloud-run-services | [references/cloud-run-services/README.md](references/cloud-run-services/README.md) |
| CPU・メモリ・環境変数・コンテナー（サイドカー）・実行環境（第 1 世代 / 第 2 世代）を設定したい | cloud-run-configuration | [references/cloud-run-configuration/README.md](references/cloud-run-configuration/README.md) |
| 同時実行・最小 / 最大インスタンス・手動スケーリング・リクエストタイムアウトを調整したい | cloud-run-scaling | [references/cloud-run-scaling/README.md](references/cloud-run-scaling/README.md) |
| GPU（NVIDIA L4 / RTX PRO 6000、fractional GPU（Preview））を使いたい | cloud-run-scaling | [references/cloud-run-scaling/README.md](references/cloud-run-scaling/README.md) |
| セキュリティ設計・Ingress 設定・サービス ID（サービスアカウント）・Secret Manager のシークレット | cloud-run-security | [references/cloud-run-security/README.md](references/cloud-run-security/README.md) |
| 公開アクセス・サービス間認証（ID トークン）・エンドユーザー認証・開発者のテスト呼び出し・IAM invoker | cloud-run-auth | [references/cloud-run-auth/README.md](references/cloud-run-auth/README.md) |
| Direct VPC egress・Serverless VPC Access コネクタ・静的送信 IP（Cloud NAT）・Shared VPC・プライベートネットワーキング | cloud-run-networking | [references/cloud-run-networking/README.md](references/cloud-run-networking/README.md) |
| HTTPS・gRPC・WebSockets・カスタムドメイン・ヘルスチェック（startup / liveness / readiness） | cloud-run-http-serving | [references/cloud-run-http-serving/README.md](references/cloud-run-http-serving/README.md) |
| Pub/Sub・Eventarc・Cloud Storage イベント・Cloud Scheduler・Cloud Tasks から Cloud Run を起動したい | cloud-run-triggers | [references/cloud-run-triggers/README.md](references/cloud-run-triggers/README.md) |
| Cloud Run jobs の作成・実行（オーバーライド・キャンセル）・並列度・リトライ・タスクタイムアウト | cloud-run-jobs | [references/cloud-run-jobs/README.md](references/cloud-run-jobs/README.md) |
| Worker pools（HTTP エンドポイントを持たない常駐処理）のデプロイ・管理・手動スケーリング・CPU autoscaling（Preview） | cloud-run-worker-pools | [references/cloud-run-worker-pools/README.md](references/cloud-run-worker-pools/README.md) |
| Cloud Run functions の概念・改称（旧 Cloud Functions）・関数の記述（Functions Framework）・デプロイ・トリガー | cloud-run-functions | [references/cloud-run-functions/README.md](references/cloud-run-functions/README.md) |
| 関数のランタイム・サポートスケジュール・Node.js / Python ランタイム・Static ランタイム（Preview、静的サイト）・ローカル実行 | cloud-run-functions-runtimes | [references/cloud-run-functions-runtimes/README.md](references/cloud-run-functions-runtimes/README.md) |
| Cloud Functions 1st gen の扱い・`--no-gen2` デプロイ・`gcloud functions upgrade`・1st gen のクォータ | cloud-functions-1st-gen | [references/cloud-functions-1st-gen/README.md](references/cloud-functions-1st-gen/README.md) |
| Cloud Run のログ・モニタリング・ローカルテスト・デプロイ / 実行時エラーのトラブルシューティング | cloud-run-operations | [references/cloud-run-operations/README.md](references/cloud-run-operations/README.md) |
| App Engine の概要・standard / flexible の違い・`app.yaml`・ランタイムのサポート状況・クォータ | app-engine | [references/app-engine/README.md](references/app-engine/README.md) |
| App Engine から Cloud Run へ移行したい（比較表・`gcloud beta app migrate-to-run`） | app-engine-migration | [references/app-engine-migration/README.md](references/app-engine-migration/README.md) |
| Cloud Scheduler のジョブ作成・cron 形式とタイムゾーン・リトライ・HTTP ターゲット認証（OIDC / OAuth）・CMEK・トラブルシューティング | scheduler | [references/scheduler/README.md](references/scheduler/README.md) |
| Cloud Run jobs を Cloud Scheduler で定期実行したい | scheduler | [references/scheduler/README.md](references/scheduler/README.md) |
| Cloud Tasks のキュー作成・レート / リトライ設定・HTTP ターゲットタスク（OIDC トークン）・クォータ | tasks | [references/tasks/README.md](references/tasks/README.md) |
| Cloud Workstations のクラスター・構成・ベースイメージ・カスタムコンテナーイメージ・boost と自動フェイルオーバー・アクセス制御・クォータ | workstations | [references/workstations/README.md](references/workstations/README.md) |
| 典型的な使い方を知りたい（Cloud Run のデプロイ・認証・トリガー・ジョブ・GPU・VPC、functions、移行、worker pools、Workstations の 16 件） | samples | [samples/README.md](samples/README.md) |
| コマンドをコピペしたい（services / jobs / worker-pools / functions / tasks / scheduler / app-engine / workstations） | scripts | [scripts/README.md](scripts/README.md) |

## 他スキルとの使い分け

- `gcp-cli` — gcloud 全般のインストール・設定・出力フォーマット・Cloud Shell。`gcloud run` / `functions` / `app` / `tasks` / `scheduler` / `workstations` のコマンドは本スキル
- `gcp-foundation` — IAM の基盤（allow / deny policy・サービスアカウント・Workload Identity Federation）・ADC・Service Usage・クォータ・課金。本スキルは各プロダクトの IAM ロール（`roles/run.invoker` など）と invoker 設計のみ
- `gcp-storage` — Cloud Storage 本体・Cloud Storage FUSE ボリュームマウント・NFS ボリューム。本スキルはイベントトリガー（Eventarc 経由）の起動側のみ
- `gcp-client-libraries` — 言語別クライアントライブラリのコード（Node.js / Python / Rust）。本スキルは Functions Framework と gcloud / REST の手順のみ
- `gcp-networking` / `gcp-load-balancing` — VPC・Serverless VPC Access の本体、Load Balancing（serverless NEG を含む）の本体
- `gcp-messaging-workflows` / `gcp-security` / `gcp-observability` / `gcp-devops` — Pub/Sub・Eventarc・Workflows、Secret Manager・IAP・Binary Authorization、Logging・Monitoring、Cloud Build・Artifact Registry の本体。本スキルは Cloud Run 側の接続・設定ページのみ
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `docker` — Dockerfile・Docker Engine 一般。本スキルは Cloud Run 向けのコンテナー契約とビルド手順のみ
- `cloudflare-workers` — Cloudflare Workers（V8 isolate）。Cloud Run / Cloud Run functions とは別基盤
- `vercel` — Vercel のデプロイ基盤と Vercel Functions。Cloud Run functions とは別
- `hono` / `fastify` — Cloud Run 上で動かす Web フレームワークの API は各スキル。本スキルはデプロイ・実行基盤のみ
- Firebase（Cloud Functions for Firebase・Firebase Hosting を含む）は別計画（`firebase-*`）。本スキルでは扱わない
- `references/tasks/` は Cloud Tasks（`cloudtasks.googleapis.com`）。Google Workspace の Google Tasks API（To-Do リスト）は対象外
