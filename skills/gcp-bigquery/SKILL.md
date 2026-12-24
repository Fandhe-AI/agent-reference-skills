---
name: gcp-bigquery
description: >
  Google Cloud (GCP) の BigQuery (dataset・table・partitioning・clustering・view)・GoogleSQL (構文・関数・DDL)・bq CLI・load / Storage Write・Read API / export・BigQuery ML。INFORMATION_SCHEMA・search index / vector search・continuous queries・Lakehouse (BigLake)・Analytics Hub・Data Transfer Service・row・column-level security・data masking・Dataform・Gemini in BigQuery・GQL。Dataplex は gcp-knowledge-catalog。
user-invocable: false
---

# gcp-bigquery

Google Cloud (GCP) のデータウェアハウス BigQuery のスキル。データセット・テーブル・スキーマ・ビュー・マテリアライズドビュー、パーティション分割とクラスタリング、クエリの実行・キャッシュ・パラメータ化クエリ、スクリプト・セッション・トランザクション・ルーティン（UDF / ストアドプロシージャ）、バッチ読み込み、Storage Write API / Storage Read API / CDC、Data Transfer Service とスケジュールされたクエリ、エクスポートと continuous queries、外部テーブルと連携クエリ、Google Cloud Lakehouse（旧 BigLake）・Iceberg・BigQuery Omni、クエリ性能と検索インデックス、BigQuery sharing（旧 Analytics Hub）、IAM・行 / 列レベルのセキュリティ・データマスキング、CMEK・VPC Service Controls・監査ログ・モニタリング、エディション・スロット・予約、移行と SQL 変換、BigQuery ML、生成 AI とベクトル検索、Gemini in BigQuery・data agents・notebooks、Dataform を扱う。

参照本文は英語（公式ドキュメントの原語）。構成は 3 種類。

- 手書きの公式ガイド 22 カテゴリ（概念・手順）
- 公式の Markdown twin を機械的に変換した SQL・CLI リファレンス 8 グループ（GoogleSQL 構文・関数・BigQuery ML 構文・GQL・INFORMATION_SCHEMA・legacy SQL・`bq`・Dataform CLI）
- gcloud・REST・IAM の機械生成ページ

メインの BigQuery CLI は `bq`（`references/bq-cli/`）で、gcloud の `bq` グループ（`references/gcloud/bq/`）は別物。gcloud の `bq` グループは小さく、`bq datasets` / `bq jobs` / `bq migration` / `bq query` / `bq tables` は alpha のみ、GA を持つのは `bq migration-workflows`（alpha・beta・GA）だけ。

名称変更の注意（references で確認したもの）。

- BigLake は Google Cloud Lakehouse に改称。`lakehouse-iceberg-omni/biglake-intro.md` は「BigLake is now called Lakehouse; the API, gcloud group and IAM names stay `biglake`」と記す。API・gcloud グループ・IAM の名前は `biglake` のまま。`about-lakehouse-catalogs.md` によれば BigLake metastore（classic）は legacy で、Lakehouse runtime catalog が推奨
- Storage Write API の名称: 従来の `tabledata.insertAll` は「Storage Write API (REST)」、従来の Storage Write API は「Storage Write API (gRPC)」（`storage-write-read-api-cdc/README.md`・`write-api-intro.md`。書き込み経路の選択は `write-api-intro.md` の比較表）
- Analytics Hub は BigQuery sharing（旧 Analytics Hub）。`sharing-analytics-hub/` のページ名には `analytics-hub-*` が残る
- Conversational Analytics API の前身 Data QnA API は非推奨（"The Data QnA API is deprecated"、日付の記載なし。`gemini-data-agents-notebooks/conversational-analytics-api-overview.md`）
- Data Catalog は deprecated date "February 3, 2025"・shutdown date "June 1, 2026"。ただし Policy Tag Manager（taxonomies / policy tags。列レベルのアクセス制御と動的データマスキングに使う）は非推奨ではなく、`datacatalog.googleapis.com` で引き続き提供される（`iam/datacatalog.md`・`rest/datacatalog/datacatalog.md` の Notes に出典の文言あり）。このため機械生成の `gcloud data-catalog`・`rest/datacatalog`・`iam/datacatalog.md` は本スキルに置く。`gcloud data-catalog` に残るのは `taxonomies` と `crawlers`（`crawler-runs` を含む）で、`entries`・`entry-groups`・`tag-templates`・`tags`・`search` は gcloud 596.0.0 で削除され、移行先は `gcloud dataplex`。Data Catalog / Knowledge Catalog のガイドは `gcp-knowledge-catalog`

## ディレクトリ構成

各ディレクトリの内容・機械生成ページのファイル名の規則・収録範囲を調べるときは [layout.md](layout.md)（ツリー全体）を読む。カテゴリ単位の短いツリー（各 `references/<カテゴリ>/README.md` が索引）を次に示す。

```text
skills/gcp-bigquery/
  SKILL.md
  task-map.md                     # タスク → カテゴリ マッピングの詳細表（SKILL.md から分離）
  layout.md                       # このディレクトリツリー（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1 の help（3 グループ）
    rest/                         # 機械生成: Discovery 由来のメソッド表（9 API）
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ（rest/ と同じ 9 API）
    iam/                          # 機械生成: IAM roles-permissions reference（16 ファイル）
    googlesql-syntax/             # 機械変換: GoogleSQL 構文・データ型・演算子・DDL / DML / DCL・手続き型言語・システム変数ほか
    googlesql-functions/          # 機械変換: GoogleSQL 関数（集計・文字列・日付時刻・JSON・地理・ウィンドウ等）
    bigqueryml-sql/               # 機械変換: BigQuery ML の SQL 構文（CREATE MODEL・ML.* / AI.* 関数）
    graph-gql/                    # 機械変換: GQL（BigQuery Graph）
    information-schema/           # 機械変換: INFORMATION_SCHEMA の各ビュー
    legacy-sql/                   # 機械変換: legacy SQL
    bq-cli/                       # 機械変換: bq コマンドラインツールのリファレンス（3 分割）
    dataform-cli/                 # 機械変換: Dataform CLI・Dataform core リファレンス
    overview-datasets/
    tables-schemas-views/
    partitioning-clustering/
    queries-results/
    scripting-sessions-transactions-routines/
    batch-loading/
    storage-write-read-api-cdc/
    data-transfer-scheduled-queries/
    export-continuous-queries/
    external-tables-federated-queries/
    lakehouse-iceberg-omni/
    query-performance-search-indexes/
    sharing-analytics-hub/
    access-control-iam/
    row-column-security-masking/
    encryption-vpc-sc-audit-monitoring/
    workload-cost-management/
    migration-sql-translation/
    bigquery-ml/
    generative-ai-vector-search/
    gemini-data-agents-notebooks/
    dataform/
```

探索手順の「上記 9 API」「上記 9 つ」は `references/rest/` と `references/rest-schemas/` の API を指す: `analyticshub`・`biglake`・`bigquery`・`bigqueryconnection`・`bigquerydatapolicy`・`bigquerydatatransfer`・`bigqueryreservation`・`datacatalog`・`dataform`。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表で手書きガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）。README の説明列にページ内の見出しが並ぶ
2. SQL の構文・文（SELECT / FROM / JOIN / DDL / DML / DCL / EXPORT DATA / LOAD DATA / 手続き型言語）→ `references/googlesql-syntax/README.md` から引く。長いページ（`query-syntax-1`〜`3`・`data-definition-language-1`〜`4`）は `-<N>` に分割されているので README の説明列で見出しを確認する
3. SQL の関数 → `references/googlesql-functions/README.md` の索引表（関数名 → ページ#アンカー）から引く。または `references/googlesql-functions/` 配下を ``## `NAME` `` で grep する（例: ``## `JSON_VALUE` ``）。同名の関数（`EXTRACT` 等）は型ごとに別ページにあるので、README で複数行を確認する。BigQuery ML の関数（`ML.*` / `AI.*`）は `references/bigqueryml-sql/README.md`、GQL は `references/graph-gql/README.md`
4. INFORMATION_SCHEMA のビュー → `references/information-schema/README.md`（概要・権限・リージョン修飾子は `overview-datasets/information-schema-intro.md`）
5. `bq` のサブコマンド → `references/bq-cli/README.md`。コマンドは `bq-cli-reference-2.md`、共通・グローバルフラグは `bq-cli-reference-1.md`。サブコマンド名で grep する。gcloud の `bq` グループとは別
6. gcloud コマンド → `references/gcloud/README.md` からグループ（`biglake` / `bq` / `data-catalog`）を選び、グループの README.md → コマンドページへ。GA は help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）なので、フラグの詳細が要るときは `gcloud alpha|beta <command> --help` を使う。BigQuery 本体の操作は gcloud ではなく `bq` と SQL が中心
7. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は上記 9 つ。収録済みの API でも、Discovery document に無いメソッド（例: `analyticshub` の長時間実行オペレーションの取得。該当する REST ページの Notes に記載）は、各 API の公式 REST リファレンスで提供の有無を確認する。Storage Read API と Storage Write API (gRPC) は gRPC のため REST ページは無い（ガイドは `storage-write-read-api-cdc`）。Storage Write API (REST)（旧 `tabledata.insertAll`）は `references/rest/bigquery/` 配下の `bigquery.tabledata.insertAll`（`grep -rn 'tabledata.insertAll' references/rest/bigquery/` で引く）。使い方（テンプレートテーブル・重複排除・トラブルシューティング等）はガイド `references/storage-write-read-api-cdc/write-api-rest.md`、メソッド定義は REST ページを引く
8. IAM ロール・権限 → `references/iam/README.md` の索引から引く。ロール ID（例: `roles/bigquery.dataViewer`・`roles/bigquery.jobUser`・`roles/analyticshub.admin`）で `references/iam/` 配下を grep して該当ファイルを特定する。BigQuery のロールの解説は `access-control-iam/access-control.md`
9. 他製品側の設定（Cloud Storage のバケット、Pub/Sub のトピック、Cloud KMS の鍵、Cloud SQL のインスタンス等）は他スキル（下記「他スキルとの使い分け」）

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックと、SQL・CLI リファレンスの例を引く。

## タスク → カテゴリ マッピング

下表は主要タスクの抜粋。全タスクの完全版（タスク文ごとにカテゴリと README を引く詳細表）は [task-map.md](task-map.md) にある。探索手順の「下記マッピング表」は、まず下表を引き、下表に無いタスクは task-map.md を読む（ガイドのどのカテゴリに書かれているか探すとき。SQL・CLI の各リファレンス・Gemini・Dataform・gcloud・REST・IAM の行を含む）。

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| BigQuery の概要・ストレージとコンピュートの分離・リソース階層・データセットの作成（ロケーション・有効期限・照合順序） | overview-datasets | [references/overview-datasets/README.md](references/overview-datasets/README.md) |
| テーブルの種類・スキーマの指定（型・モード・既定値）・STRUCT / ARRAY（ネスト / 繰り返し）・論理ビュー・マテリアライズドビュー | tables-schemas-views | [references/tables-schemas-views/README.md](references/tables-schemas-views/README.md) |
| インタラクティブ / バッチのクエリ・dry run・クエリの実行（コンソール / `bq` / API）・キャッシュ結果 | queries-results | [references/queries-results/README.md](references/queries-results/README.md) |
| 複数ステートメントのクエリ（スクリプト・変数・一時テーブル）・セッション・マルチステートメント トランザクション | scripting-sessions-transactions-routines | [references/scripting-sessions-transactions-routines/README.md](references/scripting-sessions-transactions-routines/README.md) |
| データ読み込み方法の選び方（バッチ・ストリーミング・Storage Write API・DTS）・`bq load` / `LOAD DATA`・Cloud Storage からの Parquet 読み込み | batch-loading | [references/batch-loading/README.md](references/batch-loading/README.md) |
| 外部テーブル（Cloud Storage・Drive・Bigtable）・BigLake テーブル・オブジェクトテーブルとの違い | external-tables-federated-queries | [references/external-tables-federated-queries/README.md](references/external-tables-federated-queries/README.md) |
| BigQuery の IAM ロールと権限・データセットのアクセス制御（`GRANT` / `REVOKE`）・IAM Conditions | access-control-iam | [references/access-control-iam/README.md](references/access-control-iam/README.md) |
| エディション（Standard / Enterprise / Enterprise Plus）・スロット・予約（commitment・reservation・assignment・autoscaling）・条件付き割り当て・edition のアップグレード | workload-cost-management | [references/workload-cost-management/README.md](references/workload-cost-management/README.md) |
| SQL 構文（クエリ文・サブクエリ・演算子・データ型・字句構造）・DDL / DML / DCL・手続き型言語・EXPORT / LOAD 文 | googlesql-syntax | [references/googlesql-syntax/README.md](references/googlesql-syntax/README.md) |
| SQL 関数（集計・ウィンドウ・文字列・日付時刻・JSON・配列・地理・ハッシュ・AEAD 暗号・FPE・時系列等）を名前から引きたい | googlesql-functions | [references/googlesql-functions/README.md](references/googlesql-functions/README.md) |

## 他スキルとの使い分け

- `gcp-knowledge-catalog` — Knowledge Catalog（旧 Dataplex Universal Catalog）の entries・aspects・検索・glossary・data products・データ品質・データプロファイリング・データリネージ、Data Catalog の廃止と移行。`gcloud dataplex` / `datalineage` もそちら。本スキルは BigQuery 本体と、Policy Tag Manager（taxonomies / policy tags）の `rest/datacatalog`・`iam/datacatalog.md`、`taxonomies` と `crawlers` が残る `gcloud data-catalog` の機械生成ページ
- `gcp-storage` — 読み込み・エクスポート・外部テーブルの対象になる Cloud Storage のバケットとオブジェクト、Storage Transfer Service。本スキルは BigQuery 側の読み込み・エクスポート・外部テーブルの手順
- `gcp-databases-relational` — 連携クエリ（`EXTERNAL_QUERY`）の接続先になる Cloud SQL・AlloyDB・Spanner。本スキルは BigQuery 側の連携クエリと Connections API
- `gcp-databases-nosql` — Bigtable・Firestore などの NoSQL（外部テーブル・エクスポートの対象）。本スキルは BigQuery 側
- `gcp-messaging-workflows` — Pub/Sub の BigQuery subscription・topic・subscription。continuous queries のエクスポート先の Pub/Sub トピックの設定もそちら。本スキルは BigQuery からの Pub/Sub へのエクスポートと、データセット側
- `gcp-security` — Cloud KMS の鍵（CMEK の鍵・Autokey）・VPC Service Controls の perimeter・Secret Manager。Sensitive Data Protection は `gcp-sdp-fraud-defense`。本スキルは BigQuery 側の CMEK の設定と VPC Service Controls の制約
- `gcp-security-compliance` — Security Command Center・Assured Workloads・Access Transparency 等。SCC の検出結果の BigQuery へのエクスポートはそちら
- `gcp-observability` — Cloud Logging のログシンク（BigQuery への出力）・Cloud Monitoring・Observability Analytics の linked dataset。本スキルは BigQuery 自身の監査ログとモニタリング指標
- `gcp-foundation` — IAM の基礎・サービスアカウント・リソース階層・Cloud Billing のデータの BigQuery エクスポート。本スキルは BigQuery 固有のロールとアクセス制御
- `gcp-iac` — Terraform で BigQuery のリソースを管理する場合の Infrastructure Manager・Terraform on Google Cloud。リソースの引数は本スキルの SQL・REST・ガイドで確認する
- `gcp-devops` — Cloud Build・Artifact Registry・Cloud Deploy・Developer Connect による CI/CD。BigQuery 固有の Dataform（本スキル）とは別
- `gcp-integration` — Application Integration・Integration Connectors（連携ワークフロー側）
- `gcp-run` — Cloud Run・Cloud Run functions・Cloud Scheduler から BigQuery を呼び出すアプリ側
- `gcp-cli` — gcloud のインストール・設定・認証。BigQuery の CLI は gcloud ではなく `bq`（本スキルの `bq-cli`）
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通パターン。Storage Read / Write API のライブラリ利用は本スキルのガイド
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-data-pipelines` — Dataflow・Managed Service for Apache Spark（旧 Dataproc）・Managed Service for Apache Airflow（旧 Cloud Composer）・Datastream。BigQuery から使う Spark（Spark プロシージャ）のガイドは本スキルに収録せず、`gcp-data-pipelines` の `spark-connectors-bigquery` にある
- `gcp-agent-platform` — Agent Platform（旧 Vertex AI）。BigQuery ML のリモートモデルの接続先エンドポイント・Model Registry
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（旧 Cloud DLP）
- `gcp-ai-apis` — AI 系 API（Speech-to-Text・Translation・Natural Language・Vision・Document AI 等）
- `google-gemini-api` — Gemini Developer API・Google GenAI SDK。BigQuery の `AI.GENERATE` / `ML.GENERATE_TEXT` は BigQuery 経由でモデルを呼ぶ別の機能で、本スキル
- `drizzle` / `mssql` — 別の SQL ダイアレクトと ORM / クライアント。本スキルは GoogleSQL
- `supabase` — Postgres ベースの BaaS。本スキルの BigQuery とは別
- `cloudflare-storage` — Cloudflare の D1 / R2 / KV / Hyperdrive。BigQuery とは別

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 手順の詳細ページ（個別に 2,570 行を超えるもの）: `bigquery/docs/tables`・`managing-tables`・`managing-table-schemas`・`control-access-to-resources-iam`・`tags`・`column-data-masking`・`user-defined-functions-python`・`migration-assessment`・形式別の読み込み（CSV・JSON・ORC・Avro。Parquet のみ収録）。同じトピックの概要ページ（`tables-intro`・`schemas`・`column-data-masking-intro` 等）で代替する
- DTS の転送元別ページ（Google Ads・Campaign Manager・YouTube・Amazon S3・Azure Blob・Teradata・Redshift 等、約 64 件）と、移行元別ページ（Teradata・Redshift・Snowflake・Oracle・Hive 等、約 27 件）。Cloud Storage 転送の概要と移行の概要のみ収録
- BigQuery Graph のガイド（`graph-*`）。GQL のリファレンスは `graph-gql`（パイプラインの property graph は `dataform/pipeline-property-graphs.md` に収録）
- Spark（`use-spark`・`spark-procedures`・`connect-to-spark`）・Managed Service for Apache Airflow 連携（`orchestrate-dags`）・Dataproc Metastore からの移行。`gcp-data-pipelines` の範囲（`spark-connectors-bigquery`・`airflow-operators-integrations`・`dataproc-metastore`）
- BigQuery の pipelines・data preparations（BigQuery Studio の機能。Dataprep by Trifacta とは別物。パイプラインの property graph のみ `dataform/pipeline-property-graphs.md` に収録）
- Looker・Looker Studio・Connected Sheets
- データプロファイル・データ品質スキャン（機能は Knowledge Catalog の `dataplex` API。`gcp-knowledge-catalog` の範囲）
- Data Catalog の概要・廃止告知・移行のガイド（`gcp-knowledge-catalog`）
- 認証の定型ページ・クライアントライブラリのリファレンス・事前定義ロールの一覧ページ（ロールは `references/iam/`）
- REST リファレンスの公式ページ（`references/rest/` の機械生成ページで代替）・コードサンプル集・release notes・SLA・料金・quotas。Discovery document に無いメソッドは公式 REST リファレンスを引く（探索手順 7）
- GoogleSQL リファレンスの次の 3 ページ: `functions-all`（関数の総覧）・`window-functions`・`graph-conditional-expressions`（索引・案内だけで固有の内容が無いページ）。関数の索引は `references/googlesql-functions/README.md`、ウィンドウ関数の呼び出しは `window-function-calls.md` と `navigation_functions.md`・`numbering_functions.md` を引く
- Dataprep by Trifacta のガイド（`iam/dataprep.md` のみ収録）
- 料金の表（取得していない。費用の考え方は `workload-cost-management` と `overview-datasets/storage-overview.md` の本文）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-19（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin。2026-12-24 に取得したのは、ガイド 19 ページ（新規 6: AI index・FPE の概念・条件付き割り当て・stream-to-table join・cross-cloud connections・パイプラインの property graph、内容を更新した 13。更新分は追記した箇所だけが対象で、根拠は各ページの 2026-12-24 の Source 行）、`references/bq-cli/` の 3 ページ、`bigqueryml-sql` の 6 ページと `googlesql-functions` の 3 ページ）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分。gcloud 593.0.0 / 596.0.1 の help、Discovery document、roles-permissions ページ。各ページ Notes に記載。例: `rest/bigquery/bigquery.md` は Discovery document `bigquery` v2 の revision 20261107）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1、IAM の取得日 2026-11-14 と 2026-12-23 の表記が混在する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。`googlesql-syntax` `googlesql-functions` `bigqueryml-sql` `graph-gql` `information-schema` `legacy-sql` `bq-cli` `dataform-cli` の 8 グループは公式の Markdown twin から機械的に変換した。他の 22 カテゴリは公式ガイド由来の手書き
- 機械変換した SQL・CLI リファレンスの変換規則（各ページの Notes より）: 見出しは公式ページより 1 段下げる、インデントされたコードブロックは fenced にする、各コードブロックの本文は rendered page から取る（twin は結果表の罫線のダッシュを短縮するため）、本文はそれ以外は原文のまま。罫線のダッシュは rendered page に一致するブロックがある箇所のみ復元できており、一致するブロックが無い箇所は twin の短縮のまま。一部のページには `:` で始まる定義リスト記法が残っている
- 公式ガイドの例の一部は誤りや危険を直している（直した例はコードブロック直前に `Adapted (not in the official docs)` の行を置き、ページの Notes にも残す）。gcloud の help の例を直した箇所は gcloud ページの Notes に `Corrected from the official docs:` で記載
- 変更・縮退・名称変更（references で確認したもの）:
  - Data Catalog: deprecated date "February 3, 2025"、shutdown date "June 1, 2026"。Policy Tag Manager は非推奨ではなく `datacatalog.googleapis.com` で継続（`iam/datacatalog.md`・`rest/datacatalog/datacatalog.md`）
  - Data QnA API: 非推奨（日付の記載なし。`gemini-data-agents-notebooks/conversational-analytics-api-overview.md`）
  - BigLake → Google Cloud Lakehouse、Storage Write API の改称（上の「名称変更の注意」）
- Preview など GA でない機能がガイドには含まれる。各ページの記述に従い、仕様は変わりうる
- 新しいメソッド・関数・機能は公式 reference で確認する
