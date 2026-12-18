---
name: aws-databases-other
description: >
  AWS (Amazon Web Services) の CloudDirectory・Database Migration Service (DMS)・DocumentDB・docdb-elastic・ElastiCache・Keyspaces・keyspacesstreams・MemoryDB・neptune・neptune-graph の operation・型、neptunedata の型。CreateDirectory・BatchWrite・CreateReplicationTask・CreateDBCluster・StartDBCluster・CreateCluster・TestFailover・CreateKeyspace・GetRecords・ModifyUser・CreateGraph・GetQuery、IAM・boto3・CLI
user-invocable: false
---

# aws-databases-other

AWS のその他のデータベース系スキル。10 モデルの全 operation・型と `neptunedata` の型を収録。

- 収録済み: `clouddirectory` の 66 operation（README の `AddFacetToObject` から `UpgradePublishedSchema` まで）と、データ型・エラー型
- 収録済み: `database-migration-service` の 119 operation（README の `AddTagsToResource` から `UpdateSubscriptionsToEventBridge` まで、`operations-1.md`〜`operations-4.md`）と、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）
- 収録済み: `docdb-elastic` の 19 operation（README の `ApplyPendingMaintenanceAction` から `UpdateCluster` まで、`operations-1.md`）と、データ型・エラー型（`shapes-1.md`）
- 収録済み: `docdb` の 56 operation（README の `AddSourceIdentifierToSubscription` から `SwitchoverGlobalCluster` まで、`operations-1.md`）と、データ型・エラー型（`shapes-1.md`）。`IAM actions` は `rds:` 接頭辞で、`DescribeServerlessV2PlatformVersions` だけ Service Authorization Reference に無い（not listed）
- 収録済み: `elasticache` の 77 operation（README の `AddTagsToResource` から `TestMigration` まで、`operations-1.md`〜`operations-4.md`）と、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）。`PrepareMigration`・`StopMigration` の `IAM actions` は not listed
- 収録済み: `keyspaces` 19・`keyspacesstreams` 4・`memorydb` 45 operation と、データ型・エラー型。`IAM actions` は `keyspaces`・`keyspacesstreams` が `cassandra:` 接頭辞、`memorydb` が `memorydb:` 接頭辞で、`keyspaces` の `ListTagsForResource` だけ not listed
- 収録済み: `neptune-graph` の 34 operation（`operations-1.md`）と、データ型・エラー型（`shapes-1.md`）。`IAM actions` は `neptune-graph:` 接頭辞で、`ExecuteQuery`・`GetQuery` は not listed
- 収録済み: `neptune` の 71 operation（README の `AddRoleToDBCluster` から `SwitchoverGlobalCluster` まで、`operations-1.md`・`operations-2.md`）と、データ型・エラー型（`shapes-1.md`）。`IAM actions` は `rds:` 接頭辞で、`DescribeServerlessV2PlatformVersions` だけ not listed
- 収録済み（データ型のみ。operation は未収録）: `neptunedata` の `shapes-1.md`
- 未収録: `odb`・`simpledbv2`・`timestream-*`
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
        operations-1.md
        shapes-1.md
      keyspacesstreams/
        README.md
        operations-1.md
        shapes-1.md
      memorydb/
        README.md
        operations-1.md
        shapes-1.md
      neptune-graph/
        README.md
        operations-1.md
        shapes-1.md
      neptune/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      neptunedata/
        README.md
        shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-N.md` の operation 名見出し、型は `shapes-N.md` の `### <型名>` 見出しで引ける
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
| Amazon Keyspaces の keyspace・table・UDT・PITR・auto scaling（`CreateKeyspace`・`RestoreTable` 等）、型 | api (keyspaces) | [keyspaces](references/api/keyspaces/README.md) |
| Amazon Keyspaces Streams（CDC）の stream・shard iterator・record（`GetRecords` 等）、型 | api (keyspacesstreams) | [keyspacesstreams](references/api/keyspacesstreams/README.md) |
| MemoryDB の cluster・ACL・user・snapshot・shard フェイルオーバー（`CreateACL`・`FailoverShard` 等）、型 | api (memorydb) | [memorydb](references/api/memorydb/README.md) |
| Neptune Analytics（`neptune-graph`）の graph・graph snapshot・import / export task・private graph endpoint・query・タグ（`CreateGraph`・`ExecuteQuery`・`StartImportTask`・`CreateGraphSnapshot` 等）、型 | api (neptune-graph) | [neptune-graph](references/api/neptune-graph/README.md) |
| Neptune（`neptune`）の DB cluster・instance・global cluster・endpoint・snapshot・parameter group・event subscription・タグ（`AddRoleToDBCluster`・`CreateDBCluster`・`ModifyDBClusterEndpoint`・`StartDBCluster`・`FailoverGlobalCluster` 等）、型 | api (neptune) | [neptune](references/api/neptune/README.md) |
| Neptune Data API（`neptunedata`）のデータ型（README は Data types 行のみ。`shapes-1.md` を grep。operation 未収録） | api (neptunedata) | [neptunedata](references/api/neptunedata/README.md) |

## 他スキルとの使い分け

- DynamoDB は `aws-dynamodb`、RDS・Aurora は `aws-rds-aurora`、Redshift は `aws-analytics`
- IAM ポリシー本体は `aws-iam`、サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のデータベースは `gcp-databases-nosql`・`gcp-databases-relational`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`
- `IAM actions` 行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/` の `list_<service>.html`。docdb・neptune は `rds`、DMS は `dms`、keyspacesstreams は `keyspaces`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- 手書きガイド: 未収録
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json`から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのコマンド（`dms` 等）のみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は、現在のページに含まれない
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（`smithy.api#examples` の例を含む。NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記（shapes に Smithy JSON の行範囲を引用）、Markdown 表への変換（Smithy JSON AST の変換と、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
