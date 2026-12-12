---
name: aws-sam
description: >
  AWS (Amazon Web Services) の AWS Serverless Application Repository (serverlessapplicationrepository、IAM serverlessrepo) の operation・データ型・IAM アクション。サーバーレスアプリの公開・共有・デプロイ。CreateApplication・CreateCloudFormationChangeSet・PutApplicationPolicy・ListApplications・UnshareApplication。SAM CLI・テンプレート構文は未収録
user-invocable: false
---

# aws-sam

AWS (Amazon Web Services) の AWS Serverless Application Repository 系スキル。**現時点で収録しているのは `serverlessapplicationrepository` の operation とデータ型、`serverlessrepo:` の IAM アクション**。

- 収録済み: `serverlessapplicationrepository` の全 operation（14 件、`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）。各 operation に HTTP の要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み: IAM アクション（`references/iam-actions/serverlessrepo.md`）
- 未収録: AWS SAM CLI・SAM テンプレートの構文・コマンド、手書きガイド（範囲は未定）。本スキルは SAM CLI のコマンドやテンプレート構文を扱わない

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-sam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      serverlessapplicationrepository/  # README.md + operations-1.md + shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md                   # + serverlessrepo.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下記マッピング表でタスクに対応する README を探す
2. operation → `references/api/serverlessapplicationrepository/README.md` で名前を探し、リンク先の `operations-1.md` の見出しを開く
3. データ型・エラー型 → 同 README の Data types 行から `shapes-1.md` へ。型は `### <型名>` 見出しで引ける
4. IAM アクション・リソース型・condition key → `references/iam-actions/README.md` から `serverlessrepo.md` へ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| CreateApplication / CreateApplicationVersion / CreateCloudFormationChangeSet / CreateCloudFormationTemplate / DeleteApplication / GetApplication / GetApplicationPolicy / GetCloudFormationTemplate / ListApplicationDependencies / ListApplicationVersions / ListApplications / PutApplicationPolicy / UnshareApplication / UpdateApplication の入出力・エラー、データ型 | api (serverlessapplicationrepository) | [serverlessapplicationrepository](references/api/serverlessapplicationrepository/README.md) |
| `serverlessrepo:` の IAM アクションのアクセスレベル・リソース型・ARN・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- Lambda 関数そのものは `aws-lambda`、CloudFormation の change set・テンプレート本体は `aws-cloudformation`
- AWS CLI 全般は `aws-cli`、IAM ポリシーの書き方は `aws-iam`
- サービスの索引は `aws-services-index`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json`
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_serverlessrepo.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `serverlessapplicationrepository/2017-09-08/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `serverlessrepo` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行）は `docs.aws.amazon.com` 由来で CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0。本スキルの機械生成ページにはポリシー例を含まない
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ページへの再構成、Markdown 表への変換（Smithy モデルの変換を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
