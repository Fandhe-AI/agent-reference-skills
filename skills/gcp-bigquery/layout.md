# gcp-bigquery: ディレクトリ構成

SKILL.md から分けた節。内容は元のまま。相対リンクは SKILL.md と同じ階層を基準にしている。

## ディレクトリ構成

```text
skills/gcp-bigquery/
  SKILL.md
  task-map.md                     # タスク → カテゴリ マッピングの詳細表（SKILL.md から分離）
  layout.md                       # このディレクトリツリー（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1 の help（3 グループ）
      README.md
      biglake/                    # Lakehouse（旧 BigLake。グループ名は biglake のまま）
        README.md
        biglake-<sub>.md          # ファイル: data-product-sharing / delta-sharing / hive catalogs・databases・tables /
                                  # iceberg catalogs・namespaces・tables・views
      bq/                         # bq グループ（alpha 中心）
        README.md
        bq-<sub>.md               # 6 ファイル（datasets / jobs / migration / migration-workflows / query / tables）
      data-catalog/               # Data Catalog（Policy Tag Manager のため本スキル。`search`・`entries`・`entry-groups`・`tag-templates`・`tags` は gcloud 596.0.0 で削除され、移行先は `gcloud dataplex`（`tag-templates` は `aspect-types`。[release notes](https://docs.cloud.google.com/sdk/docs/release-notes)））
        README.md
        data-catalog-<sub>.md     # 11 ファイル（crawler-runs・crawlers・taxonomies）
    rest/                         # 機械生成: Discovery 由来のメソッド表（9 API）
      README.md
      <api>/
        README.md
        <api>.md                  # 例: rest/bigquery/bigquery.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ（rest/ と同じ 9 API）
      README.md
      <api>/
        README.md
        <api>[-<N>].md
    iam/                          # 機械生成: IAM roles-permissions reference（16 ファイル）
      README.md
      <service>[-<N>].md          # 例: bigquery-1.md・bigquery-2.md / analyticshub.md / dataform-1.md・dataform-2.md
    googlesql-syntax/             # 機械変換: GoogleSQL 構文・データ型・演算子・DDL / DML / DCL・手続き型言語・システム変数ほか
      README.md
      <page>[-<N>].md
    googlesql-functions/          # 機械変換: GoogleSQL 関数（集計・文字列・日付時刻・JSON・地理・ウィンドウ等）
      README.md                   # 関数名 → ページ#アンカー の索引表
      <page>[-<N>].md             # 例: string_functions-1.md・aggregate-dp-functions.md・window-function-calls.md
    bigqueryml-sql/               # 機械変換: BigQuery ML の SQL 構文（CREATE MODEL・ML.* / AI.* 関数）
      README.md
      <page>.md
    graph-gql/                    # 機械変換: GQL（BigQuery Graph）
      README.md
      <page>.md
    information-schema/           # 機械変換: INFORMATION_SCHEMA の各ビュー
      README.md
      <view>.md
    legacy-sql/                   # 機械変換: legacy SQL
      README.md
      legacy-sql-1.md             # legacy SQL リファレンス（2 分割の 1）
      legacy-sql-2.md             # legacy SQL リファレンス（2 分割の 2）
      migrating-from-legacy-sql.md  # GoogleSQL への移行
    bq-cli/                       # 機械変換: bq コマンドラインツールのリファレンス（3 分割）
      README.md
      bq-cli-reference-1.md ... bq-cli-reference-3.md
    dataform-cli/                 # 機械変換: Dataform CLI・Dataform core リファレンス
      README.md
      dataform-cli-reference.md
      dataform-core-reference.md
    overview-datasets/            # 概要・リソース階層・ストレージ・データセット・time travel・削除テーブルの復元・snapshot / clone・既定の構成・INFORMATION_SCHEMA 概要
      README.md
      <page>.md
    tables-schemas-views/         # テーブル・スキーマ・ネスト / 繰り返し・ビュー・マテリアライズドビュー
      README.md
      <page>.md
    partitioning-clustering/      # パーティション分割テーブル（作成・クエリ・管理）・クラスタ化テーブル
      README.md
      <page>.md
    queries-results/              # クエリの概要・実行・キャッシュ・パラメータ化クエリ
      README.md
      <page>.md
    scripting-sessions-transactions-routines/  # スクリプト・セッション・トランザクション・プロシージャ・UDF
      README.md
      <page>.md
    batch-loading/                # 読み込みの概要・バッチ読み込み・Parquet
      README.md
      <page>.md
    storage-write-read-api-cdc/   # Storage Write API（gRPC / REST）・CDC・Storage Read API
      README.md
      <page>.md
    data-transfer-scheduled-queries/  # Data Transfer Service・スケジュールされたクエリ
      README.md
      <page>.md
    export-continuous-queries/    # エクスポート・Pub/Sub へのエクスポート・continuous queries・stream-to-table join
      README.md
      <page>.md
    external-tables-federated-queries/  # 外部テーブル・連携クエリ・Connections API・cross-cloud connections
      README.md
      <page>.md
    lakehouse-iceberg-omni/       # Lakehouse（旧 BigLake）・Iceberg managed tables・カタログ・BigQuery Omni
      README.md
      <page>.md
    query-performance-search-indexes/  # クエリ性能・クエリプラン・BI Engine・検索インデックス
      README.md
      <page>.md
    sharing-analytics-hub/        # BigQuery sharing（旧 Analytics Hub）の exchange・listing・購読
      README.md
      <page>.md
    access-control-iam/           # IAM・データセットのアクセス制御・承認済みビュー / データセット・IAM Conditions
      README.md
      <page>.md
    row-column-security-masking/  # 行レベル・列レベルのセキュリティ・policy tag・データマスキング・FPE
      README.md
      <page>.md
    encryption-vpc-sc-audit-monitoring/  # 暗号化・CMEK・VPC Service Controls・監査ログ・モニタリング
      README.md
      <page>.md
    workload-cost-management/     # エディション・スロット・予約・条件付き割り当て・費用のベストプラクティス・カスタム quota
      README.md
      <page>.md
    migration-sql-translation/    # 移行の概要・SQL 変換（バッチ・インタラクティブ）
      README.md
      <page>.md
    bigquery-ml/                  # BigQuery ML の概要・CREATE MODEL・リモートモデル・推論・ハイパーパラメータ調整
      README.md
      <page>.md
    generative-ai-vector-search/  # 生成 AI・テキスト生成・ベクトル検索・ベクトルインデックス・AI index
      README.md
      <page>.md
    gemini-data-agents-notebooks/ # Gemini in BigQuery・data canvas・data agents・Conversational Analytics API・DataFrames
      README.md
      <page>.md
    dataform/                     # Dataform の概要・SQLX・テーブル作成・依存関係・パイプラインの property graph
      README.md
      <page>.md
```

`references/gcloud/` のグループ（3）: `biglake` / `bq` / `data-catalog`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。`bq` グループは `migration-workflows` を除いて alpha のみ、`data-catalog` の `crawlers` と `crawler-runs` は alpha のみ、`biglake` の `data-product-sharing` と `delta-sharing` は alpha と GA（beta なし）、`hive` と `iceberg` は alpha・beta・GA（ただし `iceberg views` は alpha・beta のみ）（gcloud 593.0.0 / 596.0.1 の生成ページで確認）。

`references/rest/` `references/rest-schemas/` の API（9）: `analyticshub` / `biglake` / `bigquery` / `bigqueryconnection` / `bigquerydatapolicy` / `bigquerydatatransfer` / `bigqueryreservation` / `datacatalog` / `dataform`。

`references/iam/` のファイル（16）: `analyticshub` / `biglake` / `bigquery-1` / `bigquery-2` / `bigqueryconnection` / `bigquerycontinuousquery` / `bigquerydatapolicy` / `bigquerydatatransfer` / `bigquerymigration` / `bigqueryomni` / `bigqueryspark` / `datacatalog` / `dataform-1` / `dataform-2` / `dataprep` / `geminidataanalytics`。

機械生成のみで、ガイドを持たないサービス（ページに書かれている範囲のみ）。

- IAM ページのみ: `bigquerycontinuousquery` / `bigqueryomni` / `bigqueryspark` / `geminidataanalytics` / `dataprep`
- `bigquerymigration`: IAM ページのほか、gcloud の `bq migration` / `bq migration-workflows`。REST ページは無い
- `dataprep`（Dataprep by Trifacta）: `iam/dataprep.md` のみでガイドは収録していない
