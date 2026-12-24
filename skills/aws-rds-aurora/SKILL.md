---
name: aws-rds-aurora
description: >
  AWS (Amazon Web Services) の Amazon RDS(rds:CreateDBCluster・CreateDBInstance・CreateDBSnapshot・DeleteDBCluster・CreateDBProxy・DescribeDBInstances・RestoreDBClusterFromSnapshot・StopDBInstance)・Aurora DSQL(dsql:CreateCluster・GetCluster・CreateStream)・Performance Insights(pi:GetResourceMetrics・DescribeDimensionKeys)・RDS Data API(rds-data:ExecuteStatement・BeginTransaction)・rds-db の API・データ型・IAM アクション
user-invocable: false
---

# aws-rds-aurora

AWS (Amazon Web Services) の Amazon RDS / Amazon Aurora 系スキル。**機械生成分（`references/api/` の 4 モデルと `references/iam-actions/` の 5 prefix）はすべて収録済み**。

- 収録済み: `dsql`（Amazon Aurora DSQL、16 operation）・`pi`（Performance Insights、14 operation）・`rds-data`（RDS Data API、6 operation）の全 operation とデータ型（各 `operations-1.md`・`shapes-1.md`）。各 operation に HTTP 要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み: `rds`（Amazon Relational Database Service）の全 operation（`operations-1.md`〜`operations-9.md`、193 件）とデータ型（`shapes-1.md`〜`shapes-4.md`）
- 収録済み: IAM アクション・リソース型・condition key（`references/iam-actions/` の `dsql`・`pi`・`rds`（`rds-1.md`・`rds-2.md` の 2 分割）・`rds-data`・`rds-db`）。`rds-db` は Amazon RDS IAM Authentication の IAM prefix で、API モデルは無い
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物）。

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
        README.md                 # operation とデータ型
        operations-1.md           # operation（operations-9.md まで）
        operations-2.md
        operations-3.md
        operations-4.md
        operations-5.md
        operations-6.md
        operations-7.md
        operations-8.md
        operations-9.md
        shapes-1.md               # データ型（4 分割）
        shapes-2.md
        shapes-3.md
        shapes-4.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      dsql.md
      pi.md
      rds-1.md                    # rds part 1/2
      rds-2.md                    # rds part 2/2
      rds-data.md
      rds-db.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下記マッピング表でタスクに対応するモデルを探す
2. そのモデルの README.md で operation 名またはデータ型のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は README の名前から `operations-1.md#<小文字の operation 名>` へ。型は `shapes-1.md` の `### <型名>` 見出しで引ける
- `rds` の型は `shapes-1.md`〜`shapes-4.md` の `### <型名>` で引ける。どのページにあるかは README から順にたどるか grep する
- `rds` の operation は README の名前から `operations-1.md`〜`operations-9.md` のいずれかの `#<小文字の operation 名>` へ
- IAM アクション・リソース型・condition key は `references/iam-actions/README.md` から `dsql.md` / `pi.md` / `rds-1.md`・`rds-2.md` / `rds-data.md` / `rds-db.md` へ
- `rds` の IAM は 2 分割。Actions・Resource types と Condition keys の前半は `rds-1.md`、Condition keys の続きと operation 対応表は `rds-2.md`
- `rds-db` は operation 対応表を持たない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Aurora DSQL のクラスター・ストリーム・ポリシーの API を知りたい | api (dsql) | [references/api/dsql/README.md](references/api/dsql/README.md) |
| Performance Insights のメトリクス・ディメンション・分析レポートの API を知りたい | api (pi) | [references/api/pi/README.md](references/api/pi/README.md) |
| RDS Data API で SQL 実行・トランザクションを行う API を知りたい | api (rds-data) | [references/api/rds-data/README.md](references/api/rds-data/README.md) |
| Amazon RDS (`rds`) の DB クラスター・DB インスタンス・スナップショット・DB プロキシ・リストア・開始 / 停止・blue/green など全 operation とデータ型・エラー型を知りたい | api (rds) | [references/api/rds/README.md](references/api/rds/README.md) |
| `dsql:`・`pi:`・`rds:`・`rds-data:`・`rds-db:` の IAM アクション・リソース型・condition key と operation の対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| IAM データベース認証（`rds-db:connect`）のアクションを知りたい | iam-actions (rds-db) | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- NoSQL の Amazon DynamoDB は `aws-dynamodb`
- Google Cloud の Cloud SQL / AlloyDB / Spanner は `gcp-databases-relational`
- TypeScript ORM は `drizzle`、SQL Server クライアントは `mssql`、Supabase の Postgres は `supabase`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`dsql` 2018-05-10・`pi` 2018-02-27・`rds-data` 2018-08-01・`rds` 2014-10-31）
- IAM アクション・リソース型・condition key（`references/iam-actions/`、`list_dsql.html`・`list_pi.html`・`list_rds.html`・`list_rds-data.html`・`list_rds-db.html`）と operation ページの「IAM actions」行（`dsql`・`pi`・`rds-data`・`rds`）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- `iam-actions/dsql.md` のポリシー例: Amazon Aurora DSQL User Guide `security_iam_id-based-policy-examples` の Markdown twin、取得 2026-12-01（CC BY-SA 4.0、コードは MIT-0）
- `iam-actions/rds-1.md`・`rds-2.md` のポリシー例: Amazon RDS User Guide `security_iam_id-based-policy-examples-create-and-modify-examples` の Markdown twin、取得 2026-12-01（CC BY-SA 4.0、コードは MIT-0）
- `iam-actions/rds-db.md` のポリシー例: Amazon RDS User Guide `UsingWithRDS.IAMDBAuth.IAMPolicy` の Markdown twin、取得 2026-12-14（CC BY-SA 4.0、コードは MIT-0）
- `iam-actions/rds-data.md` のポリシー例: Amazon Aurora User Guide `data-api.access` の Markdown twin、取得 2026-12-14（CC BY-SA 4.0、コードは MIT-0）
- `iam-actions/pi.md` のポリシー例: Amazon RDS User Guide `USER_PerfInsights.access-control.dimensionAccess-policy` の Markdown twin、取得 2026-12-24（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容（`references/iam-actions/`、operation ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`iam-actions/` の `dsql.md`・`pi.md`・`rds-1.md`・`rds-2.md`・`rds-data.md`・`rds-db.md` のポリシー例（`Snippet taken from`））
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy モデルの変換を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
