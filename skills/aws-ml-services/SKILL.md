---
name: aws-ml-services
description: >
  AWS (Amazon Web Services) の機械学習・AI サービスの operation・型・enum・エラー型。comprehend・forecast・forecastquery・frauddetector・kendra・kendra-ranking・lex-model-building-service・lex-models-v2・lex-runtime-service・machine-learning・personalize・personalize-events・personalize-runtime。Kendra・Personalize。DetectEntities・CreateAutoPredictor・CreateBot・GetRecommendations・PutEvents・Predict、IAM actions・boto3・AWS CLI 名
user-invocable: false
---

# aws-ml-services

AWS (Amazon Web Services) の機械学習・AI サービス向けスキル。**現時点で収録しているのは `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-model-building-service`・`lex-models-v2`・`lex-runtime-service`・`lex-runtime-v2`・`lookoutequipment`・`machine-learning`・`personalize`・`personalize-events`・`personalize-runtime` の 15 モデル**。

- 全ページ（operation・データ型・enum・エラー型）: `comprehend`（85 operation）・`forecast`（63）・`forecastquery`（2）・`frauddetector`（73）・`kendra`（66）・`kendra-ranking`（9）・`lex-model-building-service`（42）・`lex-models-v2`（107）・`lookoutequipment`（49）・`machine-learning`（28）・`personalize-events`（5）・`personalize-runtime`（3）（件数は README の operation 行数）
- deprecated: `lex-model-building-service`（Lex V1）・`lookoutequipment` は全 operation がモデルで deprecated。サポート終了（Lex V1、`lookoutequipment` は 2026-10-07）は各ページの `## Notes`
- 一部（データ型のみ、operation は未収録）: `lex-runtime-service`・`lex-runtime-v2`・`personalize`（`shapes-1.md`）。Lex V1 のサポート終了の注記は `lex-runtime-service` の `shapes-1.md` の `## Notes`
- 未収録: 残り 20 モデル（`polly` 〜 `translate`。`rekognition`・`sagemaker` 系・`textract` 等）
- 未収録: IAM アクションのページ（`references/iam-actions/`）・手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-ml-services/
  SKILL.md
  LICENSE.md
  references/api/
    README.md                  ← 各 <model>/ にも README.md
    comprehend/                ← operations-1・2, shapes-1・2
    forecast/                  ← operations-1・2, shapes-1
    forecastquery/             ← operations-1, shapes-1
    frauddetector/             ← operations-1・2, shapes-1
    kendra/                    ← operations-1・2, shapes-1・2
    kendra-ranking/            ← operations-1, shapes-1
    lex-model-building-service/ ← operations-1・2, shapes-1
    lex-models-v2/             ← operations-1・2・3, shapes-1・2・3
    lex-runtime-service/       ← shapes-1
    lex-runtime-v2/            ← shapes-1
    lookoutequipment/          ← operations-1・2, shapes-1
    machine-learning/          ← operations-1, shapes-1
    personalize/               ← shapes-1
    personalize-events/        ← operations-1, shapes-1
    personalize-runtime/       ← operations-1, shapes-1
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は README の Name 列から `operations-N.md#<小文字アンカー>` を引く（各 operation に HTTP・CLI・boto3・IAM actions の行がある）
- データ型・enum・エラー型は `shapes-N.md` の `### <型名>` で引ける

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [README](references/api/README.md) |
| Comprehend のエンティティ・PII・感情・文書分類・flywheel などの operation（`DetectEntities` 等）と IAM アクション・型（`Entity` 等） | api (comprehend) | [README](references/api/comprehend/README.md) |
| Forecast の予測子・データセット・forecast・what-if などの operation（`CreateAutoPredictor` 等）と IAM アクション・型（`Schema` 等） | api (forecast) | [README](references/api/forecast/README.md) |
| Forecast Query Service の operation（`QueryForecast`・`QueryWhatIfForecast`）と IAM アクション・型（`DataPoint` 等） | api (forecastquery) | [README](references/api/forecastquery/README.md) |
| Fraud Detector の operation（`GetEventPrediction`・`PutDetector` 等）と IAM アクション・型（`Rule` 等） | api (frauddetector) | [README](references/api/frauddetector/README.md) |
| Kendra（`kendra`）の index・data source・検索などの operation（`Query`・`Retrieve` 等）と IAM アクション・型（`QueryResultItem` 等） | api (kendra) | [README](references/api/kendra/README.md) |
| Kendra Intelligent Ranking の operation（`Rescore` 等）と IAM アクション・型（`Document` 等） | api (kendra-ranking) | [README](references/api/kendra-ranking/README.md) |
| Lex V1（`lex-model-building-service`）の bot・intent・slot type・V2 移行の operation（`PutBot`・`StartMigration` 等。全 operation がモデルで deprecated）と IAM アクション・型（`Intent` 等） | api (lex-model-building-service) | [README](references/api/lex-model-building-service/README.md) |
| Lex Model Building V2（`lex-models-v2`）の bot・locale・alias・intent・slot の operation（`CreateBot`・`BuildBotLocale` 等）と IAM アクション・型（`BotSummary` 等） | api (lex-models-v2) | [README](references/api/lex-models-v2/README.md) |
| Lex Runtime Service（`lex-runtime-service`）の型（`ResponseCard` 等。operation は未収録）、Lex V1 のサポート終了の注記 | api (lex-runtime-service) | [README](references/api/lex-runtime-service/README.md) |
| Lex Runtime V2（`lex-runtime-v2`）の型（`Intent`・`SessionState` 等。operation は未収録） | api (lex-runtime-v2) | [README](references/api/lex-runtime-v2/README.md) |
| Lookout for Equipment（`lookoutequipment`）の dataset・モデル・推論 scheduler・label の operation（`CreateInferenceScheduler`・`StartDataIngestionJob` 等。サポート終了で全 operation が deprecated）と IAM アクション・型 | api (lookoutequipment) | [README](references/api/lookoutequipment/README.md) |
| Machine Learning（`machine-learning`）の MLModel・DataSource・Evaluation の operation（`CreateMLModel`・`Predict` 等）と IAM アクション・型（`MLModel`・`DataSource` 等） | api (machine-learning) | [README](references/api/machine-learning/README.md) |
| Personalize（`personalize`）の型（`Campaign` 等。operation は未収録） | api (personalize) | [README](references/api/personalize/README.md) |
| Personalize Events（`personalize-events`）のイベント・item・user・action 投入の operation（`PutEvents` 等）と IAM アクション・型（`Event` 等） | api (personalize-events) | [README](references/api/personalize-events/README.md) |
| Personalize Runtime（`personalize-runtime`）の推薦・再ランキングの operation（`GetRecommendations` 等）と IAM アクション・型（`PredictedItem` 等） | api (personalize-runtime) | [README](references/api/personalize-runtime/README.md) |

## 他スキルとの使い分け

- 基盤モデル・Bedrock Agents・AgentCore は `aws-bedrock`
- IAM のポリシー・ロールは `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Python からの呼び出しは `aws-sdk-python`
- 分析系サービスは `aws-analytics`
- Google Cloud 側は `gcp-agent-platform-ml`・`gcp-ai-apis`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`comprehend` 2017-11-27・`forecast` 2018-06-26・`forecastquery` 2018-06-26・`frauddetector` 2019-11-15・`kendra` 2019-02-03・`kendra-ranking` 2022-10-19・`lex-model-building-service` 2017-04-19・`lex-models-v2` 2020-08-07・`lookoutequipment` 2020-12-15・`machine-learning` 2014-12-12・`personalize` 2018-05-22・`personalize-events` 2018-03-22・`personalize-runtime` 2018-05-22）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`docs.aws.amazon.com/service-authorization/latest/reference/`、`list_comprehend.html`、`list_forecast.html`、`list_frauddetector.html`、`list_kendra.html`、`list_kendra-ranking.html`、`list_lex.html`、`list_lex-v2.html`、`list_lookoutequipment.html`、`list_machinelearning.html`、`list_personalize.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- Lex V1 のサポート終了（`lex-model-building-service`・`lex-runtime-service` の `## Notes`）: Amazon Connect Customer Administrator Guide の "Add an Amazon Lex bot to Connect Customer"（`https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html`）、取得 2026-12-17（CC BY-SA 4.0）。`lex-runtime-service` は SAR の `list_lex.html`（取得 2026-12-18）も引く
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<service>/<version>/service-2.json`（`comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lexv2-models`・`lookoutequipment`・`machinelearning`・`personalize-events`・`personalize-runtime`、版は上記と同じ）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lexv2-models`・`machinelearning`・`personalize-events`・`personalize-runtime` ページに載るコマンドのみ（`lex-models`・`lookoutequipment` の operation は載っていない）
- `lex-runtime-service` 2016-11-28・`lex-runtime-v2` 2020-08-07・`personalize`（上記の版）: Smithy モデルのみ（上記と同じ pin。型のページだけ）

全文と帰属表示は [LICENSE.md](LICENSE.md)。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と、`lex-model-building-service`・`lex-runtime-service` の `## Notes` の Lex V1 サポート終了の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない
- コードブロックは、モデルの protocol または `http` trait から組んだ要求行（`Generated example (not in the official docs)` 行付き）と Smithy モデル JSON の逐語スニペットのみ

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
