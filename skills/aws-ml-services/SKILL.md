---
name: aws-ml-services
description: >
  AWS (Amazon Web Services) の機械学習・AI サービスの operation・データ型・enum・エラー型。comprehend・forecast・forecastquery・frauddetector・kendra・kendra-ranking・lex-model-building-service・lex-models-v2・lex-runtime-service・transcribe・translate。Amazon Comprehend・Kendra・Transcribe・Translate。DetectEntities・CreateAutoPredictor・Rescore・PutBot・StartTranscriptionJob・TranslateText、Entity・DialogAction、IAM actions・boto3・AWS CLI 名
user-invocable: false
---

# aws-ml-services

AWS (Amazon Web Services) の機械学習・AI サービス向けスキル。**現時点で収録しているのは `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-model-building-service`・`lex-models-v2`・`lex-runtime-service`・`lex-runtime-v2`・`lookoutequipment`・`machine-learning`・`personalize`・`personalize-events`・`personalize-runtime`・`polly`・`qapps`・`qbusiness`・`rekognition`・`sagemaker-a2i-runtime`・`sagemaker-edge`・`sagemaker-featurestore-runtime`・`sagemaker-gateway-runtime`・`sagemaker`・`sagemakerjobruntime`・`sagemakertrainingsessionruntime`・`textract`・`transcribe`・`transcribe-streaming`・`translate` を含む 35 モデル**。

- 収録済み: `lex-model-building-service`（Amazon Lex Model Building Service = Lex V1、42 operation）の operation・データ型・enum・エラー型（全ページ）。全 operation がモデルで deprecated。Lex V1 のサポート終了は各ページの `## Notes`
- 収録済み（operation・データ型・enum・エラー型の全ページ）: `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`machine-learning`・`personalize-events`・`personalize-runtime`・`personalize`・`qapps`・`rekognition`・`sagemaker-a2i-runtime`・`sagemaker-featurestore-runtime`・`textract`
- 収録済み: `lex-models-v2`（Amazon Lex Model Building V2、107 operation）の全ページ
- 収録済み: `lookoutequipment`（Amazon Lookout for Equipment、49 operation）。全 operation がモデルで deprecated。2026-10-07 のサポート終了は各 operations ページの `## Notes`
- 収録済み: `lex-runtime-v2`（Amazon Lex Runtime V2、6 operation）・`qbusiness`（Amazon Q Business、83 operation）の operation・データ型・enum・エラー型（全ページ）
- 収録済み: `lex-runtime-service`（Amazon Lex Runtime Service、5 operation）の operation・データ型・enum・エラー型（全ページ）。Lex V1 のサポート終了の注記は `operations-1.md` と `shapes-1.md` の `## Notes`
- 収録済み: `polly`（Amazon Polly、16 operation）の operation・データ型・enum・エラー型（全ページ）。`StartSpeechSynthesisStream` は CLI 未掲載で boto3 にメソッドが無い旨を `operations-1.md` の `## Notes` に記載
- 収録済み: `sagemaker-edge`（Amazon Sagemaker Edge Manager、3 operation）の operation・データ型・enum・エラー型（全ページ）。IAM アクションの一部は SAR の actions 表から補った旨を `operations-1.md` の `## Notes` に記載
- 収録済み: `sagemaker-gateway-runtime`（Amazon SageMaker Gateway Runtime、2 operation）の operation・データ型・エラー型（全ページ）
- 収録済み: `sagemaker-geospatial`（19 operation）
- 収録済み: `sagemaker-inference-router-runtime`（2 operation）・`sagemaker-metrics`（2）・`sagemaker-runtime`（3）・`sagemaker-runtime-http2`（1 operation）の全ページ（注記は各 `## Notes`）
- 収録済み: `sagemaker`（453 operation）の全ページ（`operations-1.md`〜`operations-9.md`、`shapes-1.md`〜`shapes-12.md`）
- 収録済み: `sagemakerjobruntime`（Sagemaker Job Runtime Service、4 operation）の operation・データ型・エラー型（全ページ）
- 収録済み: `sagemakertrainingsessionruntime`（SageMaker Training Session Runtime、6 operation）の operation・データ型・エラー型（全ページ）
- 収録済み: `transcribe-streaming`（Amazon Transcribe Streaming Service、5 operation）の operation・データ型・enum・エラー型（全ページ）。CLI 未掲載で boto3 のクライアントが無い旨を `operations-1.md` の `## Notes` に記載
- 収録済み: `transcribe`（Amazon Transcribe Service、45 operation）・`translate`（Amazon Translate、19 operation）の operation・データ型・enum・エラー型（全ページ）
- 一部: `references/iam-actions/` は `comprehend.md`（Amazon Comprehend の 85 actions）のみ。他サービスは未収録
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
      forecast/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      forecastquery/
        README.md
        operations-1.md
        shapes-1.md
      frauddetector/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      kendra/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
      kendra-ranking/
        README.md
        operations-1.md
        shapes-1.md
      lex-model-building-service/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      lex-models-v2/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
      lex-runtime-service/
        README.md
        operations-1.md
        shapes-1.md
      lex-runtime-v2/
        README.md
        operations-1.md
        shapes-1.md
      lookoutequipment/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      machine-learning/
        README.md
        operations-1.md
        shapes-1.md
      personalize/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      personalize-events/
        README.md
        operations-1.md
        shapes-1.md
      personalize-runtime/
        README.md
        operations-1.md
        shapes-1.md
      polly/
        README.md
        operations-1.md
        shapes-1.md
      qapps/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      qbusiness/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
      rekognition/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
        shapes-2.md
      sagemaker-a2i-runtime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-edge/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-featurestore-runtime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-gateway-runtime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-geospatial/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-inference-router-runtime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-metrics/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-runtime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker-runtime-http2/
        README.md
        operations-1.md
        shapes-1.md
      sagemakerjobruntime/
        README.md
        operations-1.md
        shapes-1.md
      sagemakertrainingsessionruntime/
        README.md
        operations-1.md
        shapes-1.md
      sagemaker/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        operations-4.md
        operations-5.md
        operations-6.md
        operations-7.md
        operations-8.md
        operations-9.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
        shapes-4.md
        shapes-5.md
        shapes-6.md
        shapes-7.md
        shapes-8.md
        shapes-9.md
        shapes-10.md
        shapes-11.md
        shapes-12.md
      textract/
        README.md
        operations-1.md
        shapes-1.md
      transcribe/
        README.md
        operations-1.md
        shapes-1.md
      transcribe-streaming/
        README.md
        operations-1.md
        shapes-1.md
      translate/
        README.md
        operations-1.md
        shapes-1.md
    iam-actions/
      README.md
      comprehend.md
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
- IAM アクション・リソース型 ARN・condition key は `references/iam-actions/`（現在は Comprehend のみ。README の Name 列から引く）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amazon Comprehend のエンティティ・PII・感情・構文・言語検出、文書分類、非同期ジョブ、flywheel などの operation（`DetectEntities`・`ClassifyDocument` 等）と IAM アクション、データ型、enum、エラー型（`Entity`・`PiiEntity` 等） | api (comprehend) | [references/api/comprehend/README.md](references/api/comprehend/README.md) |
| Amazon Forecast の予測子・データセット・インポート・forecast・export・what-if・monitor などの operation（`CreateAutoPredictor`・`CreateForecast`・`CreateDatasetImportJob` 等）と IAM アクション、データ型、enum、エラー型（`Schema`・`FeaturizationConfig`・`PredictorSummary` 等） | api (forecast) | [references/api/forecast/README.md](references/api/forecast/README.md) |
| Amazon Forecast Query Service の operation（`QueryForecast`・`QueryWhatIfForecast`）と IAM アクション、データ型（`DataPoint`・`Forecast` 等） | api (forecastquery) | [references/api/forecastquery/README.md](references/api/forecastquery/README.md) |
| Amazon Fraud Detector の operation（`GetEventPrediction`・`PutDetector`・`CreateModelVersion`・`SendEvent` 等）と IAM アクション、データ型、enum、エラー型（`Rule`・`Model`・`ModelScores`・`RuleResult` 等） | api (frauddetector) | [references/api/frauddetector/README.md](references/api/frauddetector/README.md) |
| Amazon Kendra（`kendra`）の index・data source・文書投入・検索などの operation（`Query`・`Retrieve`・`BatchPutDocument`・`CreateIndex` 等）と IAM アクション、データ型、enum、エラー型（`QueryResultItem`・`DataSourceConfiguration`・`AttributeFilter` 等） | api (kendra) | [references/api/kendra/README.md](references/api/kendra/README.md) |
| Amazon Kendra Intelligent Ranking の operation（`Rescore`・`CreateRescoreExecutionPlan` 等）と IAM アクション、データ型、enum、エラー型（`Document`・`RescoreResultItem` 等） | api (kendra-ranking) | [references/api/kendra-ranking/README.md](references/api/kendra-ranking/README.md) |
| Amazon Lex V1（`lex-model-building-service`）の bot・intent・slot type・alias・import / export・V2 移行の operation（`PutBot`・`GetBot`・`PutIntent`・`StartMigration` 等。全 operation がモデルで deprecated）と IAM アクション、データ型・enum・エラー型（`Intent`・`Slot`・`BotMetadata` 等） | api (lex-model-building-service) | [references/api/lex-model-building-service/README.md](references/api/lex-model-building-service/README.md) |
| Amazon Lex Model Building V2（`lex-models-v2`）の bot・locale・alias・intent・slot・custom vocabulary・export の operation（`CreateBot`・`BuildBotLocale`・`CreateIntent`・`DescribeBot` 等）と IAM アクション、データ型・enum・エラー型（`BotSummary`・`DialogAction`・`ConditionalSpecification` 等） | api (lex-models-v2) | [references/api/lex-models-v2/README.md](references/api/lex-models-v2/README.md) |
| Amazon Lex Runtime Service（`lex-runtime-service`）の会話・セッションの operation（`PostText`・`PostContent`・`PutSession`・`GetSession` 等）と IAM アクション、データ型・enum・エラー型（`DialogAction`・`ResponseCard` 等）、Lex V1 のサポート終了の注記 | api (lex-runtime-service) | [references/api/lex-runtime-service/README.md](references/api/lex-runtime-service/README.md) |
| Amazon Lex Runtime V2（`lex-runtime-v2`）の会話・セッションの operation（`RecognizeText`・`RecognizeUtterance`・`StartConversation`・`PutSession` 等）と IAM アクション、データ型・enum・エラー型（`DialogAction`・`Intent`・`Interpretation`・`SessionState`・`ImageResponseCard` 等） | api (lex-runtime-v2) | [references/api/lex-runtime-v2/README.md](references/api/lex-runtime-v2/README.md) |
| Amazon Lookout for Equipment（`lookoutequipment`）の dataset・データ取り込み・モデル・推論 / 再学習 scheduler・label の operation（`CreateInferenceScheduler`・`StartDataIngestionJob`・`ListInferenceEvents`・`DescribeModelVersion` 等。サポート終了で全 operation が deprecated）と IAM アクション、データ型、enum、エラー型 | api (lookoutequipment) | [references/api/lookoutequipment/README.md](references/api/lookoutequipment/README.md) |
| Amazon Machine Learning（`machine-learning`）の MLModel・DataSource・Evaluation の operation（`CreateMLModel`・`Predict` 等）と IAM アクション、データ型、enum、エラー型（`MLModel`・`DataSource` 等） | api (machine-learning) | [references/api/machine-learning/README.md](references/api/machine-learning/README.md) |
| Amazon Personalize（`personalize`）の dataset・solution・campaign・batch job・recommender などの operation（`CreateCampaign`・`CreateSolutionVersion`・`CreateBatchInferenceJob` 等）と IAM アクション、データ型、enum、エラー型（`Campaign` 等） | api (personalize) | [references/api/personalize/README.md](references/api/personalize/README.md) |
| Amazon Personalize Events（`personalize-events`）のイベント・item・user・action の記録 operation（`PutEvents`・`PutItems`・`PutUsers`・`PutActions` 等）と IAM アクション、データ型、エラー型（`Event`・`Item`・`User` 等） | api (personalize-events) | [references/api/personalize-events/README.md](references/api/personalize-events/README.md) |
| Amazon Personalize Runtime（`personalize-runtime`）の推薦・再ランキングの operation（`GetRecommendations` 等）と IAM アクション、データ型、enum、エラー型（`PredictedItem` 等） | api (personalize-runtime) | [references/api/personalize-runtime/README.md](references/api/personalize-runtime/README.md) |
| Amazon Polly（`polly`）の音声合成・lexicon・音声一覧の operation（`SynthesizeSpeech`・`StartSpeechSynthesisTask`・`PutLexicon`・`DescribeVoices` 等）と IAM アクション、データ型・enum・エラー型（`Voice`・`Lexicon`・`Engine`・`OutputFormat` 等） | api (polly) | [references/api/polly/README.md](references/api/polly/README.md) |
| Amazon Q Apps（`qapps`）の Q App・library item・session の operation（`CreateQApp`・`ListLibraryItems`・`StartQAppSession` 等）と IAM アクション、データ型・enum・エラー型（`AppDefinition`・`Card`・`LibraryItemMember` 等） | api (qapps) | [references/api/qapps/README.md](references/api/qapps/README.md) |
| Amazon Q Business（`qbusiness`）の application・retriever・plugin・data source・チャット・検索の operation（`Chat`・`ChatSync`・`CreateApplication`・`SearchRelevantContent` 等）と IAM アクション、データ型・enum・エラー型（`Application`・`Plugin`・`Retriever`・`ActionConfiguration` 等） | api (qbusiness) | [references/api/qbusiness/README.md](references/api/qbusiness/README.md) |
| Amazon Rekognition（`rekognition`）の画像分析・collection・Custom Labels・動画結果取得の operation（`DetectLabels`・`DetectFaces`・`CompareFaces`・`CreateCollection` 等）と IAM アクション、データ型・enum・エラー型（`Label`・`Face`・`BoundingBox`・`ModerationLabel`・`CustomLabel` 等） | api (rekognition) | [references/api/rekognition/README.md](references/api/rekognition/README.md) |
| Amazon Augmented AI Runtime（`sagemaker-a2i-runtime`）の human loop の operation（`StartHumanLoop`・`DescribeHumanLoop`・`ListHumanLoops`・`StopHumanLoop`・`DeleteHumanLoop`）と IAM アクション、データ型・enum・エラー型（`HumanLoopInput`・`HumanLoopSummary` 等） | api (sagemaker-a2i-runtime) | [references/api/sagemaker-a2i-runtime/README.md](references/api/sagemaker-a2i-runtime/README.md) |
| Amazon Sagemaker Edge Manager（`sagemaker-edge`）の edge デバイス側の operation（`GetDeployments`・`GetDeviceRegistration`・`SendHeartbeat`）と IAM アクション、データ型・enum・エラー型（`EdgeDeployment`・`Model` 等） | api (sagemaker-edge) | [references/api/sagemaker-edge/README.md](references/api/sagemaker-edge/README.md) |
| Amazon SageMaker Feature Store Runtime（`sagemaker-featurestore-runtime`）の online store のレコード操作（`PutRecord`・`GetRecord`・`BatchGetRecord`・`BatchWriteRecord`・`DeleteRecord`・`ListRecords`・`UpdateRecord`）と IAM アクション、データ型・enum・エラー型（`FeatureValue`・`TtlDuration` 等） | api (sagemaker-featurestore-runtime) | [references/api/sagemaker-featurestore-runtime/README.md](references/api/sagemaker-featurestore-runtime/README.md) |
| Amazon SageMaker Gateway Runtime（`sagemaker-gateway-runtime`）の推論の operation（非 streaming の `InvokeGlobalInferenceGateway`、streaming の `InvokeGlobalInferenceGatewayWithResponseStream`）と IAM アクション、データ型・エラー型（`ResponseStream`・`PayloadPart` 等） | api (sagemaker-gateway-runtime) | [references/api/sagemaker-gateway-runtime/README.md](references/api/sagemaker-gateway-runtime/README.md) |
| SageMaker geospatial（`sagemaker-geospatial`）の operation（`StartEarthObservationJob` 等） | api (sagemaker-geospatial) | [references/api/sagemaker-geospatial/README.md](references/api/sagemaker-geospatial/README.md) |
| SageMaker Inference Router Runtime（`sagemaker-inference-router-runtime`）の operation | api (sagemaker-inference-router-runtime) | [references/api/sagemaker-inference-router-runtime/README.md](references/api/sagemaker-inference-router-runtime/README.md) |
| SageMaker Metrics（`sagemaker-metrics`）の operation（`BatchPutMetrics` 等） | api (sagemaker-metrics) | [references/api/sagemaker-metrics/README.md](references/api/sagemaker-metrics/README.md) |
| SageMaker Runtime（`sagemaker-runtime`）の operation（`InvokeEndpoint` 等） | api (sagemaker-runtime) | [references/api/sagemaker-runtime/README.md](references/api/sagemaker-runtime/README.md) |
| SageMaker Runtime HTTP2（`sagemaker-runtime-http2`）の operation | api (sagemaker-runtime-http2) | [references/api/sagemaker-runtime-http2/README.md](references/api/sagemaker-runtime-http2/README.md) |
| SageMaker（`sagemaker`）の operation（`operations-1.md`〜`operations-9.md`。Add / Create 系から Delete・Describe・List・Search・Start / Stop・Update 系の順。`operations-9.md` は `UpdateHub`〜`UpdateWorkteam`）と、データ型（`shapes-1.md`〜`shapes-12.md`）。operation 名は README の Name 列から引く | api (sagemaker) | [references/api/sagemaker/README.md](references/api/sagemaker/README.md) |
| Sagemaker Job Runtime Service（`sagemakerjobruntime`）の job 実行中の推論・rollout・reward 更新の operation（`Sample`・`SampleWithResponseStream`・`CompleteRollout`・`UpdateReward`）と IAM アクション、データ型・エラー型 | api (sagemakerjobruntime) | [references/api/sagemakerjobruntime/README.md](references/api/sagemakerjobruntime/README.md) |
| SageMaker Training Session Runtime（`sagemakertrainingsessionruntime`）の training session の operation（`ExecuteTrainingOperation`・`ExecuteSamplingOperation`・`GetTrainingOperationResult`・`SampleTrainingSession` 等）と IAM アクション、データ型・エラー型 | api (sagemakertrainingsessionruntime) | [references/api/sagemakertrainingsessionruntime/README.md](references/api/sagemakertrainingsessionruntime/README.md) |
| Amazon Textract（`textract`）の文書解析・テキスト検出・経費・ID・lending・adapter・blueprint の operation（`AnalyzeDocument`・`AnalyzeExpense`・`StartDocumentAnalysis`・`GetDocumentTextDetection`・`CreateAdapter`・`CreateBlueprint` 等）と IAM アクション、データ型・enum・エラー型（`Block`・`Document`・`ExpenseDocument`・`Adapter` 等） | api (textract) | [references/api/textract/README.md](references/api/textract/README.md) |
| Amazon Transcribe Streaming Service（`transcribe-streaming`）のストリーミング文字起こし・通話分析・医療・HealthScribe の operation（`StartStreamTranscription`・`StartCallAnalyticsStreamTranscription`・`StartMedicalStreamTranscription`・`StartMedicalScribeStream`・`GetMedicalScribeStream`）と IAM アクション、データ型・enum・エラー型（`TranscriptEvent`・`Result`・`Entity`・`AudioStream` 等） | api (transcribe-streaming) | [references/api/transcribe-streaming/README.md](references/api/transcribe-streaming/README.md) |
| Amazon Transcribe Service（`transcribe`）のバッチ文字起こし・通話分析・医療・語彙の operation（`StartTranscriptionJob`・`StartCallAnalyticsJob`・`CreateVocabulary`）と IAM アクション、データ型・enum・エラー型 | api (transcribe) | [references/api/transcribe/README.md](references/api/transcribe/README.md) |
| Amazon Translate（`translate`）の翻訳・用語集・並列データの operation（`TranslateText`・`TranslateDocument`・`StartTextTranslationJob`・`ImportTerminology`・`CreateParallelData`）と IAM アクション、データ型・enum・エラー型 | api (translate) | [references/api/translate/README.md](references/api/translate/README.md) |
| Amazon Comprehend の IAM アクション（アクセスレベル・リソース型・ARN・condition key・operation との対応） | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- 基盤モデル・Bedrock Agents・AgentCore は `aws-bedrock`
- IAM のポリシー・ロールは `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Python からの呼び出しは `aws-sdk-python`
- 分析系サービスは `aws-analytics`
- Google Cloud 側は `gcp-agent-platform-ml`・`gcp-ai-apis`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`comprehend` 2017-11-27・`forecast` 2018-06-26・`forecastquery` 2018-06-26・`frauddetector` 2019-11-15・`kendra` 2019-02-03・`kendra-ranking` 2022-10-19・`lex-model-building-service` 2017-04-19・`lex-models-v2` 2020-08-07・`lex-runtime-v2` 2020-08-07・`lookoutequipment` 2020-12-15・`machine-learning` 2014-12-12・`personalize` 2018-05-22・`personalize-events` 2018-03-22・`personalize-runtime` 2018-05-22・`polly` 2016-06-10・`qapps` 2023-11-27・`qbusiness` 2023-11-27・`rekognition` 2016-06-27・`sagemaker-a2i-runtime` 2019-11-07・`sagemaker-edge` 2020-09-23・`sagemaker-featurestore-runtime` 2020-07-01・`sagemaker-gateway-runtime` 2026-10-01・`sagemaker` 2017-07-24・`sagemaker-geospatial` 2020-05-27・`sagemaker-inference-router-runtime` 2026-01-01・`sagemaker-metrics` 2022-09-30・`sagemaker-runtime` 2017-05-13・`sagemaker-runtime-http2` 2025-10-01・`sagemakerjobruntime` 2026-02-01・`sagemakertrainingsessionruntime` 2025-02-10・`textract` 2018-06-27・`transcribe` 2017-10-26・`transcribe-streaming` 2017-10-26・`translate` 2017-07-01）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_comprehend.html`、`list_forecast.html`、`list_frauddetector.html`、`list_kendra.html`、`list_kendra-ranking.html`、`list_lex.html`、`list_lex-v2.html`、`list_lookoutequipment.html`、`list_machinelearning.html`、`list_personalize.html`、`list_rekognition.html`、`list_sagemaker.html`、`list_sagemaker-geospatial.html`、`list_polly.html`、`list_qapps.html`、`list_qbusiness.html`、`list_textract.html`、`list_transcribe.html`、`list_translate.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- Lex V1 のサポート終了（`lex-model-building-service`・`lex-runtime-service` の `## Notes`）: Amazon Connect Customer Administrator Guide の "Add an Amazon Lex bot to Connect Customer"（`https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html`）、取得 2026-12-17（CC BY-SA 4.0）。`lex-runtime-service` は SAR の `list_lex.html`（取得 2026-12-18）も引く
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<service>/<version>/service-2.json`（`comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lex-runtime`・`lexv2-models`・`lexv2-runtime`・`lookoutequipment`・`machinelearning`・`personalize`・`personalize-events`・`personalize-runtime`・`polly`・`qapps`・`qbusiness`・`rekognition`・`sagemaker-a2i-runtime`・`sagemaker-edge`・`sagemaker-featurestore-runtime`・`sagemaker-gateway-runtime`・`sagemaker`・`sagemaker-geospatial`・`sagemaker-inference-router-runtime`・`sagemaker-metrics`・`sagemaker-runtime`・`sagemakerjobruntime`・`sagemakertrainingsessionruntime`・`textract`・`transcribe`・`translate`、版は上記と同じ。http2 と `transcribe-streaming` は client 無し）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `comprehend`・`forecast`・`forecastquery`・`frauddetector`・`kendra`・`kendra-ranking`・`lex-models`・`lex-runtime`・`lexv2-models`・`lexv2-runtime`・`machinelearning`・`personalize`・`personalize-events`・`personalize-runtime`・`polly`・`qapps`・`qbusiness`・`rekognition`・`sagemaker-a2i-runtime`・`sagemaker-edge`・`sagemaker-featurestore-runtime`・`sagemaker-gateway-runtime`・`sagemaker-geospatial`・`sagemaker-inference-router-runtime`・`sagemaker-metrics`・`sagemaker`・`sagemakerjobruntime`・`sagemakertrainingsessionruntime`・`sagemaker-runtime`・`textract`・`transcribe`・`translate` ページに載るコマンドのみ（http2 と `transcribe-streaming`（名前空間なし）と、`lex-models`・`lookoutequipment` の operation と、`lexv2-runtime`・`polly`・`qbusiness`・`sagemaker-gateway-runtime`・`sagemakertrainingsessionruntime`・`sagemaker-runtime` の一部 operation は載っていない）
- `lex-runtime-service` 2016-11-28: Smithy モデル（上記と同じ pin）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と `references/api/` ページの「IAM actions」行と、`lex-model-building-service`・`lex-runtime-service` の `## Notes` の Lex V1 サポート終了の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は `references/iam-actions/comprehend.md` の公式ポリシー例（逐語）のみ
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない
- コードブロックは、`iam-actions/comprehend.md` の公式ポリシー例（逐語）と、モデルの protocol または `http` trait から組んだ要求行（`Generated example (not in the official docs)` 行付き）と Smithy モデル JSON の逐語スニペットのみ

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
