---
name: aws-cognito
description: >
  AWS (Amazon Web Services) の Amazon Cognito user pools API (cognito-identity-provider) のデータ型・エラー型 (UserPoolType・UserPoolClientType・UserType・AuthenticationResultType・ChallengeNameType・AuthFlowType・NotAuthorizedException・UsernameExistsException)。operation・IAM アクション・cognito-identity (identity pools)・cognito-sync・ガイドは今後追加。
user-invocable: false
---

# aws-cognito

AWS (Amazon Web Services) の Amazon Cognito 系スキル。**現時点で収録しているのは `cognito-identity-provider`（Amazon Cognito user pools）のデータ型のみ**。

- 収録済み: `cognito-identity-provider` モデルのデータ型・エラー型のみ（`shapes-1.md`・`shapes-2.md`、Smithy モデル由来）。operation は未収録
- 未収録（今後追加）: `cognito-identity-provider` の API operation、`cognito-identity`（identity pools / Federated Identities）、`cognito-sync`、IAM アクション（Service Authorization Reference）、Amazon Cognito Developer Guide の手書きガイド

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
        README.md                 # データ型のみ（operation は未収録）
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

- データ型・エラー型 → `references/api/cognito-identity-provider/README.md` から `shapes-1.md` / `shapes-2.md` へ。型は `### <型名>` 見出しで引ける。operation はまだ収録していない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| user pool・app client・ユーザー・認証結果・チャレンジ・認証フローのデータ型、エラー型（構造体・列挙型）を知りたい | api (cognito-identity-provider) | [references/api/cognito-identity-provider/README.md](references/api/cognito-identity-provider/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- SDK の一般的な使い方は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- TypeScript の認証ライブラリは `better-auth`、Supabase Auth は `supabase`、Google Cloud の Identity Platform は `gcp-security`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json`
- 現時点の収録ページには、Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、CC BY-SA 4.0）・boto3・AWS CLI コマンド名・手書きガイド由来の内容は無い（今後の追加で収録する）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を収録する追加時に適用）
- AWS ドキュメントのコードは MIT-0（現在の収録ページにポリシー例・コード例は無い）
- Smithy モデル由来の `references/api/` は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
