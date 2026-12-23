---
name: aws-amplify
description: >
  AWS (Amazon Web Services) の AWS Amplify 系 API。amplify の CreateApp・CreateBranch・StartJob・CreateWebhook・CreateDomainAssociation、amplifybackend (Amplify Admin API) の CreateBackend・CreateBackendAuth・CreateBackendAPI・CloneBackend、amplifyuibuilder (Amplify UI Builder) の CreateComponent・CreateForm・StartCodegenJob。各 operation の IAM アクション・AWS CLI・boto3 行、データ型・エラー型。amplifygen3 の API と IAM アクション一覧。ガイドは未収録。
user-invocable: false
---

# aws-amplify

AWS (Amazon Web Services) の AWS Amplify 系スキル。収録するのは `amplify`・`amplifybackend`・`amplifyuibuilder`・`amplifygen3` の operation・データ型・エラー型と、IAM アクション 4 プレフィックスのページ。

- 収録済み `amplify`（AWS Amplify）: operation（アプリ・ブランチ・デプロイ / ジョブ・ドメイン関連付け・Webhook・バックエンド環境・タグなど）とデータ型・エラー型。operation ごとに HTTP・AWS CLI・boto3・IAM アクションの行がある
- 収録済み `amplifybackend`（AmplifyBackend / Amplify Admin API）: operation（バックエンドの作成・複製・削除、Auth / API / Storage リソース、トークン、ジョブなど）とデータ型・エラー型
- 収録済み `amplifyuibuilder`（AWS Amplify UI Builder）: operation（component・form・theme の作成・更新・export、codegen job、metadata、tag、token の交換など）とデータ型・エラー型
- 収録済み IAM アクション（`references/iam-actions/`）: `amplify`・`amplifybackend`・`amplifyuibuilder` と `amplifygen3`（AWS Amplify Gen 3）。`amplifygen3` の API モデルのページは `references/api/amplifygen3/`（収録ページは同じディレクトリの README）
- 未収録: 手書きガイド（範囲は未定）
- 未収録: Amplify フレームワーク（ライブラリ）・Amplify CLI・Amplify UI ライブラリのドキュメント。各 operation の `CLI:` 行は AWS CLI（`aws amplify` / `aws amplifybackend` / `aws amplifyuibuilder`）であり、Amplify CLI ではない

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
      amplifyuibuilder/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
      amplifygen3/
        README.md
        operations-1.md           # operations-2.md まで
        operations-2.md
        shapes-1.md               # データ型（2 分割）
        shapes-2.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      amplify.md
      amplifybackend.md
      amplifygen3.md
      amplifyuibuilder.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は各 README の表から `operations-1.md`（`amplifygen3` は `operations-2.md` まで）へ。operation 見出しは `### \`CreateApp\`` の形式
- データ型・エラー型 → 各 README から `shapes-1.md`（`amplifygen3` は `shapes-2.md` まで）へ。型は見出しで引ける
- IAM アクション → `references/iam-actions/README.md` からプレフィックスごとのページへ。アクセスレベル・リソース型・condition key と operation の対応が載る

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amplify アプリ・ブランチ・デプロイ / ジョブ（`CreateApp`・`CreateBranch`・`StartJob`）、ドメイン関連付け、Webhook、バックエンド環境の入出力・エラーを知りたい | api (amplify) | [references/api/amplify/README.md](references/api/amplify/README.md) |
| Amplify Admin API によるバックエンドの作成・複製（`CreateBackend`・`CloneBackend`）、Auth / API / Storage リソース（`CreateBackendAuth`・`CreateBackendAPI`）、トークン、ジョブの入出力・エラーを知りたい | api (amplifybackend) | [references/api/amplifybackend/README.md](references/api/amplifybackend/README.md) |
| Amplify UI Builder の component・form・theme の作成・更新・export（`CreateComponent`・`CreateForm`・`CreateTheme`・`ExportComponents`）、codegen job（`StartCodegenJob`・`GetCodegenJob`）、metadata、token 交換の入出力・エラーを知りたい | api (amplifyuibuilder) | [references/api/amplifyuibuilder/README.md](references/api/amplifyuibuilder/README.md) |
| Amplify Gen 3 の app・environment・deployment・domain association・integration の operation（`CreateApp`・`CreateEnvironment`・`CreateDeployment`）の入出力・エラーを知りたい | api (amplifygen3) | [references/api/amplifygen3/README.md](references/api/amplifygen3/README.md) |
| `amplify`・`amplifybackend`・`amplifygen3`・`amplifyuibuilder` の IAM アクション・リソース型・condition key と operation の対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- Amplify Auth が使う Cognito ユーザープールは `aws-cognito`
- AppSync（GraphQL API）は `aws-apis-graphql`
- ストレージの S3 は `aws-s3`、関数の Lambda は `aws-lambda`
- CloudFormation は `aws-cloudformation`、IAM は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/amplify/service/2017-07-25/amplify-2017-07-25.json` と `models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json`、`models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json`、`models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json`
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_amplify.html`・`list_amplifybackend.html`・`list_amplifygen3.html`・`list_amplifyuibuilder.html`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- ポリシー例（`iam-actions/` の `amplify.md`・`amplifygen3.md`）: Amplify User Guide（`https://docs.aws.amazon.com/amplify/latest/userguide/`）の `security_iam_id-based-policy-examples` の Markdown twin、取得 2026-12-01（MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `amplify`・`amplifybackend`・`amplifyuibuilder` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と `references/api/` の各 `operations-N.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコード（ポリシー例）は MIT-0（`iam-actions/` の `amplify.md` と `amplifygen3.md`。`amplifybackend.md` と `amplifyuibuilder.md` は Notes に No policy example がある）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、`Snippet taken from` による転記、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
