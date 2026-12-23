---
name: gcp-dialogflow
description: >
  Google Cloud (GCP) の Dialogflow CX / ES（Conversational Agents コンソール）と Agent Assist。flow・page・intent・entity・playbook・data store・generator・webhook・fulfillment・detectIntent・SIP trunk・Dialogflow Messenger・conversation profile・要約・Smart Reply、gcloud alpha dialogflow、dialogflow REST v2 / v3。CX Agent Studio は gcp-gemini-enterprise-cx、Speech・Vision は gcp-ai-apis
user-invocable: false
---

# gcp-dialogflow

Google Cloud (GCP) の Dialogflow（CX と ES）と Agent Assist のスキル。API は `dialogflow.googleapis.com`、IAM ロール接頭辞は `roles/dialogflow.*`。Agent Assist の公式ドキュメントは `gemini-enterprise-cx/agent-assist/` にあるが、API と IAM は Dialogflow と共通のため本スキルに置く。収録範囲は次のとおり。

- Dialogflow CX: エディション比較・基本・Conversational Agents コンソール・エージェントと設定・リージョン、flow / page / intent / handler / entity / condition / session
- CX の生成 AI 機能: playbook（example・tool・OpenAPI tool・function tool・code block）・data store とその handler・generator
- CX の fulfillment・webhook・parameter・API の概要・long-running operation・intent の API 管理
- CX の連携と音声: Dialogflow Messenger・SIP trunk・電話ゲートウェイ・音声モデル / speech adaptation・advanced speech・DTMF・音声エージェント設計
- CX のテストと運用・セキュリティ: テストケース・バージョン・環境・変更履歴・実験・アクセス制御・CMEK・セキュリティ設定・redaction・VPC Service Controls・会話履歴・ログ・BigQuery export・複数プロジェクト・webhook の mTLS
- Dialogflow ES: エージェント・intent（学習フレーズ・パラメータ・レスポンス・リッチメッセージ）・context・entity、fulfillment / webhook・API・音声の detect intent・knowledge base / connector・リージョン
- Agent Assist: 概要・バックエンド・conversation profile 周辺・会話データ形式・conversation dataset とモデル学習・文字起こし（Chirp 3 を含む）・Pub/Sub・bidirectional streaming・リージョン・言語・CMEK・データ保持・エクスポート・フィードバック・Cloud Logging、生成 AI 機能（Smart Reply・要約・entity extraction・generative knowledge assist・proactive generative knowledge assist・Supervisor assist・live chat translation）、UI モジュール・ツール・Virtual Agent Assist・AI coach generator・感情分析・knowledge assist のフィルタ

機械生成の層として、gcloud 1 グループ（`dialogflow`、alpha のみ）、REST 1 API（`dialogflow`、v2 / v2beta1 / v3 / v3beta1）、メッセージスキーマ、IAM ロール・権限（`dialogflow`）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **`gcloud dialogflow` は alpha のみ**。同梱 gcloud 593.0.0 に GA / beta の `gcloud dialogflow` は無く、`gcloud alpha dialogflow`（`agent` / `entity-types` / `intents` の 15 コマンド）だけが存在する。CX 向けのコマンドは無く、CX の操作は REST（v3）かクライアントライブラリ
- **CX と ES は別の API 面**。CX は v3 / v3beta1（メソッド ID が `dialogflow.projects.locations.agents.` で始まる）、ES は v2 / v2beta1。ガイドも `dialogflow-cx-` で始まるカテゴリと `dialogflow-es-` で始まるカテゴリに分かれ、同名の概念（intent・entity・fulfillment・webhook）でも仕様が異なる
- **Dialogflow CX コンソールと Conversational Agents コンソールは同じ Dialogflow API を使う**。原文の「consoles use the same Dialogflow API.」に従い、API の呼び出し方は共通。CX Agent Studio（`ces`）は別製品で `gcp-gemini-enterprise-cx` の担当
- **`us-dialogflow` エンドポイント**: 2024-05-08 の終了告知（「will be discontinued starting May 21, 2024」）は 2024-11-07 のリリースノートで覆されており、原文は「As of August 2024, `us-dialogflow.*` has been re-introduced as the canonical endpoint for the US multi-region.」。終了済みとして扱わない
- Agent Assist の API の本体は Dialogflow API の v2 / v2beta1（conversation profile・conversation・participant の各メソッド。Pub/Sub 通知のメッセージは `HumanAgentAssistantEvent` / `ConversationEvent`）。REST は `references/rest/dialogflow/` に集約されている

## 非推奨・終了（原文のまま、範囲を限る）

出典は https://docs.cloud.google.com/dialogflow/docs/release-notes 、https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations 、https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/release-notes （Smart compose。ここまでは取得 2026-11-28）。ES の Test In Slack の出典は https://docs.cloud.google.com/dialogflow/es/docs/integrations/slack （取得 2026-12-24）。範囲は機能・コンソール・モデルに限り、Dialogflow ES / CX 製品全体と Agent Assist 全体は継続している。

- **Dialogflow CX コンソール**: 「will be deprecated on **October 31, 2025** . After that date all users will be automatically routed to the Conversational Agents console」。CX のガイドのページは「The Dialogflow CX console has been replaced by the Conversational Agents console.」と書く。API は同じ Dialogflow API
- **生成機能の `gemini-2.5-flash` / `gemini-2.5-flash-lite`**: 「will be deprecated by Dec 23, 2026. Upgrade to newer Gemini models such as `gemini-3.1-flash-lite` before the deprecation date.」
- **ES の Slack テストボット連携（Test In Slack）**: 「is deprecated and no longer processes webhook messages or starts new test-bot sessions」。自分の Slack アプリは対象外（`dialogflow-es-fulfillment-api/fulfillment-overview.md`）
- **Legacy Dialogflow Messenger**: 原文は「The old version is now deprecated, and it is recommended that all users of the old version」（新しい Dialogflow CX Messenger への移行を推奨）
- **Agent Assist の Article suggestion と FAQ assist**: 「| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |」「| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |」（新規 conversation profile 不可の日 / 非推奨日 / 終了日）
- **Agent Assist の Smart compose**: 「is no longer in use and will be permanently removed in October 2025」。代替は Generative smart reply
- **Agent Assist の sentiment analysis V3**: 「**Version 3 (audio-based, deprecated)**」。停止日の記載は無く、既存の設定では引き続き使える。既定は V4（出典は https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sentiment-analysis 、取得 2026-12-24）
- 製品全体の終了告知は Dialogflow ES / CX のいずれにも無い。ES の Google Assistant 連携（2023-06-13 削除）や V1 API など過去の項目は release notes にある

Dialogflow CX コンソール・Article suggestion / FAQ assist・Smart compose・`gemini-2.5-flash` 系・Test In Slack・sentiment analysis V3 は、関係するページの Notes に `- Deprecated:` 行がある（`dialogflow-cx-playbooks-generative/playbook.md` のモデル表は `gemini-2.5-flash` / `gemini-2.5-flash-lite` の Launch Stage を GA と書き、原文のまま残して Notes に release notes の告知を引用）。Legacy Dialogflow Messenger の告知は release notes だけが出典で、収録ページ（新しい Dialogflow CX Messenger）には `- Deprecated:` 行が無い。

## ディレクトリ構成

```text
skills/gcp-dialogflow/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 の help（1 グループ・alpha のみ）
      README.md
      dialogflow/                    # dialogflow-agent / dialogflow-entity-types / dialogflow-intents
        README.md
        dialogflow-<group>.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（1 API）
      README.md
      dialogflow/                    # dialogflow-1 ... dialogflow-4
    rest-schemas/                    # 機械生成: メッセージスキーマ（1 API）
      README.md
      dialogflow/                    # dialogflow-1 ... dialogflow-9
    iam/                             # 機械生成: IAM roles-permissions（2 ファイル）
      README.md
      dialogflow-1.md
      dialogflow-2.md
    dialogflow-overview-cx-agents/   # 7 ページ
    dialogflow-cx-flows-pages-intents/   # 9 ページ
    dialogflow-cx-playbooks-generative/  # 10 ページ
    dialogflow-cx-fulfillment-api/   # 7 ページ
    dialogflow-cx-integrations-voice/    # 12 ページ
    dialogflow-cx-testing-security/  # 13 ページ
    dialogflow-es-agents-intents/    # 15 ページ
    dialogflow-es-fulfillment-api/   # 7 ページ
    agent-assist-overview-data/      # 22 ページ
    agent-assist-generative-features/    # 7 ページ
    agent-assist-ui-tools/           # 9 ページ
```

手書きの 11 カテゴリが合計 118 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/` のコマンド数: `dialogflow` 15（`agent` 5 / `entity-types` 5 / `intents` 5。いずれも alpha）
- `references/rest/` `references/rest-schemas/` の API（1）: `dialogflow`（Dialogflow API。メソッド表 4 ファイル、スキーマ 9 ファイル 1,385 定義）。各メソッドの `Versions` 行で v2 / v2beta1 / v3 / v3beta1 を確認する
- `references/iam/` は Dialogflow（`dialogflow-1`・`dialogflow-2`。ロール 22）の事前定義ロールと権限

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する。まず CX か ES か Agent Assist かを決める
2. gcloud コマンド → `references/gcloud/README.md`。`gcloud alpha dialogflow` の `agent` / `entity-types` / `intents` のみ（ES 向けの面）。GA / beta の `gcloud dialogflow` は存在しない
3. REST（メソッド・パス・パラメータ）→ `references/rest/dialogflow/README.md`、メッセージ型 → `references/rest-schemas/dialogflow/README.md`。CX は `GoogleCloudDialogflowCxV3` で始まる型名、ES / Agent Assist は `GoogleCloudDialogflowV2` / `GoogleCloudDialogflowV2beta1` で始まる型名で引く
4. IAM ロール・権限 → `references/iam/README.md`。ロールは `dialogflow-1.md`、権限の逆引きは両ファイルにまたがるため全体を grep する
5. 旧コンソール・終了した機能 → Dialogflow CX コンソールと Vertex AI Agent Builder コンソールは Conversational Agents コンソールのページを引く。終了した Smart compose の代替は Generative smart reply（本スキル未収録。公式ガイド https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/priv/generative-smart-reply を引く。`smart-reply.md` は独自データでモデルを学習する従来型 Smart Reply で別機能）
6. Agent Assist のドキュメントを探すとき → `agent-assist-` で始まる 3 カテゴリ。API は Dialogflow なので REST は `references/rest/dialogflow/`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud alpha dialogflow` の agent / entity-types / intents コマンドを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Dialogflow API の REST メソッド・パスを調べたい（CX v3 / v3beta1、ES と Agent Assist v2 / v2beta1） | rest | [references/rest/README.md](references/rest/README.md) |
| Dialogflow API のメッセージ型・enum を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| `roles/dialogflow.*` の事前定義ロール（22）と権限の逆引きを調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| エディション比較・CX の基本と用語・Conversational Agents コンソール・エージェント作成のクイックスタート・エージェントの作成 / export / restore と設定・リージョン | dialogflow-overview-cx-agents | [references/dialogflow-overview-cx-agents/README.md](references/dialogflow-overview-cx-agents/README.md) |
| CX の flow・page・intent・handler・entity・condition・session | dialogflow-cx-flows-pages-intents | [references/dialogflow-cx-flows-pages-intents/README.md](references/dialogflow-cx-flows-pages-intents/README.md) |
| playbook・example・tool（OpenAPI・function・Code Interpreter）・code block・data store とその tool / handler・generator | dialogflow-cx-playbooks-generative | [references/dialogflow-cx-playbooks-generative/README.md](references/dialogflow-cx-playbooks-generative/README.md) |
| CX の fulfillment・webhook（クイックスタートを含む）・parameter・API の概要・long-running operation・intent の API 管理 | dialogflow-cx-fulfillment-api | [references/dialogflow-cx-fulfillment-api/README.md](references/dialogflow-cx-fulfillment-api/README.md) |
| CX の連携の概要・Dialogflow CX Messenger と JavaScript 関数・SIP trunk（設定・SIP ヘッダー・トラブルシューティング）・Phone Gateway・音声モデル・speech adaptation・advanced speech と音声エージェント設計・DTMF・組み込み連携の受信検証（Google Chat・Slack） | dialogflow-cx-integrations-voice | [references/dialogflow-cx-integrations-voice/README.md](references/dialogflow-cx-integrations-voice/README.md) |
| CX のテストケース・バージョン・環境・変更履歴・実験・アクセス制御・CMEK・セキュリティ設定・redaction・VPC Service Controls・会話履歴・ログ・BigQuery export・複数プロジェクト・webhook の mTLS | dialogflow-cx-testing-security | [references/dialogflow-cx-testing-security/README.md](references/dialogflow-cx-testing-security/README.md) |
| ES の基本・クイックスタート・エージェント設定・バージョンと環境・設計、intent（学習フレーズ・action / parameter・レスポンス・リッチメッセージ）・context・entity（custom・system・fuzzy） | dialogflow-es-agents-intents | [references/dialogflow-es-agents-intents/README.md](references/dialogflow-es-agents-intents/README.md) |
| ES の fulfillment webhook・組み込み連携の受信検証・API の概要・音声の detect intent・knowledge base / connector・リージョン | dialogflow-es-fulfillment-api | [references/dialogflow-es-fulfillment-api/README.md](references/dialogflow-es-fulfillment-api/README.md) |
| Agent Assist の基本・バックエンド・会話データ形式・conversation dataset・モデル学習・文字起こし（Chirp 3）・bidirectional streaming・Pub/Sub・リージョン・言語・CMEK・redaction とデータ保持・エクスポート・フィードバック・UI モジュールの custom event・Cloud Logging・Virtual Agent Assist のコンソール | agent-assist-overview-data | [references/agent-assist-overview-data/README.md](references/agent-assist-overview-data/README.md) |
| Smart Reply・要約（custom sections）・entity extraction・generative knowledge assist・proactive generative knowledge assist・Supervisor assist・live chat translation | agent-assist-generative-features | [references/agent-assist-generative-features/README.md](references/agent-assist-generative-features/README.md) |
| Agent Assist の UI モジュール（container V2・event）・ツール（OpenAPI・Integration Connectors・data store）・Virtual Agent Assist・AI coach generator・感情分析・knowledge assist のフィルタ | agent-assist-ui-tools | [references/agent-assist-ui-tools/README.md](references/agent-assist-ui-tools/README.md) |

## 他スキルとの使い分け

同じ AI API 群の兄弟スキル:

- `gcp-ai-apis` — Speech-to-Text・Text-to-Speech・Translation・Natural Language・Vision・Video Intelligence・Document AI・Agent Platform Vision・AI Commerce Search（Retail API）・Talent Solution。gcloud `ml` と、その各 API の REST・IAM もそちら。Dialogflow の音声入力が使う Speech 側の設定（本スキルは `speech-models` / `speech-adaptation` で Dialogflow 側の設定のみ）
- `gcp-media-apis` — Transcoder API・Live Stream API・Video Stitcher API
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（旧 Cloud DLP）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise）。Dialogflow の redaction が使う DLP のテンプレートの本体はそちら

関連する他スキル:

- `gcp-gemini-enterprise-cx` — CX Agent Studio（`ces`）・CCAI Platform・Customer Experience Insights。「CX Agent Studio represents the evolution of Dialogflow CX」だが別製品で、CX Agent Studio から flow を呼ぶ連携は向こうの本文にある。Dialogflow API（`dialogflow.googleapis.com`）の REST・IAM・Agent Assist は本スキル
- `gcp-agent-search` — Agent Search（旧 Vertex AI Search、Discovery Engine）。CX の data store が使う検索基盤の本体の API・データストア管理はそちら（本スキルは CX 側の data store 設定と handler）
- `gcp-agent-platform` — Gemini モデル・Gen AI SDK・`aiplatform`。playbook・generator が使う生成モデルの本体はそちら。`aiplatform` の REST・gcloud `ai`・IAM は本スキルに無い
- `gcp-agent-platform-ml` — Agent Platform の ML 運用側（custom training・endpoint・Pipelines 等）。Dialogflow とは別
- `google-gemini-api` — Gemini Developer API（`aistudio.google.com`）。Dialogflow の生成機能とは別
- `gcp-security` — CMEK（Cloud KMS）・VPC Service Controls・Secret Manager の本体。本スキルは Dialogflow での CMEK・VPC-SC の設定ページのみ
- `gcp-security-compliance` — Security Command Center・Model Armor
- `gcp-load-balancing` — Media CDN・Cloud CDN（Dialogflow とは無関係）
- `gcp-storage` — Cloud Storage。会話データのエクスポート先・データセットの置き場の本体
- `gcp-bigquery` — BigQuery。CX の BigQuery export・Agent Assist のエクスポート先の本体
- `gcp-knowledge-catalog` — Knowledge Catalog（旧 Dataplex Universal Catalog）。Dialogflow の data store とは別
- `gcp-messaging-workflows` — Pub/Sub の本体（Agent Assist の Pub/Sub 通知の購読設定のページは本スキル）
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC・課金・クォータ全般。Dialogflow Service Agent の位置づけは本スキルの `access-control` 系ページと `references/iam/`
- `gcp-client-libraries` — クライアントライブラリ共通パターン（Python / Node.js / Rust）。`google-cloud-dialogflow-cx` / `google-cloud-dialogflow` の呼び出しコードは各ガイド側
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

本スキルが機械生成で持つのは gcloud `dialogflow`（alpha）・REST `dialogflow`・IAM `dialogflow` のみ。`ces`（CX Agent Studio）・`contactcenteraiplatform`・`contactcenterinsights` は `gcp-gemini-enterprise-cx`、Discovery Engine は `gcp-agent-search`、`aiplatform` は `gcp-agent-platform` にある。

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes・サンプル集
- CX の prebuilt components（約 30 件）・prebuilt playbooks・各メッセージング連携（LINE・Slack・Google Chat・Meta 等）の設定手順（受信リクエストの検証要件だけは CX の `integration.md` と ES の `fulfillment-overview.md` に収録）
- CX の `detect-intent-stream`（約 3,000 行）、ES の audit logging（約 4,700 行）と旧 integration
- 他スキル・他ページと本文がほぼ同じページ: CX の `quick/setup`（gcp-gemini-enterprise-cx の CX Agent Studio の `quick/setup` に 81% 含まれる）と ES の `quick/setup`（CX の `quick/setup` と重複）
- CX Agent Studio（`ces`）・CCAI Platform・Customer Experience Insights は `gcp-gemini-enterprise-cx`
- docs が無い・取得できない: `dialogflow/docs/data-logging-terms` と `terms-trial-edition`（twin・HTML とも 404）、`dialogflow/docs/data/historic-release-notes.pdf`（twin が 404）
- Console の操作手順の細部（各ページの Notes に省略した形式を記載）。Java / Go / C# / PHP / Ruby / C++ のコード例は多くを省いた（各ページの Notes に記載）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（IAM roles-permissions。ページの Notes に記載の取得日）
- 2026-12-24 に一部のページを再取得・追記した（`Source:` 行に日付を記載。それ以外のページは上記の取得日のまま）。リリースノートだけが根拠の記述は本文に「release notes」と日付を付けた
- gcloud は 593.0.0 の help（取得 2026-11-28。グループ `dialogflow`。`gcloud alpha dialogflow` のみ）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（v2 / v2beta1 / v3 / v3beta1、取得 2026-11-14）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 11 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` または `Adapted from the official docs:` として元の記述を残す。公式のプレースホルダー（`PROJECT_ID` / `LOCATION` / `AGENT_ID` 等）は原文のまま残している
- webhook を扱うページは、公式が示す認証方法（service agent 認証・mTLS 等）をページの Notes に従って確認する。本スキルは独自の認証コードを足していない
- エージェント・flow・データセット等の削除や大量処理の例は、使い捨てのプロジェクトで試す（各ページの Notes に注意書き）
- 新しいメソッド・モデル・機能は公式 reference と release notes で確認する
