---
name: aws-amplify
description: >
  AWS (Amazon Web Services) の AWS Amplify 系 API。amplify の CreateApp・CreateBranch・StartJob・CreateWebhook・CreateDomainAssociation と、amplifybackend (Amplify Admin API) の CreateBackend・CreateBackendAuth・CreateBackendAPI・CloneBackend。各 operation の IAM アクション・AWS CLI・boto3 行、データ型・エラー型。amplifyuibuilder・IAM アクション一覧・ガイドは今後追加。
user-invocable: false
---

# aws-amplify

AWS (Amazon Web Services) の AWS Amplify 系スキル。**現時点で収録しているのは `amplify` と `amplifybackend` の operation とデータ型**。

- 収録済み `amplify`（AWS Amplify）: operation（アプリ・ブランチ・デプロイ / ジョブ・ドメイン関連付け・Webhook・バックエンド環境・タグなど）とデータ型・エラー型。operation ごとに HTTP・AWS CLI・boto3・IAM アクションの行がある
- 収録済み `amplifybackend`（AmplifyBackend / Amplify Admin API）: operation（バックエンドの作成・複製・削除、Auth / API / Storage リソース、トークン、ジョブなど）とデータ型・エラー型
- 未収録（今後追加）: `amplifyuibuilder`（Amplify UI Builder）、IAM アクション一覧（`references/iam-actions/`）、手書きガイド。範囲と時期は未定
- 未収録: Amplify フレームワーク（ライブラリ）・Amplify CLI・Amplify UI ライブラリのドキュメント。各 operation の `CLI:` 行は AWS CLI（`aws amplify` / `aws amplifybackend`）であり、Amplify CLI ではない

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-amplify/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      amplify/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
      amplifybackend/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は各 README の表から `operations-1.md` へ。operation 見出しは `### \`CreateApp\`` の形式
- データ型・エラー型 → 各 README から `shapes-1.md` へ。型は見出しで引ける
- `amplifyuibuilder` の operation はまだ収録していない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amplify アプリ・ブランチ・デプロイ / ジョブ（`CreateApp`・`CreateBranch`・`StartJob`）、ドメイン関連付け、Webhook、バックエンド環境の入出力・エラーを知りたい | api (amplify) | [references/api/amplify/README.md](references/api/amplify/README.md) |
| Amplify Admin API によるバックエンドの作成・複製（`CreateBackend`・`CloneBackend`）、Auth / API / Storage リソース（`CreateBackendAuth`・`CreateBackendAPI`）、トークン、ジョブの入出力・エラーを知りたい | api (amplifybackend) | [references/api/amplifybackend/README.md](references/api/amplifybackend/README.md) |

## 他スキルとの使い分け

- Amplify Auth が使う Cognito ユーザープールは `aws-cognito`
- AppSync（GraphQL API）は `aws-apis-graphql`
- ストレージの S3 は `aws-s3`、関数の Lambda は `aws-lambda`
- CloudFormation は `aws-cloudformation`、IAM は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/amplify/service/2017-07-25/amplify-2017-07-25.json` と `models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json`
- operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_amplify.html` と `list_amplifybackend.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `amplify` と `amplifybackend` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` の各 `operations-1.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコードは MIT-0（現在の収録ページにポリシー例・コード例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
