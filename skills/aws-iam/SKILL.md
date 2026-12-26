---
name: aws-iam
description: >
  AWS (Amazon Web Services) の IAM・STS・IAM Roles Anywhere・IAM Identity Center(sso-admin・sso・sso-oidc)・Sign-In・Access Analyzer・Account Access・CredentialBroker・IAM Toolbox・IAM CODA。CreateRole・AssumeRole・GetCallerIdentity・CreateTrustAnchor・CreatePermissionSet・CreateAccountAssignment・CreateAnalyzer・ValidatePolicy・GetRoleCredentials・CreateToken、IAM アクション(sts:*)・condition key・ARN、データ型、boto3・AWS CLI 名。
user-invocable: false
---

# aws-iam

AWS (Amazon Web Services) の IAM / STS 系スキル。IAM Identity Center は管理 API (sso-admin)・ポータル API (sso)・OIDC (sso-oidc)。

- 収録済み: API operation 表とデータ型（Smithy モデル由来）・IAM アクション（Service Authorization Reference 由来）・手書きガイド（IAM User Guide・IAM Identity Center User Guide・IAM Identity Center SCIM Implementation Developer Guide・IAM Roles Anywhere User Guide・AWS Sign-In User Guide・AWS Organizations User Guide）
- モデル名・prefix の一覧、各ガイドのカテゴリごとの収録トピック、iam-actions と API モデルの名前対応（`access-analyzer` と `accessanalyzer` など）、IAM アクションとの対応が無いモデルは [coverage.md](coverage.md) を読む（収録範囲を確かめるとき、どのカテゴリ・モデルにトピックがあるか探すとき）

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物・IAM User Guide・IAM Identity Center User Guide の転記）。

## ディレクトリ構成

各モデルのディレクトリは `README.md`（operation 一覧）・`operations-N.md`（入力・出力・エラー・IAM アクション・boto3 / CLI 名）・`shapes-N.md`（データ型・エラー型）を持つ。

```text
skills/aws-iam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  coverage.md                     # 収録範囲の詳細（SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピングの詳細表（SKILL.md から分離）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      <model>/                    16 モデル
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
    identity-center-set-up-your-workforce/  # 手書きガイド（IAM Identity Center User Guide）: ユーザー・グループ・identity source の変更・外部 IdP（SAML / SCIM）・複数の外部 IdP（接続・authentication scope・provisioning isolation・監視・削除）・automatic provisioning・SAML 証明書・Microsoft AD・属性マッピング・configurable AD sync（sync scope・一時停止）・Identity Center directory のユーザー / グループ管理（README + 36）
    identity-center-workforce-access/  # 手書きガイド（IAM Identity Center User Guide）: 認証セッション・セッション時間・再認証・ユーザーアクセスの無効化と SCP による拒否・Identity Center directory のパスワード・MFA（README + 9）
    identity-center-aws-account-access/  # 手書きガイド（IAM Identity Center User Guide）: AWS アカウントアクセス・delegated administration・アクセスの割り当てと取り消し・permission sets（predefined / custom・作成・変更・委任・IAM ポリシー・削除・session duration・relay state）・Deny policy による取り消し・permission set の参照・ABAC（属性の選択・無効化・ABAC ポリシー）・service-linked role（README + 23）
    identity-center-aws-access-portal/  # 手書きガイド（IAM Identity Center User Guide）: AWS access portal・サインイン・認証情報・shortcut links・マルチ Region 対応・resiliency・emergency access（Okta / ADFS の direct IAM federation・通常運用への復帰）（README + 20）
    identity-center-application-access/  # 手書きガイド（IAM Identity Center User Guide）: AWS managed applications・identity-enhanced console sessions・customer managed applications（SAML 2.0 / OAuth 2.0）・trusted identity propagation（simplified / legacy experience・IAM ポリシー・Redshift / EMR / Athena / SageMaker Studio・Lake Formation / S3 Access Grants・customer managed OAuth 2.0 アプリ・trusted token issuer・identity-enhanced IAM role session）・SAML アプリの証明書ローテーション・プロパティ・ユーザー割り当て・属性マッピング（README + 25）
    identity-center-security/     # 手書きガイド（IAM Identity Center User Guide）: IAM によるアクセス管理（identity-based / resource-based ポリシー例）・AWS managed policies・service-linked role・コンソールと API の認可・STS の condition key（identitystore / identitycenter）・Identity Store の event notifications（EventBridge・message structure・別アカウントと Region での受信）・CloudTrail ログ（use cases・イベントの一覧と例・sign-in イベント・UserName・SCIM）・configurable AD sync のエラーログ・compliance・resilience・infrastructure security・AWS PrivateLink（interface VPC endpoints・endpoint policy・ネットワーク制御）（README + 22）
    identity-center-tagging-resources/  # 手書きガイド（IAM Identity Center User Guide）: data protection・encryption at rest・customer managed KMS key（baseline / advanced key policy・考慮事項）・tagging（console / CLI）・troubleshooting（customer managed key・マルチ Region）（README + 11）
    identity-center-scim/         # 手書きガイド（IAM Identity Center SCIM Implementation Developer Guide）: SCIM v2.0 実装の概要・bearer token 認証・SCIM 仕様との差分（制限・対応属性）・users / groups の CRUD・filter / pagination・Schemas / ResourceTypes / ServiceProviderConfig（README + 16）
    roles-anywhere/               # 手書きガイド（IAM Roles Anywhere User Guide）: 概要・PKI・getting started・credential helper・aliases・quotas・trust model・属性マッピング・trusted identity propagation・CreateSession 認証と署名・data protection・IAM・service-linked role・VPC endpoint・IP アクセス・通知設定・監視（CloudWatch / EventBridge / Health / CloudTrail）（README + 28）
    sign-in/                      # 手書きガイド（AWS Sign-In User Guide）: 概要・ユーザー種別・サインイン URL・CLI サインイン・condition keys・console access control・AWS Builder ID・トラブルシューティング・project / access portal のサインイン・OAuth 2.0（セッション管理・AWS MCP Server・Glue Iceberg REST Catalog・enterprise-managed authorization）・PrivateLink（README + 34）
    organizations-policies/       # 手書きガイド（AWS Organizations User Guide）: authorization policies・SCP / RCP（評価・構文・例）・SCP のトラブルシューティング・declarative policy の継承・effective policy・invalid policy alerts（README + 12）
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

下表は主要タスクの抜粋。全タスクの完全版（タスク文ごとにカテゴリと README を引く詳細表）は [task-map.md](task-map.md) にある。探索手順の「下記マッピング表」は、まず下表を引き、下表に無いタスクは task-map.md を読む（STS・Access Analyzer・IAM などの operation をどのモデルで探すか、トピックがどのガイドのカテゴリにあるかを決められないとき）。API モデルの README は `references/api/<model>/README.md`、IAM アクションの索引は `references/iam-actions/README.md`、ガイドの各カテゴリは上のディレクトリ構成にある `references/<カテゴリ>/README.md`。

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| IAM の概要・Identities・Access management・account access manager・Access Analyzer の概要・Query API・トラブルシューティング | overview | [references/overview/README.md](references/overview/README.md) |
| IAM の入門・identities・ABAC・account ID / alias・緊急用 / workload 用 IAM ユーザー・最小権限・ベストプラクティス・チュートリアル | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| root user の一元化・privileged task・root の MFA / パスワード / アクセスキー、IAM ユーザー・MFA・認証情報レポート・IAM グループ・ロール概要・ロール作成（trust policy）・PassRole・ロール切り替え・ロール削除・EC2 ロール / インスタンスプロファイル・ID プロバイダー（OIDC / SAML 2.0）・フェデレーション・thumbprint・SAML assertion・TIP（context key・CloudTrail・対応サービス）・outbound federation（cross-partition 含む）・一時的認証情報（AssumeRole / GetSessionToken / GetFederationToken・リージョンエンドポイント）・IAM タグ・セッションタグ・confused deputy・サインイン・パスワードポリシー・アクセスキー管理 | identities | [references/identities/README.md](references/identities/README.md) |
| ポリシーの種類・managed / inline ポリシー・data perimeters・permissions boundaries・ポリシーとタグによるアクセス制御・cross-account resource access・forward access sessions (FAS)・identity-based ポリシー例（AWS 全般・Data Exchange・Data Pipeline・DynamoDB・EC2・IAM・Lambda・RDS・S3・agent / workload identity）・ポリシー管理（作成（console / CLI / API）・validation・policy simulator・attach / detach・versioning・編集・削除（console / CLI / API）・last accessed information（IAM・AWS Organizations・例・対象サービスとアクション）・ポリシー概要（policy / service / action summary・アクセスレベル・例）・IAM リソースの管理に必要な権限・IAM 管理用ポリシー例（admin access を含む）・IAM temporary delegation（概要・依頼の開始・確認・取り消し・通知・CloudTrail・Partner 向け integration・permissions・policy evaluation・policy templates）） | access-management | [references/access-management/README.md](references/access-management/README.md) |
| access denied エラーの原因調査・authorization ID / Access Troubleshooter・root user / ポリシー / FIDO キー / ロール / EC2 / S3 / SAML のトラブルシューティング・CloudFormation・CloudShell・SDK | troubleshoot-iam | [references/troubleshoot-iam/README.md](references/troubleshoot-iam/README.md) |
| STS の API 一覧から operation（AssumeRole・GetCallerIdentity 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| STS の AssumeRole / GetSessionToken / AssumeRoleWithWebIdentity / AssumeRoleWithSAML の入力・出力・エラー・boto3 / CLI 名・データ型 | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| Access Analyzer の operation（CreateAnalyzer・ValidatePolicy・CheckNoPublicAccess 等） | api (accessanalyzer) | [references/api/accessanalyzer/README.md](references/api/accessanalyzer/README.md) |
| IAM の CreateRole・AttachRolePolicy・CreatePolicy・GetRole・ListRoles・PutRolePolicy・UpdateAssumeRolePolicy・SimulatePrincipalPolicy・TagRole・UpdateUser 等 | api (iam) | [references/api/iam/README.md](references/api/iam/README.md) |
| IAM Identity Center 管理 API の CreatePermissionSet・CreateAccountAssignment・ProvisionPermissionSet・PutInlinePolicyToPermissionSet 等 | api (sso-admin) | [references/api/sso-admin/README.md](references/api/sso-admin/README.md) |
| `sts:` / `iam:` / `access-analyzer:` / `identitystore:` / `sso:` / `rolesanywhere:` / `signin:` 等のアクションのアクセスレベル・リソース型・ARN・condition key | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- GitHub Actions の OIDC 連携は `github-docs`、他社の組織管理は `anthropic-admin-platform`・`openai-platform-ops`、Google Cloud の IAM は `gcp-foundation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `2db75858fb106a3570a7f936172e785c7b2f12c1`、`b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）（版は各ページの `- Source:` 行）
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）。節は `list_<service>.html`（`list_iam-identity-center.html`・`list_sso-oidc.html` 等、サービス別）を使い、account-access-runtime・sso（ポータル API）は対応する節が無い。ポリシー例は、断りの無いものは IAM User Guide または IAM Identity Center User Guide の該当ページ（取得 2026-12-01、MIT-0。`coda`・`coda-access` は AWS の CodA のユーザーガイド、取得 2026-12-23。`identity-sync` は IAM Identity Center User Guide の service-linked role のポリシー、`rolesanywhere` は IAM Roles Anywhere User Guide の VPC エンドポイントポリシー、`signin` は AWS Sign-In User Guide、`user-subscriptions` は Amazon Q Business User Guide、いずれも取得 2026-12-24。`sso-oauth` はリソースベースのポリシー）。`greenlight`・`identitystore-auth` は公式の例が見つからず、`## Notes` に理由を記載
- 手書きガイド: IAM User Guide (`https://docs.aws.amazon.com/IAM/latest/UserGuide/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-23 または 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: IAM Identity Center User Guide (`https://docs.aws.amazon.com/singlesignon/latest/userguide/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: IAM Identity Center SCIM Implementation Developer Guide (`https://docs.aws.amazon.com/singlesignon/latest/developerguide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: IAM Roles Anywhere User Guide (`https://docs.aws.amazon.com/rolesanywhere/latest/userguide/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: AWS Sign-In User Guide (`https://docs.aws.amazon.com/signin/latest/userguide/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: AWS Organizations User Guide (`https://docs.aws.amazon.com/organizations/latest/userguide/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15、1.45.7 または 1.45.8（版はページごと。Apache-2.0）の各モデルの `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）、2.44.7（取得 2026-12-23）または 2.44.8（取得 2026-12-26。ページごと）の各モデルのページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、`references/overview/`・`references/getting-started/`・`references/identities/`・`references/access-management/`・`references/account-access-manager/`・`references/iam-for-agents/`・`references/security/`・`references/iam-access-analyzer/`・`references/troubleshoot-iam/`・`references/reference/`・`references/identity-center-getting-started/`・`references/identity-center-set-up-your-workforce/`・`references/identity-center-workforce-access/`・`references/identity-center-aws-account-access/`・`references/identity-center-aws-access-portal/`・`references/identity-center-application-access/`・`references/identity-center-security/`・`references/identity-center-tagging-resources/`・`references/identity-center-scim/`・`references/roles-anywhere/`・`references/sign-in/`・`references/organizations-policies/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（ガイド 22 カテゴリに収録）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、関連ページへの統合、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去、または行番号を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
