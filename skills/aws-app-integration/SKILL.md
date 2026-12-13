---
name: aws-app-integration
description: >
  AWS (Amazon Web Services) の Amazon AppFlow API (appflow) の operation (CreateFlow・StartFlow・DescribeFlow・CreateConnectorProfile・RegisterConnector) とデータ型・エラー型、Amazon AppIntegrations Service (appintegrations) のデータ型。残りのモデル・IAM アクション・ガイドは今後追加。
user-invocable: false
---

# aws-app-integration

AWS (Amazon Web Services) のアプリケーション統合系スキル。**現時点で収録しているのは `appflow`（Amazon AppFlow）の API リファレンスと、`appintegrations`（Amazon AppIntegrations Service）のデータ型のみ**。

- 収録済み:
  - `appflow`: 全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`）。各 operation に HTTP 要求行・CLI・boto3・IAM actions の行を載せる
  - `appintegrations`: データ型・エラー型のみ（`shapes-1.md`、Smithy モデル由来）。operation は未収録
- 未収録（今後追加）: `appintegrations` の operation、このスキルの残りのモデル（`eventbridge`・`sqs`・`sns`・`sfn`・`ses` 等）、IAM アクション（`references/iam-actions/`）、手書きガイド（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-app-integration/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      appflow/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # 全 operation
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
      appintegrations/
        README.md                 # データ型のみ（operation は未収録）
        shapes-1.md               # データ型・エラー型
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation（`CreateFlow`・`StartFlow`・`DescribeFlow`・`CreateConnectorProfile`・`RegisterConnector` 等）は `references/api/appflow/operations-1.md` の `### \`Name\`` 見出しで引ける
- データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける
- `appintegrations` の operation はまだ収録していない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| AppFlow の flow・connector profile・connector の operation、要求・応答、エラー、CLI / boto3 名、IAM アクション名を知りたい | api (appflow) | [references/api/appflow/README.md](references/api/appflow/README.md) |
| AppIntegrations のデータ型・エラー型（構造体・列挙型）を知りたい | api (appintegrations) | [references/api/appintegrations/README.md](references/api/appintegrations/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Lambda のイベントソース連携は `aws-lambda`
- Google Cloud の Pub/Sub / Eventarc / Workflows は `gcp-messaging-workflows`、Application Integration は `gcp-integration`
- Cloudflare の Queues / Workflows は `cloudflare-stateful`、Upstash の QStash は `upstash`、Inngest のイベント駆動ワークフローは `inngest`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/appflow/service/2020-08-23/appflow-2020-08-23.json`・`models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（現在の収録ページにポリシー例・コード例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
