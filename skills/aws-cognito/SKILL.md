---
name: aws-cognito
description: >
  AWS (Amazon Web Services) の Amazon Cognito の operation・データ型・エラー型・IAM アクション。cognito-identity-provider(user pools: AdminInitiateAuth・AdminCreateUser・ConfirmSignUp・CreateUserPool・SignUp、型UserPoolType・UserPoolClientType・UserType・AuthenticationResultType・ChallengeNameType・NotAuthorizedException)・cognito-identity(identity pools: GetId・GetCredentialsForIdentity)・cognito-sync・SAML・OIDC・外部 IdP・JWT トークン・MFA
user-invocable: false
---

# aws-cognito

AWS (Amazon Web Services) の Amazon Cognito 系スキル。**現時点で収録しているのは `cognito-identity-provider`（user pools）・`cognito-identity`（identity pools）・`cognito-sync` の operation とデータ型、`cognito-idp:`・`cognito-identity:`・`cognito-sync:` の IAM アクション、および Developer Guide の手書きガイド（全カテゴリ）**。

- 収録済み: `cognito-identity-provider` の全 operation（`operations-1.md`〜`operations-4.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`）。各 operation に HTTP の要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み: `cognito-identity`（identity pools / Federated Identities）と `cognito-sync` の全 operation とデータ型（各 `operations-1.md`・`shapes-1.md`）
- 収録済み: IAM アクション（`references/iam-actions/` の `cognito-idp.md`・`cognito-identity.md`・`cognito-sync.md`）
- 収録済み: Developer Guide の手書きガイド（概要、Getting started、設計、サインイン画面、認証、認証の詳細設定と実装〔app client・認証フロー・外部 IdP（social・SAML・OIDC）・属性マッピング〕、サインイン後のリソースアクセス、feature plan、user pool トークン〔ID・access・refresh、失効、JWT 検証、M2M スコープ、token exchange〕、ユーザー管理〔サインアップ・確認、管理者によるユーザー作成、グループ、検索・無効化、パスワード・アカウント回復、CSV インポート・移行トリガー、属性、設定の更新〕、user pool のカスタマイズ〔Lambda trigger（pre sign-up・認証前後・inbound federation・custom auth challenge・pre token generation・migrate user・custom message・custom email / SMS sender）、email 設定、SMS 設定（Amazon SNS / AWS End User Messaging SMS direct）、Amazon Pinpoint analytics〕、user pool の保護〔セキュリティのベストプラクティス、MFA（SMS・email・TOTP）、ACR / AMR、device、threat protection（compromised credentials・adaptive authentication・データ収集）、AWS WAF、ユーザー存在の開示防止〕、マルチテナント設計、アプリ統合〔Amplify・AWS SDK・Amazon Cognito Identity SDK for JavaScript（`amazon-cognito-identity-js`）、認証の仕組み、AWS Emulator によるローカルテスト、Amazon Verified Permissions による認可〕、user pool エンドポイント〔`/oauth2/authorize`・`/oauth2/token`・`/oauth2/userInfo`・`/oauth2/revoke`・`/login`・`/logout`・`/saml2/idpresponse`、OAuth 2.0 grant、PKCE、エラー応答〕、デプロイと運用〔クォータ・provisioned limit、multi-Region replication、point-in-time recovery、タグ付け、コスト管理、トラブルシューティング〕、identity pools〔概要・コンソール、認証フロー（enhanced / basic）、IAM ロール・trust policy・ゲストの session policy、セキュリティのベストプラクティス、ABAC・role-based access control、認証情報の取得と利用、外部 IdP（Facebook・Login with Amazon・Google・Apple・OIDC・SAML）、developer-authenticated identities、ゲストから認証済みへの切り替え、サンプルアプリ〕、セキュリティ〔データ保護（KMS による保存時の暗号化）、IAM・service-linked role・AWS managed policies、ログのエクスポート、CloudWatch 指標・Service Quotas、CloudTrail、AWS PrivateLink、コンプライアンス・回復性〕、legacy〔Amazon Cognito Sync（dataset・callback・push sync・streams・Cognito Events）、classic hosted UI の branding〕）

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物、および Developer Guide の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-cognito/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    what-is-amazon-cognito/       # 手書きガイド（各 README.md + ページ）
    getting-started/
    planning-your-design/
    setting-up-your-sign-in-surface/
    authenticating-users/
    authentication/
    accessing-resources/
    user-pool-feature-plans/
    user-pool-tokens/
    managing-users/
    customizing-user-pools/
    protecting-user-pools/
    multi-tenancy-best-practices/
    integrating-with-apps/
    user-pool-endpoints-reference/
    deploying-and-operating/
    exchanging-identities-for-aws/
    security/
    legacy/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      cognito-identity-provider/  # README.md + operations-1.md 〜 operations-4.md + shapes-1.md 〜 shapes-2.md
      cognito-identity/           # README.md + operations-1.md + shapes-1.md
      cognito-sync/               # README.md + operations-1.md + shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md                   # + cognito-idp.md / cognito-identity.md / cognito-sync.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- データ型・エラー型 → `references/api/cognito-identity-provider/README.md` から `shapes-1.md` / `shapes-2.md` へ。型は `### <型名>` 見出しで引ける
- operation → 同 README で名前を探して `operations-1.md`〜`operations-4.md` を開く。operation 名の見出しで引ける
- identity pools（`cognito-identity`）・Cognito Sync（`cognito-sync`）→ 各 `README.md` から `operations-1.md` / `shapes-1.md` へ
- IAM アクション・リソース型・condition key → `references/iam-actions/README.md` からプレフィックスごとに `cognito-idp.md` / `cognito-identity.md` / `cognito-sync.md` へ
- 手書きガイド → 各カテゴリの README.md から。次の見出しは別ページに統合済み（独立ページを持たない）: "Getting started with AWS" → `what-is-amazon-cognito.md`、"Getting started with Amazon Cognito" → `get-started-first-sign-in.md`、"Planning your Amazon Cognito design"・"Common Amazon Cognito scenarios" → `cognito-authentication-approach.md`、"Setting up your sign-in surface"・"Migrating from the classic hosted UI to managed login" → `cognito-user-pools-managed-login.md`、"Managing users"・"Importing users into a user pool" → `managing-users.md` と README、"Customizing user pools"・"Messaging and analytics" → `customizing-user-pools/README.md`、"Turning off features to change feature plans" → `cognito-sign-in-feature-plans.md`、"Authorizing access to client or server resources with Amazon Verified Permissions"・"Accessing resources with API Gateway after sign-in" → `accessing-resources.md`、"User pool case sensitivity"・"User pool deletion protection" → `managing-security.md`、"SMS and email message MFA" → `user-pool-settings-mfa.md`、"Using this service with an AWS SDK" → `cognito-integrate-apps.md`、"Per-tenant user pools"・"Per-tenant app clients"・"Per-tenant user pool groups"・"Per-tenant custom attributes"・"Multi-tenancy security recommendations" → `multi-tenant-application-best-practices.md`、"Deploying and operating" → `deploying-and-operating/README.md`、"Other capabilities"・"Identity pools third-party identity providers" → `exchanging-identities-for-aws/README.md`、"Logging and monitoring in Amazon Cognito" → `tracking-cost.md`、"Tracking quotas and usage in CloudWatch and Service Quotas" → `use-the-service-quota-console-to-track-metrics.md`、"Compliance validation"・"Resilience"・"Regional data considerations"・"Infrastructure security" → `security.md`、"Configuration and vulnerability analysis" → `security/README.md`、"Legacy" → `cognito-sync.md`、"Getting started with Amazon Cognito Sync" → `synchronizing-data.md`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| user pool の operation（`AdminCreateUser`・`AdminInitiateAuth`・`ConfirmSignUp`・`CreateUserPool`・`SignUp` 等）と、app client・ユーザー・認証結果・チャレンジ・認証フローのデータ型、エラー型 | api (cognito-identity-provider) | [references/api/cognito-identity-provider/README.md](references/api/cognito-identity-provider/README.md) |
| identity pools（Federated Identities）の operation（`GetId`・`GetCredentialsForIdentity`・`GetOpenIdToken`・`SetIdentityPoolRoles` 等）とデータ型 | api (cognito-identity) | [references/api/cognito-identity/README.md](references/api/cognito-identity/README.md) |
| Cognito Sync の operation（`ListRecords`・`UpdateRecords`・`BulkPublish` 等）とデータ型 | api (cognito-sync) | [references/api/cognito-sync/README.md](references/api/cognito-sync/README.md) |
| Amazon Cognito の概要（user pools と identity pools の違い・機能比較）、AWS アカウントの準備、用語（app client・managed login・feature plan 等） | what-is-amazon-cognito | [references/what-is-amazon-cognito/README.md](references/what-is-amazon-cognito/README.md) |
| コンソールで user pool とアプリを作る、React / Android のサンプル、社会 IdP（Google・Facebook・Apple 等）や SAML 2.0 IdP の追加、最初のサインインの流れ | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 認証方式（managed login・user pools API・外部 IdP）の選択、代表的なシナリオ、複数テナント設計の導線 | planning-your-design | [references/planning-your-design/README.md](references/planning-your-design/README.md) |
| managed login・classic hosted UI、user pool domain（prefix domain・custom domain）、ブランディングエディタ、style・terms document の app client 間共有、classic からの移行 | setting-up-your-sign-in-surface | [references/setting-up-your-sign-in-surface/README.md](references/setting-up-your-sign-in-surface/README.md) |
| user pool での認証の全体像（サインイン・フェデレーション・M2M・app client） | authenticating-users | [references/authenticating-users/README.md](references/authenticating-users/README.md) |
| 認証の詳細設定と実装: app client（クライアントシークレット・Secrets Manager 管理・OAuth grant）、DCR・CIMD、`ExplicitAuthFlows`・`AuthFlow`（USER_AUTH・USER_SRP_AUTH・passwordless・passkey・custom auth）、step-up、公開 / IAM 認可モデル、外部 IdP の設定（social: Google・Apple・Facebook・Login with Amazon、SAML 2.0・OIDC）・属性マッピング・フェデレーションユーザーのリンク | authentication | [references/authentication/README.md](references/authentication/README.md) |
| サインイン後のリソースアクセス: user pool トークンによる Verified Permissions・API Gateway 認可、identity pool で一時 AWS 認証情報を得る（logins map） | accessing-resources | [references/accessing-resources/README.md](references/accessing-resources/README.md) |
| ID / access / refresh トークンの claims、トークンの失効（RevokeToken・/oauth2/revoke）、セッション管理、JWT 検証（aws-jwt-verify・JWKS）、トークンのキャッシュ、resource server とカスタムスコープ・GetClientToken、token exchange（GetDerivedToken） | user-pool-tokens | [references/user-pool-tokens/README.md](references/user-pool-tokens/README.md) |
| ユーザー管理: サインアップ・確認（`SignUp`・`ConfirmSignUp`・`SECRET_HASH`）、管理者によるユーザー作成（`AdminCreateUser`・`AdminCreateUserConfig`）、メッセージテンプレート、グループ、検索・無効化（`ListUsers`）、パスワードとアカウント回復（`AccountRecoverySetting`）、CSV インポート・user migration trigger、属性（標準・カスタム・エイリアス）、`UpdateUserPool` | managing-users | [references/managing-users/README.md](references/managing-users/README.md) |
| Lambda trigger の全体像（`LambdaConfig`・共通 event パラメーター・client metadata）、各 trigger（`PreSignUp`・`PostConfirmation`・`PreAuthentication`・`PostAuthentication`・inbound federation・`DefineAuthChallenge` / `CreateAuthChallenge` / `VerifyAuthChallengeResponse`・`PreTokenGeneration`（event version 1〜3）・`UserMigration`・`CustomMessage`・`CustomEmailSender` / `CustomSMSSender` と KMS）、email 設定（Cognito default / Amazon SES・sending authorization policy）、SMS 設定（`SmsConfigurationType`・`EumsSms`・SMS sandbox・origination identity・SMS の Region）、Pinpoint analytics（`AnalyticsConfiguration`・`AnalyticsMetadata`） | customizing-user-pools | [references/customizing-user-pools/README.md](references/customizing-user-pools/README.md) |
| identity pools（Federated Identities）のガイド: `GetId`・`GetCredentialsForIdentity`・`GetOpenIdTokenForDeveloperIdentity`、enhanced / basic 認証フロー、IAM ロールの trust policy・guest の session policy、ABAC・role mapping（`SetIdentityPoolRoles`）、外部 IdP（Facebook・Login with Amazon・Google・Apple・OIDC・SAML）、developer provider、guest から認証済みへの切り替え、サンプルアプリ | exchanging-identities-for-aws | [references/exchanging-identities-for-aws/README.md](references/exchanging-identities-for-aws/README.md) |
| user pool の保護: セキュリティのベストプラクティス（最小権限）、MFA（SMS・email・TOTP）、ACR / AMR claims、device tracking、threat protection（`AdvancedSecurityMode`・`SetRiskConfiguration`・compromised credentials・adaptive authentication・`AdminListUserAuthEvents`）、AWS WAF web ACL、大文字小文字・削除保護、`PreventUserExistenceErrors` | protecting-user-pools | [references/protecting-user-pools/README.md](references/protecting-user-pools/README.md) |
| マルチテナント設計: per-tenant の user pool・app client・group・custom attribute・custom scope によるテナント分離、セキュリティ推奨 | multi-tenancy-best-practices | [references/multi-tenancy-best-practices/README.md](references/multi-tenancy-best-practices/README.md) |
| アプリ統合: Amplify・AWS SDK・Amazon Cognito Identity SDK for JavaScript（`amazon-cognito-identity-js`）による認証、AWS Emulator によるローカルテスト、managed login・user pools API・外部 IdP・identity pool の認証の仕組み、Amazon Verified Permissions（`IsAuthorizedWithToken`・Cedar）による認可 | integrating-with-apps | [references/integrating-with-apps/README.md](references/integrating-with-apps/README.md) |
| user pool エンドポイント（`/oauth2/authorize`・`/oauth2/token`・`/oauth2/userInfo`・`/oauth2/revoke`・`/login`・`/logout`・`/saml2/idpresponse`、OIDC discovery・JWKS、OAuth 2.0 grant・implicit grant〔legacy〕、PKCE、エラー応答） | user-pool-endpoints-reference | [references/user-pool-endpoints-reference/README.md](references/user-pool-endpoints-reference/README.md) |
| デプロイと運用: API リクエストレートのクォータ・カテゴリ、provisioned limit（`GetProvisionedLimit`・`UpdateProvisionedLimit`）、リソースクォータ、multi-Region replication（`CreateUserPoolReplica`・`UpdateUserPoolReplica`・フェイルオーバー）、point-in-time recovery（`InitiatePointInTimeRecovery` 等）、タグ（`TagResource`）、コスト管理（MAU）、エラー別トラブルシューティング | deploying-and-operating | [references/deploying-and-operating/README.md](references/deploying-and-operating/README.md) |
| feature plan（Lite / Essentials / Plus）の比較・選択（`UserPoolTier`）、プラン変更時に無効化する機能 | user-pool-feature-plans | [references/user-pool-feature-plans/README.md](references/user-pool-feature-plans/README.md) |
| セキュリティ: データ保護（`KeyConfiguration`・customer managed key の key policy、暗号化）、IAM（ポリシー例・condition key・トラブルシューティング）、service-linked role（`AWSServiceRoleForAmazonCognitoIdp`）、AWS managed policies、ログのエクスポート（log delivery）、CloudWatch 指標（`CallCount`・`ThrottleCount`）・Service Quotas、CloudTrail イベント・Logs Insights、AWS PrivateLink の endpoint policy・RCP | security | [references/security/README.md](references/security/README.md) |
| legacy: Cognito Sync（dataset・`synchronize`・push sync・Kinesis streams・bulk publish・Sync Trigger Lambda）、classic hosted UI の branding（CSS・ロゴ・`SetUICustomization` / `GetUICustomization`） | legacy | [references/legacy/README.md](references/legacy/README.md) |
| `cognito-idp:`・`cognito-identity:`・`cognito-sync:` の IAM アクション・リソース型・condition key と operation の対応 | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`（identity pools が返す一時認証情報は STS 由来）
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- SDK の一般的な使い方は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- TypeScript の認証ライブラリは `better-auth`、Supabase Auth は `supabase`、Google Cloud の Identity Platform は `gcp-security`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `2db75858fb106a3570a7f936172e785c7b2f12c1` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/cognito-identity-provider/service/2016-04-18/`・`models/cognito-identity/service/2014-06-30/`・`models/cognito-sync/service/2014-06-30/`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_cognito-idp.html`・`list_cognito-identity.html`・`list_cognito-sync.html`。`references/iam-actions/` も同じ）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.8（版はページごと。Apache-2.0）の `cognito-idp` / `cognito-identity` / `cognito-sync` の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.8（取得 2026-12-26。ページごと）の `cognito-idp` / `cognito-identity` / `cognito-sync` ページに載るコマンドのみ
- 手書きガイド: Amazon Cognito Developer Guide（`https://docs.aws.amazon.com/cognito/latest/developerguide/`）の Markdown twin、取得 2026-12-11・2026-12-24・2026-12-26（ページごと。各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（現在の収録ページでは `references/api/` の `IAM actions` 行、`references/iam-actions/`、および手書きガイドが該当）
- AWS ドキュメントのコードは MIT-0（手書きガイドのコード例・IAM ポリシー例が該当。`references/iam-actions/` は 3 ページともポリシー例あり。`references/api/` 中の JSON は Smithy モデルの `smithy.api#examples`）
- Smithy モデル由来の `references/api/`（`smithy.api#examples` の例を含む）と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）、手書きガイドでの短いページの統合・定義リストの表化・自ページ内リンクの絶対 URL 化・タブの小節化・callout の GitHub alert 化・見出し階層の調整・破壊的な例の省略（各ページの `## Notes` に記載）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
