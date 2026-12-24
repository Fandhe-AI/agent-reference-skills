---
name: gcp-observability
description: >
  Google Cloud (GCP) の Cloud Logging・Cloud Monitoring・Cloud Trace・Cloud Profiler・Error Reporting・Ops Agent・Service Health・Audit Logs・SLO・uptime check・Managed Service for Prometheus・Observability Analytics。Google Cloud Observability (旧 Stackdriver)。Log Router・alerting policy・PromQL・OpenTelemetry・log-based metrics。Cloud Debugger 停止済み、MQL は非推奨、レガシーエージェントはサポート終了。pino・自前 Prometheus とは別。
user-invocable: false
---

# gcp-observability

Google Cloud (GCP) のオブザーバビリティ系スキル（Google Cloud Observability。旧 Stackdriver 系で、公式 URL の `stackdriver/docs/` パスと `roles/stackdriver.*` に名称が残る）。Cloud Logging（Log Router・sink・log bucket / log view・Logging query language・Logs Explorer・log-based metrics・log-based alerting policies）、Cloud Audit Logs（Admin Activity / Data Access / System Event / Policy Denied・`auditConfigs`）、Observability Analytics（SQL・linked dataset・observability bucket・observability scope）、Cloud Monitoring（metrics scope・metric model・alerting policies・notification channels・alerts・snoozes・dashboards・Metrics Explorer・uptime check・synthetic monitors・SLO）、PromQL（MQL は非推奨）、Google Cloud Managed Service for Prometheus（managed collection・PodMonitoring・managed rules・Alertmanager）、Ops Agent（インストール・設定・agent policies・トラブルシューティング）、OpenTelemetry（Google-Built OpenTelemetry Collector・Telemetry (OTLP) API・Node.js / Python の計装）、Cloud Trace・Cloud Profiler・Error Reporting、Personalized Service Health、Application Monitoring / App Topology を扱う。加えて gcloud 7 グループ・REST（Discovery）6 API・IAM 14 ファイルを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。Service Health の Discovery document は無いため REST ページは無い（`gcloud service-health` と IAM の機械生成ページ、およびガイドのみ）。

**Cloud Debugger は 2023-05-31 に停止済み**（`observability-overview/deprecations.md`。IAM の `clouddebugger` ロールは `references/iam/` に残る）。**MQL は 2024-10-22 から推奨されないクエリ言語**（停止ではなく既存の MQL のチャート・ダッシュボード・アラートは動作し、2025-07-22 から Console での新規作成は不可、Monitoring API では可。`monitoring-promql-mql/mql-end-of-support.md`）。**レガシー Monitoring / Logging エージェントは 2026-09-28 にサポート終了**（既存のインストールは停止せず動作し続けるが非推奨、2027-09-28 に Cloud Customer Care の移行支援が終了。`ops-agent-install-configure/legacy-agents.md`）。新規作業では PromQL と Ops Agent を使う。Trace の span を sink で export する機能は 2027-02-18 に停止予定（`cloud-trace/trace-export-overview.md`）。

## 補助ファイル（SKILL.md から分けた節）

次のファイルは SKILL.md から分けた節で、原文のまま置いている。読む条件に当てはまるときだけ開く。

| 読む条件 | ファイル |
| --- | --- |
| `references/` 配下の全カテゴリの配置、各カテゴリの担当範囲、gcloud グループ・REST API・IAM サービスの一覧を確認するとき | [layout.md](layout.md) |
| 「収録していない」と答える前に、対象外を確認するとき | [coverage.md](coverage.md) |
| 取得日・gcloud の版・ライセンス・非推奨 / サポート終了の日付・既知の制約を確認するとき | [freshness.md](freshness.md) |

## ディレクトリ構成

カテゴリ単位の短い一覧。各 `references/<カテゴリ>/README.md` が索引。下位ディレクトリ・ページ名・gcloud グループ・REST API・IAM サービスの全一覧は [layout.md](layout.md) を読む。

```text
skills/gcp-observability/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1、取得 2026-11-14 / 2026-12-01 / 2026-12-23
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
    observability-overview/
    logging-concepts/
    logging-routing-sinks/
    logging-buckets-views/
    logging-query-explorer/
    logging-metrics-alerts/
    audit-logs/
    observability-storage-analytics/
    monitoring-concepts-metrics/
    monitoring-alerting-policies/
    monitoring-notifications-incidents/
    monitoring-dashboards-charts/
    monitoring-promql-mql/
    monitoring-uptime-synthetic/
    monitoring-slo/
    managed-prometheus/
    ops-agent-install-configure/
    ops-agent-policies-troubleshooting/
    opentelemetry-telemetry-api/
    cloud-trace/
    profiler-error-reporting/
    service-health/
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/README.md` からグループの README（例: `references/gcloud/logging/README.md`）→ グループページ・コマンドページを引く。`trace`（alpha のみ）・`error-reporting`（beta のみ）は GA コマンドが無い。GKE の `--logging` / `--monitoring` は `gcp-gke`、`gcloud compute instances ops-agents policies` は `gcp-compute`
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は `layout.md` の 6 API。Service Health の REST ページは無い（Discovery document なし）。Pub/Sub・BigQuery の REST は本スキル外
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。ロール ID（例: `roles/logging.viewer`・`roles/monitoring.editor`・`roles/cloudtrace.agent`）で `references/iam/` 配下を grep して該当ファイルを特定する。Monitoring のロールは `monitoring-1.md` と `monitoring-2.md` に分かれる
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. Logging は 6 カテゴリ（`logging-concepts` / `logging-routing-sinks` / `logging-buckets-views` / `logging-query-explorer` / `logging-metrics-alerts` / `audit-logs`）、Monitoring は 7 カテゴリに分かれる。概念か操作か、保管か検索か通知かで選ぶ
6. 非推奨・サポート終了を確認するときは `observability-overview/deprecations.md`、`monitoring-promql-mql/mql-end-of-support.md`、`ops-agent-install-configure/legacy-agents.md`、`cloud-trace/trace-export-overview.md` を引く
7. Security Command Center・Access Transparency は `gcp-security-compliance`、IAM・Organization Policy は `gcp-foundation`

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` と各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（7 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud logging`（sinks・buckets・views・metrics・read・write・tail・links・scopes・saved-queries）のフラグを調べたい | gcloud/logging | [references/gcloud/logging/README.md](references/gcloud/logging/README.md) |
| `gcloud monitoring`（policies・dashboards・snoozes・uptime・channels・metrics-scopes・alerts）のフラグを調べたい | gcloud/monitoring | [references/gcloud/monitoring/README.md](references/gcloud/monitoring/README.md) |
| `gcloud observability`（buckets・scopes・settings・trace-scopes）のフラグを調べたい | gcloud/observability | [references/gcloud/observability/README.md](references/gcloud/observability/README.md) |
| `gcloud service-health`（events・impacts・organization-events・organization-impacts・artifacts）を調べたい | gcloud/service-health | [references/gcloud/service-health/README.md](references/gcloud/service-health/README.md) |
| `gcloud app-topology`（domains・locations・resources-graph）を調べたい | gcloud/app-topology | [references/gcloud/app-topology/README.md](references/gcloud/app-topology/README.md) |
| `gcloud alpha trace sinks`（alpha 専用）を調べたい | gcloud/trace | [references/gcloud/trace/README.md](references/gcloud/trace/README.md) |
| `gcloud beta error-reporting events`（beta 専用）を調べたい | gcloud/error-reporting | [references/gcloud/error-reporting/README.md](references/gcloud/error-reporting/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/logging.*` / `roles/monitoring.*` / `roles/cloudtrace.*` / `roles/errorreporting.*` / `roles/cloudprofiler.*` / `roles/observability.*` / `roles/servicehealth.*` / `roles/telemetry.*` / `roles/stackdriver.*` / `roles/clouddebugger.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/logging、rest/monitoring、rest/cloudtrace、rest/cloudprofiler、rest/clouderrorreporting、rest/observability | [references/rest/logging/README.md](references/rest/logging/README.md)、[references/rest/monitoring/README.md](references/rest/monitoring/README.md)、[references/rest/cloudtrace/README.md](references/rest/cloudtrace/README.md)、[references/rest/cloudprofiler/README.md](references/rest/cloudprofiler/README.md)、[references/rest/clouderrorreporting/README.md](references/rest/clouderrorreporting/README.md)、[references/rest/observability/README.md](references/rest/observability/README.md) |
| REST のリクエスト・レスポンスのメッセージ型（LogEntry・AlertPolicy・Dashboard・Span 等）を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/`<api>`（rest/ と同じ 6 API） | [references/rest-schemas/logging/README.md](references/rest-schemas/logging/README.md)、[references/rest-schemas/monitoring/README.md](references/rest-schemas/monitoring/README.md)、[references/rest-schemas/cloudtrace/README.md](references/rest-schemas/cloudtrace/README.md)、[references/rest-schemas/cloudprofiler/README.md](references/rest-schemas/cloudprofiler/README.md)、[references/rest-schemas/clouderrorreporting/README.md](references/rest-schemas/clouderrorreporting/README.md)、[references/rest-schemas/observability/README.md](references/rest-schemas/observability/README.md) |
| Google Cloud Observability の全体像・ログ / 指標 / トレースの集約（centralized observability）・observability scope / log scope / metrics scope / trace scope・非推奨と停止の一覧（MQL・レガシーエージェント・Cloud Debugger）・Application Monitoring・App Topology | observability-overview | [references/observability-overview/README.md](references/observability-overview/README.md) |
| Cloud Logging の概要・LogEntry のデータモデル・構造化ログ（`jsonPayload`・特殊フィールド）・エージェントかクライアントライブラリかの選択・リージョン・IAM・トレース相関 | logging-concepts | [references/logging-concepts/README.md](references/logging-concepts/README.md) |
| Log Router・sink の作成 / 認可 / 無効化・フィルタ（除外）・aggregated sink（intercepting / non-intercepting）・組織の集中ログ保管 | logging-routing-sinks | [references/logging-routing-sinks/README.md](references/logging-routing-sinks/README.md) |
| log bucket の作成・保持期間・ロック・削除（7 日の保留）と復元・Observability Analytics へのアップグレード・linked BigQuery dataset・log view とアクセス付与 | logging-buckets-views | [references/logging-buckets-views/README.md](references/logging-buckets-views/README.md) |
| Logging query language の構文・関数（`regexp_extract`・`SEARCH` 等）・Logs Explorer のクエリ作成・サンプルクエリ（Compute・Kubernetes・IAM / セキュリティ） | logging-query-explorer | [references/logging-query-explorer/README.md](references/logging-query-explorer/README.md) |
| log-based metrics（counter / distribution）・ラベルの抽出・bucket スコープ・log-based alerting policies（LogMatch）・トラブルシューティング | logging-metrics-alerts | [references/logging-metrics-alerts/README.md](references/logging-metrics-alerts/README.md) |
| Cloud Audit Logs の種類・ログ名・Data Access 監査ログの有効化（`auditConfigs`）・ベストプラクティス・監査ログの SQL 分析 | audit-logs | [references/audit-logs/README.md](references/audit-logs/README.md) |
| observability bucket（`_Trace`）の作成・observability bucket の CMEK・Observability Analytics の SQL クエリ・analytics views | observability-storage-analytics | [references/observability-storage-analytics/README.md](references/observability-storage-analytics/README.md) |
| Cloud Monitoring の概要・metric model（monitored resource・metric type・ラベル）・kind と value type・保持期間・命名規則・集計・metrics scope（management project との自動同期は Preview）・IAM・user-defined metrics | monitoring-concepts-metrics | [references/monitoring-concepts-metrics/README.md](references/monitoring-concepts-metrics/README.md) |
| alerting policy の概念・条件（metric-threshold / absence 等）・`AlertPolicy` の API・gcloud での作成・通知のドキュメントと変数 | monitoring-alerting-policies | [references/monitoring-alerting-policies/README.md](references/monitoring-alerting-policies/README.md) |
| notification channels（Email・SMS・Slack・PagerDuty・webhook・Pub/Sub）・通知ペイロードのスキーマ・alerts の表示 / 調査 / 確認応答 / snooze / クローズ | monitoring-notifications-incidents | [references/monitoring-notifications-incidents/README.md](references/monitoring-notifications-incidents/README.md) |
| カスタムダッシュボード・Metrics Explorer・Dashboards API（作成・更新・削除）・レイアウトとウィジェットの JSON・ダッシュボード変数 | monitoring-dashboards-charts | [references/monitoring-dashboards-charts/README.md](references/monitoring-dashboards-charts/README.md) |
| Cloud Monitoring の PromQL・PromQL アラート・Prometheus のアラートルール移行・Grafana ダッシュボードのインポート・MQL（非推奨）の扱い | monitoring-promql-mql | [references/monitoring-promql-mql/README.md](references/monitoring-promql-mql/README.md) |
| uptime check の作成・ICMP ping・失敗原因・synthetic monitor（Mocha / Puppeteer の Cloud Run functions）のデプロイとトラブルシューティング | monitoring-uptime-synthetic | [references/monitoring-uptime-synthetic/README.md](references/monitoring-uptime-synthetic/README.md) |
| SLI / SLO・エラーバジェット・service の定義・SLO の作成・burn rate アラート・SLO API の JSON・`select_slo_*` セレクタ | monitoring-slo | [references/monitoring-slo/README.md](references/monitoring-slo/README.md) |
| Managed Service for Prometheus の managed collection・PodMonitoring / ClusterPodMonitoring・OperatorConfig・managed rules・Alertmanager・rule-evaluator | managed-prometheus | [references/managed-prometheus/README.md](references/managed-prometheus/README.md) |
| Ops Agent の概要・インストール・アップグレード・設定（logging receivers / processors・metrics）・レガシーエージェントからの移行とサポート終了 | ops-agent-install-configure | [references/ops-agent-install-configure/README.md](references/ops-agent-install-configure/README.md) |
| Ops Agent の agent policies（Beta / GA）・認可（サービスアカウント）・インストール失敗のトラブルシューティング・ログローテーション・サードパーティ連携 | ops-agent-policies-troubleshooting | [references/ops-agent-policies-troubleshooting/README.md](references/ops-agent-policies-troubleshooting/README.md) |
| 計装方式の選択・Google-Built OpenTelemetry Collector・Telemetry (OTLP) API・OTLP exporter への移行・Node.js / Python の OpenTelemetry 計装・gRPC のオブザーバビリティ | opentelemetry-telemetry-api | [references/opentelemetry-telemetry-api/README.md](references/opentelemetry-telemetry-api/README.md) |
| Cloud Trace の trace / span・`traceparent` / `X-Cloud-Trace-Context`・サンプリング・Trace Explorer・フィルタ・ログとの連携・プロジェクト横断・trace sink の廃止と Observability Analytics への移行 | cloud-trace | [references/cloud-trace/README.md](references/cloud-trace/README.md) |
| Cloud Profiler（Go / Node.js / Python のプロファイリング）・Error Reporting（エラーのグルーピング・ログ形式・収集・Node.js / Python のセットアップ・管理） | profiler-error-reporting | [references/profiler-error-reporting/README.md](references/profiler-error-reporting/README.md) |
| Personalized Service Health のイベント・影響を受けるリソース・組織ビュー・Cloud Logging でのアラート・ログ・アクセス管理・インシデントレポート・agent skill と MCP server | service-health | [references/service-health/README.md](references/service-health/README.md) |

## 他スキルとの使い分け

- `gcp-foundation` — IAM・サービスアカウント・Organization Policy・Cloud Asset Inventory・リソース階層・認証（ADC）。本スキルは Logging / Monitoring / Trace 等のロールと権限の機械生成ページ
- `gcp-compute` — Compute Engine（Ops Agent を動かす VM）・`gcloud compute instances ...`・VM Manager（OS Config）と `ops-agents policies` コマンド。本スキルは Ops Agent の設定・agent policies のガイド
- `gcp-gke` — GKE の logging / monitoring 設定（`gcloud container clusters ... --logging / --monitoring`）・クラスター側の Managed Service for Prometheus の有効化。本スキルは Managed Service for Prometheus のリソース（PodMonitoring・managed rules 等）と PromQL
- `gcp-run` — Cloud Run / Cloud Run functions / App Engine 自体のログ・トレース設定。synthetic monitor のスクリプトは Cloud Run functions として動くが、関数のデプロイ手順は本スキルの `monitoring-uptime-synthetic`
- `gcp-networking` — VPC Flow Logs・ファイアウォールルールのログ・Cloud NAT のログの設定。本スキルは Cloud Logging 側の sink・クエリ・保管
- `gcp-load-balancing` — ロードバランサーのログ設定。本スキルは Cloud Logging 側の sink・クエリ・保管
- `gcp-security` — Cloud KMS（log bucket の CMEK 鍵）・VPC Service Controls。本スキルは log bucket / observability bucket の CMEK 設定のガイド
- `gcp-security-compliance` — Security Command Center・Access Transparency・Access Approval。本スキルは Cloud Audit Logs（管理アクティビティ・データアクセスの監査ログ）
- `gcp-storage` — sink の宛先となる Cloud Storage バケット。本スキルは sink の作成と書き込み ID の認可
- `gcp-databases-relational` / `gcp-databases-nosql` — 各データベースのプロダクト側の設定
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通パターン（認証・リトライ・ページネーション）。本スキルは Logging / Profiler / Error Reporting の個別ライブラリの使い方
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-bigquery` — sink の宛先と linked dataset の BigQuery
- `gcp-messaging-workflows`— sink / notification channel の宛先となる Pub/Sub
- `gcp-devops` — Cloud Build・Artifact Registry
- `gcp-iac` — Terraform
- `gcp-agent-platform` — Gemini Cloud Assist
- `pino` — pino ロガー本体。Cloud Logging は stdout の JSON を、特殊フィールド（`severity` 等）が合うときに構造化ログとして取り込む（`logging-concepts/structured-logging.md`、`opentelemetry-telemetry-api/instrument-nodejs.md`）
- 自前 Prometheus サーバー — Managed Service for Prometheus は Google Cloud のマネージドサービスで、PromQL の意味は上流 Prometheus に従う。自前サーバーの運用は対象外
- `openai-agents` / `vercel-ai-sdk` — それぞれ Agents SDK のトレースと AI SDK のテレメトリ。本スキルは Google Cloud の OpenTelemetry（Cloud Trace・Telemetry (OTLP) API）
- `playwright` — ブラウザ E2E テスト。本スキルの synthetic monitor は Mocha / Puppeteer のスクリプトを Cloud Run functions で実行する
- `docker` — コンテナランタイム自体。本スキルはコンテナのログの Cloud Logging への取り込み側
