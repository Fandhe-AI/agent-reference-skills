---
name: aws-ml-services
description: >
  AWS (Amazon Web Services) の機械学習・AI サービスの operation・データ型・enum・エラー型。comprehend・forecast・forecastquery・frauddetector・kendra・kendra-ranking・lex-model-building-service・lex-models-v2・lex-runtime-service・personalize・polly・qapps。Polly・Q Apps。DetectEntities・CreateAutoPredictor・GetEventPrediction・Rescore・Query・PutBot・CreateBot・SynthesizeSpeech、Entity・QueryResultItem・DialogAction、IAM actions・boto3・AWS CLI 名
user-invocable: false
---

# aws-ml-services

AWS (Amazon Web Services) の機械学習・AI サービス向けスキル。**現時点で収録しているのは `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-model-building-service`・`lex-models-v2`・`lex-runtime-service`・`lex-runtime-v2`・`lookoutequipment`・`machine-learning`・`personalize`・`personalize-runtime`・`polly`・`qapps` の 16 モデル**。

- 収録済み（operation・データ型・enum・エラー型の全ページ）: `comprehend`（85 operation）・`forecast`（63）・`forecastquery`（2）・`frauddetector`（73）・`kendra`（66）・`kendra-ranking`（9）・`lex-model-building-service`（42）・`lex-models-v2`（107）・`lookoutequipment`（49）・`machine-learning`（28）・`personalize`（71）・`personalize-runtime`（3）・`polly`（16）
- deprecated: `lex-model-building-service`（Lex V1）と `lookoutequipment` は全 operation がモデルで deprecated。Lex V1 のサポート終了と `lookoutequipment` の 2026-10-07 のサポート終了は各ページの `## Notes`
- 一部: `lex-runtime-service`・`lex-runtime-v2`・`qapps`（`QApps`）はデータ型のみ（operation は未収録）。Lex V1 のサポート終了の注記は `lex-runtime-service` の `shapes-1.md` の `## Notes`
- 未収録: 残り 19 モデル（`personalize-events`・`qbusiness` 〜 `translate`。`rekognition`・`sagemaker` 系・`textract` 等）
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 手書きガイド: 未収録（範囲は未定）

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-ml-services/
  SKILL.md
  LICENSE.md
  references/api/
    README.md
    <model>/README.md          ← 各モデルの索引
    <model>/operations-N.md    ← operation（データ型のみのモデルには無い）
    <model>/shapes-N.md        ← データ型・enum・エラー型
```

`<model>` は上記 16 モデル。`samples/`・`scripts/` は無い。

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md で目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は README の Name 列から `operations-N.md#<小文字アンカー>` を引く（各 operation に HTTP・CLI・boto3・IAM actions の行）
- データ型・enum・エラー型は `shapes-N.md` の `### <型名>` で引ける

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amazon Comprehend の operation（`DetectEntities` 等）と IAM アクション、データ型（`Entity` 等） | api (comprehend) | [references/api/comprehend/README.md](references/api/comprehend/README.md) |
| Amazon Forecast の operation（`CreateAutoPredictor`・`CreateForecast` 等）と IAM アクション、データ型（`Schema` 等） | api (forecast) | [references/api/forecast/README.md](references/api/forecast/README.md) |
| Amazon Forecast Query Service の operation（`QueryForecast` 等）と IAM アクション、データ型（`DataPoint` 等） | api (forecastquery) | [references/api/forecastquery/README.md](references/api/forecastquery/README.md) |
| Amazon Fraud Detector の operation（`GetEventPrediction`・`PutDetector` 等）と IAM アクション、データ型（`Rule`・`Model` 等） | api (frauddetector) | [references/api/frauddetector/README.md](references/api/frauddetector/README.md) |
| Amazon Kendra の index・data source・検索の operation（`Query`・`Retrieve`・`CreateIndex` 等）と IAM アクション、データ型（`QueryResultItem` 等） | api (kendra) | [references/api/kendra/README.md](references/api/kendra/README.md) |
| Amazon Kendra Intelligent Ranking の operation（`Rescore` 等）と IAM アクション、データ型（`Document` 等） | api (kendra-ranking) | [references/api/kendra-ranking/README.md](references/api/kendra-ranking/README.md) |
| Amazon Lex V1 の bot・intent・slot type・V2 移行の operation（`PutBot`・`GetBot`・`StartMigration` 等。全 deprecated）と IAM アクション、データ型（`Intent` 等） | api (lex-model-building-service) | [references/api/lex-model-building-service/README.md](references/api/lex-model-building-service/README.md) |
| Amazon Lex Model Building V2 の bot・locale・intent・slot の operation（`CreateBot`・`BuildBotLocale` 等）と IAM アクション、データ型（`BotSummary` 等） | api (lex-models-v2) | [references/api/lex-models-v2/README.md](references/api/lex-models-v2/README.md) |
| Amazon Lex Runtime Service のデータ型・enum・エラー型（`DialogAction`・`ResponseCard` 等。operation は未収録）、Lex V1 のサポート終了の注記 | api (lex-runtime-service) | [references/api/lex-runtime-service/README.md](references/api/lex-runtime-service/README.md) |
| Amazon Lex Runtime V2 のデータ型・enum・エラー型（`DialogAction`・`Intent`・`SessionState`・`ImageResponseCard` 等。operation は未収録） | api (lex-runtime-v2) | [references/api/lex-runtime-v2/README.md](references/api/lex-runtime-v2/README.md) |
| Amazon Lookout for Equipment の operation（`CreateInferenceScheduler` 等。全 deprecated）と IAM アクション、データ型 | api (lookoutequipment) | [references/api/lookoutequipment/README.md](references/api/lookoutequipment/README.md) |
| Amazon Machine Learning の operation（`CreateMLModel`・`Predict` 等）と IAM アクション、データ型（`MLModel` 等） | api (machine-learning) | [references/api/machine-learning/README.md](references/api/machine-learning/README.md) |
| Amazon Personalize の operation（`CreateCampaign`・`CreateSolutionVersion`・`CreateBatchInferenceJob` 等）と IAM アクション、データ型（`Campaign` 等） | api (personalize) | [references/api/personalize/README.md](references/api/personalize/README.md) |
| Amazon Personalize Runtime の推薦・再ランキングの operation（`GetRecommendations` 等）と IAM アクション、データ型（`PredictedItem` 等） | api (personalize-runtime) | [references/api/personalize-runtime/README.md](references/api/personalize-runtime/README.md) |
| Amazon Polly の operation（`SynthesizeSpeech`・`StartSpeechSynthesisTask`・`PutLexicon` 等）と IAM アクション、データ型・enum・エラー型 | api (polly) | [references/api/polly/README.md](references/api/polly/README.md) |
| Amazon Q Apps（`qapps`）のデータ型（`AppDefinition`・`Card`・`LibraryItemMember` 等。operation は未収録） | api (qapps) | [references/api/qapps/README.md](references/api/qapps/README.md) |

## 他スキルとの使い分け

- 基盤モデル・Bedrock Agents・AgentCore は `aws-bedrock`
- IAM のポリシー・ロールは `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Python からの呼び出しは `aws-sdk-python`
- 分析系サービスは `aws-analytics`
- Google Cloud 側は `gcp-agent-platform-ml`・`gcp-ai-apis`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`comprehend` 2017-11-27・`forecast` 2018-06-26・`forecastquery` 2018-06-26・`frauddetector` 2019-11-15・`kendra` 2019-02-03・`kendra-ranking` 2022-10-19・`lex-model-building-service` 2017-04-19・`lex-models-v2` 2020-08-07・`lookoutequipment` 2020-12-15・`machine-learning` 2014-12-12・`personalize` 2018-05-22・`personalize-runtime` 2018-05-22・`polly` 2016-06-10）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_comprehend.html`、`list_forecast.html`、`list_frauddetector.html`、`list_kendra.html`、`list_kendra-ranking.html`、`list_lex.html`、`list_lex-v2.html`、`list_lookoutequipment.html`、`list_machinelearning.html`、`list_personalize.html`、`list_polly.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- Lex V1 のサポート終了（`lex-model-building-service`・`lex-runtime-service` の `## Notes`）: Amazon Connect Customer Administrator Guide の "Add an Amazon Lex bot to Connect Customer"（`https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html`）、取得 2026-12-17（CC BY-SA 4.0）。`lex-runtime-service` は SAR の `list_lex.html`（取得 2026-12-18）も引く
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<service>/<version>/service-2.json`（`comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lexv2-models`・`lookoutequipment`・`machinelearning`・`personalize`・`personalize-runtime`・`polly`、版は上記と同じ）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lexv2-models`・`machinelearning`・`personalize`・`personalize-runtime`・`polly` ページに載るコマンドのみ（`lex-models`・`lookoutequipment` の operation は載っていない）
- `lex-runtime-service` 2016-11-28・`lex-runtime-v2` 2020-08-07・`qapps` 2023-11-27: Smithy モデルのみ（上記と同じ pin。型のページだけ）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と、`lex-model-building-service`・`lex-runtime-service` の `## Notes` の Lex V1 サポート終了の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない
- コードブロックは、モデルの protocol または `http` trait から組んだ要求行（`Generated example (not in the official docs)` 行付き）と Smithy モデル JSON の逐語スニペットのみ

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
