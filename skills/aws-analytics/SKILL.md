---
name: aws-analytics
description: >
  AWS (Amazon Web Services) の分析。Athena・Redshift(redshift-data・redshift-serverless)・QuickSight・sqlworkbench・Glue・EMR(emr-containers・emr-serverless)・Kinesis(kinesis-analytics)・firehose・OpenSearch・MSK(kafka・kafkaconnect)・CleanRooms(cleanrooms・cleanroomsml)・CloudSearch(cloudsearch-domain)・Data Pipeline・elasticsearch-service・entityresolution・lakeformation・datazone・mwaa・databrew・dataexchange operation・IAM
user-invocable: false
---

# aws-analytics

AWS (Amazon Web Services) の分析系スキル（Athena・Glue・EMR・Kinesis・Redshift・OpenSearch・QuickSight・Lake Formation など 32 モデルと IAM アクション）。

- 収録済み（operation 全部とデータ型）: 32 モデルすべて（一覧は [api](references/api/README.md)）。operation は `operations-N.md`、データ型・enum・エラー型は `shapes-N.md`
- 補足: `elasticsearch-service` はモデル ID のまま（CLI / boto3 は `es`）
- 収録済み（IAM アクション）: `references/iam-actions/` の 33 プレフィックス・35 ページ（`glue` は `glue-1.md` / `glue-2.md`、`quicksight` は `quicksight-1.md` / `quicksight-2.md` の 2 分割。[iam-actions](references/iam-actions/README.md)。`dbqms` は Athena・Redshift のクエリエディタ用 Database Query Metadata Service）
- 未収録: 上記 33 プレフィックス以外の IAM アクション、手書きガイド（範囲は後日決定）

## ディレクトリ構成

```text
skills/aws-analytics/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      <model>/               # README.md / operations-N.md / shapes-N.md（operation 付き 32 モデル）
      quicksight/            # README.md / shapes-1.md〜shapes-13.md / operations-1.md〜operations-7.md
    iam-actions/             # 機械生成: Service Authorization Reference（<prefix>.md、33 プレフィックス）
```

`samples/`・`scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（32 モデル）から operation またはデータ型のページを特定する
3. IAM アクションは `references/iam-actions/README.md` から `<prefix>.md` を探す
4. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し、データ型・enum・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける
- `cleanroomsml` の IAM プレフィックスはページ上 `cleanrooms-ml:`
- 各 operation の `IAM actions` 行は Service Authorization Reference 由来（`cloudsearch-domain` は対応節なし）
- `kinesis-analytics` / `kinesis-analytics-v2` の IAM プレフィックスは共に `kinesisanalytics:`（1 ページを共有）。v2 の CLI と boto3 のクライアント名は `kinesisanalyticsv2`
- `mwaa` の IAM プレフィックスは `airflow:`、`mwaa-serverless` は `airflow-serverless:`、`opensearchserverless` は `aoss:`、`data-pipeline` は `datapipeline:`
- `elasticsearch-service` と `opensearch` モデルの IAM は `es:`、`opensearchmemory` は `osm:`、`emr` は `elasticmapreduce:`。`kafka` は通常 `kafka:`、トピック操作（`CreateTopic` 等）は `kafka-cluster:`。`opensearch:` プレフィックスは独立ページ（`opensearch.md`、API モデルの operation には対応しない）
- `redshift-data:`（Redshift Data API）・`redshift-serverless:`・`quicksight:` は各 API モデルの operation に対応。`sqlworkbench:`（AWS SQL Workbench。`dbqms` とは別ページ）は API モデルに operation が無く、IAM ページのみ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| IAM アクション（アクセスレベル・リソース型・ARN・condition key） | iam-actions | [iam-actions](references/iam-actions/README.md) |
| QuickSight の IAM アクション（`quicksight:`、2 分割） | iam-actions (quicksight) | [quicksight-1](references/iam-actions/quicksight-1.md)・[quicksight-2](references/iam-actions/quicksight-2.md) |
| Redshift・Redshift Data API・Redshift Serverless・SQL Workbench の IAM アクション | iam-actions (redshift) | [redshift](references/iam-actions/redshift.md)・[redshift-data](references/iam-actions/redshift-data.md)・[redshift-serverless](references/iam-actions/redshift-serverless.md)・[sqlworkbench](references/iam-actions/sqlworkbench.md) |
| Athena（StartQueryExecution・GetQueryResults 等） | api (athena) | [athena](references/api/athena/README.md) |
| Clean Rooms（CreateCollaboration・CreateMembership 等） | api (cleanrooms) | [cleanrooms](references/api/cleanrooms/README.md) |
| Clean Rooms ML（CreateAudienceModel・CreateTrainedModel 等） | api (cleanroomsml) | [cleanroomsml](references/api/cleanroomsml/README.md) |
| CloudSearch（CreateDomain・DefineIndexField 等） | api (cloudsearch) | [cloudsearch](references/api/cloudsearch/README.md) |
| CloudSearch Domain（Search・Suggest 等） | api (cloudsearch-domain) | [cloudsearch-domain](references/api/cloudsearch-domain/README.md) |
| Data Pipeline（CreatePipeline・PutPipelineDefinition 等） | api (data-pipeline) | [data-pipeline](references/api/data-pipeline/README.md) |
| Glue DataBrew（CreateDataset・StartJobRun 等） | api (databrew) | [databrew](references/api/databrew/README.md) |
| Data Exchange（CreateDataSet・CreateJob 等） | api (dataexchange) | [dataexchange](references/api/dataexchange/README.md) |
| DataZone（`CreateDomain`・`CreateProject` 等） | api (datazone) | [datazone](references/api/datazone/README.md) |
| Elasticsearch Service（`CreateElasticsearchDomain`・`UpgradeElasticsearchDomain` 等） | api (elasticsearch-service) | [elasticsearch-service](references/api/elasticsearch-service/README.md) |
| EMR Containers（`StartJobRun`・`CreateVirtualCluster` 等） | api (emr-containers) | [emr-containers](references/api/emr-containers/README.md) |
| EMR Serverless（`CreateApplication`・`StartApplication` 等） | api (emr-serverless) | [emr-serverless](references/api/emr-serverless/README.md) |
| EMR（`RunJobFlow`・`AddJobFlowSteps` 等） | api (emr) | [emr](references/api/emr/README.md) |
| Entity Resolution（`CreateMatchingWorkflow`・`StartMatchingJob` 等） | api (entityresolution) | [entityresolution](references/api/entityresolution/README.md) |
| Firehose（`CreateDeliveryStream`・`PutRecord` 等） | api (firehose) | [firehose](references/api/firehose/README.md) |
| Glue（`CreateJob`・`CreateCrawler` 等） | api (glue) | [glue](references/api/glue/README.md) |
| Kafka（MSK）（`CreateCluster`・`CreateTopic` 等） | api (kafka) | [kafka](references/api/kafka/README.md) |
| MSK Connect（`CreateConnector`・`ListConnectors` 等） | api (kafkaconnect) | [kafkaconnect](references/api/kafkaconnect/README.md) |
| Kinesis Data Analytics（v1）（`CreateApplication`・`DiscoverInputSchema` 等） | api (kinesis-analytics) | [kinesis-analytics](references/api/kinesis-analytics/README.md) |
| Kinesis Data Streams（`PutRecord`・`GetRecords` 等） | api (kinesis) | [kinesis](references/api/kinesis/README.md) |
| Managed Service for Apache Flink（Kinesis Data Analytics v2）（`CreateApplication`・`StartApplication` 等） | api (kinesis-analytics-v2) | [kinesis-analytics-v2](references/api/kinesis-analytics-v2/README.md) |
| Lake Formation（`GrantPermissions`・`CreateLFTag` 等） | api (lakeformation) | [lakeformation](references/api/lakeformation/README.md) |
| MWAA Serverless（`CreateWorkflow`・`StartWorkflowRun` 等） | api (mwaa-serverless) | [mwaa-serverless](references/api/mwaa-serverless/README.md) |
| MWAA（`CreateEnvironment`・`GetEnvironment` 等） | api (mwaa) | [mwaa](references/api/mwaa/README.md) |
| OpenSearch Service（`CreateDomain`・`DescribeDomain` 等） | api (opensearch) | [opensearch](references/api/opensearch/README.md) |
| OpenSearch Memory（`CreateSpace`・`CreateEvent` 等） | api (opensearchmemory) | [opensearchmemory](references/api/opensearchmemory/README.md) |
| OpenSearch Serverless（`CreateCollection`・`CreateAccessPolicy` 等） | api (opensearchserverless) | [opensearchserverless](references/api/opensearchserverless/README.md) |
| OpenSearch Ingestion（`CreatePipeline`・`StartPipeline` 等） | api (osis) | [osis](references/api/osis/README.md) |
| QuickSight（`CreateDashboard`・`UpdateDataSet` 等） | api (quicksight) | [quicksight](references/api/quicksight/README.md) |
| Redshift（`CreateCluster`・`CreateClusterSnapshot` 等） | api (redshift) | [redshift](references/api/redshift/README.md) |
| Redshift Data API（`ExecuteStatement`・`GetStatementResult` 等） | api (redshift-data) | [redshift-data](references/api/redshift-data/README.md) |
| Redshift Serverless（`CreateWorkgroup`・`CreateNamespace` 等） | api (redshift-serverless) | [redshift-serverless](references/api/redshift-serverless/README.md) |

## 他スキルとの使い分け

- データレイクのストレージ（S3）は `aws-s3`
- DynamoDB は `aws-dynamodb`、RDS・Aurora は `aws-rds-aurora`
- IAM ポリシー・STS は `aws-iam`
- 機械学習・AI サービスは `aws-ml-services`、その他のデータベースは `aws-databases-other`
- サービス名から担当スキルを逆引きするのは `aws-services-index`
- SDK の使い方は `aws-sdk-python`・`aws-sdk-js`
- Google Cloud の BigQuery は `gcp-bigquery`、データパイプラインは `gcp-data-pipelines`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。各ページの `source:` が `models/<model>/service/<版>/<model>-<版>.json` を指す
- IAM アクションのページと operation の対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、各サービスの `list_*.html`。cloudsearch-domain は対応節が無い）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の各モデルの `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各サービスのページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` の「IAM actions」行と `references/iam-actions/`）と改変後の本文は CC BY-SA 4.0
- AWS ドキュメントのコード（MIT-0）は IAM アクションの `athena`・`aoss`・`cloudsearch`・`databrew`・`datapipeline`・`emr-serverless`・`es`・`firehose`・`glue`・`kinesis`・`osis`・`osm`・`redshift` の 13 プレフィックス（14 ページ）のポリシー例（`Snippet taken from`）のみ。他 21 ページはポリシー例なし
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンス未記載のため収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
