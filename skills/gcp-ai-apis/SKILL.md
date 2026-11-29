---
name: gcp-ai-apis
description: >
  Google Cloud (GCP) の AI API。Speech-to-Text (v1 / v2・Chirp)・Text-to-Speech (Gemini-TTS)・Cloud Translation・Natural Language・Vision API (Product Search)・Video Intelligence・Document AI・Agent Platform Vision（旧 Vertex AI Vision）・AI Commerce Search（旧 Retail Search、Retail API）・Recommendations AI・Talent Solution、gcloud ml。Dialogflow は gcp-dialogflow、Transcoder は gcp-media-apis、DLP は gcp-sdp-fraud-defense
user-invocable: false
---

# gcp-ai-apis

Google Cloud (GCP) の事前学習済み AI API 群のスキル。収録範囲は次のとおり。

分割投入中: 以下の収録範囲と機械生成の層は完成形の内容。分割投入中のため、未投入のカテゴリ（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。

- Speech-to-Text（v1 / v2、recognizer、Chirp 2 / Chirp 3、モデル適応、Custom Speech models、暗号化・IAM）
- Text-to-Speech（基本、Chirp 3: HD、Gemini-TTS）
- Cloud Translation（Basic (v2) / Advanced (v3)、Translation LLM、ドキュメント翻訳、adaptive translation、custom translation、エンドポイント）
- Natural Language API（感情分析・分類・モデレーション）
- Vision API（機能一覧、OCR、ラベル・PDF / TIFF のバッチ、Product Search）
- Video Intelligence API（ラベル・ショット検出・文字起こし・ストリーミング）
- Document AI（プロセッサ、リクエスト、Layout Parser、カスタム extractor / classifier / splitter）
- Agent Platform Vision（旧 Vertex AI Vision。アプリ・ストリーム・Vision Warehouse・事前構築モデル）
- AI Commerce Search（旧 Vertex AI Search for commerce / Retail Search。API は Retail API）と Recommendations AI
- Cloud Talent Solution（Job Search API。IAM 名は `cloudjobdiscovery`）

機械生成の層として、gcloud `ml` グループ、REST 10 API（`speech` / `texttospeech` / `translate` / `vision` / `videointelligence` / `language` / `documentai` / `retail` / `recommendationengine` / `jobs`）、メッセージスキーマ、IAM ロール・権限 8 サービスを収録する。

製品名の変更: Vertex AI Vision → Agent Platform Vision（Gemini Enterprise Agent Platform Vision。API は `visionai.googleapis.com`）、Vertex AI Search for commerce（旧 Retail Search）→ AI Commerce Search（2026-06-29 の release notes）。API 名（`retail.googleapis.com`）・IAM ロール接頭辞（`roles/retail.` / `roles/visionai.` / `roles/cloudjobdiscovery.` で始まる）・gcloud グループ・クライアントライブラリ名は旧名のまま。Cloud Talent Solution は旧 Cloud Job Discovery。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **API の版を取り違えない**: Speech-to-Text は v1 と v2（recognizer ベース）、Translation は Basic (v2) と Advanced (v3)、Talent Solution は v4 が現行。各ページの版・Preview / GA の表記を確認してから使う
- **Speech-to-Text v2・Agent Platform Vision・Translation Hub は Discovery document が無い**。REST ページ（`references/rest/`）を持たず、v2 の REST は手書きガイドの記述のみ。Agent Platform Vision は機械生成に IAM ページだけがある。Timeseries Insights も Discovery document が無く IAM ページのみ
- `gcloud ml` は language / speech / translate / video / vision を 1 グループに持つ。GA・beta・alpha でコマンドが異なり、`ml speech recognizers` は alpha のみ、`ml vision product-search` と `ml translate` は beta / alpha のみ
- Gemini-TTS は Cloud Text-to-Speech API の機能で、`google-gemini-api`（Gemini Developer API の音声生成）とは別

## 非推奨・終了（原文のまま、範囲を限る）

出典は `data/lifecycle.json` の各エントリ（`automl` / `translationhub` / `clouddocumentai` / `cloudjobdiscovery` / `recommendationengine` / `timeseriesinsights`）と、該当ページの Notes の `- Deprecated:` 行（Vision API・AI Commerce Search・Text-to-Speech）。取得 2026-11-28。

- **AutoML Translation**: deprecated 2024-09-16 / shutdown 2025-09-30。移行先は Cloud Translation - Advanced（`translation-documents-custom/automl-upgrade.md`）。レガシー AutoML Vision・Natural Language・Video Intelligence も終了済みで、docs は Agent Platform 側へリダイレクトされる。Translation 自体は終了していない
- **Translation Hub**: 「Starting on June 30, 2025, Translation Hub is officially deprecated and will no longer be supported. You can continue using Translation Hub until September 20, 2026, when it will be shut down.」。日付は取得日より前だが原文は未来形のまま。ガイドは持たず IAM ページ（`translationhub`）のみ
- **Document AI**: legacy processors は「will be discontinued on **June 30, 2026**」（release notes）、Human in the Loop は 2024-01-16 に deprecated、processor version `pretrained-foundation-model-v1.4-2025-05-16` は 2026-03-31 に deprecated（`document-ai-overview-processors/deprecation.md`）。Document AI 全体は継続
- **Vision API**: Celebrity Recognition は 2024-09-16 に deprecated、「will no longer be available on Google Cloud after September 16, 2025」。face detection の emotion 項目（`joyLikelihood` 等）は deprecated で、2026-10-15 から新規プロジェクトと最近 Face Detection を使っていないプロジェクトで `UNKNOWN`、「Beginning January 14, 2027, these fields will permanently return `UNKNOWN` for all projects.」。どちらも機能単位で、Vision API 本体は継続（`vision-features-ocr/features-list.md` の Notes）
- **Talent Solution**: v3 / v3p1beta1 / v4beta1 は deprecated で、v4 が現行。migrate ページは 2021-10-14 以降の呼び出し失敗、release notes は 2021-10-13 に停止と書き、原文のまま両方を残す
- **Recommendations AI（`recommendationengine`、beta）**: 「remain available, but they will no longer be updated」で、deprecated とは書かれていない。移行先は Retail API（AI Commerce Search）
- **AI Commerce Search**: Merchant Center connector は deprecated（新規ユーザーは Catalog API または BigQuery を使う）
- **Text-to-Speech**: Gemini-TTS の旧 `relax_safety_filters` フィールドは deprecated
- **Timeseries Insights API**: 現行の Services Summary に残るが docs は 404。IAM ページ（`timeseriesinsights`）のみ収録

## ディレクトリ構成

```text
skills/gcp-ai-apis/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 の help（ml グループ）
      README.md
      ml/                            # ml-language・ml-speech で始まる 4・ml-translate・ml-video・ml-vision で始まる 18 の 25 ファイル
        README.md
        ml-<group>.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（10 API）（分割投入中: 収録済みは documentai / jobs）
      README.md
      documentai/ jobs/
    iam/                             # 機械生成: IAM roles-permissions（9 ファイル）
      README.md
      clouddocumentai.md cloudjobdiscovery.md cloudtranslate.md retail.md
      speech.md timeseriesinsights.md translationhub.md
      visionai-1.md visionai-2.md
    speech-overview-recognize/       # 11 ページ
    speech-models-adaptation/        # 5 ページ
    speech-v1-custom-security/       # 15 ページ
    text-to-speech/                  # 8 ページ
    translation-overview-text/       # 9 ページ
    translation-documents-custom/    # 7 ページ
    natural-language/                # 5 ページ
    vision-features-ocr/             # 6 ページ
    vision-labels-files-batch/       # 3 ページ
    vision-product-search/           # 6 ページ
    video-intelligence/              # 7 ページ
    document-ai-overview-processors/ # 7 ページ
    document-ai-requests-layout/     # 5 ページ
    document-ai-custom-security/     # 8 ページ
    vision-ai-apps-streams/          # 8 ページ
    vision-ai-warehouse-models/      # 10 ページ
    commerce-overview-catalog/       # 6 ページ
    commerce-user-events/            # 4 ページ
    commerce-search-recommendations/ # 7 ページ
    talent-solution/                 # 9 ページ
```

手書きの 20 カテゴリが合計 146 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/` のコマンド数（リリーストラック合算）: `ml` 143（language 15 / speech 19 / translate 8 / video 21 / vision 80。GA 27・beta 54・alpha 62）
- `references/rest/` `references/rest-schemas/`（後続 PR で投入） の API（10）と版: `speech`（v1 / v1p1beta1）/ `texttospeech`（v1 / v1beta1）/ `translate`（v2 / v3 / v3beta1）/ `vision`（v1 / v1p1beta1 / v1p2beta1）/ `videointelligence`（v1 と beta 4 版）/ `language`（v1 / v1beta2 / v2）/ `documentai`（v1 / v1beta3）/ `retail`（v2 / v2alpha / v2beta）/ `recommendationengine`（v1beta1）/ `jobs`（v3 / v3p1beta1 / v4）。各メソッドの `Versions` 行で版を確認する
- `references/iam/` は `speech`・`cloudtranslate`・`translationhub`・`clouddocumentai`・`visionai`（2 ファイル）・`retail`・`cloudjobdiscovery`・`timeseriesinsights` のロールと権限

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/ml/README.md` でグループを選ぶ。トラック（GA / beta / alpha）ごとに存在するコマンドが異なる
3. REST（メソッド・パス・パラメータ）→ `references/rest/README.md` の索引で収録済みの API を確認し、その `references/rest/<api>/README.md`、メッセージ型 → 各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas`（メッセージ型のページは後続 PR で投入）。`<api>` は上記 10 API。同じ API でも版ごとにメソッドとスキーマが異なる
4. IAM ロール・権限 → `references/iam/README.md` から引く。`roles/visionai.` で始まるロールは 2 ファイル（`visionai-1.md` / `visionai-2.md`）に分かれるため両方を grep する
5. 旧名で探されたとき → Vertex AI Vision は Agent Platform Vision、Retail Search / Vertex AI Search for commerce は AI Commerce Search、Cloud Job Discovery は Talent Solution を引く
6. Natural Language は IAM ページが無い。Translation Hub・Timeseries Insights はガイドが無く IAM のみ

分割投入中: `references/rest/` は `documentai` / `jobs` のみ収録済みで、`language` / `recommendationengine` / `retail` / `speech` / `texttospeech` / `translate` / `videointelligence` / `vision` は後続 PR で投入する。メッセージ型のページ（`rest-schemas/`）も後続 PR で投入するため、それまで REST ページに名前だけ出る型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスで引く。それまで未投入の API・グループは、各 API の公式 REST リファレンスと gcloud の公式リファレンス（https://docs.cloud.google.com/sdk/gcloud/reference ）を引く。未投入の API の Discovery document: https://language.googleapis.com/$discovery/rest?version=v2 、https://language.googleapis.com/$discovery/rest?version=v1 、https://language.googleapis.com/$discovery/rest?version=v1beta2 、https://recommendationengine.googleapis.com/$discovery/rest?version=v1beta1 、https://retail.googleapis.com/$discovery/rest?version=v2 、https://retail.googleapis.com/$discovery/rest?version=v2beta 、https://retail.googleapis.com/$discovery/rest?version=v2alpha 、https://speech.googleapis.com/$discovery/rest?version=v1 、https://speech.googleapis.com/$discovery/rest?version=v1p1beta1 、https://texttospeech.googleapis.com/$discovery/rest?version=v1 、https://texttospeech.googleapis.com/$discovery/rest?version=v1beta1 、https://translate.googleapis.com/$discovery/rest?version=v3 、https://translate.googleapis.com/$discovery/rest?version=v2 、https://translate.googleapis.com/$discovery/rest?version=v3beta1 、https://videointelligence.googleapis.com/$discovery/rest?version=v1 、https://videointelligence.googleapis.com/$discovery/rest?version=v1p3beta1 、https://videointelligence.googleapis.com/$discovery/rest?version=v1p2beta1 、https://videointelligence.googleapis.com/$discovery/rest?version=v1p1beta1 、https://videointelligence.googleapis.com/$discovery/rest?version=v1beta2 、https://vision.googleapis.com/$discovery/rest?version=v1 、https://vision.googleapis.com/$discovery/rest?version=v1p2beta1 、https://vision.googleapis.com/$discovery/rest?version=v1p1beta1 。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud ml` の speech / translate / video / vision / language コマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| 各 API の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Speech-to-Text / Translation / Translation Hub / Document AI / Agent Platform Vision（`visionai`）/ AI Commerce Search（`retail`）/ Talent Solution（`cloudjobdiscovery`）/ Timeseries Insights の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| Speech-to-Text の概要・クイックスタート・同期 / ストリーミング / バッチ認識・recognizer・エンコーディング・ベストプラクティス・マルチチャンネル・話者ダイアライゼーション・voice activity events | speech-overview-recognize | [references/speech-overview-recognize/README.md](references/speech-overview-recognize/README.md) |
| 文字起こしモデルの選択（`chirp_3` / `chirp_2` / `telephony`）・Chirp 2 / Chirp 3・モデル適応（PhraseSet / CustomClass）・複数言語の認識 | speech-models-adaptation | [references/speech-models-adaptation/README.md](references/speech-models-adaptation/README.md) |
| v1 から v2 への移行・v1 のリクエスト・Custom Speech models（データ準備・学習・評価・デプロイ・利用）・自動句読点・不適切な表現のフィルタ・単語ごとの信頼度・暗号化（CMEK）・IAM・トラブルシューティング | speech-v1-custom-security | [references/speech-v1-custom-security/README.md](references/speech-v1-custom-security/README.md) |
| 音声合成の基本・コマンドラインのクイックスタート・Chirp 3: HD（SSML・音声コントロール）・Gemini-TTS（単一話者 / 複数話者 / Vertex AI API 経由 / markup tag・safety 設定） | text-to-speech | [references/text-to-speech/README.md](references/text-to-speech/README.md) |
| Translation の概要・Basic と Advanced の違い・テキスト翻訳・モデル指定と transliteration・言語検出・Advanced への移行・Translation LLM・エンドポイント・IAM | translation-overview-text | [references/translation-overview-text/README.md](references/translation-overview-text/README.md) |
| ドキュメント翻訳（online / batch）・adaptive translation・custom translation・AutoML Translation からの移行 | translation-documents-custom | [references/translation-documents-custom/README.md](references/translation-documents-custom/README.md) |
| Natural Language の基本（メソッド・リクエスト・レスポンス・データ使用 FAQ）・感情分析・テキスト分類・モデレーション・対応言語 | natural-language | [references/natural-language/README.md](references/natural-language/README.md) |
| Vision API の機能一覧・`images:annotate` リクエスト・OCR・fullTextAnnotation・対応画像形式とサイズ・データ使用 FAQ | vision-features-ocr | [references/vision-features-ocr/README.md](references/vision-features-ocr/README.md) |
| Vision API のラベル検出・PDF / TIFF の OCR・バッチ（非同期）アノテーション | vision-labels-files-batch | [references/vision-labels-files-batch/README.md](references/vision-labels-files-batch/README.md) |
| Vision Product Search の product set 作成・CSV 形式・検索・一般的なヒント・認証・オペレーション状態 | vision-product-search | [references/vision-product-search/README.md](references/vision-product-search/README.md) |
| Video Intelligence のコマンドラインのクイックスタート・ラベル・ショット検出・文字起こし・長時間オペレーション・ライブストリーミング / ストリーミング（Beta） | video-intelligence | [references/video-intelligence/README.md](references/video-intelligence/README.md) |
| Document AI の概要・事前学習済みパーサー・プロセッサ一覧・Enterprise Document OCR・Form Parser・出力サンプル・非推奨 | document-ai-overview-processors | [references/document-ai-overview-processors/README.md](references/document-ai-overview-processors/README.md) |
| Document AI のリクエスト送信（online / batch）・Layout Parser（Gemini layout parser・クイックスタート）・リージョン・対応ファイル形式 | document-ai-requests-layout | [references/document-ai-requests-layout/README.md](references/document-ai-requests-layout/README.md) |
| Document AI のカスタム extractor / classifier / splitter・データセットとスキーマ・ラベル付け・評価・セキュリティ | document-ai-custom-security | [references/document-ai-custom-security/README.md](references/document-ai-custom-security/README.md) |
| Agent Platform Vision（旧 Vertex AI Vision）の概要・環境設定（`vaictl`・SDK）・ストリームの作成と取り込み・アプリ構築・デプロイ・app instance・ストリーム出力と読み取り | vision-ai-apps-streams | [references/vision-ai-apps-streams/README.md](references/vision-ai-apps-streams/README.md) |
| Vision Warehouse（画像・ストリーミング）の作成と検索・search config と hypernyms・事前構築モデル（占有分析・物体検出・PPE・人物 / 車両・person blur・モーションフィルタ） | vision-ai-warehouse-models | [references/vision-ai-warehouse-models/README.md](references/vision-ai-warehouse-models/README.md) |
| AI Commerce Search の概要・仕組み・セットアップ・カタログのアップロードと管理・IAM | commerce-overview-catalog | [references/commerce-overview-catalog/README.md](references/commerce-overview-catalog/README.md) |
| AI Commerce Search のユーザーイベントの記録・インポート・管理 | commerce-user-events | [references/commerce-user-events/README.md](references/commerce-user-events/README.md) |
| AI Commerce Search の検索と browse・自動補完（SAYT）・推薦モデルの種類と作成・推薦（predict）・serving control | commerce-search-recommendations | [references/commerce-search-recommendations/README.md](references/commerce-search-recommendations/README.md) |
| Talent Solution の基本・事前準備（API 有効化・認証情報）・テナント・求人の作成と求人フィールド / ロケーション・求人検索とフィルタ・v4 への移行・IAM | talent-solution | [references/talent-solution/README.md](references/talent-solution/README.md) |

後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: `rest/speech` / `rest-schemas` / `rest/language` / `rest/recommendationengine` / `rest/retail` / `rest/texttospeech` / `rest/translate` / `rest/videointelligence` / `rest/vision`。収録済みのページは各カテゴリの README.md の索引で確認する

## 他スキルとの使い分け

本スキルを含む 4 スキルのファミリーで担当を分ける。

- `gcp-dialogflow` — Dialogflow CX / ES・Conversational Agents コンソール・Agent Assist。API・IAM・`gcloud alpha dialogflow` もそちら。本スキルの Speech-to-Text・Text-to-Speech とは別面
- `gcp-media-apis` — Transcoder API・Live Stream API・Video Stitcher API（`gcloud transcoder` / `gcloud alpha media`、IAM `transcoder` / `livestream` / `videostitcher` / `mediaasset`）
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（旧 Cloud DLP。`dlp` API）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise。`recaptchaenterprise` API）
- `gcp-gemini-enterprise-cx` — CX Agent Studio・CCAI Platform・Customer Experience Insights。AI Commerce Search は docs が `gemini-enterprise-cx/ai-commerce-search` 配下にあるが、API は Retail API で本スキルが担当
- `gcp-agent-search` — Agent Search / Discovery Engine（Agent Search for Industry を含む）。Retail API（本スキル）とは別の API
- `gcp-agent-platform` — Gemini モデル・Gen AI SDK・Model Garden・`aiplatform` の REST / gcloud `ai` / IAM。本スキルの Vision・Translation・Speech とは別で、`aiplatform` の機械生成は本スキルに無い
- `gcp-agent-platform-ml` — custom training・Agent Platform 上の AutoML・ML モデルの endpoint など ML 運用側。レガシー AutoML Vision / Natural Language / Video Intelligence と AutoML Translation は終了済みで、本スキルには AutoML Translation からの移行ページ（`translation-documents-custom/automl-upgrade.md`）のみ
- `google-gemini-api` — Gemini Developer API（`aistudio.google.com`）。Gemini-TTS（Cloud Text-to-Speech API の機能）とは別
- `gcp-security` / `gcp-security-compliance` — Cloud Armor・KMS / CMEK・VPC Service Controls・Security Command Center・Model Armor。本スキルの CMEK・IAM ページは各製品側の設定のみ
- `gcp-load-balancing` — Media CDN / Cloud CDN
- `gcp-storage` — Cloud Storage。入力・出力バケットの扱いは各ガイドの範囲のみ
- `gcp-bigquery` — BigQuery（AI Commerce Search の BigQuery インポートは各ガイドの範囲のみ）
- `gcp-knowledge-catalog` — Knowledge Catalog（Dataplex）
- `gcp-messaging-workflows` — Pub/Sub
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC・クォータ全般
- `gcp-client-libraries` — クライアントライブラリ共通パターン（本スキルは各 API のサンプルコードのみ）
- `gcp-architecture`（予定）— アーキテクチャ ガイド
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes
- Document AI Warehouse（`contentwarehouse`）— 終了済み（lifecycle の引用は「will no longer be available on Google Cloud after January 16, 2025」。docs は残る）。ガイドも機械生成も作らない
- Cloud IoT Core（`cloudiot`、2023-08-16 に終了）・Immersive Stream（`stream`）・Speaker ID（`speakerid`）・Cloud Optimization（`cloudoptimization`）— docs が無い、または終了済み
- Fleet Engine・Route Optimization（`fleetengine` / `routeoptimization`）— docs は Google Maps Platform 側
- Telecom Network Automation（`telcoautomation`）— 業界別 API
- Speech-to-Text v2・Agent Platform Vision・Translation Hub・Timeseries Insights の REST リファレンス（Discovery document が無い）。v2 は手書きガイドの記述のみ
- 収録していない主なガイド群: Speech-to-Text の class tokens・on-prem・言語別の対応表、Text-to-Speech の SSML リファレンス全般（Chirp 3: HD の SSML は収録）・custom voice、Document AI の各 specialized processor ページと `handle-response`、Vision Product Search の tutorial、Agent Platform Vision のアセット管理 API、AI Commerce Search の `user-events` 全文・ペルソナ別の導入ガイド・会話型コマース・attribute 設定

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（IAM roles-permissions。`translationhub.md` の Notes の非推奨告知のみ 2026-11-28）
- gcloud は 593.0.0 の help（グループ `ml`。`dialogflow` / `dlp` / `media` が alpha のみなのと異なり、`ml` は GA・beta・alpha の 3 トラックを持つ）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/`（後続 PR で投入） `references/iam/` は機械生成。他の 20 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` として元の記述を残す。公式のプレースホルダー（`PROJECT_ID` 等）は原文のまま残している
- Discovery の説明文の誤りは REST ページの Notes で訂正している。新しいメソッド・モデル・機能は公式 reference で確認する
