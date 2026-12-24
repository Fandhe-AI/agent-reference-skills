# gcp-observability: ディレクトリ構成

SKILL.md から分けた節。原文のまま置いている。同じ階層の補助ファイル（layout.md・coverage.md・freshness.md）は、ツリーの先頭に載せている。

## ディレクトリ構成

```text
skills/gcp-observability/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1、取得 2026-11-14 / 2026-12-01 / 2026-12-23
      README.md
      app-topology/               # domains・locations・resources-graph
        README.md
        app-topology-<group>.md
      error-reporting/            # beta のみ（gcloud beta error-reporting events）
        README.md
        error-reporting-events.md
      logging/                    # buckets・links・logs・metrics・sinks・views・scopes・saved-queries・read・write・tail 等
        README.md
        logging-<group>.md
      monitoring/                 # alerts・channels・dashboards・metrics-scopes・policies・snoozes・uptime 等
        README.md
        monitoring-<group>.md
      observability/              # buckets・scopes・settings・trace-scopes
        README.md
        observability-<group>.md
      service-health/             # events・impacts・organization-events・organization-impacts・artifacts
        README.md
        service-health-<group>.md
      trace/                      # alpha のみ（gcloud alpha trace sinks）
        README.md
        trace-sinks.md
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
      README.md
      <service>.md                # clouddebugger / cloudprofiler / cloudtrace / errorreporting / logging / monitoring-1 / monitoring-2 / observability / servicehealth / telemetry / apptopology / firebasetelemetry / firebasetelemetryadmin / telemetrymanagement
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # clouderrorreporting / cloudprofiler / cloudtrace / logging / monitoring / observability
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # rest/ と同じ 6 API
        <api>.md
    observability-overview/       # Google Cloud Observability の概要・集約（centralized observability）・scopes・非推奨一覧・Application Monitoring・App Topology
      README.md
      <page>.md                   # 例: deprecations.md
    logging-concepts/             # Cloud Logging の概要・LogEntry・構造化ログ・保存・リージョン・IAM・トレース相関
      README.md
      <page>.md
    logging-routing-sinks/        # Log Router・sink の作成と認可・aggregated sink・集中ログ保管
      README.md
      <page>.md
    logging-buckets-views/        # log bucket の作成・保持期間・削除と復元・Observability Analytics へのアップグレード・log view
      README.md
      <page>.md
    logging-query-explorer/       # Logging query language・関数・Logs Explorer・サンプルクエリ
      README.md
      <page>.md
    logging-metrics-alerts/       # log-based metrics・ラベル・bucket スコープ・log-based alerting policies
      README.md
      <page>.md
    audit-logs/                   # Cloud Audit Logs の概要・構造・Data Access の有効化・ベストプラクティス
      README.md
      <page>.md
    observability-storage-analytics/  # observability bucket・CMEK・Observability Analytics の SQL・analytics views
      README.md
      <page>.md
    monitoring-concepts-metrics/  # Cloud Monitoring の概要・metric model・kind と type・metrics scope（management project との自動同期は Preview）・IAM・user-defined metrics
      README.md
      <page>.md
    monitoring-alerting-policies/ # alerting policies の概念・Console / API での作成・ドキュメントと変数
      README.md
      <page>.md
    monitoring-notifications-incidents/  # notification channels・ペイロード・alerts の表示・調査・管理
      README.md
      <page>.md
    monitoring-dashboards-charts/ # ダッシュボード・Metrics Explorer・Dashboards API・レイアウトとウィジェット・変数
      README.md
      <page>.md
    monitoring-promql-mql/        # PromQL・PromQL アラート・Prometheus からの移行・Grafana・MQL（非推奨）
      README.md
      <page>.md
    monitoring-uptime-synthetic/  # uptime check・synthetic monitors
      README.md
      <page>.md
    monitoring-slo/               # SLI / SLO・エラーバジェット・burn rate アラート・SLO API
      README.md
      <page>.md
    managed-prometheus/           # Managed Service for Prometheus: managed collection・PodMonitoring・managed rules・Alertmanager
      README.md
      <page>.md
    ops-agent-install-configure/  # Ops Agent の概要・インストール・設定（receivers・processors）・レガシーエージェントのサポート終了
      README.md
      <page>.md
    ops-agent-policies-troubleshooting/  # agent policies・認可・トラブルシューティング・ログローテーション・サードパーティ連携
      README.md
      <page>.md
    opentelemetry-telemetry-api/  # 計装方式の選択・Google-Built OpenTelemetry Collector・Telemetry (OTLP) API・Node.js / Python / gRPC
      README.md
      <page>.md
    cloud-trace/                  # Cloud Trace: trace / span・コンテキスト伝搬・サンプリング・フィルタ・ログ連携・trace export の廃止
      README.md
      <page>.md
    profiler-error-reporting/     # Cloud Profiler（Go / Node.js / Python）と Error Reporting（グルーピング・収集・Node.js / Python）
      README.md
      <page>.md
    service-health/               # Personalized Service Health: イベント・影響・組織ビュー・アラート・ログ・インシデントレポート・agent skill と MCP server
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（7）: `app-topology` / `error-reporting` / `logging` / `monitoring` / `observability` / `service-health` / `trace`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。

- `trace` は gcloud 593.0.0 では alpha 専用（`gcloud alpha trace sinks` の 5 コマンド）。Trace の GA の gcloud コマンドは無い
- `error-reporting` は beta 専用（`gcloud beta error-reporting events` の `delete` / `report` の 2 コマンド）
- `service-health` は `events` / `organization-events` / `organization-impacts` に GA がある。`artifacts` / `impacts` は alpha / beta のみ
- `monitoring` の `channels` / `channel-descriptors` / `metrics-scopes` は alpha / beta のみ（GA なし）

`references/rest/` `references/rest-schemas/` の API（6）: `logging`（v2）/ `monitoring`（v3・v1）/ `cloudtrace`（v2・v1・v2beta1）/ `cloudprofiler`（v2）/ `clouderrorreporting`（v1beta1）/ `observability`（v1）。各 `<api>.md` 冒頭の Versions 行で版を確認する。

`references/iam/` のファイル（14）: `clouddebugger`（廃止済みの Cloud Debugger）/ `cloudprofiler` / `cloudtrace` / `errorreporting` / `logging` / `monitoring-1` / `monitoring-2`（`monitoring` を 2 分割）/ `observability` / `servicehealth`（Personalized Service Health）/ `telemetry`（Telemetry API）/ `apptopology` / `firebasetelemetry` / `firebasetelemetryadmin` / `telemetrymanagement`。
