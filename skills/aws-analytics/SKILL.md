---
name: aws-analytics
description: >
  AWS (Amazon Web Services) の分析サービス。Amazon Athena (athena)・Clean Rooms (cleanrooms)・cleanroomsml・CloudSearch (cloudsearch・cloudsearch-domain)・Data Pipeline (data-pipeline)・databrew・dataexchange の operation・データ型・enum・エラー型（CreateCollaboration・StartProtectedQuery、CreateAudienceModel、CreateDomain・Search・PutPipelineDefinition、CreateDataSet）、datazone の型、IAM actions（athena:StartQueryExecution）、boto3・CLI 名
user-invocable: false
---

# aws-analytics

AWS (Amazon Web Services) の分析系スキル（Athena・Glue・EMR・Kinesis・Redshift・OpenSearch・QuickSight・Lake Formation など 32 モデルを対象）。現在は部分収録。

- 収録済み: `athena`（Amazon Athena）。operation は `operations-1.md`・`operations-2.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `cleanrooms`（AWS Clean Rooms Service）。全 operation は `operations-1.md`・`operations-2.md`、データ型・enum・エラー型は `shapes-1.md`〜`shapes-3.md`。各 operation に要求行・CLI・boto3・IAM actions の行
- 収録済み: `cleanroomsml`（AWS Clean Rooms ML）。全 operation は `operations-1.md`・`operations-2.md`、データ型・enum・エラー型は `shapes-1.md`・`shapes-2.md`。各 operation に要求行・CLI・boto3・IAM actions の行
- 収録済み: `cloudsearch`（Amazon CloudSearch）。全 operation は `operations-1.md`、データ型・enum・エラー型は `shapes-1.md`
- 収録済み: `cloudsearch-domain`（Amazon CloudSearch Domain）。全 operation は `operations-1.md`、データ型は `shapes-1.md`。この operation の IAM actions は Service Authorization Reference に対応が無く `not listed` と表記
- 収録済み: `data-pipeline`（AWS Data Pipeline）。全 operation は `operations-1.md`、データ型・enum・エラー型は `shapes-1.md`
- 収録済み: `databrew`（AWS Glue DataBrew）。全 operation は `operations-1.md`、データ型・enum・エラー型は `shapes-1.md`
- 収録済み: `dataexchange`（AWS Data Exchange）。全 operation は `operations-1.md`、データ型・エラー型は `shapes-1.md`
- 一部: `datazone`（Amazon DataZone）はデータ型 4 分割のうち `shapes-1.md`・`shapes-2.md` のみ（operation・shapes-3/4 は未収録）
- 未収録: 上記以外の 23 モデル（`elasticsearch-service`・`emr`・`emr-containers`・`emr-serverless`・`entityresolution`・`firehose`・`glue`・`kafka`・`kafkaconnect`・`kinesis`・`kinesis-analytics`・`kinesis-analytics-v2`・`lakeformation`・`mwaa`・`mwaa-serverless`・`opensearch`・`opensearchmemory`・`opensearchserverless`・`osis`・`quicksight`・`redshift`・`redshift-data`・`redshift-serverless`）
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-analytics/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      athena/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      cleanrooms/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
      cleanroomsml/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
      cloudsearch/
        README.md
        operations-1.md
        shapes-1.md
      cloudsearch-domain/
        README.md
        operations-1.md
        shapes-1.md
      data-pipeline/
        README.md
        operations-1.md
        shapes-1.md
      databrew/
        README.md
        operations-1.md
        shapes-1.md
      dataexchange/
        README.md
        operations-1.md
        shapes-1.md
      datazone/
        README.md
        shapes-1.md
        shapes-2.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（`athena`・`cleanrooms`・`cleanroomsml`・`cloudsearch`・`cloudsearch-domain`・`data-pipeline`・`databrew`・`dataexchange`・`datazone`）から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-1.md`・`operations-2.md` の `### <Operation>` 見出し（例: `StartQueryExecution`）、型は `shapes-1.md` の見出し（例: `QueryExecution`）で引ける
- `cleanrooms` の operation は `operations-1.md`・`operations-2.md` の `### <Operation>` 見出し（例: `StartProtectedQuery`）、データ型は `shapes-1.md`〜`shapes-3.md` の `### <型名>` 見出し（例: `Collaboration`）で引ける
- `cleanroomsml` の operation は `operations-1.md`・`operations-2.md` の `### <Operation>` 見出し（例: `CreateAudienceModel`）、型は `shapes-1.md`・`shapes-2.md` で引ける。IAM プレフィックスはページ上 `cleanrooms-ml:`
- `cloudsearch` の operation は `operations-1.md` の `### <Operation>` 見出し（例: `CreateDomain`）、型は `shapes-1.md` で引ける
- `cloudsearch-domain` の operation は `operations-1.md` の `### <Operation>` 見出し（例: `Search`）、型は `shapes-1.md` の `### <型名>` 見出し（例: `Bucket`）で引ける
- `data-pipeline` の operation は `operations-1.md` の `### <Operation>` 見出し（例: `PutPipelineDefinition`）、型は `shapes-1.md` で引ける
- `databrew` の operation は `operations-1.md` の `### <Operation>` 見出し（例: `StartJobRun`）、型は `shapes-1.md`（例: `Dataset`）で引ける
- `dataexchange` の operation は `operations-1.md` の `### <Operation>` 見出し（例: `CreateDataSet`）、型は `shapes-1.md`（例: `DataSetEntry`）で引ける
- 各 operation の `IAM actions` 行は Service Authorization Reference 由来（`cloudsearch-domain` は `not listed in the Service Authorization Reference`）
- 範囲外のモデルは未収録のため、このスキルでは引けない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Athena の operation（StartQueryExecution・GetQueryResults・CreateWorkGroup 等）の入出力・エラー、データ型 | api (athena) | [athena](references/api/athena/README.md) |
| Clean Rooms の operation（CreateCollaboration・CreateMembership・StartProtectedQuery 等）の入出力・エラー、コラボレーション・メンバーシップ・設定済みテーブル・分析テンプレート・保護クエリなどのデータ型・enum・エラー型 | api (cleanrooms) | [cleanrooms](references/api/cleanrooms/README.md) |
| Clean Rooms ML の operation（CreateAudienceModel・CreateTrainedModel・StartAudienceGenerationJob 等）とデータ型 | api (cleanroomsml) | [cleanroomsml](references/api/cleanroomsml/README.md) |
| CloudSearch の operation（CreateDomain・DefineIndexField・IndexDocuments 等）とデータ型 | api (cloudsearch) | [cloudsearch](references/api/cloudsearch/README.md) |
| CloudSearch Domain の operation（Search・Suggest・UploadDocuments）とデータ型 | api (cloudsearch-domain) | [cloudsearch-domain](references/api/cloudsearch-domain/README.md) |
| Data Pipeline の operation（CreatePipeline・PutPipelineDefinition・ActivatePipeline 等）とデータ型 | api (data-pipeline) | [data-pipeline](references/api/data-pipeline/README.md) |
| Glue DataBrew の operation（CreateDataset・StartJobRun・CreateRecipe 等）とデータ型 | api (databrew) | [databrew](references/api/databrew/README.md) |
| Data Exchange の operation（CreateDataSet・CreateJob・CreateDataGrant 等）とデータ型 | api (dataexchange) | [dataexchange](references/api/dataexchange/README.md) |
| DataZone のデータ型（`DomainSummary` 等）・enum・エラー型。shapes-1/2 のみ・operation は未収録 | api (datazone) | [datazone](references/api/datazone/README.md) |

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

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/athena/service/2017-05-18/athena-2017-05-18.json`、`models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json`、`models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json`、`models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json`、`models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json`、`models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json`、`models/databrew/service/2017-07-25/databrew-2017-07-25.json`、`models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json`、`models/datazone/service/2018-05-10/datazone-2018-05-10.json`
- `datazone` の IAM actions・boto3・CLI 名は operation ページと一緒に未収録
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_athena.html`、`list_cleanrooms.html`、`list_cleanroomsml.html`、`list_cloudsearch.html`、`list_datapipeline.html`、`list_databrew.html`、`list_dataexchange.html`。cloudsearch-domain は対応節が無い）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `athena/2017-05-18/service-2.json`・`cleanrooms/2022-02-17/service-2.json`・`cleanroomsml/2023-09-06/service-2.json`・`cloudsearch/2013-01-01/service-2.json`・`cloudsearchdomain/2013-01-01/service-2.json`・`datapipeline/2012-10-29/service-2.json`・`databrew/2017-07-25/service-2.json`・`dataexchange/2017-07-25/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `athena`・`cleanrooms`・`cleanroomsml`・`cloudsearch`・`cloudsearchdomain`・`datapipeline`・`databrew`・`dataexchange` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
