---
name: aws-iam
description: >
  AWS (Amazon Web Services) の IAM・STS・IAM Roles Anywhere・IAM Identity Center (sso-admin)・Sign-In・Access Analyzer・Account Access・CredentialBroker・IAM Toolbox。CreateRole・AssumeRole・GetCallerIdentity・CreateTrustAnchor・CreateProfile・CreatePermissionSet・CreateAccountAssignment・CreateAnalyzer・ValidatePolicy・GetRoleCredentials、IAM アクション(sts:*)・condition key・ARN、データ型、boto3・AWS CLI 名。
user-invocable: false
---

# aws-iam

AWS (Amazon Web Services) の IAM / STS 系スキル。収録は IAM・STS・IAM Access Analyzer・Account Access・CredentialBroker・IAM Toolbox・Identity Store の API リファレンスと、IAM Roles Anywhere・Sign-In の API リファレンス、IAM Identity Center 管理 API (sso-admin) の一部。

- 収録済み:
  - STS (`sts`): API operation 表（12 operation）とデータ型（Smithy モデル由来）、IAM アクション 18 件（アクション・説明・アクセスレベル・リソース型・condition key・operation と IAM アクションの対応・ポリシー例）
  - IAM Access Analyzer (`accessanalyzer`): operation 表（39 operation）とデータ型
  - Account Access (`account-access`): operation 表（11 operation）とデータ型
  - Account Access Runtime (`account-access-runtime`): operation 表（2 operation）とデータ型。IAM アクションの対応はすべて `not listed`（Service Authorization Reference に対応節が無い）
  - CredentialBroker (`credentialbroker`): operation 表（4 operation）とデータ型。IAM アクションの対応はすべて `not listed`
  - CredentialBroker Control (`credentialbroker-control`): operation 表（13 operation）とデータ型。IAM アクションの対応はすべて `not listed`
  - IAM Toolbox (Preview) (`iam-toolbox`): operation 表（2 operation）とデータ型。IAM アクションは `iam:` プレフィックス
  - IAM (`iam`): `operations-1.md`〜`operations-4.md` の operation 表（181 operation）とデータ型
  - AWS SSO Identity Store (`identitystore`): operation 表（22 operation）とデータ型。IAM アクションは `identitystore:` と `sso-directory:` プレフィックス
  - IAM Roles Anywhere (`rolesanywhere`): operation 表（30 operation）とデータ型。IAM アクションは `rolesanywhere:` と一部 `iam:`
  - AWS Sign-In Service (`signin`): operation 表（16 operation）とデータ型。IAM アクションは `signin:`
  - AWS Single Sign-On Admin (`sso-admin`、IAM Identity Center の管理 API): 一部。`operations-1.md` の operation 表（59 operation）とデータ型。IAM アクションは `sso:`
- 未収録（今後追加）: `sso-admin` の `operations-2.md`、AWS Single Sign-On (`sso`)・AWS SSO OIDC (`sso-oidc`)、IAM ポリシー文法、ポリシー評価ロジック、IAM ロール、Organizations SCP
- iam-actions ページ（アクション単位の説明・リソース型・condition key）は `sts:` のみ。IAM（`iam:` プレフィックス）・Access Analyzer・Account Access・Identity Store・Roles Anywhere・Sign-In・SSO Admin は operation ページの `IAM actions` 行にアクション名のみ載る

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

各モデルのディレクトリは `README.md`（operation 一覧）・`operations-N.md`（入力・出力・エラー・IAM アクション・boto3 / CLI 名）・`shapes-N.md`（データ型・エラー型）を持つ。

```text
skills/aws-iam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      accessanalyzer/             README.md operations-1.md shapes-1.md
      account-access/             README.md operations-1.md shapes-1.md
      account-access-runtime/     README.md operations-1.md shapes-1.md
      credentialbroker/           README.md operations-1.md shapes-1.md
      credentialbroker-control/   README.md operations-1.md shapes-1.md
      iam/                        README.md operations-1.md operations-2.md operations-3.md operations-4.md shapes-1.md shapes-2.md
      iam-toolbox/                README.md operations-1.md shapes-1.md
      identitystore/              README.md operations-1.md shapes-1.md
      rolesanywhere/              README.md operations-1.md shapes-1.md
      signin/                     README.md operations-1.md shapes-1.md
      sso-admin/                  README.md operations-1.md shapes-1.md（operations-2.md は未収録）
      sts/                        README.md operations-1.md shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      sts.md                      # sts: プレフィックスのアクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/<model>/README.md`（`sts` / `accessanalyzer` / `account-access` / `account-access-runtime` / `credentialbroker` / `credentialbroker-control` / `iam-toolbox` / `iam` / `identitystore` / `rolesanywhere` / `signin` / `sso-admin`）から `operations-N.md` のアンカーへ。型の定義は `shapes-N.md`
- IAM ポリシーに書くアクション名（`sts:AssumeRole` 等）・リソース ARN・condition key → `references/iam-actions/sts.md`
- `Generated example` の要求行は値を含まない。`Snippet taken from <URL>` は借用ポリシー例。`not listed` は IAM アクション対応の記載なし

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| STS の API 一覧から operation（AssumeRole・GetCallerIdentity 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| STS の AssumeRole / GetSessionToken / AssumeRoleWithWebIdentity / AssumeRoleWithSAML の入力・出力・エラー、boto3 メソッド名・AWS CLI コマンド名、データ型（Credentials・AssumedRoleUser 等）を知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| Access Analyzer の operation（CreateAnalyzer・ValidatePolicy・CheckNoPublicAccess 等）の入力・出力・エラーを知りたい | api (accessanalyzer) | [references/api/accessanalyzer/README.md](references/api/accessanalyzer/README.md) |
| Account Access の operation を知りたい | api (account-access) | [references/api/account-access/README.md](references/api/account-access/README.md) |
| GetRoleCredentials など Account Access Runtime の operation を知りたい | api (account-access-runtime) | [references/api/account-access-runtime/README.md](references/api/account-access-runtime/README.md) |
| CredentialBroker の GetOAuthToken・GetApiKey 等の operation を知りたい | api (credentialbroker) | [references/api/credentialbroker/README.md](references/api/credentialbroker/README.md) |
| CredentialBroker Control の CreateCredentialProvider 等の operation とデータ型を知りたい | api (credentialbroker-control) | [references/api/credentialbroker-control/README.md](references/api/credentialbroker-control/README.md) |
| IAM Toolbox の GetRequestAuthorizationDetails・GetRequestAuthorizationPolicy を知りたい | api (iam-toolbox) | [references/api/iam-toolbox/README.md](references/api/iam-toolbox/README.md) |
| IAM の CreateRole・AttachRolePolicy・CreatePolicy・GetRole・ListRoles・PutRolePolicy・UpdateAssumeRolePolicy・SimulatePrincipalPolicy・TagRole・UpdateUser 等の operation とデータ型を知りたい | api (iam) | [references/api/iam/README.md](references/api/iam/README.md) |
| Identity Store の CreateUser・ListUsers・ListGroupMemberships・IsMemberInGroups 等の operation とデータ型を知りたい | api (identitystore) | [references/api/identitystore/README.md](references/api/identitystore/README.md) |
| IAM Roles Anywhere の CreateTrustAnchor・CreateProfile・ImportCrl 等の operation とデータ型を知りたい | api (rolesanywhere) | [references/api/rolesanywhere/README.md](references/api/rolesanywhere/README.md) |
| Sign-In の CreateOAuth2Token・ListSessions 等を知りたい | api (signin) | [references/api/signin/README.md](references/api/signin/README.md) |
| IAM Identity Center 管理 API の CreatePermissionSet・CreateAccountAssignment・ListPermissionSets 等（一部）を知りたい | api (sso-admin) | [references/api/sso-admin/README.md](references/api/sso-admin/README.md) |
| `sts:*` アクションのアクセスレベル・リソース型・ARN・condition key、operation に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。パスは `models/<model>/service/<version>/<model>-<version>.json`（版は各ページの `- Source:` 行）
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。節は `list_rolesanywhere.html`・`list_signin.html`・`list_iam-identity-center.html`・`list_accessanalyzer.html` と `list_account-access-manager.html`、`list_iam.html`（iam-toolbox）、`list_identitystore.html` を使い、credentialbroker と credentialbroker-control は対応する節が無く、account-access-runtime は対応する節が無い。ポリシー例は IAM ユーザーガイドの該当ページ（取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の各モデルの `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
