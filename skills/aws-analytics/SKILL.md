---
name: aws-analytics
description: >
  AWS (Amazon Web Services) の分析サービス。Athena・Clean Rooms (cleanrooms・cleanroomsml)・CloudSearch (cloudsearch-domain)・Data Pipeline・databrew・dataexchange・datazone・elasticsearch-service・emr-containers・emr-serverless・emr の operation・データ型・エラー型（StartJobRun・CreateApplication・CreateCollaboration・StartProtectedQuery・CreateDomain・PutPipelineDefinition）、IAM actions（athena:StartQueryExecution）、boto3・CLI 名
user-invocable: false
---

# aws-analytics

AWS (Amazon Web Services) の分析系スキル（Athena・Glue・EMR・Kinesis・Redshift・OpenSearch・QuickSight・Lake Formation など 32 モデルを対象）。現在は部分収録。

- 収録済み: `athena`（Amazon Athena）。operation は `operations-1.md`・`operations-2.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `cleanrooms`（AWS Clean Rooms Service）。全 operation は `operations-1.md`・`operations-2.md`、データ型・enum・エラー型は `shapes-1.md`〜`shapes-3.md`
- 収録済み: `cleanroomsml`（AWS Clean Rooms ML）。全 operation は `operations-1.md`・`operations-2.md`、データ型・enum・エラー型は `shapes-1.md`・`shapes-2.md`
- 収録済み: `cloudsearch`（Amazon CloudSearch）・`data-pipeline`（AWS Data Pipeline）・`databrew`（AWS Glue DataBrew）・`elasticsearch-service`（Amazon Elasticsearch Service）。全 operation は `operations-1.md`、データ型・enum・エラー型は `shapes-1.md`（`elasticsearch-service` は `shapes-1.md`・`shapes-2.md`）
- 収録済み: `cloudsearch-domain`（Amazon CloudSearch Domain）。全 operation は `operations-1.md`、データ型は `shapes-1.md`
- 収録済み: `dataexchange`（AWS Data Exchange）・`emr-containers`（Amazon EMR Containers）・`emr-serverless`（Amazon EMR Serverless）。全 operation は `operations-1.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `datazone`（Amazon DataZone）。全 operation は `operations-1.md`〜`operations-5.md`、データ型・enum・エラー型は `shapes-1.md`〜`shapes-4.md`
- 補足: `elasticsearch-service` はモデル ID のまま（CLI / boto3 は `es`）。`opensearch` は未収録
- 一部: `emr`（Amazon EMR）。operation は前半のみ `operations-1.md`（`operations-2.md` は未収録）、データ型・enum・エラー型は `shapes-1.md`・`shapes-2.md`
- 一部: `entityresolution`（AWS Entity Resolution）はデータ型のみ（`shapes-1.md`。operation は未収録）
- 未収録: 上記以外の 18 モデル（`firehose`・`glue`・`kafka`・`kafkaconnect`・`kinesis`・`kinesis-analytics`・`kinesis-analytics-v2`・`lakeformation`・`mwaa`・`mwaa-serverless`・`opensearch`・`opensearchmemory`・`opensearchserverless`・`osis`・`quicksight`・`redshift`・`redshift-data`・`redshift-serverless`）
- 未収録: IAM アクションのページ（`references/iam-actions/`）・手書きガイド

参照本文は英語（Smithy モデル等の生成物）。

## ディレクトリ構成

```text
skills/aws-analytics/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      athena/            # README.md / operations-1.md〜operations-2.md / shapes-1.md
      cleanrooms/        # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-3.md
      cleanroomsml/      # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      cloudsearch/ cloudsearch-domain/ data-pipeline/ databrew/ dataexchange/  # 各 README.md / operations-1.md / shapes-1.md
      datazone/          # README.md / operations-1.md〜operations-5.md / shapes-1.md〜shapes-4.md
      elasticsearch-service/  # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      emr-containers/ emr-serverless/  # 各 README.md / operations-1.md / shapes-1.md
      emr/               # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      entityresolution/  # README.md / shapes-1.md
```

`samples/`・`scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（`athena`・`cleanrooms`・`cleanroomsml`・`cloudsearch`・`cloudsearch-domain`・`data-pipeline`・`databrew`・`dataexchange`・`datazone`・`elasticsearch-service`・`emr`・`emr-containers`・`emr-serverless`・`entityresolution`）から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `StartQueryExecution`）、データ型・enum・エラー型は `shapes-N.md` の `### <型名>` 見出し（例: `QueryExecution`）で引ける
- `cleanroomsml` の IAM プレフィックスはページ上 `cleanrooms-ml:`
- 各 operation の `IAM actions` 行は Service Authorization Reference 由来（`cloudsearch-domain` は `not listed in the Service Authorization Reference`）
- `elasticsearch-service` の IAM は `es:`。`emr-containers` / `emr-serverless` の IAM プレフィックスは各モデル名と同じ。`emr` は `elasticmapreduce:`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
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
| EMR の operation（`RunJobFlow`・`AddJobFlowSteps`・`DescribeCluster` 等。後半の operation は未収録）とデータ型・enum・エラー型 | api (emr) | [emr](references/api/emr/README.md) |
| Entity Resolution のデータ型（operation は未収録） | api (entityresolution) | [entityresolution](references/api/entityresolution/README.md) |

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

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/athena/service/2017-05-18/athena-2017-05-18.json`、`models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json`、`models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json`、`models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json`、`models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json`、`models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json`、`models/databrew/service/2017-07-25/databrew-2017-07-25.json`、`models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json`、`models/datazone/service/2018-05-10/datazone-2018-05-10.json`、`models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json`、`models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json`、`models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json`、`models/emr/service/2009-03-31/emr-2009-03-31.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_athena.html`、`list_cleanrooms.html`、`list_cleanroomsml.html`、`list_cloudsearch.html`、`list_datapipeline.html`、`list_databrew.html`、`list_dataexchange.html`、`list_datazone.html`、`list_es.html`、`list_emr-containers.html`、`list_emr-serverless.html`。cloudsearch-domain は対応節が無い）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `athena/2017-05-18/service-2.json`・`cleanrooms/2022-02-17/service-2.json`・`cleanroomsml/2023-09-06/service-2.json`・`cloudsearch/2013-01-01/service-2.json`・`cloudsearchdomain/2013-01-01/service-2.json`・`datapipeline/2012-10-29/service-2.json`・`databrew/2017-07-25/service-2.json`・`dataexchange/2017-07-25/service-2.json`・`datazone/2018-05-10/service-2.json`・`es/2015-01-01/service-2.json`・`emr-containers/2020-10-01/service-2.json`・`emr-serverless/2021-07-13/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `athena`・`cleanrooms`・`cleanroomsml`・`cloudsearch`・`cloudsearchdomain`・`datapipeline`・`databrew`・`dataexchange`・`datazone`・`es`・`emr-containers`・`emr-serverless` ページに載るコマンドのみ
- 補足: `emr`（`operations-1.md`・`shapes-2.md`）と `entityresolution`（`shapes-1.md`）の出典は、各ページの `source:` と `## Notes` の `- Source:` 行に記載

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
