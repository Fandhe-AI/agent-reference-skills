---
name: aws-governance-ops
description: >
  AWS (Amazon Web Services) のガバナンス・運用系 API・データ型。abuse-signal・account・appconfig・appconfigdata・artifact・auditmanager・chatbot・config-service、controlcatalog の型。CreateAbuseReport・PutAlternateContact・EnableRegion・CreateApplication・CreateConfigurationProfile・StartDeployment・GetLatestConfiguration・GetReport・CreateAssessment・CreateCustomAction・PutConfigRule・SelectResourceConfig。IAM actions・boto3・CLI 名。部分収録
user-invocable: false
---

# aws-governance-ops

AWS (Amazon Web Services) のガバナンス・運用系スキル。API モデルごとの operation・データ型・エラー型を収録する（機械生成）。

- 収録済み（全 operation とデータ型・エラー型）: `abuse-signal`（AWS Abuse Signal API）・`account`（AWS Account）・`appconfig`（Amazon AppConfig）・`appconfigdata`（AWS AppConfig Data）・`artifact`（AWS Artifact）・`auditmanager`（AWS Audit Manager）・`chatbot`（AWS Chatbot）・`config-service`（AWS Config）・`controlcatalog`（AWS Control Catalog）・`controltower`（AWS Control Tower）・`devops-agent`（AWS DevOps Agent Service）・`fis`（AWS Fault Injection Simulator）・`health`（AWS Health APIs and Notifications）・`license-manager`（AWS License Manager）・`license-manager-linux-subscriptions`（AWS License Manager Linux Subscriptions）・`license-manager-user-subscriptions`（AWS License Manager User Subscriptions）・`mpa`（AWS Multi-party Approval）。ページ構成は下のディレクトリ構成
- 収録済み（データ型のみ、operation は未収録）: `notifications`（AWS User Notifications）の `shapes-1.md`
- 未収録: ほかのモデル（`notificationscontacts` 〜 `uxc`）と `notifications` の operation
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-governance-ops/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      abuse-signal/      # README.md / operations-1.md / shapes-1.md
      account/           # README.md / operations-1.md / shapes-1.md
      appconfig/         # README.md / operations-1.md〜operations-2.md / shapes-1.md
      appconfigdata/     # README.md / operations-1.md / shapes-1.md
      artifact/          # README.md / operations-1.md / shapes-1.md
      auditmanager/      # README.md / operations-1.md〜operations-2.md / shapes-1.md
      chatbot/           # README.md / operations-1.md / shapes-1.md
      config-service/    # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-3.md
      controlcatalog/    # README.md / operations-1.md / shapes-1.md
      controltower/      # README.md / operations-1.md / shapes-1.md
      devops-agent/      # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      fis/               # README.md / operations-1.md / shapes-1.md
      health/            # README.md / operations-1.md / shapes-1.md
      license-manager/   # README.md / operations-1.md〜operations-2.md / shapes-1.md
      license-manager-linux-subscriptions/ と license-manager-user-subscriptions/  # README.md / operations-1.md / shapes-1.md
      mpa/               # README.md / operations-1.md / shapes-1.md
      notifications/     # README.md / shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でモデルを探す
2. そのモデルの README.md から目的の operation またはデータ型を特定する
3. 該当ページを Read する

補足:
- operation は `### <Operation>` 見出しで引ける（例: `CreateAbuseReport`）
- `IAM actions` 行は Service Authorization Reference 由来。`devops-agent` の prefix は `aidevops:`
- 複数ページに分かれるモデル（`appconfig`・`auditmanager`・`config-service`・`devops-agent`・`license-manager`）は `operations-1.md`・`operations-2.md`（型は `shapes-N.md`）の両方を grep する。並びはアルファベット順ではない
- `notifications` は型のみ（operation は未収録）
- 範囲外の operation とモデルは引けない
- `Generated example (not in the official docs)` の要求行はモデル由来（`account`・`appconfigdata`・`controlcatalog`・`controltower`・`fis`・`health`・`license-manager-linux-subscriptions`・`license-manager-user-subscriptions`・`mpa` に各 1 件、`auditmanager`・`config-service`・`devops-agent`・`license-manager` に各 2 件［`operations-1.md`・`operations-2.md` に各 1 件］）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | README |
| --- | --- | --- |
| API 索引、収録モデルの一覧 | api | `references/api/README.md` |
| 濫用報告の提出・状況確認（`CreateAbuseReport`・`GetAbuseReportStatus`） | abuse-signal | `references/api/abuse-signal/README.md` |
| 代替連絡先・主連絡先・主メールアドレス・Region の opt-in・アカウント名（`PutAlternateContact`・`EnableRegion`） | account | `references/api/account/README.md` |
| アプリケーション・環境・構成プロファイル・デプロイ戦略・extension・experiment（`CreateApplication`・`StartDeployment`） | appconfig | `references/api/appconfig/README.md` |
| 構成データの取得（`GetLatestConfiguration`） | appconfigdata | `references/api/appconfigdata/README.md` |
| コンプライアンスレポート・契約・compliance inquiry（`GetReport`・`ListReports`） | artifact | `references/api/artifact/README.md` |
| 評価・フレームワーク・コントロール・証拠・委任・評価レポート（`CreateAssessment`・`GetEvidence`） | auditmanager | `references/api/auditmanager/README.md` |
| Slack / Microsoft Teams / Amazon Chime のチャネル構成・custom action・アカウント設定（`CreateSlackChannelConfiguration`） | chatbot | `references/api/chatbot/README.md` |
| Config ルール・構成レコーダー・配信チャネル・アグリゲーター・コンフォーマンスパック・修復・高度なクエリとデータ型（`PutConfigRule`・`SelectResourceConfig`） | config-service | `references/api/config-service/README.md` |
| コントロール・共通コントロール・コントロールのマッピング・ドメイン・目標の取得と一覧（`GetControl`・`ListControls`） | controlcatalog | `references/api/controlcatalog/README.md` |
| ランディングゾーン・ベースライン・コントロールの有効化／無効化と操作状況・タグ（`CreateLandingZone`・`EnableControl`） | controltower | `references/api/controltower/README.md` |
| AgentSpace・サービスの関連付け・asset・backlog task・chat・trigger・recommendation・Private Connection とデータ型（`CreateAgentSpace`・`AssociateService`） | devops-agent | `references/api/devops-agent/README.md` |
| 実験テンプレート・実験の開始／停止・アクション・ターゲットアカウント構成・safety lever（`CreateExperimentTemplate`・`StartExperiment`） | fis | `references/api/fis/README.md` |
| イベント・影響エンティティ・組織ビュー・タグ追跡（`DescribeEvents`・`DescribeAffectedEntities`・`EnableHealthServiceAccessForOrganization`） | health | `references/api/health/README.md` |
| ライセンス構成・grant・ライセンスのチェックアウト／チェックイン・トークン・レポートジェネレーター（`CreateLicenseConfiguration`・`CheckoutLicense`・`CreateGrant`） | license-manager | `references/api/license-manager/README.md` |
| Linux サブスクリプションの検出・BYOL サブスクリプションプロバイダー・サービス設定（`ListLinuxSubscriptions`・`RegisterSubscriptionProvider`） | license-manager-linux-subscriptions | `references/api/license-manager-linux-subscriptions/README.md` |
| ユーザーベースのサブスクリプション・ID プロバイダー・RDS ライセンスサーバーエンドポイント（`RegisterIdentityProvider`・`AssociateUser`・`CreateLicenseServerEndpoint`） | license-manager-user-subscriptions | `references/api/license-manager-user-subscriptions/README.md` |
| 承認チーム・ID ソース・承認セッション・ポリシー（`CreateApprovalTeam`・`CreateIdentitySource`・`GetSession`） | mpa | `references/api/mpa/README.md` |
| AWS User Notifications のデータ型（operation は未収録） | notifications | `references/api/notifications/README.md` |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS → `aws-iam`
- セキュリティサービス → `aws-security`
- CloudWatch / CloudTrail → `aws-observability`
- コスト管理・請求 → `aws-cost-billing`
- テンプレートによるプロビジョニング → `aws-cloudformation`
- サービス名から担当スキルを逆引き → `aws-services-index`
- Google Cloud の組織・アカウント基盤 → `gcp-foundation`、コンプライアンス → `gcp-security-compliance`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`abuse-signal` 2026-01-12・`account` 2021-02-01・`appconfig` 2019-10-09・`appconfigdata` 2021-11-11・`artifact` 2018-05-10・`auditmanager` 2017-07-25・`chatbot` 2017-10-11・`config-service` 2014-11-12・`controlcatalog` 2018-05-10・`controltower` 2018-05-10・`devops-agent` 2026-01-01・`fis` 2020-12-01・`health` 2016-08-04・`license-manager` 2018-08-01・`license-manager-linux-subscriptions` 2018-05-10・`license-manager-user-subscriptions` 2018-05-10・`mpa` 2022-07-26・`notifications` 2018-05-10）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_abuse-signal.html`・`list_account.html`・`list_appconfig.html`・`list_artifact.html`・`list_auditmanager.html`・`list_chatbot.html`・`list_config.html`・`list_controlcatalog.html`・`list_controltower.html`・`list_devops-agent.html`・`list_fis.html`・`list_health.html`・`list_license-manager.html`・`list_license-manager-linux-subscriptions.html`・`list_license-manager-user-subscriptions.html`・`list_mpa.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ）から `xform_name` で導出（`config-service` のディレクトリ名は `config`、`config/2014-11-12/service-2.json`）
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのページ（`config-service` は `configservice`）に載るコマンドのみ
- 訂正（`Corrected from the official docs`）の根拠: AWS AppConfig API Reference（`https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/`、取得 2026-12-17、CC BY-SA 4.0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と、operation・データ型ページの `## Notes` の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（docs.aws.amazon.com のポリシー例・コード例）は MIT-0。現在のページには含まれない
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy モデルの JSON AST の変換を含む）。公式例の無い operation には `Generated example (not in the official docs): ...` 行付きで要求行を生成して置いた。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
