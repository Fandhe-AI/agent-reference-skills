---
name: gcp-agent-platform-ml
description: >
  Google Cloud (GCP) の Agent Platform（旧 Vertex AI）の ML 運用側。custom training・hyperparameter tuning・Vizier・Managed Training Clusters・Ray・endpoint / batch inference・Model Registry・Model Monitoring・Pipelines (KFP)・Feature Store・Experiments / TensorBoard・Workbench・Colab Enterprise、gcloud colab / workbench / notebooks。生成 AI 側は gcp-agent-platform、Vision / Speech は gcp-ai-apis
user-invocable: false
---

# gcp-agent-platform-ml

Google Cloud (GCP) の Gemini Enterprise Agent Platform（以下 Agent Platform。旧 Vertex AI）の ML 運用側のスキル。収録範囲は次のとおり。

- ML 向けの概要・インターフェース・MLOps・Agent Platform SDK for Python（クラス群・2.0.1 への移行）・Terraform
- custom training（serverless training。prebuilt container・custom container・CustomJob）、計算資源（マシンタイプ・GPU / TPU・分散トレーニング・Reduction Server・予約）
- hyperparameter tuning と Vizier
- Managed Training Clusters（旧 Vertex AI Training Clusters）と Ray on Agent Platform（旧 Ray on Vertex AI）
- ML モデルの endpoint（作成・計算資源・自動スケーリング・rolling deployment・undeploy）、推論用 custom container・Optimized TensorFlow runtime・batch inference
- Model Registry（import・versioning）、ML のモデル評価、Explainable AI（概要のみ。非推奨）、Model Monitoring
- Pipelines（Kubeflow Pipelines / Google Cloud Pipeline Components）、ML Metadata、Experiments、TensorBoard
- Feature Store（現行の V2。Bigtable online serving・feature group・feature view・データ同期・直接書き込み）
- データセットと AutoML の表形式の分類・回帰
- Workbench（instances）と Colab Enterprise（ランタイム・ランタイムテンプレート）

機械生成の層として、gcloud 3 グループ（`colab` / `workbench` / `notebooks`）、REST 2 API（`notebooks` / `colaboratory`）、メッセージスキーマ、IAM ロール・権限（`notebooks` / `visualinspection`）を収録する。

製品名の変更（Agent Platform の改称表による）: Vertex AI Training → Managed Training、Vertex AI Serverless Training → Serverless Training、Vertex AI Training Clusters → Managed Training Clusters、Ray on Vertex AI → Ray on Agent Platform、Vertex AI Pipelines → Agent Platform Pipelines、Vertex AI Feature Store → Feature Store on Agent Platform、Vertex AI Workbench → Agent Platform Workbench、Vertex AI Colab Enterprise → Agent Platform Colab Enterprise、Vertex AI Model Registry / Experiments / Model Monitoring → 各 on Agent Platform。TensorBoard・Vizier・ML Metadata・Explainable AI は改称表に無く、ページでは原文の呼称（Vertex ML Metadata・Vertex Explainable AI 等）のまま。ただし現行の公式ページには TensorBoard を「TensorBoard in Gemini」と書くものがあり、旧称も混在する。公式の散文は Agent Platform を「Gemini platform」と略すこともある。API 名（`aiplatform.googleapis.com` / `notebooks.googleapis.com`）・gcloud グループ・IAM ロール接頭辞（`roles/aiplatform.*` / `roles/notebooks.*`）・SDK モジュール（`google.cloud.aiplatform` / `vertexai`）は旧名のまま。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **`aiplatform` の機械生成は `gcp-agent-platform` にある**。REST（`aiplatform` API。ML 運用側のメソッドを含む）、gcloud `ai` / `ai-platform`、IAM `aiplatform`（`roles/aiplatform.*`）は本スキルに置かない。本スキルの手書きガイドで CustomJob・endpoint・Feature Store 等の REST メソッドを調べるときは、`gcp-agent-platform` を引く
- **`gcloud notebooks` は旧面**。managed notebooks / user-managed notebooks の時代のグループで、`runtimes` / `instances` / `environments` は gcloud 595.0.0 で削除され、596.0.1 に残るのは `locations list` だけ。移行先と現行の Workbench instances は `gcloud workbench instances`。Notebooks API の REST は、v1 の `instances.migrate` が user-managed notebooks から Workbench instances への移行で、v2 の `instances` が Workbench instances（各メソッドの Versions 行で確認する。他の v1 リソースの帰属は Discovery に記載なし）
- **Workbench の Python 3.10 系イメージ**（`workbench-instances` / `workbench-container` / `workbench-container-slim`）は 2026-12-15 にサポート終了（新しい版・CVE 修正・バグ修正なし）。新規は `workbench-instances-2603` / `workbench-container-2606`（`workbench/image-versioning.md`）
- Colab Enterprise のランタイムの REST は `aiplatform`（`notebookRuntimes` 等）で、`colaboratory`（Colab API）とは別

## 非推奨・終了（原文のまま、範囲を限る）

出典は https://docs.cloud.google.com/vertex-ai/docs/deprecations（取得 2026-11-28）。

- **Workbench の managed notebooks / user-managed notebooks**: 「On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed. Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.」「On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs).」。Workbench instances は継続しており、Workbench 全体が終了したわけではない
- **Vertex Explainable AI**: 「Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available.」。本スキルは概要のみ（`model-registry-evaluation-monitoring/explainable-ai-overview.md`）
- **Feature Store**: 「Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available.」「Vertex AI Feature Store (Legacy) is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the service will be fully sunset and APIs will no longer be available.」。deprecations の表の列は February 17, 2026 / February 17, 2027 で、本文の May 17, 2026 と併記されている。Bigtable online serving は非推奨ではなく、Feature Store 全体の終了ではない。本スキルは現行の V2 を収録し、Legacy のガイドは収録しない
- **Legacy AI Platform Pipelines**: 「| Legacy AI Platform Pipelines | July 31, 2023 | January 31, 2025 |」（非推奨日 / 終了日）
- **Model Monitoring**: 概要の原文は「Model Monitoring v2 is in Preview」「Model Monitoring v1 is Generally Available」。本スキルの設定ページは v2（Preview）を扱う。v1（GA）の手順ページは収録していない

## ディレクトリ構成

```text
skills/gcp-agent-platform-ml/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 / 596.0.1 の help（3 グループ。版は各ページの Notes）
      README.md
      colab/                         # colab-runtimes / colab-runtime-templates / colab-executions / colab-schedules
        README.md
        colab-<group>.md
      workbench/                     # workbench-instances-1・2 / workbench-executions / workbench-schedules
        README.md
        workbench-<group>.md
      notebooks/                     # notebooks-locations
        README.md
        notebooks-<group>.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（2 API）
      README.md
      colaboratory/
      notebooks/
    rest-schemas/                    # 機械生成: メッセージスキーマ（2 API）
      README.md
      colaboratory/
      notebooks/
    iam/                             # 機械生成: IAM roles-permissions（5 ファイル）
      README.md
      notebooks-1.md ... notebooks-4.md
      visualinspection.md
    overview-setup-sdk/              # 13 ページ
    custom-training/                 # 7 ページ
    training-compute/                # 5 ページ
    hyperparameter-tuning-vizier/    # 4 ページ
    training-clusters-ray/           # 10 ページ
    inference-endpoints-deploy/      # 8 ページ
    inference-containers-batch/      # 5 ページ
    model-registry-evaluation-monitoring/  # 9 ページ
    pipelines/                       # 9 ページ
    ml-metadata-experiments-tensorboard/   # 15 ページ
    feature-store-setup/             # 9 ページ
    feature-store-serving/           # 5 ページ
    automl-tabular-datasets/         # 6 ページ
    workbench/                       # 13 ページ
    colab-enterprise/                # 8 ページ
```

手書きの 15 カテゴリが合計 126 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/` のコマンド数（リリーストラック合算）: `colab` 52 / `notebooks` 3 / `workbench` 60
- `references/rest/` `references/rest-schemas/` の API（2）: `notebooks`（Notebooks API。スキーマ定義 107）/ `colaboratory`（Colab API。スキーマ 12）。各メソッドの `Versions` 行で v1 / v2 / v1beta を確認する
- `references/iam/` は Notebooks（`notebooks-1` ... `notebooks-4`。ロール 7）と Visual Inspection AI（`visualinspection`。ロール 5）の事前定義ロールと権限

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/README.md` でグループを選ぶ。Workbench instances は `workbench`、Colab Enterprise は `colab`。`notebooks` は旧面。location の指定はコマンドごとに異なる（`gcloud workbench instances` は `--location`、`gcloud workbench executions` と `gcloud colab` は `--region`。各ページの Options 表で確認する）。GA と beta / alpha で存在するコマンド・フラグが異なる
3. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は `notebooks` / `colaboratory`。CustomJob・endpoint・Feature Store 等の `aiplatform` API は `gcp-agent-platform`
4. IAM ロール・権限 → `references/iam/README.md` から引く。`roles/notebooks.*` は 4 ファイルに分かれるため全体を grep する。`roles/aiplatform.*` は `gcp-agent-platform`
5. 旧名で探されたとき → Vertex AI Training は Managed Training、Ray on Vertex AI は Ray on Agent Platform、Vertex AI Pipelines は Agent Platform Pipelines を引く
6. Visual Inspection AI は IAM のみ（公式のガイド・Discovery・gcloud グループが無い）

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud colab` / `workbench` / `notebooks` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Notebooks API・Colab API の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Notebooks API・Colab API のメッセージ型・enum を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| `roles/notebooks.*`・`roles/visualinspection.*` の権限一覧を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| ML 側のインターフェース・MLOps の概要・Agent Platform SDK for Python のインストールとクラス・SDK 2.0.1 への移行・Terraform | overview-setup-sdk | [references/overview-setup-sdk/README.md](references/overview-setup-sdk/README.md) |
| custom training の概要・方法の選択・トレーニングコードの要件・prebuilt / custom container・CustomJob の作成 | custom-training | [references/custom-training/README.md](references/custom-training/README.md) |
| トレーニングのマシンタイプ・GPU / TPU・分散トレーニング・Reduction Server・予約 | training-compute | [references/training-compute/README.md](references/training-compute/README.md) |
| hyperparameter tuning の設定とジョブ管理・Vizier の概要 | hyperparameter-tuning-vizier | [references/hyperparameter-tuning-vizier/README.md](references/hyperparameter-tuning-vizier/README.md) |
| Managed Training Clusters の作成・Ray on Agent Platform のクラスタ作成・アプリケーション開発・ログ・削除 | training-clusters-ray | [references/training-clusters-ray/README.md](references/training-clusters-ray/README.md) |
| 公開 endpoint の作成・推論の計算資源・自動スケーリング・rolling deployment・undeploy | inference-endpoints-deploy | [references/inference-endpoints-deploy/README.md](references/inference-endpoints-deploy/README.md) |
| モデルアーティファクトの書き出し・推論用 custom container・Optimized TensorFlow runtime・batch inference | inference-containers-batch | [references/inference-containers-batch/README.md](references/inference-containers-batch/README.md) |
| Model Registry への import・versioning・モデル評価・Explainable AI の概要（非推奨）・Model Monitoring | model-registry-evaluation-monitoring | [references/model-registry-evaluation-monitoring/README.md](references/model-registry-evaluation-monitoring/README.md) |
| Pipelines の概要・構築・実行・キャッシュ・Google Cloud Pipeline Components・パイプラインテンプレート | pipelines | [references/pipelines/README.md](references/pipelines/README.md) |
| ML Metadata・Experiments（run・ログ・autolog・比較）・TensorBoard | ml-metadata-experiments-tensorboard | [references/ml-metadata-experiments-tensorboard/README.md](references/ml-metadata-experiments-tensorboard/README.md) |
| Feature Store の概要・online serving の種類・feature group / feature / online store の作成・データ同期・過去の特徴量値 | feature-store-setup | [references/feature-store-setup/README.md](references/feature-store-setup/README.md) |
| feature view の作成・特徴量値の提供・直接書き込み | feature-store-serving | [references/feature-store-serving/README.md](references/feature-store-serving/README.md) |
| データセットの概要・AutoML トレーニング・表形式の分類・回帰（データ準備・データセット作成・モデルのトレーニング） | automl-tabular-datasets | [references/automl-tabular-datasets/README.md](references/automl-tabular-datasets/README.md) |
| Workbench instances の作成・IAM とアクセス管理・idle shutdown・アップグレード・イメージの版とサポート・シャットダウン・移行 | workbench | [references/workbench/README.md](references/workbench/README.md) |
| Colab Enterprise の概要・quickstart・ランタイムとテンプレート・接続・IAM・idle shutdown | colab-enterprise | [references/colab-enterprise/README.md](references/colab-enterprise/README.md) |

## 他スキルとの使い分け

- `gcp-agent-platform` — Agent Platform の生成 AI 側（Gemini・Gen AI SDK・Model Garden・生成モデルの tuning・Gen AI evaluation service・Agent Runtime・RAG Engine・Vector Search）と、online inference の基本（endpoint の種類の選択・API によるデプロイ・オンライン推論）・Model Registry と ML Diagnostics の基本。さらに**機械生成の `aiplatform` の REST（ML 運用側のメソッドを含む）・gcloud `ai` / `ai-platform`・IAM `aiplatform`** をすべて保持する。本スキルは ML 運用側の手書きガイドと `notebooks` / `colaboratory` / `colab` / `workbench` の機械生成を担当し、重複して収録しない
- `gcp-ai-apis` — Speech-to-Text・Text-to-Speech・Translation・Vision・Video Intelligence・Natural Language・Document AI・Vertex AI Vision（現 Agent Platform Vision）
- `gcp-dialogflow` — Dialogflow（CX / ES）・Agent Assist
- `gcp-architecture` — アーキテクチャ ガイド
- `gcp-bigquery` — BigQuery と BigQuery ML
- `gcp-data-pipelines` — Dataflow・Managed Service for Apache Spark（旧 Dataproc）・Managed Airflow・Datastream
- `gcp-gke` — GKE（オープンソースの Ray on GKE を含む）
- `gcp-compute` — Compute Engine の VM・GPU・TPU・Cluster Director。Managed Training Clusters（本スキル）とは別
- `gcp-storage` — Cloud Storage
- `gcp-devops` — Artifact Registry・Cloud Build
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC・クォータ全般
- `gcp-security` — CMEK・VPC Service Controls の本体
- `gcp-networking` — VPC・Private Service Connect
- `gcp-observability` — Cloud Logging / Monitoring
- `gcp-iac` — Terraform
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-cli` — gcloud のインストール・認証
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- TensorFlow・PyTorch・scikit-learn・XGBoost・KFP・TFX・Ray・Jupyter 自体は上流のドキュメントが正で、本スキルはそれらの Google Cloud 側の使い方のみ

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes（Workbench のイメージの版ごとの一覧を含む）・サンプル集
- ノートブックのリンク集（各機能のノートブック一覧、Experiments の notebook tutorials 等）
- 他ページと本文がほぼ同じ重複ページ（正本のみ収録）
- Workbench の Notebooks API の REST / RPC リファレンス（Discovery 由来の機械生成のみ収録）
- 版別の表（TensorFlow 等のフレームワークの対応表、学習用・推論用 prebuilt container の版ごとの一覧）
- Model Monitoring v1（GA）の手順ページ
- Feature Store (Legacy) のガイド。Explainable AI は概要のみ
- 画像 AutoML（分類・物体検出）・予測（forecasting）・Tabular Workflows・Edge のガイド。表形式の分類・回帰のみ収録
- Workbench / Colab Enterprise のノートブック実行のスケジュールのガイド（gcloud の `executions` / `schedules` は機械生成に収録）
- 大規模なチュートリアル（オンプレミスから Pipelines への PSC 接続、AutoML の推論ページ、ML Metadata の `managing-metadata` 等）
- managed notebooks / user-managed notebooks のガイド（終了済み。docs も残っていない）
- Vertex AI Vision（現 Agent Platform Vision）のガイドは `gcp-ai-apis`。Visual Inspection AI は公式のガイド・Discovery・gcloud グループが無く、状態は一次情報で未確認。本スキルは IAM ページ（`visualinspection`）のみ収録
- オープンソースの Ray on GKE
- Console の操作手順の細部（各ページの Notes に省略した形式を記載）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-12-23（IAM roles-permissions の機械生成ページ）。2026-12-24 にガイドの原文を再取得して 2026-11-28 版と比較し、本文を直したページだけ取得日を更新したため、手書きページの日付は混在する。Markdown twin は表示用の HTML より古いことがあるため、本文を直したページは英語版の HTML（`?hl=en`）で照合した
- gcloud は 593.0.0 の help（グループ `colab` / `notebooks` / `workbench`。版は各ページに記載し、596.0.1 の分は取得 2026-12-23）、REST は `google-api-python-client` v2.202.0 / v2.204.1 同梱の Discovery document（commit `ff24987` / `e891d4c`）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1 の表記が混在する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 15 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` として元の記述を残す。公式のプレースホルダー（`project_id = PROJECT_ID` 等）は原文のまま残している
- SDK: `google-cloud-aiplatform==2.0.0` は入れず、2.0.1 を version 2 の境界として扱う（`overview-setup-sdk/sdk-migration.md`）。`vertexai.Client` は非推奨で `agentplatform.Client` を使う。従来の ML の面（datasets・training・models・prediction・tracking・pipelines）は影響を受けない
- 新しいメソッド・モデル・機能は公式 reference で確認する
