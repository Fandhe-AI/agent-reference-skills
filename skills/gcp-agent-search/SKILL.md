---
name: gcp-agent-search
description: >
  Google Cloud (GCP) の Agent Search (旧 Vertex AI Search、Discovery Engine API) と Gemini Enterprise (旧 Agentspace)。app・engine・data store・ingestion・search / streamAnswer / summarySpec・ranking・serving controls・user events・autocomplete・CMEK・コネクタ・ADK / A2A agent 登録・REST・IAM。Gemini Developer API は google-gemini-api、Agent Platform は gcp-agent-platform。
user-invocable: false
---

# gcp-agent-search

Google Cloud (GCP) の検索・アンサー生成・社内エージェント基盤スキル。Agent Search（旧 Vertex AI Search。API は引き続き Discovery Engine、`discoveryengine.googleapis.com`）と Gemini Enterprise（旧 Agentspace）を扱う。

- Agent Search: app（engine）・data store・取り込み（website / 非構造化 / 構造化 / FHIR）・スキーマ・parse と chunk・ドメイン検証・search / `searchLite`・filter・boost・`streamAnswer`・check grounding・`summarySpec`・snippets・ranking API・custom ranking・serving controls（one-way synonyms を含む）・Knowledge Graph による query 拡張（Preview）・user events・autocomplete・CMEK・データソースのアクセス制御・VPC Service Controls・Organization Policy
- Gemini Enterprise: エディションとライセンス・app 作成・Assistant 設定・コネクタと data store（Cloud Storage・BigQuery・Knowledge Catalog・custom MCP server）・ADK / A2A agent の登録と共有・`streamAssist` による agent 呼び出し（登録した ADK / A2A agent の headless 呼び出しは A2A エンドポイント）・Agent Registry からの取り込み・app 単位の IAM policy・identity provider（Workforce Identity Federation）
- 機械生成: REST（Discovery）`discoveryengine` 1 API、メッセージスキーマ 1692 件、IAM（`roles/discoveryengine.*`）

参照本文は英語（公式ドキュメントの原語）。**製品専用の gcloud グループはこれらのプロダクトに無い**ため本スキルは gcloud のカテゴリを持たず、手順の正は REST・クライアントライブラリ・コンソール。認証（ADC・サービスアカウント）・IAM・組織ポリシー・VPC Service Controls などの共通の gcloud コマンドは、使う手順のページに例として収録する（探索手順 2）。REST を `curl` で呼ぶ例は、`gcloud auth print-access-token` で得た bearer token を変数 `TOKEN` に入れ、`-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN")` で渡し、コマンド全体を `( set +x; set +a; ... )` のサブシェルで実行する（呼び出し元の `set -a`（allexport）を `set +a` で切り、サブシェル内で代入した値を自動 export させない。token を curl の引数に載せず、`set -x` のトレースにも出さず、`TOKEN` を呼び出し元のシェルに残さない。サブシェル先頭の `unset` で、代入する変数（`TOKEN`・入力・本文）の呼び出し元の `export` も外し、`curl` などの環境変数に token や本文を入れない。`curl` の第 1 引数は `-q` にして `.curlrc` を読ませない（`trace` / `trace-ascii` の設定で送信ヘッダーの token がファイルに記録されないため。curl のマニュアルは `-q, --disable` について「If used as the first parameter on the command line, the curlrc config file is not read or used.」と書く）。`-H @file` は curl 7.55.0 以降、HTTP 4xx/5xx で非ゼロ終了にする `--fail-with-body` は 7.76.0 以降、`<(...)` は bash / zsh が必要）。

名称の対応（出典 https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes 、取得 2026-11-21）: Vertex AI Search → Agent Search、Agentspace → Gemini Enterprise、Vertex AI → Gemini Enterprise Agent Platform（Agent Platform）。API 名・IAM ロールの接頭辞（`roles/discoveryengine.*`）は旧名のまま。

## ディレクトリ構成

```text
skills/gcp-agent-search/
  SKILL.md
  references/
    rest/                                # 機械生成: Discovery 由来のメソッド表
      README.md
      discoveryengine/
        README.md
        discoveryengine-1.md ... discoveryengine-4.md   # 4 ページ
    rest-schemas/                        # 機械生成: メッセージスキーマ
      README.md
      discoveryengine/
        README.md
        discoveryengine-1.md ... discoveryengine-12.md  # 12 ページ
    iam/                                 # 機械生成: IAM roles-permissions reference
      README.md
      discoveryengine-1.md ... discoveryengine-4.md     # 4 ページ
    agent-search-overview-setup/         # 14 ページ: 概要・セットアップ・認証・IAM・app 作成・LRO
      README.md
      <page>.md
    data-stores-ingestion/               # 6 ページ: データ準備・スキーマ・parse / chunk・website indexing
      README.md
      <page>.md
    search-query-results/                # 3 ページ: search・filter・boost
      README.md
      <page>.md
    answers-summaries/                   # 7 ページ: streamAnswer・grounding・summary・snippets・モデル
      README.md
      <page>.md
    user-events-autocomplete/            # 5 ページ: user events・autocomplete
      README.md
      <page>.md
    ranking-serving-controls/            # 6 ページ: ranking・serving controls・relevance filter・Knowledge Graph
      README.md
      <page>.md
    security-identity-access/            # 8 ページ: CMEK・ACL・VPC-SC・identity・Organization Policy
      README.md
      <page>.md
    gemini-enterprise-overview-apps/     # 7 ページ: クイックスタート・エディション・app・ライセンス・agents 概要
      README.md
      <page>.md
    gemini-enterprise-connectors-data-stores/  # 7 ページ: コネクタ・data store・custom MCP server
      README.md
      <page>.md
    gemini-enterprise-agents-admin/      # 6 ページ: ADK / A2A agent の登録・共有・呼び出し・IAM
      README.md
      <page>.md
```

収録ページ数は機械生成 20（rest 4・rest-schemas 12・iam 4）と手書き 69 の計 89。`references/rest/` `references/rest-schemas/` の API は `discoveryengine`（Discovery Engine API）のみ。メソッドは 4 分割（billingAccounts・projects。`projects.locations.collections.dataStores` / `engines`・`userEvents`・`rankingConfigs`・`sampleQuerySets` 等）、IAM は 4 分割（`discoveryengine-1` はロール 5、`discoveryengine-2` はロール 12 と権限、`discoveryengine-3` / `discoveryengine-4` は権限の続き）。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（各カテゴリ（サブディレクトリ）に README.md がある。ガイド直下に README.md は無い）。Agent Search（検索 app）は `agent-search-overview-setup` から、Gemini Enterprise（社内アシスタント・agent）は、agent の登録・共有・呼び出しなら `gemini-enterprise-agents-admin`、app の作成・設定・アシスタントの機能なら `gemini-enterprise-overview-apps` から入る
2. gcloud コマンド → 製品専用のコマンドグループとカテゴリは無い（手順は REST・クライアントライブラリ・コンソール）。認証・セットアップ用の共通コマンドの例は次のページにある: ADC・サービスアカウント・IAM（`gcloud auth application-default login`・`gcloud iam service-accounts`・`gcloud projects add-iam-policy-binding`）は `references/agent-search-overview-setup/authentication.md`、`gcloud init` は `references/agent-search-overview-setup/before-you-begin.md`、`gcloud org-policies` は `references/security-identity-access/org-policy-custom-constraints.md`、`gcloud access-context-manager` は `references/security-identity-access/use-vpc-service-controls.md`、A2A agent の `gcloud run services add-iam-policy-binding` は `references/gemini-enterprise-agents-admin/register-and-manage-an-a2a-agent.md`。REST を `curl` で呼ぶときの bearer token は `gcloud auth print-access-token` で得て `TOKEN` 経由のヘッダーファイルで渡し、`set +x; set +a; unset TOKEN;` で始まるサブシェルの中で `curl -q`（第 1 引数で `.curlrc` を読まない）として実行する。gcloud 全般は `gcp-cli`
3. REST（メソッド・パス・パラメータ）→ `references/rest/discoveryengine/README.md`、メッセージ型 → `references/rest-schemas/discoveryengine/README.md`。メソッドのパスは `projects.locations.collections.dataStores...` / `engines...` / `dataStores...`（collection 無し）と複数の系統があるため、メソッド ID で grep する
4. IAM ロール・権限 → `references/iam/README.md` の索引から引く。ロール ID（例: `roles/discoveryengine.admin`・`roles/discoveryengine.editor`・`roles/discoveryengine.user`・`roles/discoveryengine.viewer`）や権限（例: `discoveryengine.servingConfigs.search`）で `references/iam/` 配下を grep する。ファイルは 4 分割のため全体を grep する
5. 検索の挙動の調整（filter・boost・ranking・serving controls・relevance filter・prefix / partial matching・one-way synonyms・Knowledge Graph による query 拡張）は `search-query-results` と `ranking-serving-controls`、生成回答（`streamAnswer`・summary・grounding。agentic retrieval は非推奨）は `answers-summaries`
6. エージェントの登録・共有・呼び出しは `gemini-enterprise-agents-admin`。Agent Runtime 上に ADK agent を作る側は `gcp-agent-platform`（他スキルは下記「他スキルとの使い分け」）

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/discoveryengine.*`） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Discovery Engine API（`discoveryengine`）のメソッド（dataStores・engines・documents・userEvents・servingConfigs 等） | rest/discoveryengine | [references/rest/discoveryengine/README.md](references/rest/discoveryengine/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| Discovery Engine API の各メッセージ型（1692 件） | rest-schemas/discoveryengine | [references/rest-schemas/discoveryengine/README.md](references/rest-schemas/discoveryengine/README.md) |
| Agent Search の始め方（プロジェクト・課金・API の有効化）・カスタム検索のチェックリスト・Enterprise edition | agent-search-overview-setup | [references/agent-search-overview-setup/README.md](references/agent-search-overview-setup/README.md) |
| 認証（ADC・API キー・impersonation）・IAM ロール・検索 app（engine）の作成・対応言語 | agent-search-overview-setup | [references/agent-search-overview-setup/README.md](references/agent-search-overview-setup/README.md) |
| long-running operation の確認・Programmable Search Engine からの移行 | agent-search-overview-setup | [references/agent-search-overview-setup/README.md](references/agent-search-overview-setup/README.md) |
| データの準備（website・非構造化・構造化・FHIR）・data store の作成と取り込み | data-stores-ingestion | [references/data-stores-ingestion/README.md](references/data-stores-ingestion/README.md) |
| スキーマの指定・ドキュメントの parse と chunk（RAG 向け）・advanced website indexing・ドメイン検証 | data-stores-ingestion | [references/data-stores-ingestion/README.md](references/data-stores-ingestion/README.md) |
| 検索結果の取得とプレビュー（`search` / `searchLite`）・メタデータ filter（`EXISTS`・`STARTS_WITH` / `CONTAINS` の prefix / partial matching）・boost（`boostSpec`） | search-query-results | [references/search-query-results/README.md](references/search-query-results/README.md) |
| `streamAnswer` による生成回答・check grounding・検索の要約（`summarySpec`）・snippets・extractive content | answers-summaries | [references/answers-summaries/README.md](references/answers-summaries/README.md) |
| agentic retrieval のストリーミング（非推奨）・回答生成モデルのバージョン・safety settings と fallback | answers-summaries | [references/answers-summaries/README.md](references/answers-summaries/README.md) |
| user events の種類と必須項目・記録（JavaScript pixel・`userEvents.write`）・過去分の import・purge | user-events-autocomplete | [references/user-events-autocomplete/README.md](references/user-events-autocomplete/README.md) |
| autocomplete（`completeQuery`）の設定・denylist・言語 boost | user-events-autocomplete | [references/user-events-autocomplete/README.md](references/user-events-autocomplete/README.md) |
| retrieval と ranking の仕組み・Ranking API（`rankingConfigs.rank`）・custom ranking | ranking-serving-controls | [references/ranking-serving-controls/README.md](references/ranking-serving-controls/README.md) |
| serving controls（boost・filter・synonyms・one-way synonyms・redirect・promote）・relevance filter（`relevanceFilterSpec`）・Knowledge Graph による query 拡張（`queryKnowledgeEnhancement`、Preview） | ranking-serving-controls | [references/ranking-serving-controls/README.md](references/ranking-serving-controls/README.md) |
| CMEK・データソースの ACL・VPC Service Controls・Organization Policy の custom constraints | security-identity-access | [references/security-identity-access/README.md](references/security-identity-access/README.md) |
| コンプライアンス・データ ガバナンス・Gemini Enterprise のセキュリティ概要・identity provider の設定 | security-identity-access | [references/security-identity-access/README.md](references/security-identity-access/README.md) |
| Gemini Enterprise のクイックスタート・エディション・app 作成・app と data store の関係・blended search（複数 data store を接続した app の検索と制限）・ライセンスの配布と割り当て | gemini-enterprise-overview-apps | [references/gemini-enterprise-overview-apps/README.md](references/gemini-enterprise-overview-apps/README.md) |
| agent の種類・Agent Gallery・Assistant の設定とチャット | gemini-enterprise-overview-apps | [references/gemini-enterprise-overview-apps/README.md](references/gemini-enterprise-overview-apps/README.md) |
| コネクタと data store の概念・同期の種類とスケジュール・Cloud Storage / BigQuery / Knowledge Catalog の接続・custom MCP server | gemini-enterprise-connectors-data-stores | [references/gemini-enterprise-connectors-data-stores/README.md](references/gemini-enterprise-connectors-data-stores/README.md) |
| ADK agent・A2A agent の登録と管理・Agent Registry からの取り込み・agent の共有と所有権の移転 | gemini-enterprise-agents-admin | [references/gemini-enterprise-agents-admin/README.md](references/gemini-enterprise-agents-admin/README.md) |
| `streamAssist` での agent 呼び出し（Core Assistant・Deep Research・Workflow Builder の chat agent / workflow。登録した ADK / A2A agent の headless 呼び出しは A2A エンドポイント）・app 単位の IAM policy（`getIamPolicy` / `setIamPolicy`） | gemini-enterprise-agents-admin | [references/gemini-enterprise-agents-admin/README.md](references/gemini-enterprise-agents-admin/README.md) |

## 他スキルとの使い分け

- `google-gemini-api` — Gemini Developer API（aistudio.google.com、Google AI Studio の API キー）と Gen AI SDK。本スキルは Google Cloud 上の Agent Search / Gemini Enterprise
- `gcp-agent-platform` — Agent Platform（旧 Vertex AI）。Gemini モデルの呼び出し・RAG Engine・Vector Search（Agent Retrieval）・Agent Runtime（旧 Agent Engine）での ADK agent の開発とデプロイ・Agent Registry / Agent Gateway・Agent Identity。本スキルは登録済み agent を Gemini Enterprise の app から使う側
- `gcp-gemini-enterprise-cx` — Gemini Enterprise for Customer Experience（CX Agent Studio）・Customer Experience Insights・CCAI Platform。名称が似ているが別製品で、本スキルの Gemini Enterprise はナレッジワーカー向けの社内アシスタント・検索
- `gcp-integration` — Application Integration と Integration Connectors。Gemini Enterprise のコネクタとは別製品（名称が近い）
- `gcp-knowledge-catalog` — Knowledge Catalog。本スキルは Gemini Enterprise からの federated query 接続のページのみ
- `gcp-bigquery` — BigQuery。本スキルは BigQuery を data store として接続するガイドのみ
- `gcp-storage` — Cloud Storage。本スキルは Cloud Storage を data store として取り込むガイドのみ
- `gcp-security` — Cloud KMS・Secret Manager・VPC Service Controls の本体。本スキルは Agent Search の CMEK 登録と VPC-SC の設定のガイド
- `gcp-security-compliance` — Model Armor・Security Command Center（AI protection）
- `gcp-foundation` — IAM 全般・サービスアカウント・Workload Identity Federation・ADC・Organization Policy・クォータ全般。本スキルは製品別ロールの機械生成ページと Workforce Identity の設定
- `gcp-observability` — Cloud Logging / Monitoring / Trace
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通パターン
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-ai-apis` — Retail API / AI Commerce Search・Speech / Translation / Vision 等
- `gcp-dialogflow` — Agent Assist・Dialogflow（CX / ES）
- `anthropic-*` — Claude 自体。Google 側の Agent Runtime / ADK は Claude Code・Agent SDK・OpenAI Agents とは別

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- Gemini Enterprise のコネクタ別ページ（331 件）。ただし個別ガイドとして収録したものがあり、`gemini-enterprise-connectors-data-stores/` の Cloud Storage（`connect-cloud-storage.md`）・BigQuery（`connect-bigquery.md`）・Knowledge Catalog（`connect-knowledge-catalog.md`）・custom MCP server（`set-up-custom-mcp-server.md`）の 4 件。Google Drive・Gmail・Google Calendar などの Google データソースと、Jira Cloud・Confluence Cloud・ServiceNow などのサードパーティコネクタの個別ページは未収録で、提供段階と一覧は `create-data-store.md`（Google データソース）と `introduction-to-connectors-and-data-stores.md`（サードパーティ）にある。まずカテゴリの README.md を確認する
- 新しい版の Gemini（Gemini Team などのプラン、`gemini-enterprise/client` 配下の docs）。本スキルの Gemini Enterprise は公式が "Gemini Enterprise (Classic)" と呼ぶ側
- Retail API / AI Commerce Search（`gcp-ai-apis` の担当）
- 料金（取得していない。公式の料金ページを確認する）
- Console の操作手順の細部（各ページの Notes に省略した形式を記載）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-21（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin。更新したページは 2026-12-23 で、`.md.txt` が HTML より古いページは HTML 版が根拠。取得日は各ページの Notes）、2026-12-23（IAM の機械生成ページ、roles-permissions reference。手書きページが引く出典の取得日は各ページの Notes。`gemini-enterprise-*/` の一部は 2026-12-23 に再取得）
- REST・スキーマは `google-api-python-client` 同梱の Discovery document。版は v2.204.1（commit `e891d4c`、revision 20261202）。製品専用の gcloud グループは無いため gcloud の機械生成ページは持たない。共通コマンドの例の一部は gcloud 593.0.0 の help から借り、そのページの Notes に `Snippet taken from` で出典を記す
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 10 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` 等で理由を残す
- 終了・非推奨（references で確認したもの）:
  - agentic retrieval を使う `streamAnswer` は非推奨で 2027-01-31 より後は利用できない。agentic retrieval なしの `streamAnswer` は対象外（`answers-summaries/agentic-retrieval-stream-answer.md` の出典 https://docs.cloud.google.com/generative-ai-app-builder/docs/agentic-retrieval-stream-answer ）
  - Agent Search for healthcare は非推奨で 2027-05-15 以降は利用できない（`data-stores-ingestion/prepare-data.md` の出典 https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data ）
  - Grounded Generation API は非推奨で新規リクエストを受け付けない。本スキルは現行機能として扱わない（`answers-summaries` 参照。出典 https://docs.cloud.google.com/generative-ai-app-builder/docs/grounded-gen ）
- 新しいメソッド・機能は公式 reference で確認する
