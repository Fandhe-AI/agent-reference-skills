---
name: aws-dynamodb
description: >
  AWS (Amazon Web Services) の Amazon DynamoDB 本体 (dynamodb) の GetItem・ExecuteStatement (PartiQL)・AttributeValue 等のデータ型、DynamoDB Streams API (dynamodb-streams) の DescribeStream・GetRecords・GetShardIterator・ListStreams・StreamRecord・ShardIteratorType・StreamViewType、DAX (dax) の CreateCluster・DescribeClusters・IncreaseReplicationFactor、dynamodb:・dax: アクション・リソース型・condition key、boto3 メソッド名・AWS CLI コマンド名。
user-invocable: false
---

# aws-dynamodb

AWS (Amazon Web Services) の Amazon DynamoDB 系スキル。DynamoDB 本体（`dynamodb`）・DynamoDB Streams（`dynamodb-streams`）・DAX（`dax`）の API operation とデータ型、`dynamodb:` / `dax:` の IAM アクションを収録する。

- 収録済み（DynamoDB 本体）: `dynamodb` モデルの 62 operation（入力・出力・エラー・IAM アクション・boto3 / CLI 名。PartiQL の `ExecuteStatement` 等を含む）とデータ型
- 収録済み（Streams・DAX）: Streams の operation 表とデータ型、`dax` の operation 21 件とデータ型
- 収録済み（IAM）: `dynamodb:` の IAM アクション 85 件（アクセスレベル・リソース型・condition key・ARN 形式・operation 対応・ポリシー例）と、別の行に `dax:` の IAM アクション 30 件（リソース型・condition key）
- 未収録: データモデリング、PartiQL のガイド等の手書きガイド
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

`dynamodb:` プレフィックスの IAM ページは、`dynamodb`（本体）と `dynamodbstreams`（Streams）の両 SDK クライアントの operation を対応表に載せる（末尾の表の「SDK client」列）。

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-dynamodb/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      dax/
        README.md                 # operation 一覧と Data types
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型（Cluster・ParameterGroup・SubnetGroup 等）
      dynamodb/
        README.md                 # operation 一覧と Data types
        operations-1.md           # operation part 1/2（BatchExecuteStatement〜RestoreTableFromBackup）
        operations-2.md           # operation part 2/2（RestoreTableToPointInTime〜UpdateTimeToLive）
        shapes-1.md               # データ型 part 1/2（AttributeValue・KeySchemaElement・GlobalSecondaryIndex 等）
        shapes-2.md               # データ型 part 2/2（TableDescription・TransactWriteItem 等）
      dynamodb-streams/
        README.md                 # operation 一覧（4）
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型・エラー型（StreamRecord・Shard 等）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      dynamodb.md                 # dynamodb: プレフィックスのアクション・リソース型・condition key
      dax.md                      # dax: プレフィックスのアクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- Streams operation の入力・出力・エラー → `references/api/dynamodb-streams/README.md` から `operations-1.md` のアンカーへ。型の定義（`Record`・`StreamRecord`・`ShardIteratorType`・`StreamViewType` 等）は `shapes-1.md`
- DAX の operation（CreateCluster・DescribeClusters・UpdateCluster・IncreaseReplicationFactor 等）→ `references/api/dax/README.md` から `operations-1.md` のアンカーへ。型は `dax/shapes-1.md`。CLI 名は `aws dax ...`、boto3 の client は `dax`。各 operation の `IAM actions` 行に `dax:` アクションが載る（CreateCluster には `iam:PassRole` も付く）。`dax:` のアクション・リソース型・condition key は `references/iam-actions/dax.md`
- DynamoDB 本体のデータ型（`AttributeValue`・`KeySchemaElement`・`TableDescription`・`GlobalSecondaryIndex` 等）→ `references/api/dynamodb/README.md` から `shapes-1.md` / `shapes-2.md` へ。本体 operation の入力・出力・エラーは同 README から `operations-1.md` / `operations-2.md` のアンカーへ（CLI は `aws dynamodb ...`、boto3 client は `dynamodb`、HTTP は `awsJson1_0` の `X-Amz-Target`）。一部 operation の `IAM actions` 行には `dax:` アクションも併記される
- IAM ポリシーに書くアクション名（`dynamodb:GetItem`・`dynamodb:GetRecords` 等）・リソース ARN（table / index / stream）・condition key → `references/iam-actions/dynamodb.md`
- ページ内の `Snippet taken from <URL>` は、その URL から借りたコード（verbatim）。`iam-actions/dynamodb.md` のポリシー例は IAM ユーザーガイドから（`dax.md` にポリシー例は無い）、`shapes-1.md` の JSON はモデルファイルの該当行から借りている
- `Generated example (not in the official docs)` は、モデルから組み立てた要求行（値を含まない）の注記。`dax/operations-1.md` のみにある（本体 operation の JSON 例はモデルの `smithy.api#examples` を verbatim）
- `not listed` は operation に対応する IAM アクションがドキュメントに無いことを示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| DynamoDB Streams・DAX・DynamoDB 本体の API 一覧から operation（DescribeStream・GetRecords・CreateCluster・GetItem 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| GetRecords / GetShardIterator / DescribeStream / ListStreams の入力・出力・エラー・boto3 メソッド名・AWS CLI コマンド名を知りたい | api (dynamodb-streams) | [references/api/dynamodb-streams/README.md](references/api/dynamodb-streams/README.md) |
| ストリームレコード（StreamRecord・StreamViewType・OperationType）やシャードのデータ型を知りたい | api (dynamodb-streams) | [references/api/dynamodb-streams/README.md](references/api/dynamodb-streams/README.md) |
| DAX のクラスター等の操作（CreateCluster・DescribeClusters・UpdateCluster 等）の入力・出力・エラーを知りたい | api (dax) | [references/api/dax/README.md](references/api/dax/README.md) |
| DAX operation の boto3 メソッド名（client `dax`）・AWS CLI コマンド名・IAM アクション、DAX のデータ型（Cluster・ParameterGroup 等）を知りたい | api (dax) | [references/api/dax/README.md](references/api/dax/README.md) |
| DynamoDB 本体の item 操作（GetItem・PutItem・Query・Scan・TransactWriteItems 等）の入力・出力・エラーを知りたい | api (dynamodb) | [references/api/dynamodb/README.md](references/api/dynamodb/README.md) |
| PartiQL の operation（ExecuteStatement・BatchExecuteStatement・ExecuteTransaction）を知りたい | api (dynamodb) | [references/api/dynamodb/README.md](references/api/dynamodb/README.md) |
| テーブル・バックアップ・エクスポート / インポート・TTL の operation（CreateTable・CreateBackup・ImportTable・UpdateTimeToLive 等）を知りたい | api (dynamodb) | [references/api/dynamodb/README.md](references/api/dynamodb/README.md) |
| DynamoDB 本体のデータ型（AttributeValue・KeySchemaElement・TableDescription・GlobalSecondaryIndex 等）を知りたい | api (dynamodb) | [references/api/dynamodb/README.md](references/api/dynamodb/README.md) |
| ポリシーに書く `dynamodb:*` アクションのアクセスレベル・リソース型・ARN を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| ポリシーに書く `dax:*` アクション・リソース型・`dax:EnclosingOperation` を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| `dynamodb:LeadingKeys` 等の condition key とその型を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| operation（GetItem・Query・TransactWriteItems 等）に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0、2026-11-30）。DynamoDB Streams は `models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json`、DAX は `models/dax/service/2017-04-19/dax-2017-04-19.json`、DynamoDB 本体は `models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json`
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。DAX operation と DynamoDB 本体 operation の `IAM actions` 行は `list_dynamodb.html` と `list_dax.html`、`iam-actions/dax.md` は `list_dax.html`（いずれも取得 2026-12-01）。ポリシー例は IAM ユーザーガイドの該当ページ（取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`、Apache-2.0）の `dynamodb/2012-08-10/service-2.json`・`dynamodbstreams/2012-08-10/service-2.json`・`dax/2017-04-19/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `dynamodb`・`dynamodbstreams`・`dax` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
