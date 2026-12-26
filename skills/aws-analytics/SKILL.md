---
name: aws-analytics
description: >
  AWS (Amazon Web Services) の分析。Athena・Clean Rooms(cleanrooms・cleanroomsml)・CloudSearch(cloudsearch-domain)・Data Pipeline・databrew・dataexchange・datazone・elasticsearch-service・emr・emr-containers・emr-serverless・entityresolution・firehose・glue・kafka・kafkaconnect(MSK)・kinesis・kinesis-analytics・lakeformation・mwaa・opensearch の operation・型（CreateJob・RunJobFlow・PutRecord・GetRecords）、IAM actions、boto3・CLI
user-invocable: false
---

# aws-analytics

AWS (Amazon Web Services) の分析系スキル（Athena・Glue・EMR・Kinesis・Redshift・OpenSearch・QuickSight・Lake Formation など 32 モデルと IAM アクション）。

- 収録済み（operation 全部とデータ型）: `athena`・`cleanrooms`・`cleanroomsml`・`cloudsearch`・`cloudsearch-domain`・`data-pipeline`・`databrew`・`dataexchange`・`datazone`・`elasticsearch-service`・`emr`・`emr-containers`・`emr-serverless`・`entityresolution`・`firehose`・`glue`・`kafka`・`kafkaconnect`・`kinesis`・`kinesis-analytics`・`kinesis-analytics-v2`・`lakeformation`・`mwaa`・`mwaa-serverless`・`opensearch`・`opensearchmemory`・`opensearchserverless`・`osis`・`quicksight`・`redshift`・`redshift-data`・`redshift-serverless`。operation は `operations-N.md`、データ型・enum・エラー型は `shapes-N.md`
- 補足: `elasticsearch-service` はモデル ID のまま（CLI / boto3 は `es`）
- 収録済み（IAM アクション）: `references/iam-actions/` の 34 プレフィックス・36 ページ（`glue` は `glue-1.md` / `glue-2.md`、`quicksight` は `quicksight-1.md` / `quicksight-2.md` の 2 分割。[iam-actions](references/iam-actions/README.md)。`dbqms` は Athena・Redshift のクエリエディタ用 Database Query Metadata Service）
- 未収録: 上記 34 プレフィックス以外の IAM アクション、手書きガイド（範囲は後日決定）

参照本文は英語（Smithy モデル等の生成物）。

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
    iam-actions/             # 機械生成: Service Authorization Reference（<prefix>.md、34 プレフィックス）
```

`samples/`・`scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（収録済みの 32 モデル）から operation またはデータ型のページを特定する
3. IAM アクションは `references/iam-actions/README.md` から `<prefix>.md` を探す
4. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `StartQueryExecution`）、データ型・enum・エラー型は `shapes-N.md` の `### <型名>` 見出し（例: `QueryExecution`）で引ける
- `cleanroomsml` の IAM プレフィックスはページ上 `cleanrooms-ml:`
- 各 operation の `IAM actions` 行は Service Authorization Reference 由来（`cloudsearch-domain` は `not listed in the Service Authorization Reference`）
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
| Athena の operation（StartQueryExecution・GetQueryResults・CreateWorkGroup 等）の入出力・エラー、データ型 | api (athena) | [athena](references/api/athena/README.md) |
| Clean Rooms の operation（CreateCollaboration・CreateMembership・StartProtectedQuery 等）の入出力・エラー、データ型・enum・エラー型 | api (cleanrooms) | [cleanrooms](references/api/cleanrooms/README.md) |
| Clean Rooms ML の operation（CreateAudienceModel・CreateTrainedModel・StartAudienceGenerationJob 等）とデータ型 | api (cleanroomsml) | [cleanroomsml](references/api/cleanroomsml/README.md) |
| CloudSearch の operation（CreateDomain・DefineIndexField・IndexDocuments 等）とデータ型 | api (cloudsearch) | [cloudsearch](references/api/cloudsearch/README.md) |
| CloudSearch Domain の operation（Search・Suggest・UploadDocuments）とデータ型 | api (cloudsearch-domain) | [cloudsearch-domain](references/api/cloudsearch-domain/README.md) |
| Data Pipeline の operation（CreatePipeline・PutPipelineDefinition・ActivatePipeline 等）とデータ型 | api (data-pipeline) | [data-pipeline](references/api/data-pipeline/README.md) |
| Glue DataBrew の operation（CreateDataset・StartJobRun・CreateRecipe 等）とデータ型 | api (databrew) | [databrew](references/api/databrew/README.md) |
| Data Exchange の operation（CreateDataSet・CreateJob・CreateDataGrant 等）とデータ型 | api (dataexchange) | [dataexchange](references/api/dataexchange/README.md) |
| DataZone の operation（`CreateDomain`・`CreateProject`・`GetAsset`・`SearchListings` 等）とデータ型・enum・エラー型 | api (datazone) | [datazone](references/api/datazone/README.md) |
| Elasticsearch Service の operation（`CreateElasticsearchDomain`・`UpgradeElasticsearchDomain` 等）とデータ型 | api (elasticsearch-service) | [elasticsearch-service](references/api/elasticsearch-service/README.md) |
| EMR Containers の operation（`StartJobRun`・`CreateVirtualCluster`・`CreateManagedEndpoint` 等）とデータ型 | api (emr-containers) | [emr-containers](references/api/emr-containers/README.md) |
| EMR Serverless の operation（`CreateApplication`・`StartApplication`・`StartJobRun`・`GetDashboardForJobRun` 等）とデータ型 | api (emr-serverless) | [emr-serverless](references/api/emr-serverless/README.md) |
| EMR の operation（`RunJobFlow`・`AddJobFlowSteps`・`DescribeCluster`・`TerminateJobFlows` 等）とデータ型・enum・エラー型 | api (emr) | [emr](references/api/emr/README.md) |
| Entity Resolution の operation（`CreateMatchingWorkflow`・`StartMatchingJob`・`CreateIdMappingWorkflow` 等）とデータ型 | api (entityresolution) | [entityresolution](references/api/entityresolution/README.md) |
| Firehose の operation（`CreateDeliveryStream`・`PutRecord`・`PutRecordBatch`・`UpdateDestination` 等）の入出力・エラー、データ型 | api (firehose) | [firehose](references/api/firehose/README.md) |
| Glue の operation（`CreateJob`・`CreateCrawler`・`CreateTable`・`GetTable`・`GetJobRun`・`GetPartitions`・`ListJobs` 等）とデータ型・enum・エラー型（`AccessDeniedException`・`Crawler`・`Table`・`Job`・`WorkerType` 等） | api (glue) | [glue](references/api/glue/README.md) |
| Kafka（MSK）の operation（`CreateCluster`・`CreateTopic`・`RebootBroker`・`UpdateTopic` 等）とデータ型（`AmazonMskCluster`・`ApacheKafkaCluster` 等） | api (kafka) | [kafka](references/api/kafka/README.md) |
| MSK Connect の operation（`CreateConnector`・`ListConnectors`・`PauseConnector`・`UpdateConnector` 等）とデータ型 | api (kafkaconnect) | [kafkaconnect](references/api/kafkaconnect/README.md) |
| Kinesis Data Analytics（v1）の operation（`CreateApplication`・`DiscoverInputSchema`・`AddApplicationInput` 等）とデータ型（`ApplicationDetail`・`InputConfiguration` 等） | api (kinesis-analytics) | [kinesis-analytics](references/api/kinesis-analytics/README.md) |
| Kinesis Data Streams の operation（`PutRecord`・`GetRecords`・`CreateStream`・`SubscribeToShard` 等）とデータ型・enum・エラー型 | api (kinesis) | [kinesis](references/api/kinesis/README.md) |
| Managed Service for Apache Flink（Kinesis Data Analytics v2）の operation（`CreateApplication`・`StartApplication`・`UpdateApplication`・`CreateApplicationSnapshot`・`RollbackApplication` 等）とデータ型・enum・エラー型 | api (kinesis-analytics-v2) | [kinesis-analytics-v2](references/api/kinesis-analytics-v2/README.md) |
| Lake Formation の operation（`GrantPermissions`・`CreateLFTag`・`GetDataCellsFilter` 等）とデータ型 | api (lakeformation) | [lakeformation](references/api/lakeformation/README.md) |
| MWAA Serverless の operation（`CreateWorkflow`・`StartWorkflowRun`・`GetWorkflowRun` 等）とデータ型 | api (mwaa-serverless) | [mwaa-serverless](references/api/mwaa-serverless/README.md) |
| MWAA の operation（`CreateEnvironment`・`GetEnvironment`・`UpdateEnvironment`・`InvokeRestApi`・`CreateCliToken` 等）とデータ型 | api (mwaa) | [mwaa](references/api/mwaa/README.md) |
| OpenSearch Service の operation（`CreateDomain`・`DescribeDomain`・`UpdateDomainConfig`・`UpgradeDomain` 等）とデータ型（`DomainStatus`・`ClusterConfig`・`DomainEndpointOptions`・`VPCDerivedInfo` 等） | api (opensearch) | [opensearch](references/api/opensearch/README.md) |
| OpenSearch Memory の operation（`CreateSpace`・`CreateEvent`・`SearchMemories` 等）とデータ型（`Memory`・`Event`・`MemoryStrategy`・`SpaceSummary` 等） | api (opensearchmemory) | [opensearchmemory](references/api/opensearchmemory/README.md) |
| OpenSearch Serverless の operation（`CreateCollection`・`CreateAccessPolicy`・`BatchGetCollection` 等）とデータ型（`CollectionDetail` 等） | api (opensearchserverless) | [opensearchserverless](references/api/opensearchserverless/README.md) |
| OpenSearch Ingestion の operation（`CreatePipeline`・`StartPipeline`・`UpdatePipeline`・`ValidatePipeline` 等）とデータ型（`Pipeline`・`PipelineBlueprint`・`BufferOptions` 等） | api (osis) | [osis](references/api/osis/README.md) |
| QuickSight の operation（`CreateDashboard`・`UpdateDataSet` 等）とデータ型（`Agent`・`AdHocFilteringOption` 等） | api (quicksight) | [quicksight](references/api/quicksight/README.md) |
| Redshift の operation（`CreateCluster`・`CreateClusterSnapshot`・`AuthorizeDataShare` 等）とデータ型 | api (redshift) | [redshift](references/api/redshift/README.md) |
| Redshift Data API の operation（`ExecuteStatement`・`GetStatementResult` 等）とデータ型 | api (redshift-data) | [redshift-data](references/api/redshift-data/README.md) |
| Redshift Serverless の operation（`CreateWorkgroup`・`CreateNamespace`・`GetCredentials` 等）とデータ型 | api (redshift-serverless) | [redshift-serverless](references/api/redshift-serverless/README.md) |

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

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。各ページの `source:` が `models/<model>/service/<版>/<model>-<版>.json` を指す
- IAM アクションのページと operation の対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、各サービスの `list_*.html`。cloudsearch-domain は対応節が無い）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の各モデルの `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の各サービスのページに載るコマンドのみ
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` の「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は `references/iam-actions/` のポリシー例（`Snippet taken from`）のみ。`dbqms`・`sqlworkbench` を除く全プレフィックスのページにある（この 2 ページは `## Notes` に理由を記載）。`cleanrooms-ml` はリソースベースのポリシー、`entityresolution` は `Action` 要素だけの断片
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
