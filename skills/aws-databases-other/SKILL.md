---
name: aws-databases-other
description: >
  AWS (Amazon Web Services) の CloudDirectory (clouddirectory)・Database Migration Service (DMS)・DocumentDB (docdb)・DocumentDB Elastic Clusters (docdb-elastic)・ElastiCache (elasticache) の operation・型、keyspaces の型。CreateDirectory・ApplySchema・BatchWrite・CreateReplicationTask・CreateDBCluster・CreateCluster・CreateReplicationGroup・TestFailover・ModifyUser、IAM・boto3・CLI。neptune・memorydb・odb・timestream-* は未収録。
user-invocable: false
---

# aws-databases-other

AWS (Amazon Web Services) のその他のデータベース系スキル。現在は API モデル `clouddirectory`・`database-migration-service`・`docdb`・`docdb-elastic` と、`elasticache`（全 operation とデータ型）と、`keyspaces` のデータ型を収録する。

- 収録済み: `clouddirectory` の 66 operation（README の `AddFacetToObject` から `UpgradePublishedSchema` まで）と、データ型・エラー型
- 各 operation（`clouddirectory`・`database-migration-service`・`docdb`・`docdb-elastic`・`elasticache`）に HTTP 要求行・CLI 名・boto3 メソッド名・`IAM actions` 行がある
- 収録済み: `database-migration-service` の 119 operation（README の `AddTagsToResource` から `UpdateSubscriptionsToEventBridge` まで、`operations-1.md`〜`operations-4.md`）と、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）
- 収録済み: `docdb-elastic` の 19 operation（README の `ApplyPendingMaintenanceAction` から `UpdateCluster` まで、`operations-1.md`）と、データ型・エラー型（`shapes-1.md`）
- 収録済み: `docdb` の 56 operation（README の `AddSourceIdentifierToSubscription` から `SwitchoverGlobalCluster` まで、`operations-1.md`）と、データ型・エラー型（`shapes-1.md`）。`IAM actions` は `rds:` 接頭辞で、`DescribeServerlessV2PlatformVersions` だけ Service Authorization Reference に無い（not listed）
- 収録済み: `elasticache` の 77 operation（README の `AddTagsToResource` から `TestMigration` まで、`operations-1.md`〜`operations-4.md`）と、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）。`PrepareMigration`・`StopMigration` の `IAM actions` は not listed
- 収録済み（データ型のみ。operation は未収録）: `keyspaces`（Amazon Keyspaces）の `shapes-1.md`
- 未収録: 残り 10 モデル（`keyspacesstreams`・`memorydb`・`neptune`・`neptune-graph`・`neptunedata`・`odb`・`simpledbv2`・`timestream-influxdb`・`timestream-query`・`timestream-write`）
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-databases-other/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      clouddirectory/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
      database-migration-service/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        operations-4.md
        shapes-1.md
        shapes-2.md
      docdb-elastic/
        README.md
        operations-1.md
        shapes-1.md
      docdb/
        README.md
        operations-1.md
        shapes-1.md
      elasticache/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        operations-4.md
        shapes-1.md
        shapes-2.md
      keyspaces/
        README.md
        shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- `clouddirectory` の operation は `operations-1.md`・`operations-2.md` の operation 名の見出しで引ける
- 型は `shapes-1.md`・`shapes-2.md` の `### <型名>` 見出しで引ける
- `database-migration-service` の operation は `operations-1.md`〜`operations-4.md` の operation 名の見出しで引ける。型は `shapes-1.md`・`shapes-2.md` の `### <型名>` で引ける
- `docdb-elastic`・`docdb` の operation は `operations-1.md`、型は `shapes-1.md` の `### <型名>` で引ける
- `elasticache` の operation は `operations-1.md`〜`operations-4.md` の operation 名の見出しで引ける。型は `shapes-1.md`・`shapes-2.md` の `### <型名>` で引ける
- `keyspaces` はデータ型のみ（`shapes-1.md`）。README に型名の表が無いため、`references/api/keyspaces/shapes-1.md` の `### <型名>` 見出しを grep で引く。operation はまだ引けない
- `IAM actions` 行は Service Authorization Reference 由来
- 範囲外のモデルはまだ引けない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| directory・schema・facet・object・index・typed link・policy の作成・付け外し・取得、batch 読み書き（`CreateDirectory`・`CreateSchema`・`ApplySchema`・`BatchRead`・`BatchWrite`・`ListDirectories`・`PublishSchema`・`UpgradeAppliedSchema` 等）、データ型・エラー型 | api (clouddirectory) | [clouddirectory](references/api/clouddirectory/README.md) |
| DMS (Database Migration Service) の replication instance・replication task・endpoint・data provider・migration project・event subscription・Fleet Advisor collector・instance profile・replication config・subnet group・certificate の作成・削除、metadata model の変換、タグ付け（`CreateReplicationInstance`・`CreateReplicationTask`・`CreateEndpoint`・`CreateDataMigration`・`AddTagsToResource`・`BatchStartRecommendations` 等）、開始・停止・検査（`StartReplicationTask`・`StopReplicationTask`・`TestConnection`・`RefreshSchemas`・`ReloadTables`・`StartMetadataModelConversion`）、タグ削除（`RemoveTagsFromResource`）、一覧取得・詳細取得（`DescribeReplicationTasks`・`DescribeEndpoints`・`DescribeEvents`・`DescribeReplications`・`DescribeFleetAdvisorCollectors`・`DescribeMetadataModel`）、変更（`ModifyReplicationTask`・`ModifyEndpoint`）、証明書の import（`ImportCertificate`）、タグ一覧（`ListTagsForResource`）、replication task の移動（`MoveReplicationTask`）、metadata model assessment の export（`ExportMetadataModelAssessment`）、データ型・エラー型 | api (database-migration-service) | [database-migration-service](references/api/database-migration-service/README.md) |
| DocumentDB elastic cluster と snapshot の作成・削除・取得・一覧・開始・停止・更新、pending maintenance action、タグ（`CreateCluster`・`GetCluster`・`ListClusters`・`UpdateCluster`・`CreateClusterSnapshot`・`RestoreClusterFromSnapshot`・`ApplyPendingMaintenanceAction`・`TagResource` 等）、データ型・エラー型 | api (docdb-elastic) | [docdb-elastic](references/api/docdb-elastic/README.md) |
| DocumentDB (`docdb`) の cluster・instance・global cluster・parameter group・snapshot・subnet group・event subscription・pending maintenance・タグの操作（`CreateDBCluster`・`CreateDBInstance`・`ModifyDBCluster`・`RestoreDBClusterFromSnapshot`・`FailoverGlobalCluster`・`DescribeDBClusters` 等）、データ型・エラー型 | api (docdb) | [docdb](references/api/docdb/README.md) |
| ElastiCache の cache cluster・replication group・serverless cache・snapshot・parameter group・security group・subnet group・user・user group の作成・削除・一覧取得、タグ付け（`CreateCacheCluster`・`CreateReplicationGroup`・`CreateServerlessCache`・`CreateSnapshot`・`DescribeCacheClusters`・`AddTagsToResource` 等）、変更・フェイルオーバー・migration・reserved node・再起動（`ModifyReplicationGroup`・`DescribeReplicationGroups`・`FailoverGlobalReplicationGroup`・`TestFailover`・`StartMigration`・`PurchaseReservedCacheNodesOffering`・`RebootCacheCluster`）、データ型・エラー型 | api (elasticache) | [elasticache](references/api/elasticache/README.md) |
| Amazon Keyspaces のデータ型（operation は未収録） | api (keyspaces) | [keyspaces](references/api/keyspaces/README.md) |

## 他スキルとの使い分け

- DynamoDB は `aws-dynamodb`、RDS・Aurora は `aws-rds-aurora`、Redshift は `aws-analytics`
- IAM ポリシー本体は `aws-iam`、サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のデータベースは `gcp-databases-nosql`・`gcp-databases-relational`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json`、`models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json`、`models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json`、`models/docdb/service/2014-10-31/docdb-2014-10-31.json`、`models/elasticache/service/2015-02-02/elasticache-2015-02-02.json`、`models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json`
- `IAM actions` 行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_clouddirectory.html`・`list_dms.html`・`list_rds.html`（docdb）・`list_docdb-elastic.html`・`list_elasticache.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- 手書きガイド: 未収録
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `clouddirectory/2017-01-11/service-2.json`・`dms/2016-01-01/service-2.json`・`docdb/2014-10-31/service-2.json`・`docdb-elastic/2022-11-28/service-2.json`・`elasticache/2015-02-02/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `clouddirectory`・`dms`・`docdb`・`docdb-elastic`・`elasticache` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は、現在のページに含まれない
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（`smithy.api#examples` の例を含む。NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記（shapes に Smithy JSON の行範囲を引用）、Markdown 表への変換（Smithy JSON AST の変換と、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
