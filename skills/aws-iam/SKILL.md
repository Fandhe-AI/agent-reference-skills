---
name: aws-iam
description: >
  AWS (Amazon Web Services) の IAM・STS・IAM Roles Anywhere・IAM Identity Center(sso-admin・sso・sso-oidc)・Sign-In・Access Analyzer・Account Access・CredentialBroker・IAM Toolbox。CreateRole・AssumeRole・GetCallerIdentity・CreateTrustAnchor・CreateProfile・CreatePermissionSet・CreateAccountAssignment・CreateAnalyzer・ValidatePolicy・GetRoleCredentials・CreateToken、IAM アクション(sts:*)・condition key・ARN、データ型、boto3・AWS CLI 名。
user-invocable: false
---

# aws-iam

AWS (Amazon Web Services) の IAM / STS 系スキル。IAM Identity Center は管理 API (sso-admin)・ポータル API (sso)・OIDC (sso-oidc)。

- 収録済み:
  - API operation 表とデータ型（Smithy モデル由来）: `sts`・`accessanalyzer`・`account-access`・`account-access-runtime`・`credentialbroker`・`credentialbroker-control`・`iam-toolbox`・`iam`・`identitystore`・`rolesanywhere`・`signin`・`sso-admin`・`sso`・`sso-oidc`
  - IAM アクション（アクション・説明・アクセスレベル・リソース型・condition key・ポリシー例）: `references/iam-actions/README.md` の全 prefix
  - ガイド（IAM User Guide）: `overview`（概要・Identities・Access management・account access manager・Access Analyzer・Query API・トラブルシューティング）、`getting-started`（入門・identities・ABAC・account alias・最小権限・ベストプラクティス・チュートリアル）、`identities`（root user・MFA・IAM ユーザー・サインイン・パスワードポリシー・アクセスキー・認証情報・IAM グループ・ロール概要・共通シナリオ・作成（service-linked・OIDC / SAML）・role manager / template・PassRole・切り替え・EC2 のロールとインスタンスプロファイル・ID プロバイダーとフェデレーション（OIDC / SAML 2.0・thumbprint・共有 OIDC プロバイダーの制御・SAML assertion・コンソールアクセス）・Trusted identity propagation (TIP)（IAM federation の設定・context key・ポリシー・CloudTrail・対応サービス）・outbound federation（外部サービス向け JWT・cross-partition）・一時的認証情報（STS の要求・利用・アクセス制御・リージョンエンドポイント）・コンソールのカスタム URL・IAM リソースのタグ・STS セッションタグ（transitive・role chaining）・account access manager のタグ・セッション失効・更新・削除・confused deputy）、`access-management`（ポリシーと権限の概要（ポリシーの種類）・managed / inline ポリシー（非推奨の AWS managed policy を含む）・data perimeters・permissions boundaries・ポリシーとタグによるアクセス制御・cross-account resource access・forward access sessions (FAS)・identity-based ポリシー例（AWS 全般・Data Exchange・Data Pipeline・DynamoDB・EC2・IAM・Lambda・RDS・S3・agent / workload identity）・ポリシー管理（作成（console / CLI / API）・validation・policy simulator・attach / detach・versioning・編集・削除（console / CLI / API）・last accessed information（IAM・AWS Organizations・例・対象サービスとアクション）・ポリシー概要（policy / service / action summary・アクセスレベル・例）・IAM リソースの管理に必要な権限・IAM 管理用ポリシー例（admin access を含む）・IAM temporary delegation（概要・依頼の開始・確認・取り消し・通知・CloudTrail・Partner 向け integration・permissions・policy evaluation・policy templates）））・`account-access-manager`（getting started・delegated administration・IAM ロールの準備・割り当てと解除・割り当ての表示・sessions・account access portal・ユーザーのアクセス・security・AWS managed policies・quotas）、`iam-for-agents`（agent and workload identity (Preview)・provider / template / attestation policy・EKS / AgentCore・外部サービスへの認証（JWT-SVID / X.509-SVID）・ログ・AWS IAM Credential Broker (Preview)（M2M / API key / 3LO / OBO / session binding・permissions・security）・enterprise-managed authorization）、`security`（AWS security credentials・programmatic access・security audit・data protection・CloudTrail ログ（IAM / STS / sign-in イベント例）・privileged task の追跡・compliance・resilience・infrastructure security・AWS managed policies（IAM / Access Analyzer / root user 系）・IAM 外のセキュリティ機能）、`iam-access-analyzer`（findings・external / internal / unused access analyzer・dashboard・archive rules・error findings・対応リソース型・delegated administrator・EventBridge・Security Hub CSPM・CloudTrail・filter keys・service-linked role・access preview・policy validation・policy validation check reference（policy check のメッセージと対処）・custom policy checks・policy generation（CloudTrail に基づくポリシー生成・対応サービスとアクション）・quotas）、`troubleshoot-iam`（access denied エラー・authorization ID / Access Troubleshooter・root user・ポリシー・FIDO / passkey・ロール・EC2・S3・SAML 2.0・CloudFormation・CloudShell・SDK）、`reference`（ARN・IAM identifiers・IAM / STS quotas・dual-stack endpoint・interface VPC endpoints（IAM / STS / STS OIDC discovery）・STS の VPC endpoint policy・federated access の VPC condition key・IAM と連携するサービス一覧・SigV4（署名要素・認証方式・署名付きリクエストの作成・例・トラブルシューティング）・IAM JSON ポリシー要素（Version / Id / Statement / Sid / Effect / Principal / NotPrincipal / Action / NotAction / Resource / NotResource / Condition）・condition operators・複数 context key / 値・single / multivalued context key（例を含む）・ポリシー変数とタグ・データ型・評価ロジック（request context・enforcement code logic・単一アカウント・cross-account・explicit / implicit deny）・ポリシー文法・job function 用 AWS managed policies（ロール作成を含む）・global condition keys・IAM / STS condition keys（OIDC プロバイダー別・SAML・STS））
  - ガイド（IAM Identity Center User Guide）: `identity-center-getting-started`（概要・AWS CLI 連携・quotas・getting started・前提条件（アプリのみ・IAM ロール・Organizations）・Region（選択・データ保存・切り替え・無効化）・instance（organization / account・作成許可・SCP）・削除・有効化（firewall / gateway）・identity source・チュートリアル（Active Directory・CyberArk・Google Workspace・JumpCloud・Microsoft Entra ID・Okta・OneLogin・PingFederate・PingOne・デフォルトの Identity Center directory））、`identity-center-set-up-your-workforce`（ユーザー・グループ・provisioning・identity source の変更・SCIM 属性・外部 IdP（SAML 2.0 / SCIM）・automatic provisioning と access token・監査と reconcile・SAML 証明書のローテーション・Microsoft AD（AWS Managed Microsoft AD / self-managed）・属性マッピング・configurable AD sync）、`identity-center-workforce-access`（認証セッション（user interactive / application / background / Kiro 拡張 / IAM role session）・セッション時間・アクティブセッションの終了・再認証の要求（ForceAuthn）・ユーザーアクセスの無効化・SCP による拒否・Identity Center directory のパスワード（要件・email OTP・リセット）・MFA（種類・プロンプト・デバイス強制・登録・名前変更 / 削除））、`identity-center-aws-account-access`（AWS アカウントアクセス・delegated administration・割り当てと取り消し・permission sets（predefined / custom・作成・変更・委任・IAM ポリシー・削除・session duration・relay state）・Deny policy によるセッション取り消し・permission set の参照・ABAC）、`identity-center-aws-access-portal`（AWS access portal（有効化・URL のカスタマイズ・サインイン・パスワードのリセット・CLI / SDK 用の認証情報・shortcut links・MFA デバイス登録・セッション終了）・マルチ Region 対応（Region の追加と削除・workforce アクセス・フェイルオーバー・アプリケーション・ユースケース）・resiliency・emergency access））、`identity-center-application-access`（AWS managed applications（一覧・クイックスタート・詳細の表示と変更・無効化）・identity-enhanced console sessions・customer managed applications（SAML 2.0 / OAuth 2.0・カタログ・独自 SAML アプリ・AWS アカウントアクセスの有効化）・trusted identity propagation（simplified / legacy experience・identity context の IAM ポリシー・前提条件・有効化・Redshift / EMR / Athena / SageMaker Studio・Lake Formation / S3 Access Grants・OAuth 2.0 アプリ設定・trusted token issuer・identity-enhanced IAM role session）・SAML アプリ（証明書ローテーション・プロパティ・割り当て・属性マッピング））、`identity-center-security`（IAM によるアクセス管理（identity-based / resource-based ポリシー例）・AWS managed policies・service-linked role・コンソールと API の認可・STS の condition key（identitystore / identitycenter）・Identity Store の event notifications（EventBridge・message structure・別アカウントと Region での受信）・CloudTrail ログ（use cases・イベントの一覧と例・sign-in イベント・UserName・SCIM）・configurable AD sync のエラーログ・compliance・resilience・infrastructure security）
- 未収録（今後追加）: SCP の詳細など
- 名前対応: iam-actions の `access-analyzer` は API モデル `accessanalyzer`、`sso` は `sso-admin`、`sso-oauth` は `sso-oidc`。`sso-directory` は `identitystore` の一部 operation が使う。`identity-sync`・`identitystore-auth`・`user-subscriptions` に対応する API モデルは本スキルに無い
- `credentialbroker`・`credentialbroker-control`・`account-access-runtime`・`sso` の IAM アクション対応はすべて `not listed`（対応節が無い）

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物・IAM User Guide・IAM Identity Center User Guide の転記）。

## ディレクトリ構成

各モデルのディレクトリは `README.md`（operation 一覧）・`operations-N.md`（入力・出力・エラー・IAM アクション・boto3 / CLI 名）・`shapes-N.md`（データ型・エラー型）を持つ。

```text
skills/aws-iam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      <model>/                    14 モデル
    overview/                     # 手書きガイド: 概要・Identities・Access management・Access Analyzer・Query API・トラブルシューティング（README + 9）
    getting-started/              # 手書きガイド: 入門・ベストプラクティス・チュートリアル（README + 30）
    identities/                   # 手書きガイド: root user・IAM ユーザー・アクセスキー・MFA・グループ・ロール・EC2 ロール・OIDC / SAML フェデレーション・TIP・outbound federation・STS 一時的認証情報・タグ・セッションタグ（README + 154）
    access-management/            # 手書きガイド: ポリシーと権限・managed / inline・data perimeters・permissions boundaries・タグによるアクセス制御・cross-account・FAS・identity-based ポリシー例・ポリシー管理・ポリシー概要・IAM 管理用ポリシー例・IAM temporary delegation（README + 121）
    account-access-manager/       # 手書きガイド: account access manager の有効化・delegated administration・IAM ロール準備・割り当て・sessions・account access portal・security・AWS managed policies・quotas（README + 10）
    iam-for-agents/               # 手書きガイド: agent and workload identity (Preview)・provider / template / attestation policy・EKS / AgentCore・外部認証・ログ・Credential Broker (Preview)・enterprise-managed authorization（README + 26）
    security/                     # 手書きガイド: security credentials・programmatic access・audit・data protection・CloudTrail・privileged task・resilience・AWS managed policies（README + 9）
    iam-access-analyzer/          # 手書きガイド: findings・external / internal / unused analyzer・dashboard・archive rules・error findings・resource types・delegated administrator・EventBridge・Security Hub CSPM・CloudTrail・filter keys・service-linked role・access preview・policy validation・policy validation check reference・custom policy checks・policy generation・quotas（README + 39）
    troubleshoot-iam/             # 手書きガイド: access denied エラー・authorization ID・root user・ポリシー・FIDO・ロール・EC2・S3・SAML・CloudFormation・CloudShell・SDK（README + 12）
    reference/                    # 手書きガイド: ARN・IAM identifiers・quotas・dual-stack endpoint・interface VPC endpoints・STS の VPC endpoint policy・federated access の VPC condition key・IAM と連携するサービス一覧・SigV4 署名・IAM JSON ポリシー要素・condition operators・context key・ポリシー変数・評価ロジック・文法・job function 用 managed policies・global condition keys・IAM / STS condition keys（OIDC プロバイダー別・SAML・STS）（README + 52）
    identity-center-getting-started/  # 手書きガイド（IAM Identity Center User Guide）: 概要・quotas・前提条件・Region・instance・SCP・有効化・identity source・外部 IdP チュートリアル（README + 23）
    identity-center-set-up-your-workforce/  # 手書きガイド（IAM Identity Center User Guide）: ユーザー・グループ・identity source の変更・外部 IdP（SAML / SCIM）・automatic provisioning・SAML 証明書・Microsoft AD・属性マッピング・configurable AD sync（sync scope・一時停止）・Identity Center directory のユーザー / グループ管理（README + 28）
    identity-center-workforce-access/  # 手書きガイド（IAM Identity Center User Guide）: 認証セッション・セッション時間・再認証・ユーザーアクセスの無効化と SCP による拒否・Identity Center directory のパスワード・MFA（README + 9）
    identity-center-aws-account-access/  # 手書きガイド（IAM Identity Center User Guide）: AWS アカウントアクセス・delegated administration・アクセスの割り当てと取り消し・permission sets（predefined / custom・作成・変更・委任・IAM ポリシー・削除・session duration・relay state）・Deny policy による取り消し・permission set の参照・ABAC（属性の選択・無効化・ABAC ポリシー）・service-linked role（README + 23）
    identity-center-aws-access-portal/  # 手書きガイド（IAM Identity Center User Guide）: AWS access portal・サインイン・認証情報・shortcut links・マルチ Region 対応・resiliency・emergency access（Okta / ADFS の direct IAM federation・通常運用への復帰）（README + 20）
    identity-center-application-access/  # 手書きガイド（IAM Identity Center User Guide）: AWS managed applications・identity-enhanced console sessions・customer managed applications（SAML 2.0 / OAuth 2.0）・trusted identity propagation（simplified / legacy experience・IAM ポリシー・Redshift / EMR / Athena / SageMaker Studio・Lake Formation / S3 Access Grants・customer managed OAuth 2.0 アプリ・trusted token issuer・identity-enhanced IAM role session）・SAML アプリの証明書ローテーション・プロパティ・ユーザー割り当て・属性マッピング（README + 25）
    identity-center-security/     # 手書きガイド（IAM Identity Center User Guide）: IAM によるアクセス管理（identity-based / resource-based ポリシー例）・AWS managed policies・service-linked role・コンソールと API の認可・STS の condition key（identitystore / identitycenter）・Identity Store の event notifications（EventBridge・message structure・別アカウントと Region での受信）・CloudTrail ログ（use cases・イベントの一覧と例・sign-in イベント・UserName・SCIM）・configurable AD sync のエラーログ・compliance・resilience・infrastructure security（README + 21）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      <prefix>.md                 全 prefix は README
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/<model>/README.md`（`<model>` は `references/api/README.md` の表の ID）から `operations-N.md` のアンカーへ。型の定義は `shapes-N.md`
- IAM ポリシーに書くアクション名（`sts:AssumeRole` 等）・リソース ARN・condition key → `references/iam-actions/README.md` から prefix 別ページ
- `Generated example` の要求行は値無し。`Snippet taken from <URL>` は借用ポリシー例。`not listed` は IAM アクション対応の記載なし

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| IAM の概要・Identities・Access management・account access manager・Access Analyzer の概要・Query API・トラブルシューティング | overview | [references/overview/README.md](references/overview/README.md) |
| IAM の入門・identities・ABAC・account ID / alias・緊急用 / workload 用 IAM ユーザー・最小権限・ベストプラクティス・チュートリアル | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| root user の一元化・privileged task・root の MFA / パスワード / アクセスキー、IAM ユーザー・MFA・認証情報レポート・IAM グループ・ロール概要・ロール作成（trust policy）・PassRole・ロール切り替え・ロール削除・EC2 ロール / インスタンスプロファイル・ID プロバイダー（OIDC / SAML 2.0）・フェデレーション・thumbprint・SAML assertion・TIP（context key・CloudTrail・対応サービス）・outbound federation（cross-partition 含む）・一時的認証情報（AssumeRole / GetSessionToken / GetFederationToken・リージョンエンドポイント）・IAM タグ・セッションタグ・confused deputy・サインイン・パスワードポリシー・アクセスキー管理 | identities | [references/identities/README.md](references/identities/README.md) |
| ポリシーの種類・managed / inline ポリシー・data perimeters・permissions boundaries・ポリシーとタグによるアクセス制御・cross-account resource access・forward access sessions (FAS)・identity-based ポリシー例（AWS 全般・Data Exchange・Data Pipeline・DynamoDB・EC2・IAM・Lambda・RDS・S3・agent / workload identity）・ポリシー管理（作成（console / CLI / API）・validation・policy simulator・attach / detach・versioning・編集・削除（console / CLI / API）・last accessed information（IAM・AWS Organizations・例・対象サービスとアクション）・ポリシー概要（policy / service / action summary・アクセスレベル・例）・IAM リソースの管理に必要な権限・IAM 管理用ポリシー例（admin access を含む）・IAM temporary delegation（概要・依頼の開始・確認・取り消し・通知・CloudTrail・Partner 向け integration・permissions・policy evaluation・policy templates）） | access-management | [references/access-management/README.md](references/access-management/README.md) |
| account access manager の有効化・delegated administration・IAM ロールの準備・ユーザー / グループへの割り当てと解除・割り当ての表示・sessions と access control・account access portal・ユーザーのアクセス・security（IAM 権限）・AWS managed policies・quotas | account-access-manager | [references/account-access-manager/README.md](references/account-access-manager/README.md) |
| agent and workload identity (Preview)（provider・template・attestation policy・EKS / AgentCore・condition key・JWT-SVID / X.509-SVID・CloudTrail）、AWS IAM Credential Broker (Preview)（credential provider pool / provider・M2M / API key / 3LO / OBO・session binding・permissions・security）、enterprise-managed authorization | iam-for-agents | [references/iam-for-agents/README.md](references/iam-for-agents/README.md) |
| 認証情報の種類（long-term / temporary）・プログラムからのアクセス・セキュリティ監査・データ保護 / 暗号化・CloudTrail の IAM / STS / sign-in イベント・AssumeRoot の追跡・耐障害性と STS Regional endpoint・compliance・infrastructure security・IAM / Access Analyzer の AWS managed policies・IAM 外のセキュリティ機能 | security | [references/security/README.md](references/security/README.md) |
| IAM Access Analyzer の findings の仕組み・getting started・external / internal / unused access analyzer の作成と管理・findings dashboard・findings のレビュー / filter / archive / 解決・error findings・対応リソース型・delegated administrator・archive rules・EventBridge・Security Hub CSPM・CloudTrail・filter keys・service-linked role・access preview・policy validation・policy validation check reference（policy check のメッセージと対処）・custom policy checks・policy generation（CloudTrail に基づくポリシー生成・対応サービスとアクション）・quotas | iam-access-analyzer | [references/iam-access-analyzer/README.md](references/iam-access-analyzer/README.md) |
| access denied エラーの原因調査・authorization ID / Access Troubleshooter・root user / ポリシー / FIDO キー / ロール / EC2 / S3 / SAML のトラブルシューティング・CloudFormation・CloudShell・SDK | troubleshoot-iam | [references/troubleshoot-iam/README.md](references/troubleshoot-iam/README.md) |
| ARN・IAM identifiers（friendly name・unique ID prefix）・IAM / STS quotas と文字数制限・dual-stack endpoint・interface VPC endpoints（IAM / STS / STS OIDC discovery）・STS の VPC endpoint policy・federated access の VPC condition key・IAM と連携するサービスの機能対応表・SigV4 署名（署名要素・Authorization ヘッダー / クエリ文字列認証・署名付きリクエストの作成・署名エラーの対処）・ポリシー要素（Version / Id / Statement / Sid / Effect / Principal / NotPrincipal / Action / NotAction / Resource / NotResource / Condition）・condition operators・複数 context key / 値・single / multivalued context key・ポリシー変数とタグ・データ型・評価ロジック（request context・enforcement code logic・単一アカウント・cross-account・explicit / implicit deny）・ポリシー文法・job function 用 AWS managed policies・global condition keys・IAM / STS condition keys（OIDC プロバイダー別・SAML・STS） | reference | [references/reference/README.md](references/reference/README.md) |
| IAM Identity Center の概要・AWS CLI 連携・quotas・getting started・前提条件（アプリのみ・IAM ロール・Organizations）・Region（選択・データ保存・切り替え・無効化）・organization / account instance・SCP による account instance 作成制御・instance の削除・有効化（firewall / gateway）・identity source・チュートリアル（Active Directory・CyberArk・Google Workspace・JumpCloud・Microsoft Entra ID・Okta・OneLogin・PingFederate・PingOne・デフォルトの Identity Center directory） | identity-center-getting-started | [references/identity-center-getting-started/README.md](references/identity-center-getting-started/README.md) |
| IAM Identity Center workforce の設定: ユーザー・グループ・provisioning・identity source の変更・SCIM 属性・外部 IdP（SAML 2.0 / SCIM）・automatic provisioning と access token・監査と reconcile・SAML 証明書のローテーション・Microsoft AD（AWS Managed Microsoft AD / self-managed）・属性マッピング・configurable AD sync（sync scope・一時停止）・Identity Center directory のユーザー / グループ管理 | identity-center-set-up-your-workforce | [references/identity-center-set-up-your-workforce/README.md](references/identity-center-set-up-your-workforce/README.md) |
| IAM Identity Center の workforce アクセス管理: 認証セッション（user interactive / background / Kiro）・セッション時間・アクティブセッションの終了・再認証（ForceAuthn）・ユーザーアクセスの無効化・SCP による拒否・Identity Center directory のパスワード・MFA（種類・デバイス強制・登録） | identity-center-workforce-access | [references/identity-center-workforce-access/README.md](references/identity-center-workforce-access/README.md) |
| IAM Identity Center の AWS アカウントアクセス: アカウントアクセスの管理・delegated administration（登録・解除）・ユーザー / グループの割り当てと解除・permission sets（predefined / custom・作成・変更・委任・IAM ポリシー・削除・session duration・relay state）・Deny policy によるアクティブセッションの取り消し・permission set role の参照（resource policy / EKS / KMS）・ABAC（属性・チェックリスト・属性の選択と無効化・ABAC ポリシー）・service-linked role（AWSServiceRoleForSSO） | identity-center-aws-account-access | [references/identity-center-aws-account-access/README.md](references/identity-center-aws-account-access/README.md) |
| IAM Identity Center の AWS access portal とマルチ Region: ポータルの有効化・URL・サインイン・パスワードのリセット・CLI / SDK の認証情報・shortcut links・MFA デバイス登録・Region の追加と削除・workforce アクセス・フェイルオーバー・resiliency・emergency access（Okta / ADFS の direct IAM federation・通常運用への復帰） | identity-center-aws-access-portal | [references/identity-center-aws-access-portal/README.md](references/identity-center-aws-access-portal/README.md) |
| IAM Identity Center のアプリケーションアクセス: AWS managed applications（一覧・クイックスタート・詳細の表示と変更・無効化）・identity-enhanced console sessions・customer managed applications（SAML 2.0 / OAuth 2.0・カタログ・独自 SAML アプリ・アカウントアクセス）・trusted identity propagation（simplified / legacy experience・identity context の IAM ポリシー・前提条件・有効化・Redshift / EMR / Athena / SageMaker Studio・Lake Formation / S3 Access Grants・OAuth 2.0 アプリ設定・trusted token issuer・identity-enhanced IAM role session）・SAML アプリ（証明書ローテーション・プロパティ・割り当て・属性マッピング） | identity-center-application-access | [references/identity-center-application-access/README.md](references/identity-center-application-access/README.md) |
| IAM Identity Center のセキュリティ: IAM によるアクセス管理（identity-based / resource-based ポリシー例）・AWS managed policies・service-linked role・コンソールと API の認可・STS の condition key（identitystore / identitycenter）・Identity Store の event notifications（EventBridge・message structure・別アカウントと Region での受信）・CloudTrail ログ（use cases・イベントの一覧と例・sign-in イベント・UserName・SCIM）・configurable AD sync のエラーログ・compliance・resilience・infrastructure security | identity-center-security | [references/identity-center-security/README.md](references/identity-center-security/README.md) |
| STS の API 一覧から operation（AssumeRole・GetCallerIdentity 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| STS の AssumeRole / GetSessionToken / AssumeRoleWithWebIdentity / AssumeRoleWithSAML の入力・出力・エラー・boto3 / CLI 名・データ型 | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| Access Analyzer の operation（CreateAnalyzer・ValidatePolicy・CheckNoPublicAccess 等） | api (accessanalyzer) | [references/api/accessanalyzer/README.md](references/api/accessanalyzer/README.md) |
| Account Access の operation | api (account-access) | [references/api/account-access/README.md](references/api/account-access/README.md) |
| GetRoleCredentials など Account Access Runtime の operation | api (account-access-runtime) | [references/api/account-access-runtime/README.md](references/api/account-access-runtime/README.md) |
| CredentialBroker の GetOAuthToken・GetApiKey 等の operation | api (credentialbroker) | [references/api/credentialbroker/README.md](references/api/credentialbroker/README.md) |
| CredentialBroker Control の CreateCredentialProvider 等 | api (credentialbroker-control) | [references/api/credentialbroker-control/README.md](references/api/credentialbroker-control/README.md) |
| IAM Toolbox の GetRequestAuthorizationDetails・GetRequestAuthorizationPolicy | api (iam-toolbox) | [references/api/iam-toolbox/README.md](references/api/iam-toolbox/README.md) |
| IAM の CreateRole・AttachRolePolicy・CreatePolicy・GetRole・ListRoles・PutRolePolicy・UpdateAssumeRolePolicy・SimulatePrincipalPolicy・TagRole・UpdateUser 等 | api (iam) | [references/api/iam/README.md](references/api/iam/README.md) |
| Identity Store の CreateUser・ListUsers・ListGroupMemberships・IsMemberInGroups 等 | api (identitystore) | [references/api/identitystore/README.md](references/api/identitystore/README.md) |
| IAM Roles Anywhere の CreateTrustAnchor・CreateProfile・ImportCrl 等 | api (rolesanywhere) | [references/api/rolesanywhere/README.md](references/api/rolesanywhere/README.md) |
| Sign-In の CreateOAuth2Token・ListSessions 等 | api (signin) | [references/api/signin/README.md](references/api/signin/README.md) |
| IAM Identity Center ポータルの GetRoleCredentials・ListAccounts・ListAccountRoles・Logout | api (sso) | [references/api/sso/README.md](references/api/sso/README.md) |
| SSO OIDC の CreateToken・CreateTokenWithIAM・RegisterClient・StartDeviceAuthorization | api (sso-oidc) | [references/api/sso-oidc/README.md](references/api/sso-oidc/README.md) |
| IAM Identity Center 管理 API の CreatePermissionSet・CreateAccountAssignment・ProvisionPermissionSet・PutInlinePolicyToPermissionSet 等 | api (sso-admin) | [references/api/sso-admin/README.md](references/api/sso-admin/README.md) |
| `sts:` / `iam:` / `access-analyzer:` / `identitystore:` / `sso:` / `rolesanywhere:` / `signin:` 等のアクションのアクセスレベル・リソース型・ARN・condition key | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- GitHub Actions の OIDC 連携は `github-docs`、他社の組織管理は `anthropic-admin-platform`・`openai-platform-ops`、Google Cloud の IAM は `gcp-foundation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）（版は各ページの `- Source:` 行）
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。節は `list_<service>.html`（`list_iam-identity-center.html`・`list_sso-oidc.html` 等、サービス別）を使い、credentialbroker・credentialbroker-control・account-access-runtime・sso（ポータル API）は対応する節が無い。ポリシー例は IAM User Guide または IAM Identity Center User Guide の該当ページ（取得 2026-12-01、MIT-0）
- 手書きガイド: IAM User Guide (`https://docs.aws.amazon.com/IAM/latest/UserGuide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: IAM Identity Center User Guide (`https://docs.aws.amazon.com/singlesignon/latest/userguide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の各モデルの `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、`references/overview/`・`references/getting-started/`・`references/identities/`・`references/access-management/`・`references/account-access-manager/`・`references/iam-for-agents/`・`references/security/`・`references/iam-access-analyzer/`・`references/troubleshoot-iam/`・`references/reference/`・`references/identity-center-getting-started/`・`references/identity-center-set-up-your-workforce/`・`references/identity-center-workforce-access/`・`references/identity-center-aws-account-access/`・`references/identity-center-aws-access-portal/`・`references/identity-center-application-access/`・`references/identity-center-security/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（ガイド 17 カテゴリに収録）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、関連ページへの統合、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
