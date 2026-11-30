---
name: gcp-api-management
description: >
  Google Cloud (GCP) の API 管理。API Gateway (apigateway・gcloud api-gateway)・Cloud Endpoints (ESP / ESPv2・OpenAPI / gRPC・Endpoints Frameworks・gcloud endpoints)・API hub (Apigee API hub・apihub・plugins・MCP)・Service Infrastructure (Service Management / Service Control)・Service Broker / Apigee Registry の IAM。Apigee 本体は gcp-apigee / gcp-apigee-ops
user-invocable: false
---

# gcp-api-management

Google Cloud (GCP) の API 管理（Apigee 本体を除く）のスキル。収録範囲は次のとおり。

分割投入中: 以下の収録範囲と機械生成の層は完成形の内容。分割投入中のため、未投入のカテゴリ（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。

- API Gateway（API・API config・gateway、OpenAPI 2.0 / 3.x・gRPC、認証（API key・JWT・service account）、Cloud Run / Cloud Run functions / App Engine バックエンド、MCP・model routing・streaming、監視・ログ、API hub 連携）
- Cloud Endpoints（OpenAPI / gRPC の構成とデプロイ、ESP / ESPv2、ESPv2 の起動オプションと認証、CORS、ESP から ESPv2 への移行、監視・トレース・ログ、Endpoints Frameworks）
- API hub（Apigee API hub。プロビジョニング、API・version・spec・operation・deployment・attribute、plugin・curation、MCP proxy / tool、依存関係、insights・security score・observation）
- Service Infrastructure（Service Management API・Service Control API・Service Consumer Management。Endpoints と API Gateway の基盤）
- 機械生成の層として、gcloud 3 グループ（`api-gateway` / `apihub` / `endpoints`）、REST 2 API（`apigateway` / `apihub`）、メッセージスキーマ、IAM ロール・権限 5 サービス（`apigateway` / `apigeeregistry` / `apihub` / `endpoints` / `servicebroker`）

製品名: API hub のガイドは Apigee のドキュメント配下にあり、本文では「Apigee API hub」と呼ぶ。API 名は `apihub.googleapis.com`、gcloud グループは `apihub`。Apigee Registry（`apigeeregistry`）は IAM ページのみを持つ。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **Apigee 本体は別スキル**: Apigee X / hybrid のプロキシ開発・ポリシー・環境・運用は `gcp-apigee` / `gcp-apigee-ops`。本スキルの API hub は Apigee のドキュメント配下にあるが、API の登録・管理面（`apihub`）のみ
- **ESP と ESPv2 を取り違えない**: Endpoints は ESP または ESPv2 で動く。プラットフォーム別の対応は `endpoints-overview-openapi/about-cloud-endpoints.md`（例: App Engine flexible は ESP のみ、App Engine standard と Cloud Run functions は ESPv2 のみ）。移行は `endpoints-espv2-config-auth/migrate-to-esp-v2.md`
- **API Gateway と Cloud Endpoints は別製品**: OpenAPI の拡張（`x-google-*`）や quota の扱いが似ているが、デプロイ単位と用語（API config / gateway と service configuration / ESP）が異なる。Endpoints の OpenAPI を API Gateway に載せる手順は `api-gateway-openapi-grpc/endpoints-apis.md`
- **Preview の機能が多い**: API Gateway のカスタムドメイン・ロードバランサ連携・MCP、API hub の spec linter / spec boost / API observation などは各ページが Preview と明記する。GA 前提で使わず、各ページの表記を確認する
- `gcloud endpoints services` は Service Management の操作で、Service Infrastructure の手書きガイド（`service-infrastructure/`）と同じ API を指す

## 非推奨・終了（原文のまま、範囲を限る）

出典は `data/lifecycle.json` の各エントリ（`endpoints` / `endpointsportal` / `apihub` / `servicebroker` / `apigeeregistry`、取得 2026-11-30）と、該当ページの Notes の `- Deprecated:` 行。

- **Endpoints Frameworks v1（App Engine standard 環境）**: 「Cloud Endpoints Frameworks v1 (App Engine standard environment) \| August 2, 2017 \| September 3, 2018」（deprecated / shut down）。範囲は Frameworks v1 のみで、Cloud Endpoints（OpenAPI / gRPC と ESP / ESPv2）と Endpoints Frameworks v2 は継続（`endpoints-operations-frameworks/known-issues.md`）
- **Cloud Endpoints Portal**: 「Cloud Endpoints Portal was deprecated as an API documentation tool for Cloud Endpoints on March 21, 2022.」で 2023-03-21 に shut down。ガイドは持たず、`control-api-access.md` の Notes に出る
- **API hub（機能単位）**: 「The Vertex AI Extensions feature is no longer supported in API hub as of **September 8, 2025**.」、Apigee・Apigee hybrid plugin の pull-based ingestion は「no longer supported ... as of **July 31, 2025**」（既存の plugin は 2025-08 から push-based へ自動移行）。Apigee proxy deployment の属性も deprecated。API hub 本体は継続（`apihub-overview-provision/plugins.md` ほか）
- **Open Service Broker for Google Cloud（`servicebroker`）**: lifecycle の記録は deprecated で、日付は無し。SAP のガイドが「The Cloud Service Broker (`cloud-service-broker`) replaced the Open Service Broker for Google Cloud (`gcp-service-broker`（分割投入中で未配布。それまでは公式ドキュメント https://docs.cloud.google.com/ を引く）) as the service broker for Cloud Foundry.」と書く。IAM ページのみ収録
- **Apigee Registry（`apigeeregistry`）**: ロールは Preview（Beta）で、廃止の告知は確認できていない（lifecycle の status は unconfirmed）。IAM ページのみ収録
- **周辺の終了**: Container Registry は 2025-03-18 に shut down（`about-cloud-endpoints.md` の Notes。`gcr.io` の Artifact Registry 上のホストは影響なしと原文にある。担当は `gcp-devops`）。Endpoints Frameworks が使う App Engine standard の Python 2.7 / Java 8 は、`gcp-run` の support schedule で End of support 2024-01-31 / Deprecated 2026-01-31 / Decommissioned 2027-01-31（Frameworks の各ページの Notes）

## ディレクトリ構成

```text
skills/gcp-api-management/
  SKILL.md
  references/
    gcloud/                            # 機械生成: gcloud 593.0.0 の help
      README.md
      api-gateway/                     # 4 ファイル（api-configs / apis / gateways / operations）
      apihub/                          # 35 ファイル
      endpoints/                       # 4 ファイル（configs / operations / quota / services）
    rest/                              # 機械生成: Discovery 由来のメソッド表（2 API）（分割投入中: 収録済みは apigateway）
      README.md
      apigateway/
    iam/                               # 機械生成: IAM roles-permissions（5 ファイル）
      README.md
      apigateway.md apigeeregistry.md apihub.md endpoints.md servicebroker.md
    api-gateway-overview-deploy/       # 10 ページ
    api-gateway-openapi-grpc/          # 12 ページ
    api-gateway-auth-ops/              # 10 ページ
    api-gateway-mcp-streaming-api-hub/ # 10 ページ
    endpoints-overview-openapi/        # 14 ページ
    endpoints-openapi-espv2-deploy/    # 4 ページ
    endpoints-espv2-config-auth/       # 8 ページ
    endpoints-grpc/                    # 7 ページ
    endpoints-operations-frameworks/   # 12 ページ
    apihub-overview-provision/         # 14 ページ
    apihub-apis-specs-attributes/      # 9 ページ
    apihub-plugins-mcp-insights/       # 12 ページ
    service-infrastructure/            # 19 ページ
```

手書きの 13 カテゴリが合計 141 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/` のコマンド数（リリーストラック合算）: `api-gateway` 75（api-configs 15 / apis 24 / gateways 24 / operations 12）、`apihub` 168（alpha と GA）、`endpoints` 46（configs 6 / operations 9 / quota 4（alpha のみ）/ services 27）。`apihub` の長いコマンド群は `-1` / `-2`（`apis update`・`specs`・`deployments`・`plugins instances`）に分割されている
- `references/rest/` `references/rest-schemas/`（後続 PR で投入） は `apigateway`（v1 / v1beta）と `apihub`（v1）。`rest-schemas/apihub/` は `apihub-1.md` / `apihub-2.md` の 2 ファイル
- `references/iam/` の件数: API Gateway 5 ロール、Apigee Registry 4 ロール、API Hub 10 ロール、Cloud Endpoints 1 ロール（service agent）、Open Service Broker for Google Cloud 2 ロール

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/<group>/README.md`（`api-gateway` / `apihub` / `endpoints`）でコマンド群を選ぶ。GA・beta・alpha でコマンドが異なる
3. REST（メソッド・パス・パラメータ）→ `references/rest/README.md` の索引で収録済みの API を確認し、その `references/rest/<api>/README.md`、メッセージ型 → 各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas`（メッセージ型のページは後続 PR で投入）。`<api>` は `apigateway` / `apihub`（分割投入中: REST メソッドは `references/rest/README.md` に載っている API（`apigateway`）だけが収録済み。未収録の API は、各 API の公式 REST リファレンスか、この節の末尾にある未投入の API の Discovery document を引く。収録済みの API でページに無い型は、その API の REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、公式 REST リファレンスを引く）。Service Management / Service Control の REST は Discovery を収録していないため `service-infrastructure/` の手書きページを引く
4. IAM ロール・権限 → `references/iam/README.md` から引く。API Gateway・API hub・Endpoints の使い方側のロールは各手書きページ（`api-access-and-backend-security.md`・`iam-roles.md`・`control-api-access.md`）にもある
5. 旧名・別名で探されたとき → Apigee API hub は API hub、Endpoints の ESP の後継は ESPv2、Apigee Registry は IAM のみ
6. Service Broker・Apigee Registry はガイド・gcloud・REST が無く、IAM のみ

分割投入中: `references/rest/` は `apigateway` のみ収録済みで、`apihub` は後続 PR で投入する。メッセージ型のページ（`rest-schemas/`）も後続 PR で投入するため、それまで REST ページに名前だけ出る型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスで引く。それまで未投入の API・グループは、各 API の公式 REST リファレンスと gcloud の公式リファレンス（https://docs.cloud.google.com/sdk/gcloud/reference ）を引く。未投入の API の Discovery document: https://apihub.googleapis.com/$discovery/rest?version=v1 。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud api-gateway`（apis / api-configs / gateways / operations）・`gcloud apihub`・`gcloud endpoints` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| API Gateway・API hub の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| API Gateway・Apigee Registry・API Hub・Cloud Endpoints・Service Broker の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| API Gateway の概要・デプロイモデル・開発環境・API / API config / gateway の作成・クイックスタート・バックエンドの IAM・カスタムドメイン | api-gateway-overview-deploy | [references/api-gateway-overview-deploy/README.md](references/api-gateway-overview-deploy/README.md) |
| API Gateway の OpenAPI 2.0 / 3.x 拡張（`x-google-*`）・制限・OpenAPI 3.x への移行・パステンプレート・バックエンドへのデータ受け渡し・gRPC・Endpoints の OpenAPI を載せる | api-gateway-openapi-grpc | [references/api-gateway-openapi-grpc/README.md](references/api-gateway-openapi-grpc/README.md) |
| API Gateway の認証（API key・service account・JWT）・ロードバランサ（serverless NEG）・マルチリージョン・監視・ログ・トラブルシューティング | api-gateway-auth-ops | [references/api-gateway-auth-ops/README.md](references/api-gateway-auth-ops/README.md) |
| API Gateway の MCP・model routing・streaming・監査ログ・API hub 連携・App Engine バックエンド | api-gateway-mcp-streaming-api-hub | [references/api-gateway-mcp-streaming-api-hub/README.md](references/api-gateway-mcp-streaming-api-hub/README.md) |
| Cloud Endpoints の概要・ESP / ESPv2 の選択・アーキテクチャ・OpenAPI の構成・デプロイ・サービス名と config ID・バージョニング・custom nginx | endpoints-overview-openapi | [references/endpoints-overview-openapi/README.md](references/endpoints-overview-openapi/README.md) |
| Cloud Endpoints を Cloud Run・GKE・App Engine flexible・Compute Engine にデプロイしたい（ESPv2、API の有効化と API key） | endpoints-openapi-espv2-deploy | [references/endpoints-openapi-espv2-deploy/README.md](references/endpoints-openapi-espv2-deploy/README.md) |
| ESPv2 の起動オプション・ESP から ESPv2 への移行・認証（Google ID・custom JWT・service account）・API key・CORS・アクセス制御 | endpoints-espv2-config-auth | [references/endpoints-espv2-config-auth/README.md](references/endpoints-espv2-config-auth/README.md) |
| Endpoints for gRPC のサービス設定・transcoding・デプロイ・Cloud Run + ESPv2・認証・GKE のトラブルシューティング | endpoints-grpc | [references/endpoints-grpc/README.md](references/endpoints-grpc/README.md) |
| Endpoints の監視・ログ・トレース・トラブルシューティング・独自ドメイン・`cloud.goog` の DNS・API の削除と復元・Endpoints Frameworks | endpoints-operations-frameworks | [references/endpoints-operations-frameworks/README.md](references/endpoints-operations-frameworks/README.md) |
| API hub の概要・リソースの概念・プロビジョニング（CLI / Terraform / CMEK）・IAM・VPC Service Controls・プロジェクトの関連付け・検索・plugin・attribute | apihub-overview-provision | [references/apihub-overview-provision/README.md](references/apihub-overview-provision/README.md) |
| API hub の API・version・spec・operation・deployment の管理・spec の検証（linter）・spec boost・attribute・タグ | apihub-apis-specs-attributes | [references/apihub-apis-specs-attributes/README.md](references/apihub-apis-specs-attributes/README.md) |
| API hub の plugin・plugin instance・curation・MCP proxy / tool / API・依存関係・insights・security score・observation | apihub-plugins-mcp-insights | [references/apihub-plugins-mcp-insights/README.md](references/apihub-plugins-mcp-insights/README.md) |
| Service Management・Service Control・Service Consumer Management の API・サービス設定のデプロイと rollout・quota・telemetry・tenancy unit | service-infrastructure | [references/service-infrastructure/README.md](references/service-infrastructure/README.md) |

後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: `rest-schemas` / `rest/apihub`。収録済みのページは各カテゴリの README.md の索引で確認する

## 他スキルとの使い分け

同じ分割の 5 スキルで担当を分ける。

- `gcp-apigee` — Apigee X / hybrid のプロキシ開発・ポリシー・API product・開発者ポータル・セキュリティ。本スキルの API hub はその上の登録・管理面
- `gcp-apigee-ops` — Apigee のプロビジョニング・hybrid のインストール・運用・デバッグ
- `gcp-hybrid-migration` / `gcp-vmware-engine` — 移行（Migration Center 等）と VMware Engine。本スキルとは無関係

隣接する公開済みスキル（スキル名のみ参照）:

- `gcp-networking` — VPC・Cloud DNS・Private Service Connect。Endpoints の DNS（`cloud.goog`）は本スキルのガイドの範囲のみ
- `gcp-load-balancing` — Cloud Load Balancing・serverless NEG。API Gateway のロードバランサ連携は本スキルのガイドの範囲のみ
- `gcp-security` — IAP・Cloud Armor・Secret Manager・Identity Platform。API Gateway の App Engine バックエンドの IAP は本スキルのガイドの範囲のみ
- `gcp-run` — Cloud Run・Cloud Run functions・App Engine（旧 Cloud Functions）。API Gateway・Endpoints のバックエンド側
- `gcp-gke` — GKE。Endpoints の ESP / ESPv2 のデプロイ先としての GKE は本スキルのガイドの範囲のみ
- `gcp-compute` — Compute Engine（Endpoints の ESP のデプロイ先）
- `gcp-devops` — Artifact Registry（Container Registry からの移行）・Cloud Build
- `gcp-iac` — Terraform on Google Cloud。API hub の Terraform は本スキルのガイドの範囲のみ
- `gcp-observability` — Cloud Logging・Cloud Monitoring・Cloud Trace。Endpoints・API Gateway のログ・メトリクス・トレースは本スキルのガイドの範囲のみ
- `gcp-integration` — Application Integration。API hub の curation の Application Integration 設定は本スキルのガイドの範囲のみ
- `gcp-agent-platform` — Agent Platform（旧 Vertex AI）・Model Garden・Agent Registry。API Gateway の model routing は Model Garden のモデルへ送る設定側のみ、API hub の MCP API の Agent Registry 同期は連携の設定のみ
- `gcp-foundation` — IAM 全般・Resource Manager のタグ・サービスアカウント・クォータ全般・Service Usage
- `gcp-architecture` — アーキテクチャ ガイド
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `mcp-spec` — Model Context Protocol の仕様。本スキルの MCP は API Gateway・API hub が MCP を扱う設定のみ

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes
- Apigee 本体（`gcp-apigee` / `gcp-apigee-ops`）
- Cloud Endpoints Portal（`endpointsportal`、2023-03-21 に終了）— ガイドも IAM ページも作らない
- `api-registry`（全コマンドが削除済みで後継は Agent Registry）
- Open Service Broker for Google Cloud（`servicebroker`）と Apigee Registry（`apigeeregistry`）のガイド・gcloud・REST — IAM ページのみ
- Service Management API・Service Control API の REST リファレンス（Discovery の機械生成は収録せず、手書きガイドのみ）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-30（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（IAM roles-permissions）
- gcloud は 593.0.0 の help（2026-11-30 生成。グループ `api-gateway` / `apihub` / `endpoints`。`apihub` は GA と alpha）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/`（後続 PR で投入） `references/iam/` は機械生成。他の 13 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に元の記述を残す。公式のプレースホルダー（`PROJECT_ID` 等）は原文のまま残している
- Discovery の説明文の誤りは REST ページの Notes で訂正している。新しいメソッド・モデル・機能は公式 reference で確認する
