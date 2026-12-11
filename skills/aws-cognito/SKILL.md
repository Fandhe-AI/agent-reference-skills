---
name: aws-cognito
description: >
  AWS (Amazon Web Services) の Amazon Cognito user pools API(cognito-identity-provider) operation(AdminInitiateAuth・AdminCreateUser・ConfirmSignUp・CreateUserPool・GetGroup・SignUp・GetUser)・データ型・エラー型(UserPoolType・UserPoolClientType・UserType・AuthenticationResultType・ChallengeNameType・AuthFlowType・NotAuthorizedException・UsernameExistsException)。IAM アクション・cognito-identity(identity pools)・cognito-sync・ガイド未収録
user-invocable: false
---

# aws-cognito

AWS (Amazon Web Services) の Amazon Cognito 系スキル。**現時点で収録しているのは `cognito-identity-provider`（Amazon Cognito user pools）の operation の一部とデータ型**。

- 収録済み: `cognito-identity-provider` モデルのデータ型・エラー型（`shapes-1.md`・`shapes-2.md`、Smithy モデル由来）
- 収録済み（一部）: `cognito-identity-provider` の operation のうち `operations-1.md`（part 1/4、`AddCustomAttributes`〜`CreateUserImportJob`）、`operations-2.md`（part 2/4、`CreateUserPool`〜`GetIdentityProviderByIdentifier`）、`operations-3.md`（part 3/4、`GetLogDeliveryConfiguration`〜`StartPointInTimeRecovery`）。各 operation に HTTP の要求行・CLI 名・boto3 メソッド名・対応する IAM アクションの行がある
- 未収録（今後追加）: `cognito-identity-provider` の残りの operation（part 4）、`cognito-identity`（identity pools / Federated Identities）、`cognito-sync`、IAM アクション一覧（`references/iam-actions/`）、Amazon Cognito Developer Guide の手書きガイド

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-cognito/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      cognito-identity-provider/
        README.md                 # operation（一部）・データ型
        operations-1.md           # operation（part 1/4）
        operations-2.md           # operation（part 2/4）
        operations-3.md           # operation（part 3/4）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- データ型・エラー型 → `references/api/cognito-identity-provider/README.md` から `shapes-1.md` / `shapes-2.md` へ。型は `### <型名>` 見出しで引ける
- operation → 同 README で名前を探して `operations-1.md` / `operations-2.md` / `operations-3.md` を開く。operation 名の見出しで引ける。part 4/4 はまだ収録していない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| user pool の operation（ユーザー管理 `AdminCreateUser`、サインイン `AdminInitiateAuth`、サインアップ確認 `ConfirmSignUp`、user pool 作成 `CreateUserPool`、パスワードリセット `ForgotPassword`、サインアップ `SignUp`、ユーザー一覧 `ListUsers`、トークン取り消し `RevokeToken` 等）と、app client・ユーザー・認証結果・チャレンジ・認証フローのデータ型、エラー型（構造体・列挙型）を知りたい | api (cognito-identity-provider) | [references/api/cognito-identity-provider/README.md](references/api/cognito-identity-provider/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- SDK の一般的な使い方は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- TypeScript の認証ライブラリは `better-auth`、Supabase Auth は `supabase`、Google Cloud の Identity Platform は `gcp-security`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_cognito-idp.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `cognito-idp/2016-04-18/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `cognito-idp` ページに載るコマンドのみ
- 手書きガイド（Amazon Cognito Developer Guide）由来の内容は未収録
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（現在の収録ページでは `references/api/` の `IAM actions` 行が該当）
- AWS ドキュメントのコードは MIT-0（現在の収録ページに AWS ドキュメント由来のポリシー例・コード例は無い。ページ中の JSON は Smithy モデルの `smithy.api#examples`）
- Smithy モデル由来の `references/api/`（`smithy.api#examples` の例を含む）と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
