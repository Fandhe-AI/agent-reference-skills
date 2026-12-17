---
name: aws-ml-services
description: >
  AWS (Amazon Web Services) の機械学習・AI サービス。現時点の収録は Amazon Comprehend (comprehend) の API リファレンス全量。operation (DetectEntities・DetectSentiment・DetectPiiEntities・ClassifyDocument・StartEntitiesDetectionJob)、IAM actions 行、boto3・AWS CLI 名、データ型・enum・エラー型 (Entity・PiiEntity・SentimentScore・DocumentClassifierProperties)。他の機械学習・AI 系モデル、IAM アクションのページ、ガイドは未収録。
user-invocable: false
---

# aws-ml-services

AWS (Amazon Web Services) の機械学習・AI サービス向けスキル。**現時点で収録しているのは `comprehend`（Amazon Comprehend）の API リファレンス（85 operation、データ型・enum・エラー型）のみ**。

- 収録済み: `comprehend` の operation（`operations-1.md` と `operations-2.md`）とデータ型・enum・エラー型（`shapes-1.md` と `shapes-2.md`）
- 未収録: `comprehend` 以外の 34 モデル（`forecast`、`forecastquery`、`frauddetector`、`kendra`、`kendra-ranking`、`lex-model-building-service`、`lex-models-v2`、`lex-runtime-service`、`lex-runtime-v2`、`lookoutequipment`、`machine-learning`、`personalize`、`personalize-events`、`personalize-runtime`、`polly`、`qapps`、`qbusiness`、`README.md`、`rekognition`、`sagemaker`、`sagemaker-a2i-runtime`、`sagemaker-edge`、`sagemaker-featurestore-runtime`、`sagemaker-gateway-runtime`、`sagemaker-geospatial`、`sagemaker-inference-router-runtime`、`sagemaker-metrics`、`sagemaker-runtime`、`sagemaker-runtime-http2`、`sagemakerjobruntime`、`sagemakertrainingsessionruntime`、`textract`、`transcribe`、`transcribe-streaming`、`translate`）
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 手書きガイド: 未収録（範囲は未定）

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-ml-services/
  SKILL.md
  LICENSE.md
  references/
    api/
      README.md
      comprehend/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は README の Name 列から `operations-N.md#<小文字アンカー>` を引く（各 operation に HTTP・CLI・boto3・IAM actions の行がある）
- データ型・enum・エラー型は `shapes-N.md` の `### <型名>` で引ける

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amazon Comprehend のエンティティ・PII・感情・構文・言語検出、文書分類、非同期ジョブ、flywheel などの operation（`DetectEntities`・`ClassifyDocument` 等）と IAM アクションを知りたい | api (comprehend) | [references/api/comprehend/README.md](references/api/comprehend/README.md) |
| Amazon Comprehend のデータ型、enum、エラー型（`Entity`・`PiiEntity` 等）を知りたい | api (comprehend) | [references/api/comprehend/README.md](references/api/comprehend/README.md) |

## 他スキルとの使い分け

- 基盤モデル・Bedrock Agents・AgentCore は `aws-bedrock`
- IAM のポリシー・ロールは `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Python からの呼び出しは `aws-sdk-python`
- 分析系サービスは `aws-analytics`
- Google Cloud 側は `gcp-agent-platform-ml`・`gcp-ai-apis`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/comprehend/service/2017-11-27/comprehend-2017-11-27.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_comprehend.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `comprehend/2017-11-27/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `comprehend` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない
- コードブロックは、モデルの protocol から組んだ `http` 要求行（`Generated example (not in the official docs)` 行付き）と Smithy モデル JSON の逐語スニペットのみ

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
