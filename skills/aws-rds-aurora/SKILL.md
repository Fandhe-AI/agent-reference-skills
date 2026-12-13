---
name: aws-rds-aurora
description: >
  AWS (Amazon Web Services) の Amazon RDS(rds:CreateDBCluster・CreateDBInstance・CreateDBSnapshot・DeleteDBCluster・CreateDBProxy・AddTagsToResource・BacktrackDBCluster・DescribeDBInstances・DeleteDBProxy・DescribeEvents)・Aurora DSQL(dsql:CreateCluster・GetCluster・CreateStream)・Performance Insights(pi:GetResourceMetrics・DescribeDimensionKeys)・RDS Data API(rds-data:ExecuteStatement・BeginTransaction) の API とデータ型
user-invocable: false
---

# aws-rds-aurora

AWS (Amazon Web Services) の Amazon RDS / Amazon Aurora 系スキル。**現時点の収録は `dsql`・`pi`・`rds-data` の API operation とデータ型、`rds` の operation の一部（140 件）とデータ型**。

- 収録済み: `dsql`（Amazon Aurora DSQL、16 operation）・`pi`（Performance Insights、14 operation）・`rds-data`（RDS Data API、6 operation）の全 operation とデータ型（各 `operations-1.md`・`shapes-1.md`）。各 operation に HTTP 要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み（一部）: `rds`（Amazon Relational Database Service）の operation `operations-1.md`（`AddRoleToDBCluster`〜`CreateDBClusterEndpoint` の 19 件）・`operations-2.md`（`CreateDBClusterParameterGroup`〜`DeleteDBInstance` の 24 件）・`operations-3.md`（`DeleteDBInstanceAutomatedBackup`〜`DescribeDBClusterSnapshotAttributes` の 24 件）・`operations-4.md`（`DescribeDBClusterSnapshots`〜`DescribeEventSubscriptions` の 24 件）・`operations-5.md`（`DescribeEvents`〜`ModifyDBCapacityReservation` の 25 件）・`operations-6.md`（`ModifyDBCluster`〜`RebootDBInstance` の 24 件）とデータ型 `shapes-1.md`〜`shapes-3.md`。各 operation に HTTP 要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 未収録（今後追加。範囲は未定）: `rds` の残りの operation（`operations-7.md` 以降）、手書きガイド

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-rds-aurora/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      dsql/
        README.md
        operations-1.md           # operation
        shapes-1.md               # データ型・エラー型
      pi/
        README.md
        operations-1.md
        shapes-1.md
      rds-data/
        README.md
        operations-1.md
        shapes-1.md
      rds/
        README.md                 # operation の一部（140 件）とデータ型
        operations-1.md           # operation（19 件）
        operations-2.md           # operation（24 件）
        operations-3.md           # operation（24 件）
        operations-4.md           # operation（24 件）
        operations-5.md           # operation（25 件）
        operations-6.md           # operation（24 件）
        shapes-1.md               # データ型（3 分割）
        shapes-2.md
        shapes-3.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下記マッピング表でタスクに対応するモデルを探す
2. そのモデルの README.md で operation 名またはデータ型のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は README の名前から `operations-1.md#<小文字の operation 名>` へ。型は `shapes-1.md` の `### <型名>` 見出しで引ける
- `rds` の型は `shapes-1.md`〜`shapes-3.md` の `### <型名>` で引ける。どのページにあるかは README から順にたどるか grep する
- `rds` の operation は README の名前から `operations-1.md`〜`operations-6.md` のいずれかの `#<小文字の operation 名>` へ。README に無い operation は未収録

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Aurora DSQL のクラスター・ストリーム・ポリシーの API を知りたい | api (dsql) | [references/api/dsql/README.md](references/api/dsql/README.md) |
| Performance Insights のメトリクス・ディメンション・分析レポートの API を知りたい | api (pi) | [references/api/pi/README.md](references/api/pi/README.md) |
| RDS Data API で SQL 実行・トランザクションを行う API を知りたい | api (rds-data) | [references/api/rds-data/README.md](references/api/rds-data/README.md) |
| Amazon RDS (`rds`) の DB クラスター・タグ・IAM ロール関連、DB インスタンス・リードレプリカ・スナップショット・DB プロキシ・パラメータ / オプション / サブネットグループ・イベント購読・グローバルクラスターの作成系、残りの削除系（DB インスタンスの自動バックアップ・パラメータグループ・DB プロキシ・シャードグループ・スナップショット・サブネットグループ・イベント購読・グローバルクラスター・統合・オプショングループ・テナント DB）、`DeregisterDBProxyTargets`、Describe 系（アカウント属性・blue/green・証明書・キャパシティ予約・クラスター・インスタンス・スナップショット・エンジンバージョン・ログファイル・パラメータ・プロキシ・推奨事項・セキュリティグループ・サブネットグループ・イベントカテゴリ・イベント購読・イベント・エクスポートタスク・グローバルクラスター・統合・オプショングループ / オプション・orderable なインスタンスオプション・保留中のメンテナンス・リザーブド DB インスタンスとオファリング・Serverless v2 プラットフォームバージョン・ソースリージョン・テナント DB・有効なインスタンス変更）、HTTP エンドポイントの有効化 / 無効化、ログファイルの部分ダウンロード、フェイルオーバー（DB クラスター / グローバルクラスター）、タグ一覧、Modify 系（アクティビティストリーム・証明書・Serverless v1 のキャパシティ・CEV・キャパシティ予約・DB クラスター / エンドポイント / パラメータグループ / スナップショット属性・DB インスタンス・パラメータグループ・DB プロキシ / エンドポイント / ターゲットグループ・推奨事項・シャードグループ・スナップショット / 属性・サブネットグループ・イベント購読・グローバルクラスター・統合・オプショングループ・テナント DB）、リードレプリカ / リードレプリカ DB クラスターの昇格、リザーブド DB インスタンスの購入、DB クラスター・DB インスタンスの再起動の operation（`operations-6.md` までの 140 件）とデータ型・エラー型を知りたい | api (rds) | [references/api/rds/README.md](references/api/rds/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- NoSQL の Amazon DynamoDB は `aws-dynamodb`
- Google Cloud の Cloud SQL / AlloyDB / Spanner は `gcp-databases-relational`
- TypeScript ORM は `drizzle`、SQL Server クライアントは `mssql`、Supabase の Postgres は `supabase`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`dsql` 2018-05-10・`pi` 2018-02-27・`rds-data` 2018-08-01・`rds` 2014-10-31）
- operation ページの「IAM actions」行（`dsql`・`pi`・`rds-data`・`rds`）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容（operation ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（現在の収録ページに docs.aws.amazon.com 由来のポリシー例・コード例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy モデルの変換を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
