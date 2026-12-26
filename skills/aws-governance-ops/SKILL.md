---
name: aws-governance-ops
description: >
  AWS (Amazon Web Services) のガバナンス・運用API・データ型。CreateAbuseReport・CreateApplication・PutConfigRule・StartAppAssessment・StartTestRun・CreateSupportPermit。abuse-signal・account・appconfig・appconfigdata・artifact・auditmanager・chatbot・config-service・controlcatalog・ram・resiliencehub・resiliencehubv2・resource-explorer-2・service-catalog・service-catalog-appregistry・support・supportauthz・trustedadvisor・uxc。IAM actions
user-invocable: false
---

# aws-governance-ops

AWS (Amazon Web Services) のガバナンス・運用系スキル。API モデルごとの operation・データ型・エラー型を収録する（機械生成）。

- 収録済み（全 operation とデータ型・エラー型）: `abuse-signal`・`account`・`appconfig`・`appconfigdata`・`artifact`・`auditmanager`・`chatbot`・`config-service`・`controlcatalog`・`controltower`・`devops-agent`・`fis`・`health`・`license-manager`・`license-manager-linux-subscriptions`・`license-manager-user-subscriptions`・`mpa`・`notifications`・`notificationscontacts`・`organizations`（AWS Organizations）・`ram`（AWS Resource Access Manager）・`resiliencehub`（AWS Resilience Hub）・`resiliencehubv2`（AWS Resilience Hub V2）・`resource-explorer-2`（AWS Resource Explorer）・`resource-groups`（AWS Resource Groups）・`resource-groups-tagging-api`（AWS Resource Groups Tagging API）・`service-catalog`（AWS Service Catalog）・`service-catalog-appregistry`（AWS Service Catalog App Registry）・`service-quotas`（AWS Service Quotas）・`ssm`（Amazon Simple Systems Manager (SSM)）・`ssm-contacts`・`ssm-guiconnect`（AWS SSM-GUIConnect）・`ssm-incidents`（AWS Systems Manager Incident Manager）・`ssm-quicksetup`（AWS Systems Manager QuickSetup）・`support`（AWS Support API）・`support-app`（AWS Support App）・`supportauthz`（SupportAuthZ）・`trustedadvisor`（TrustedAdvisor Public API）・`uxc`（AWS User Experience Customization）。正式名は `references/api/README.md`
- 収録済み（全 prefix）: IAM アクション（`references/iam-actions/`）の全 45 prefix。一覧と正式名は `references/iam-actions/README.md`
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
      abuse-signal/ account/ appconfigdata/ artifact/ chatbot/ controlcatalog/ controltower/ fis/ health/ mpa/ notifications/ notificationscontacts/ license-manager-linux-subscriptions/ license-manager-user-subscriptions/ service-quotas/ ssm-guiconnect/ ssm-incidents/ ssm-quicksetup/ support/ support-app/ supportauthz/ trustedadvisor/ uxc/  # 各 README.md / operations-1.md / shapes-1.md
      appconfig/         # README.md / operations-1.md〜operations-2.md / shapes-1.md
      auditmanager/      # README.md / operations-1.md〜operations-2.md / shapes-1.md
      config-service/    # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-3.md
      devops-agent/      # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      license-manager/   # README.md / operations-1.md〜operations-2.md / shapes-1.md
      organizations/     # README.md / operations-1.md〜operations-2.md / shapes-1.md
      ram/               # README.md / operations-1.md / shapes-1.md
      resiliencehub/     # README.md / operations-1.md〜operations-2.md / shapes-1.md
      resiliencehubv2/   # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      resource-explorer-2/ resource-groups/ resource-groups-tagging-api/ service-catalog-appregistry/  # 各 README.md / operations-1.md / shapes-1.md
      service-catalog/   # README.md / operations-1.md〜operations-2.md / shapes-1.md
      ssm-contacts/      # README.md / operations-1.md / shapes-1.md
      ssm/               # README.md / operations-1.md〜operations-3.md / shapes-1.md〜shapes-4.md
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md / abuse.md / account.md / account-resolution-center.md / action-recommendations.md / aidevops.md / appconfig.md / artifact.md / auditmanager.md / chatbot.md / cloudshell.md / config.md / consoleapp.md / controlcatalog.md / controltower.md / fis.md / health.md / license-manager.md / license-manager-linux-subscriptions.md / license-manager-user-subscriptions.md / mpa.md / notifications.md / notifications-contacts.md / organizations.md / ram.md / resiliencehub.md / resource-explorer.md / resource-explorer-2.md / resource-groups.md / servicecatalog.md / servicequotas.md / ssm.md / ssm-contacts.md / ssm-guiconnect.md / ssm-incidents.md / ssm-quicksetup.md / ssmmessages.md / support.md / support-console.md / supportapp.md / supportauthz.md / supportplans.md / tag.md / trustedadvisor.md / ts.md / uxc.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でモデルを探す
2. そのモデルの README.md から目的の operation またはデータ型を特定する
3. 該当ページを Read する

補足:
- operation は `### <Operation>` 見出しで引ける（例: `CreateAbuseReport`）
- `IAM actions` 行は Service Authorization Reference 由来。`devops-agent` の prefix は `aidevops:`
- 複数ページに分かれるモデル（`appconfig`・`auditmanager`・`config-service`・`devops-agent`・`license-manager`・`organizations`・`service-catalog`・`resiliencehub`・`resiliencehubv2`・`ssm`）は `operations-1.md`・`operations-2.md`（型は `shapes-N.md`）の両方を grep する（`ssm` は `operations-1.md`〜`operations-3.md` の 3 ページ）。並びはアルファベット順ではない
- `ssm` は全 operation を収録済み。`ssm` の型は `shapes-1.md`〜`shapes-4.md` に並びが不順で分かれるため 4 ページとも grep する。IAM prefix は `notificationscontacts` が `notifications-contacts:`、`service-quotas` が `servicequotas:`、`support-app` が `supportapp:`。`config-service` の IAM ページは `config`（`config:`）、`service-catalog` は `servicecatalog:`、`resource-groups-tagging-api` は `tag:`。`resource-explorer` は公式名 Tag Editor のページで、AWS Resource Explorer の IAM は `resource-explorer-2`。`account-resolution-center`・`action-recommendations`・`cloudshell`・`consoleapp`・`ssmmessages`（Amazon Message Gateway Service）・`support-console`（AWS Support Console）・`supportplans`（AWS Support Plans）・`ts`（AWS Diagnostic tools）は IAM ページのみで API モデルは無い
- IAM のアクション・resource type・condition key は `references/iam-actions/<prefix>.md`（全 prefix は `references/iam-actions/README.md`）で引く
- `Generated example (not in the official docs)` の要求行はモデル由来（ページ内の件数は `grep -c` で数える）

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
| 通知構成・イベントルール・通知ハブ・チャネル関連付け（`CreateNotificationConfiguration`・`CreateEventRule`） | notifications | `references/api/notifications/README.md` |
| メール連絡先の作成・有効化・アクティベーションコード送信（`CreateEmailContact`・`ActivateEmailContact`） | notificationscontacts | `references/api/notificationscontacts/README.md` |
| 組織・アカウント・OU・ポリシー・ハンドシェイク（`CreateAccount`・`AttachPolicy`・`InviteAccountToOrganization`・`ListCreateAccountStatus`・`MoveAccount`）とデータ型 | organizations | `references/api/organizations/README.md` |
| リソース共有・プリンシパル・リソース関連付け・managed permission とそのバージョン・招待・組織内共有の有効化（`CreateResourceShare`・`AssociateResourceShare`・`CreatePermission`） | ram | `references/api/ram/README.md` |
| アプリケーション・アプリバージョン・評価・レジリエンスポリシー・推奨テンプレート・メトリクスのエクスポート・リソースのインポート（`CreateApp`・`StartAppAssessment`・`PublishAppVersion`・`ImportResourcesToDraftAppVersion`） | resiliencehub | `references/api/resiliencehub/README.md` |
| サービス・システム・ユーザージャーニー・アサーション・ポリシー・テスト・テストラン・依存関係インサイト・障害モード評価・V1 からのインポートとデータ型（`CreateService`・`StartTestRun`） | resiliencehubv2 | `references/api/resiliencehubv2/README.md` |
| ビュー・インデックス・デフォルトビュー・検索・セットアップとデータ型（`CreateView`・`CreateIndex`・`Search`） | resource-explorer-2 | `references/api/resource-explorer-2/README.md` |
| リソースグループ・グループ設定・クエリ・tag-sync タスク・アカウント設定とデータ型（`CreateGroup`・`SearchResources`・`StartTagSyncTask`） | resource-groups | `references/api/resource-groups/README.md` |
| タグ付きリソースの取得・タグ付け／解除・コンプライアンスサマリー・レポート作成とデータ型（`GetResources`・`TagResources`・`StartReportCreation`） | resource-groups-tagging-api | `references/api/resource-groups-tagging-api/README.md` |
| ポートフォリオ・プロダクト・制約・プロビジョニングアーティファクト・TagOption・self-service action・共有・Organizations アクセス（`CreatePortfolio`・`ProvisionProduct`・`SearchProducts`・`UpdatePortfolio`）とデータ型 | service-catalog | `references/api/service-catalog/README.md` |
| アプリケーション・属性グループ・リソース関連付け・タグ・TagKey 構成（`CreateApplication`・`AssociateAttributeGroup`・`PutConfiguration`）とデータ型 | service-catalog-appregistry | `references/api/service-catalog-appregistry/README.md` |
| クォータ値・引き上げリクエスト・リクエストテンプレート・使用率レポート・Automatic Management・タグ（`ListServiceQuotas`・`RequestServiceQuotaIncrease`・`GetServiceQuota`）とデータ型 | service-quotas | `references/api/service-quotas/README.md` |
| タグ・アクティベーション・アソシエーション・ドキュメント・メンテナンスウィンドウ・パッチベースライン・OpsItem・Automation 実行（`AddTagsToResource`・`CreateDocument`・`CreateMaintenanceWindow`・`CreatePatchBaseline`・`PutParameter`・`SendCommand`・`StartSession`。`operations-1.md`〜`operations-3.md`。`GetParameter`・`GetCommandInvocation`・`DescribeParameters`）とデータ型（`Alarm`・`CommandInvocation`） | ssm | `references/api/ssm/README.md` |
| 連絡先・連絡チャネル・エスカレーション・エンゲージメント・ローテーション・オーバーライド・リソースポリシー・タグ（`CreateContact`・`StartEngagement`・`CreateRotation`）とデータ型 | ssm-contacts | `references/api/ssm-contacts/README.md` |
| RDP 接続録画設定（`GetConnectionRecordingPreferences`・`UpdateConnectionRecordingPreferences`）とデータ型 | ssm-guiconnect | `references/api/ssm-guiconnect/README.md` |
| レスポンスプラン・レプリケーションセット・インシデントレコード・タイムラインイベント・関連アイテム・finding・リソースポリシー・タグ（`StartIncident`・`CreateResponsePlan`・`CreateReplicationSet`）とデータ型 | ssm-incidents | `references/api/ssm-incidents/README.md` |
| configuration manager・設定定義・サービス設定・Quick Setup タイプ・タグ（`CreateConfigurationManager`・`ListQuickSetupTypes`・`GetConfiguration`）とデータ型 | ssm-quicksetup | `references/api/ssm-quicksetup/README.md` |
| AWS Support App の Slack チャネル構成・Slack ワークスペース登録・アカウントエイリアス（`CreateSlackChannelConfiguration`・`PutAccountAlias`・`RegisterSlackWorkspaceForOrganization`）とデータ型 | support-app | `references/api/support-app/README.md` |
| ケース・添付・コミュニケーション・サービス・重大度・Trusted Advisor チェック（`CreateCase`・`DescribeCases`・`AddCommunicationToCase`・`DescribeTrustedAdvisorChecks`）とデータ型 | support | `references/api/support/README.md` |
| サポートパーミット・パーミット要求・アクション一覧・タグ（`CreateSupportPermit`・`ListSupportPermits`・`RejectSupportPermitRequest`）とデータ型 | supportauthz | `references/api/supportauthz/README.md` |
| チェック・推奨事項・組織推奨事項・リソース除外・ライフサイクル更新（`ListChecks`・`ListRecommendations`・`UpdateRecommendationLifecycle`）とデータ型 | trustedadvisor | `references/api/trustedadvisor/README.md` |
| アカウントのカスタマイズ設定（`GetAccountCustomizations`・`UpdateAccountCustomizations`・`ListServices`）とデータ型 | uxc | `references/api/uxc/README.md` |
| 全 45 prefix（`references/iam-actions/README.md` の `Name` 列）の IAM アクション・リソース型・condition key | iam-actions | `references/iam-actions/README.md` |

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

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `2db75858fb106a3570a7f936172e785c7b2f12c1`、`b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（版は各ページの `source:` 行）
- operation と IAM アクションの対応（`IAM actions` 行）と `references/iam-actions/` のページ（アクション・リソース型・condition key）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_*.html`。対象は各ページの `## Notes` の `- Source:` 行）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）。ポリシー例の出典は各ページの `Snippet taken from` 行と `## Notes` の `- Source:` 行
- boto3 メソッド名: `boto/botocore` 1.44.15、1.45.7 または 1.45.8（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json`（版は各ページの `source:` 行と同じ）から `xform_name` で導出（`config-service` のディレクトリ名は `config`、`config/2014-11-12/service-2.json`）
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）、2.44.7（取得 2026-12-23）または 2.44.8（取得 2026-12-26。ページごと）の各モデルのページ（`config-service` は `configservice`）に載るコマンドのみ
- 訂正（`Corrected from the official docs`）の根拠: AWS AppConfig API Reference（`https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/`、取得 2026-12-17、CC BY-SA 4.0）と AWS Resilience Hub User Guide（`https://docs.aws.amazon.com/resilience-hub/latest/userguide/security-iam-resilience-cross-account-roles.html`、取得 2026-12-19、CC BY-SA 4.0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行、`references/iam-actions/` のページと、operation・データ型ページの `## Notes` の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（docs.aws.amazon.com のポリシー例・コード例）は MIT-0（`iam-actions/` のうち `Snippet taken from` 行を持つページのポリシー例。`grep -l 'Snippet taken from'` で確認）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy モデルの JSON AST の変換を含む）。公式例の無い operation には `Generated example (not in the official docs): ...` 行付きで要求行を生成して置いた。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
