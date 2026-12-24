# gcp-bigquery: タスク → カテゴリ マッピング

SKILL.md から分けた節。内容は元のまま。相対リンクは SKILL.md と同じ階層を基準にしている。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| BigQuery の概要・ストレージとコンピュートの分離・リソース階層・データセットの作成（ロケーション・有効期限・照合順序） | overview-datasets | [references/overview-datasets/README.md](references/overview-datasets/README.md) |
| time travel・過去時点のデータ参照（`FOR SYSTEM_TIME AS OF`）・削除したテーブルの復元・table snapshot・table clone・プロジェクト / 組織の既定の構成（`ALTER PROJECT` / `ALTER ORGANIZATION SET OPTIONS`）・INFORMATION_SCHEMA の概要 | overview-datasets | [references/overview-datasets/README.md](references/overview-datasets/README.md) |
| テーブルの種類・スキーマの指定（型・モード・既定値）・STRUCT / ARRAY（ネスト / 繰り返し）・論理ビュー・マテリアライズドビュー | tables-schemas-views | [references/tables-schemas-views/README.md](references/tables-schemas-views/README.md) |
| 時間単位列・取り込み時間・整数範囲のパーティション分割テーブルの作成・パーティションのプルーニングとクエリ・パーティションの有効期限・パーティションフィルタ必須・パーティションのコピーと削除 | partitioning-clustering | [references/partitioning-clustering/README.md](references/partitioning-clustering/README.md) |
| クラスタ化テーブル・自動再クラスタ化・クラスタ化テーブルへのクエリ | partitioning-clustering | [references/partitioning-clustering/README.md](references/partitioning-clustering/README.md) |
| インタラクティブ / バッチのクエリ・dry run・クエリの実行（コンソール / `bq` / API）・キャッシュ結果 | queries-results | [references/queries-results/README.md](references/queries-results/README.md) |
| パラメータ化クエリ（名前付き / 位置指定、配列・構造体・タイムスタンプ・範囲のパラメータ） | queries-results | [references/queries-results/README.md](references/queries-results/README.md) |
| 複数ステートメントのクエリ（スクリプト・変数・一時テーブル）・セッション・マルチステートメント トランザクション | scripting-sessions-transactions-routines | [references/scripting-sessions-transactions-routines/README.md](references/scripting-sessions-transactions-routines/README.md) |
| ストアド プロシージャ・SQL / JavaScript の UDF | scripting-sessions-transactions-routines | [references/scripting-sessions-transactions-routines/README.md](references/scripting-sessions-transactions-routines/README.md) |
| データ読み込み方法の選び方（バッチ・ストリーミング・Storage Write API・DTS）・`bq load` / `LOAD DATA`・Cloud Storage からの Parquet 読み込み | batch-loading | [references/batch-loading/README.md](references/batch-loading/README.md) |
| Storage Write API（gRPC）のストリーム・exactly-once・Storage Write API（REST、旧 `tabledata.insertAll`） | storage-write-read-api-cdc | [references/storage-write-read-api-cdc/README.md](references/storage-write-read-api-cdc/README.md) |
| CDC（`_CHANGE_TYPE`・`max_staleness`・主キー）・Storage Read API のセッション・ストリーム | storage-write-read-api-cdc | [references/storage-write-read-api-cdc/README.md](references/storage-write-read-api-cdc/README.md) |
| Data Transfer Service の概要・有効化と権限・Cloud Storage 転送 | data-transfer-scheduled-queries | [references/data-transfer-scheduled-queries/README.md](references/data-transfer-scheduled-queries/README.md) |
| スケジュールされたクエリの作成・更新・バックフィル・ランタイムパラメータ | data-transfer-scheduled-queries | [references/data-transfer-scheduled-queries/README.md](references/data-transfer-scheduled-queries/README.md) |
| テーブルデータのエクスポート（`EXPORT DATA`・`bq extract`・形式・圧縮）・Pub/Sub へのエクスポート | export-continuous-queries | [references/export-continuous-queries/README.md](references/export-continuous-queries/README.md) |
| continuous queries（対応ステートメント・予約・サービスアカウント・制限）・stream-to-table join（`SNAPSHOT`） | export-continuous-queries | [references/export-continuous-queries/README.md](references/export-continuous-queries/README.md) |
| 外部テーブル（Cloud Storage・Drive・Bigtable）・BigLake テーブル・オブジェクトテーブルとの違い | external-tables-federated-queries | [references/external-tables-federated-queries/README.md](references/external-tables-federated-queries/README.md) |
| 連携クエリ（`EXTERNAL_QUERY`）・Cloud SQL 連携・Connections API（接続の種類とサービスアカウント）・cross-cloud connections（AWS / Azure / Data 360） | external-tables-federated-queries | [references/external-tables-federated-queries/README.md](references/external-tables-federated-queries/README.md) |
| Google Cloud Lakehouse（旧 BigLake）の概要・主要概念・Lakehouse runtime catalog・Iceberg REST catalog | lakehouse-iceberg-omni | [references/lakehouse-iceberg-omni/README.md](references/lakehouse-iceberg-omni/README.md) |
| Iceberg managed tables・BigLake テーブル（アクセス委任・メタデータキャッシュ）・BigQuery Omni（AWS / Azure 上のクエリ） | lakehouse-iceberg-omni | [references/lakehouse-iceberg-omni/README.md](references/lakehouse-iceberg-omni/README.md) |
| クエリ性能のベストプラクティス・クエリプランとタイムライン・BI Engine | query-performance-search-indexes | [references/query-performance-search-indexes/README.md](references/query-performance-search-indexes/README.md) |
| 検索（`SEARCH` 関数）・検索インデックスの作成と管理 | query-performance-search-indexes | [references/query-performance-search-indexes/README.md](references/query-performance-search-indexes/README.md) |
| BigQuery sharing（旧 Analytics Hub）の概要・exchange・listing の管理・listing の購読 | sharing-analytics-hub | [references/sharing-analytics-hub/README.md](references/sharing-analytics-hub/README.md) |
| BigQuery の IAM ロールと権限・データセットのアクセス制御（`GRANT` / `REVOKE`）・IAM Conditions | access-control-iam | [references/access-control-iam/README.md](references/access-control-iam/README.md) |
| 承認済みビュー・承認済みデータセットでの共有 | access-control-iam | [references/access-control-iam/README.md](references/access-control-iam/README.md) |
| 行レベルセキュリティ（`CREATE ROW ACCESS POLICY`）・列レベルセキュリティ（policy tag・taxonomy）・データマスキング（data policy）・形式保持暗号化（FPE）の概念 | row-column-security-masking | [references/row-column-security-masking/README.md](references/row-column-security-masking/README.md) |
| 保存時の暗号化・CMEK（既定鍵・ローテーション・Autokey）・VPC Service Controls と BigQuery | encryption-vpc-sc-audit-monitoring | [references/encryption-vpc-sc-audit-monitoring/README.md](references/encryption-vpc-sc-audit-monitoring/README.md) |
| BigQuery の監査ログ・Cloud Monitoring の指標とダッシュボード | encryption-vpc-sc-audit-monitoring | [references/encryption-vpc-sc-audit-monitoring/README.md](references/encryption-vpc-sc-audit-monitoring/README.md) |
| エディション（Standard / Enterprise / Enterprise Plus）・スロット・予約（commitment・reservation・assignment・autoscaling）・条件付き割り当てと優先度（`condition` / `precedence`）・edition のアップグレード | workload-cost-management | [references/workload-cost-management/README.md](references/workload-cost-management/README.md) |
| 費用のベストプラクティス（dry run・`maximum_bytes_billed`・ストレージ費用）・カスタム quota | workload-cost-management | [references/workload-cost-management/README.md](references/workload-cost-management/README.md) |
| 他のデータウェアハウスからの移行の概要・SQL 変換（バッチ・インタラクティブ） | migration-sql-translation | [references/migration-sql-translation/README.md](references/migration-sql-translation/README.md) |
| BigQuery ML の概要・`CREATE MODEL`・評価・予測・ハイパーパラメータ調整・Vertex AI のモデルとの連携 | bigquery-ml | [references/bigquery-ml/README.md](references/bigquery-ml/README.md) |
| 生成 AI 関数・リモートモデルでのテキスト生成（`AI.GENERATE_TEXT` / `ML.GENERATE_TEXT`）・ベクトル検索（`VECTOR_SEARCH`）・ベクトルインデックス・AI index（`AI.SEARCH`） | generative-ai-vector-search | [references/generative-ai-vector-search/README.md](references/generative-ai-vector-search/README.md) |
| Gemini in BigQuery の設定・data canvas・data agents・Conversational Analytics API・notebooks・BigQuery DataFrames | gemini-data-agents-notebooks | [references/gemini-data-agents-notebooks/README.md](references/gemini-data-agents-notebooks/README.md) |
| Dataform のリポジトリ・ワークスペース・SQLX・テーブル作成（table / view / incremental）・`ref()` による依存関係・BigQuery pipelines の property graph（`graph.yaml`） | dataform | [references/dataform/README.md](references/dataform/README.md) |
| SQL 構文（クエリ文・サブクエリ・演算子・データ型・字句構造）・DDL / DML / DCL・手続き型言語・EXPORT / LOAD 文 | googlesql-syntax | [references/googlesql-syntax/README.md](references/googlesql-syntax/README.md) |
| SQL 関数（集計・ウィンドウ・文字列・日付時刻・JSON・配列・地理・ハッシュ・AEAD 暗号・FPE・時系列等）を名前から引きたい | googlesql-functions | [references/googlesql-functions/README.md](references/googlesql-functions/README.md) |
| BigQuery ML の SQL 構文（`ML.*` / `AI.*` 関数） | bigqueryml-sql | [references/bigqueryml-sql/README.md](references/bigqueryml-sql/README.md) |
| GQL（BigQuery Graph）のクエリ・パターン・グラフスキーマ文 | graph-gql | [references/graph-gql/README.md](references/graph-gql/README.md) |
| INFORMATION_SCHEMA のビュー（JOBS・TABLES・COLUMNS・SEARCH_INDEXES・VECTOR_INDEXES・ASSIGNMENTS 等）の列を調べたい | information-schema | [references/information-schema/README.md](references/information-schema/README.md) |
| legacy SQL の構文・関数・標準 SQL への移行 | legacy-sql | [references/legacy-sql/README.md](references/legacy-sql/README.md) |
| `bq` コマンド（`bq query` / `bq load` / `bq extract` / `bq mk` 等）とグローバルフラグ | bq-cli | [references/bq-cli/README.md](references/bq-cli/README.md) |
| Dataform CLI のコマンドとオプション | dataform-cli | [references/dataform-cli/README.md](references/dataform-cli/README.md) |
| gcloud コマンド（`biglake` / `bq` / `data-catalog`）を調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Lakehouse（BigLake）のコマンド（`biglake iceberg` / `hive` / `delta-sharing` / `data-product-sharing`） | gcloud/biglake | [references/gcloud/biglake/README.md](references/gcloud/biglake/README.md) |
| gcloud `bq` グループ（datasets・jobs・migration・migration-workflows・query・tables） | gcloud/bq | [references/gcloud/bq/README.md](references/gcloud/bq/README.md) |
| Policy Tag Manager（taxonomies・policy tags）のコマンド | gcloud/data-catalog | [references/gcloud/data-catalog/README.md](references/gcloud/data-catalog/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/`<api>`（`analyticshub` / `biglake` / `bigquery` / `bigqueryconnection` / `bigquerydatapolicy` / `bigquerydatatransfer` / `bigqueryreservation` / `datacatalog` / `dataform`） | [references/rest/bigquery/README.md](references/rest/bigquery/README.md)、[references/rest/bigqueryreservation/README.md](references/rest/bigqueryreservation/README.md)、[references/rest/analyticshub/README.md](references/rest/analyticshub/README.md)、[references/rest/biglake/README.md](references/rest/biglake/README.md)、[references/rest/bigquerydatatransfer/README.md](references/rest/bigquerydatatransfer/README.md)、[references/rest/bigqueryconnection/README.md](references/rest/bigqueryconnection/README.md)、[references/rest/bigquerydatapolicy/README.md](references/rest/bigquerydatapolicy/README.md)、[references/rest/datacatalog/README.md](references/rest/datacatalog/README.md)、[references/rest/dataform/README.md](references/rest/dataform/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/`<api>`（rest/ と同じ 9 API） | [references/rest-schemas/bigquery/README.md](references/rest-schemas/bigquery/README.md)、[references/rest-schemas/dataform/README.md](references/rest-schemas/dataform/README.md)、[references/rest-schemas/analyticshub/README.md](references/rest-schemas/analyticshub/README.md) ほか（`<api>` 名は `references/rest-schemas/README.md` の索引） |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/bigquery.*` / `roles/analyticshub.*` / `roles/biglake.*` / `roles/dataform.*` / `roles/datacatalog.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
