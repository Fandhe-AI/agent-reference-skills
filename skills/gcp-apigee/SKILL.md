---
name: gcp-apigee
description: >
  Google Cloud (GCP) の Apigee (Apigee / Apigee hybrid) API プロキシ開発。flows・shared flows・ポリシー (DecisionCallout・Quota・SpikeArrest・OAuthv2・VerifyAPIKey・JWT・AssignMessage・SemanticCache・LLMTokenQuota)・YAML プロキシ・AI gateway・MCP・Advanced API Security・API products・monetization・Apigee in VS Code、gcloud apigee、REST apigee。Edge・hybrid 運用・API Gateway・API hub は別
user-invocable: false
---

# gcp-apigee

Google Cloud (GCP) の Apigee（Apigee と Apigee hybrid）の開発側のスキル。収録範囲は次のとおり。

- 概念・プロビジョニングの概要（organization・environment・environment group・評価組織・Application Integration 連携）
- API プロキシ開発（flows・route・flow hooks・shared flows・プロキシ間接続・ポリシーのアタッチ・resource files）
- フロー変数・条件・フォールトハンドリング
- LLM API proxy、1 hostname に複数の MCP server
- ポリシー（Quota / SpikeArrest、キャッシュ / KVM、メディエーション、OAuthv2 / VerifyAPIKey / BasicAuthentication、JWT / JSON threat protection、Extension / Callout、AssignMessage、AI / LLM 系、semantic cache）
- YAML プロキシ（Feature Templates）と AI gateway、streaming、GraphQL
- MCP（Apigee 上の MCP）と Apigee Extension Processor
- デプロイ・環境（UI でのデプロイ、archive deployment、バックエンドの負荷分散）
- Apigee in VS Code（ローカル開発・emulator・テスト）
- OAuth・API キー・クライアントアプリの登録・スコープ・JWT
- Advanced API Security（security scores・abuse detection・security actions）
- API モニタリング・analytics・アラート・fault codes・shadow API discovery
- API products・開発者・アプリ・統合ポータル・monetization
- リファレンス（プロキシ設定・条件・変数・limits・命名規則、JavaScript オブジェクトモデル、message template）

機械生成の層として、gcloud `apigee`、REST `apigee`、メッセージスキーマ、IAM ロール・権限（`apigee`）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **対象は Apigee と Apigee hybrid**。多くのページは両方に適用される旨を書いている。DecisionCallout と 1 hostname の複数 MCP server は Apigee のみ。Apigee Edge は別サイト（docs.apigee.com）の別ドキュメントで、本スキルには無い
- **hybrid のインストール・運用・トラブルシュート・IAM・ネットワークは `gcp-apigee-ops`**。本スキルは API プロキシ・ポリシー・セキュリティ機能・公開（API products / ポータル）の開発側
- **Apigee のポリシー名と同名の別製品に注意**: Model Armor（`gcp-security-compliance`）や Vector Search（`gcp-agent-platform`）はポリシーから呼び出す対象で、製品本体の設定は各スキルが担当する
- Apigee API（`apigee.googleapis.com`）の REST は `references/rest/apigee/`、IAM ロールは `references/iam/` で引く

## 非推奨・終了（原文のまま、範囲を限る）

出典は `data/lifecycle.json` の `apigee` エントリ（取得 2026-11-30。https://docs.cloud.google.com/apigee/docs/deprecations.md.txt ほか）。hybrid の旧版の行だけは supported-platforms ページ（https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms、取得 2026-12-23）が出典（`data/lifecycle.json` の該当記述は 1.13 以前のまま）。**機能単位の告知であり、Apigee・Apigee hybrid は継続**する。

- **Apigee Classic UI**: 廃止告知 2025-05-29、終了日 2025-08-29。release notes（2025-11-02）は「The Apigee Classic UI shutdown is complete. The shutdown was finalized on November 2, 2025」。deprecations ページの現行の表は 2025-08-29 のままで、両方を原文のまま残す。移行先は Google Cloud コンソールの Apigee
- **`apigeectl`**: deprecated 2024-04-17、終了日 2025-04-17。移行先は Helm（運用は `gcp-apigee-ops`）
- **ProxyV2 / TargetV2 メトリクス**: 2024-04-17 / 2025-04-17
- **Configurable API proxies (Preview)**: 2023-08-17 / 2023-11-10
- **Gemini Code Assist `@Apigee` ツール**: 2025-10-09 / 2025-10-14
- **GenAI Incident Summary (Preview)**: deprecated and shut down as of July 10, 2026（release notes は July 9, 2026 と書き、両方を原文のまま残す）
- **Apigee hybrid の旧版**: 「The official EOL dates for Apigee hybrid versions 1.14 and older have been reached.」（supported-platforms ページ）
- **API hub 側の告知**（Vertex AI Extensions、Apigee プラグインの pull-based ingestion、Apigee proxy deployment attributes）は `gcp-api-management` の担当

## ディレクトリ構成

```text
skills/gcp-apigee/
  SKILL.md
  references/
    gcloud/                                       # 機械生成: gcloud 593.0.0 / 596.0.1 の help（apigee グループ）
      README.md
      apigee/
        README.md
        apigee-apis.md apigee-applications.md apigee-archives.md
        apigee-deployments.md apigee-developers.md apigee-environments.md
        apigee-operations.md apigee-organizations.md apigee-products.md
    rest/                                         # 機械生成: Discovery 由来のメソッド表
      README.md
      apigee/
        README.md
        apigee-1.md apigee-2.md apigee-3.md
    rest-schemas/                                 # 機械生成: メッセージスキーマ（349 件）
      README.md
      apigee/
        README.md
        apigee-1.md apigee-2.md apigee-3.md
    iam/                                          # 機械生成: IAM roles-permissions
      README.md
      apigee-1.md apigee-2.md apigee-3.md
    apigee-overview-concepts/                     # 12 ページ
    apigee-proxy-development/                     # 10 ページ
    apigee-flow-variables-faults/                 # 3 ページ
    apigee-yaml-proxy-ai-gateway/                 # 8 ページ
    apigee-deploy-environments/                   # 8 ページ
    apigee-local-dev-vscode/                      # 11 ページ
    apigee-policies-quota-spike-arrest/           # 5 ページ
    apigee-policies-cache-kvm/                    # 5 ページ
    apigee-policies-mediation/                    # 3 ページ
    apigee-policies-oauth-api-keys/               # 3 ページ
    apigee-policies-jwt-threat-protection/        # 6 ページ
    apigee-policies-extension-callout/            # 5 ページ
    apigee-policies-ai-llm/                       # 6 ページ
    apigee-policies-semantic-cache-tutorials/     # 6 ページ
    apigee-policies-assign-message/               # 6 ページ
    apigee-reference-proxy-config/                # 7 ページ
    apigee-reference-javascript-message-template/ # 10 ページ
    apigee-security-oauth-keys/                   # 9 ページ
    apigee-advanced-api-security/                 # 6 ページ
    apigee-api-monitoring-analytics/              # 7 ページ
    apigee-publish-products-portal/               # 13 ページ
    apigee-mcp-service-extensions/                # 6 ページ
```

手書きの 22 カテゴリが合計 155 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/apigee/` のコマンド数（リリーストラック合算）: 9 グループ 75 コマンド（`apis` 18 / `applications` 6 / `archives` 10 / `deployments` 6 / `developers` 6 / `environments` 5 / `operations` 4 / `organizations` 5 / `products` 15）。`archives` と `operations` は beta / alpha のみ
- `references/rest/apigee/` は `apigee` API の 3 分割（`hybrid`・`organizations`・`projects` リソース）、`references/rest-schemas/apigee/` は 133 + 151 + 65 のスキーマ
- `references/iam/` は `apigee` のロール（part 1 は 22 ロール、part 2 は 2 ロールと権限の索引）と権限の索引（part 2・3）

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. ポリシー名（`Quota`・`SpikeArrest`・`OAuthV2` 等）で探すときは、ポリシー系 9 カテゴリ（`apigee-policies-*`）の README を引く
3. gcloud コマンド → `references/gcloud/apigee/README.md` でグループを選ぶ。トラック（GA / beta / alpha）ごとに存在するコマンドが異なる
4. REST（メソッド・パス・パラメータ）→ `references/rest/apigee/README.md`、メッセージ型 → `references/rest-schemas/apigee/README.md`
5. IAM ロール・権限 → `references/iam/README.md`。ロールと権限索引が 3 ファイルに分かれるため全部を grep する
6. 旧名・旧機能で探されたとき → Classic UI は Google Cloud コンソールの Apigee、`apigeectl` は Helm（`gcp-apigee-ops`）。上記「非推奨・終了」を参照

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud apigee` の apis / deployments / developers / environments / organizations / products 等のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `apigee.googleapis.com` の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Apigee API のメッセージ型・enum を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| Apigee の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| Apigee とは何か・基本概念・organization 構造・environment と environment group・プロビジョニングの概要と権限・評価組織・Application Integration 連携 | apigee-overview-concepts | [references/apigee-overview-concepts/README.md](references/apigee-overview-concepts/README.md) |
| API プロキシの作成・flows・route・flow hooks・shared flows・プロキシ間の接続・ポリシーのアタッチと適用・resource files | apigee-proxy-development | [references/apigee-proxy-development/README.md](references/apigee-proxy-development/README.md) |
| フロー変数と条件・フォールトハンドリング・ポリシーエラーの扱い | apigee-flow-variables-faults | [references/apigee-flow-variables-faults/README.md](references/apigee-flow-variables-faults/README.md) |
| YAML でのプロキシ設定（Feature Templates）・AI gateway の構築・ストリーミング・GraphQL・プロキシ設計のベストプラクティス | apigee-yaml-proxy-ai-gateway | [references/apigee-yaml-proxy-ai-gateway/README.md](references/apigee-yaml-proxy-ai-gateway/README.md) |
| UI でのプロキシの作成・編集・デプロイ・undeploy・archive deployment・環境・バックエンドの負荷分散 | apigee-deploy-environments | [references/apigee-deploy-environments/README.md](references/apigee-deploy-environments/README.md) |
| Apigee in VS Code でのプロキシ・shared flow 開発・emulator・テスト・デプロイ・promote | apigee-local-dev-vscode | [references/apigee-local-dev-vscode/README.md](references/apigee-local-dev-vscode/README.md) |
| Quota・SpikeArrest・ResetQuota の設定・両者の使い分け | apigee-policies-quota-spike-arrest | [references/apigee-policies-quota-spike-arrest/README.md](references/apigee-policies-quota-spike-arrest/README.md) |
| ResponseCache・PopulateCache・LookupCache・KeyValueMapOperations・キャッシュキー | apigee-policies-cache-kvm | [references/apigee-policies-cache-kvm/README.md](references/apigee-policies-cache-kvm/README.md) |
| ExtractVariables・JSON to XML・RaiseFault | apigee-policies-mediation | [references/apigee-policies-mediation/README.md](references/apigee-policies-mediation/README.md) |
| OAuthV2・VerifyAPIKey・BasicAuthentication ポリシー | apigee-policies-oauth-api-keys | [references/apigee-policies-oauth-api-keys/README.md](references/apigee-policies-oauth-api-keys/README.md) |
| JWT の検証・デコード・JSON threat protection・VerifyIAM・AssertCondition | apigee-policies-jwt-threat-protection | [references/apigee-policies-jwt-threat-protection/README.md](references/apigee-policies-jwt-threat-protection/README.md) |
| JavaScript・Java callout・Python script・ServiceCallout・FlowCallout ポリシー | apigee-policies-extension-callout | [references/apigee-policies-extension-callout/README.md](references/apigee-policies-extension-callout/README.md) |
| LLM API proxy・LLMTokenQuota・DecisionCallout（Preview）・SanitizeUserPrompt・SanitizeLLMResponse（Model Armor 連携）ポリシー | apigee-policies-ai-llm | [references/apigee-policies-ai-llm/README.md](references/apigee-policies-ai-llm/README.md) |
| SemanticCacheLookup / Populate・PromptTokenLimit・LLM トークンポリシーと Model Armor ポリシーのチュートリアル | apigee-policies-semantic-cache-tutorials | [references/apigee-policies-semantic-cache-tutorials/README.md](references/apigee-policies-semantic-cache-tutorials/README.md) |
| AssignMessage ポリシー（Set / Add / Copy / Remove / AssignVariable / AssignTo・エラー） | apigee-policies-assign-message | [references/apigee-policies-assign-message/README.md](references/apigee-policies-assign-message/README.md) |
| プロキシバンドル設定・endpoint プロパティ・条件・変数・limits・命名規則のリファレンス | apigee-reference-proxy-config | [references/apigee-reference-proxy-config/README.md](references/apigee-reference-proxy-config/README.md) |
| JavaScript オブジェクトモデル・context オブジェクト・httpClient・crypto・message template の関数 | apigee-reference-javascript-message-template | [references/apigee-reference-javascript-message-template/README.md](references/apigee-reference-javascript-message-template/README.md) |
| API セキュリティ・OAuth 2.0・アクセストークン・API キー・クライアントアプリ・スコープ・JWT による OAuth | apigee-security-oauth-keys | [references/apigee-security-oauth-keys/README.md](references/apigee-security-oauth-keys/README.md) |
| Advanced API Security の有効化・security scores・abuse detection・security actions・ベストプラクティス | apigee-advanced-api-security | [references/apigee-advanced-api-security/README.md](references/apigee-advanced-api-security/README.md) |
| API モニタリング・analytics・カスタムレポート・アラート・fault codes・データのエクスポート・shadow API discovery | apigee-api-monitoring-analytics | [references/apigee-api-monitoring-analytics/README.md](references/apigee-api-monitoring-analytics/README.md) |
| API products の作成・開発者とアプリの管理・API の公開・統合ポータル・monetization | apigee-publish-products-portal | [references/apigee-publish-products-portal/README.md](references/apigee-publish-products-portal/README.md) |
| MCP（Model Context Protocol）の Apigee 経由での公開・1 hostname の複数 MCP server・ツールアクセス管理・Extension Processor（Application Load Balancer との連携） | apigee-mcp-service-extensions | [references/apigee-mcp-service-extensions/README.md](references/apigee-mcp-service-extensions/README.md) |

## 他スキルとの使い分け

本スキルは Apigee と周辺の API 管理を扱う 5 スキルの 1 つで、次のように分担する。

- `gcp-apigee-ops` — Apigee hybrid のインストール・運用・トラブルシュート・IAM・ネットワーク、`apigeectl` から Helm への移行、debug / trace の運用
- `gcp-api-management` — API Gateway・Cloud Endpoints・API hub（Apigee のデプロイ連携を含む API hub 側）
- `gcp-hybrid-migration` / `gcp-vmware-engine` — 移行・VMware 系。Apigee の開発とは別面
- `gcp-networking` / `gcp-load-balancing` — VPC・PSC・Application Load Balancer。Apigee Extension Processor が使う load balancer / traffic extension の製品側の設定は `gcp-load-balancing`
- `gcp-security` — Cloud Armor・KMS・Secret Manager・IAP
- `gcp-security-compliance` — Model Armor（Apigee のポリシーから呼び出す製品側の設定）・Security Command Center
- `gcp-agent-platform` / `gcp-agent-search` — Vector Search・Gemini モデル・Agent Search。SemanticCache・LLM 系ポリシーの呼び出し先の製品側
- `gcp-integration` — Application Integration・Integration Connectors（Apigee から連携するときの製品側）
- `gcp-run` / `gcp-gke` / `gcp-compute` — バックエンドのホスト先
- `gcp-devops` — Cloud Build・Artifact Registry・Cloud Deploy（CI/CD で Apigee をデプロイするときのパイプライン側）
- `gcp-iac` — Terraform・Infrastructure Manager
- `gcp-observability` — Cloud Logging・Cloud Monitoring（Apigee 固有の API monitoring と analytics は本スキル）
- `gcp-architecture` — API 管理を含む設計ガイド
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC・クォータ全般
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-cli` — gcloud 共通機能（install・config・auth・format / filter）
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/apigee/docs/ 配下、Edge は https://docs.apigee.com/）。

- Apigee Edge（Public Cloud / Private Cloud）— 別サイトの別ドキュメント
- Apigee hybrid のインストール・運用・トラブルシュート・ネットワーク・IAM の設計 — `gcp-apigee-ops`
- debug / trace・アンチパターン — `gcp-apigee-ops`
- Apigee Registry（`apigeeregistry`、IAM ページのみ）と API hub は `gcp-api-management`、Apigee Connect（`apigeeconnect`）は `gcp-apigee-ops`
- 料金・クォータ・SLA・release notes
- `gcloud apigee` 以外の API・CLI（`apigeectl` は終了済み）
- 収録していないポリシーの個別ページ（本スキルのポリシー系カテゴリに無いポリシーは公式の policy reference を確認する）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-12-23（更新したページ。各ページの `Source:` 行が正）、他の手書きガイドは 2026-11-30（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin。個別ページの Notes の retrieved 日付で確認する）、2026-11-14（IAM roles-permissions）
- gcloud は 593.0.0 の help（2026-11-30 生成）と 596.0.1 の help（2026-12-23 生成）、REST は `google-api-python-client` v2.204.1 同梱の Discovery document（commit `e891d4c`）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1 の表記が混在する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 22 カテゴリは公式ガイド由来の手書き
- `gcloud apigee` は `archives` と `operations` が beta / alpha のみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す
- Discovery の説明文の誤りは REST ページの Notes で訂正している。新しいメソッド・ポリシー・機能は公式 reference で確認する
