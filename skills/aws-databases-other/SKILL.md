---
name: aws-databases-other
description: >
  AWS の CloudDirectory・DMS・DocumentDB・docdb-elastic・ElastiCache・Keyspaces・keyspacesstreams・MemoryDB・neptune・neptune-graph・neptunedata・odb・simpledbv2・timestream-influxdb・timestream-query・timestream-write の API・IAM (cassandra: sdb: neptune-db: timestream:)。CreateDirectory・CreateReplicationTask・CreateDBCluster・StartDBCluster・CreateCloudVmCluster・CreateGraph・GetRecords・CreateKeyspace・StartDomainExport・CreateDbInstance、boto3・CLI
user-invocable: false
---

# aws-databases-other

AWS のその他のデータベース系スキル。機械生成分はすべて収録: 16 モデルの全 operation・データ型・エラー型（`references/api/`）と、IAM アクションの 12 prefix ページ（`references/iam-actions/`）。手書きガイドは未収録（範囲は未定）。参照本文は英語（Smithy モデル等からの生成物）。

- `IAM actions` が not listed の operation: `keyspaces` の `ListTagsForResource`、`elasticache` の `PrepareMigration`・`StopMigration`、`neptune-graph` の `ExecuteQuery`・`GetQuery`、`odb` の `ListAutonomousDatabaseRefreshableClones`・`StartAutonomousDatabaseRefresh`、`docdb`・`neptune` の `DescribeServerlessV2PlatformVersions`、`neptunedata` は全 operation（一部は `Also named in the description` 行に `neptune-db:` の権限名）
- `docdb`・`neptune` の IAM 接頭辞は `rds:`（`aws-rds-aurora` の担当）

## ディレクトリ構成

```text
skills/aws-databases-other/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      <model>/               # 16 モデル: clouddirectory, database-migration-service, docdb-elastic, docdb,
                             # elasticache, keyspaces, keyspacesstreams, memorydb, neptune-graph, neptune,
                             # neptunedata, odb, simpledbv2, timestream-influxdb, timestream-query, timestream-write
        README.md
        operations-N.md
        shapes-N.md
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md
      cassandra.md  clouddirectory.md  dms.md  docdb-elastic.md  elasticache.md  memorydb.md
      neptune-db.md  neptune-graph.md  odb.md  sdb.md  timestream.md  timestream-influxdb.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-N.md` の operation 名見出し、型は `shapes-N.md` の `### <型名>` 見出しで引ける
- `IAM actions` 行は Service Authorization Reference 由来
- IAM のアクション・リソース型・condition key は `references/iam-actions/README.md` から prefix ごとのページへ。prefix が `rds:` の docdb・neptune は `aws-rds-aurora`、not listed の operation は api の説明文を使う

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| directory・schema・facet・object・index・typed link・policy、batch 読み書き（`CreateDirectory`・`CreateSchema`・`ApplySchema`・`BatchRead`・`BatchWrite`・`PublishSchema` 等）、データ型・エラー型 | api (clouddirectory) | [clouddirectory](references/api/clouddirectory/README.md) |
| DMS (Database Migration Service) の replication instance・task・endpoint・data provider・migration project・Fleet Advisor・証明書（`CreateReplicationInstance`・`CreateReplicationTask`・`CreateEndpoint`・`DescribeReplicationTasks`・`ModifyEndpoint`・`ImportCertificate` 等）、開始・停止・検査（`StartReplicationTask`・`TestConnection`・`ReloadTables`）、データ型・エラー型 | api (database-migration-service) | [database-migration-service](references/api/database-migration-service/README.md) |
| DocumentDB elastic cluster・snapshot・pending maintenance action・タグ（`CreateCluster`・`UpdateCluster`・`CreateClusterSnapshot`・`RestoreClusterFromSnapshot`・`ApplyPendingMaintenanceAction` 等）、データ型・エラー型 | api (docdb-elastic) | [docdb-elastic](references/api/docdb-elastic/README.md) |
| DocumentDB (`docdb`) の cluster・instance・global cluster・parameter group・snapshot・subnet group・event subscription・pending maintenance・タグの操作（`CreateDBCluster`・`CreateDBInstance`・`ModifyDBCluster`・`RestoreDBClusterFromSnapshot`・`FailoverGlobalCluster`・`DescribeDBClusters` 等）、データ型・エラー型 | api (docdb) | [docdb](references/api/docdb/README.md) |
| ElastiCache の cache cluster・replication group・serverless cache・snapshot・parameter group・user（`CreateCacheCluster`・`CreateReplicationGroup`・`CreateServerlessCache`・`DescribeCacheClusters`・`ModifyReplicationGroup`・`AddTagsToResource` 等）、フェイルオーバー・migration・再起動（`TestFailover`・`StartMigration` 等）、データ型・エラー型 | api (elasticache) | [elasticache](references/api/elasticache/README.md) |
| Amazon Keyspaces の keyspace・table・UDT・PITR・auto scaling（`CreateKeyspace`・`RestoreTable` 等）、型 | api (keyspaces) | [keyspaces](references/api/keyspaces/README.md) |
| Amazon Keyspaces Streams（CDC）の stream・shard iterator・record（`GetRecords` 等）、型 | api (keyspacesstreams) | [keyspacesstreams](references/api/keyspacesstreams/README.md) |
| MemoryDB の cluster・ACL・user・snapshot・shard フェイルオーバー（`CreateACL`・`FailoverShard` 等）、型 | api (memorydb) | [memorydb](references/api/memorydb/README.md) |
| Neptune Analytics（`neptune-graph`）の graph・graph snapshot・import / export task・private graph endpoint・query・タグ（`CreateGraph`・`ExecuteQuery`・`StartImportTask`・`CreateGraphSnapshot` 等）、型 | api (neptune-graph) | [neptune-graph](references/api/neptune-graph/README.md) |
| Neptune（`neptune`）の DB cluster・instance・global cluster・endpoint・snapshot・parameter group・event subscription・タグ（`AddRoleToDBCluster`・`CreateDBCluster`・`ModifyDBClusterEndpoint`・`StartDBCluster`・`FailoverGlobalCluster` 等）、型 | api (neptune) | [neptune](references/api/neptune/README.md) |
| Neptune Data API（`neptunedata`）の Gremlin・openCypher・SPARQL query、bulk loader job、Neptune ML、statistics、stream（`ExecuteGremlinQuery`・`ExecuteOpenCypherQuery`・`StartLoaderJob`・`GetEngineStatus`・`StartMLModelTrainingJob` 等）、データ型・エラー型 | api (neptunedata) | [neptunedata](references/api/neptunedata/README.md) |
| `odb`（Oracle Database@AWS）の ODB network・Cloud VM cluster・Autonomous Database 等の operation（`CreateOdbNetwork`・`CreateCloudVmCluster`・`CreateAutonomousDatabase`・`ListCloudVmClusters`・`UpdateOdbPeeringConnection` 等、`operations-1.md`・`operations-2.md`）、データ型・エラー型 | api (odb) | [odb](references/api/odb/README.md) |
| SimpleDB（`simpledbv2`）の domain export（`GetExport`・`ListExports`・`StartDomainExport`）、型 | api (simpledbv2) | [simpledbv2](references/api/simpledbv2/README.md) |
| Timestream for InfluxDB（`timestream-influxdb`）の DB instance・DB cluster・DB parameter group・DB backup・タグ・reboot・restore（`CreateDbInstance`・`CreateDbCluster`・`RestoreFromDbBackup`・`RebootDbInstance`・`ListDbInstancesForCluster` 等）、型 | api (timestream-influxdb) | [timestream-influxdb](references/api/timestream-influxdb/README.md) |
| Timestream の Query（`timestream-query`）の query 実行・準備、scheduled query、account settings（`Query`・`PrepareQuery`・`CreateScheduledQuery`・`ExecuteScheduledQuery`・`UpdateAccountSettings` 等）、型 | api (timestream-query) | [timestream-query](references/api/timestream-query/README.md) |
| Timestream の Write（`timestream-write`）の database・table・batch load task・書き込み（`WriteRecords`・`CreateDatabase`・`CreateTable`・`CreateBatchLoadTask` 等）、型 | api (timestream-write) | [timestream-write](references/api/timestream-write/README.md) |
| IAM のアクション・リソース型・condition key（12 prefix: `cassandra:`・`clouddirectory:`・`dms:`・`docdb-elastic:`・`elasticache:`・`memorydb:`・`neptune-db:`・`neptune-graph:`・`odb:`・`sdb:`・`timestream:`・`timestream-influxdb:`）。api との対応は `keyspaces`・`keyspacesstreams`→`cassandra:`、`simpledbv2`→`sdb:`、`timestream-query`・`timestream-write`→`timestream:`、`neptunedata`→`neptune-db:`（api 側は not listed） | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- DynamoDB は `aws-dynamodb`、RDS・Aurora と `docdb` / `neptune` の IAM 接頭辞 `rds:` は `aws-rds-aurora`、Redshift は `aws-analytics`
- IAM ポリシー本体は `aws-iam`、サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のデータベースは `gcp-databases-nosql`・`gcp-databases-relational`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`
- `IAM actions` 行と `references/iam-actions/` の 12 ページ: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/` の `list_<service>.html`）の `full.md`、取得 2026-12-01（CC BY-SA 4.0）。ページ名と `list_` 名の対応は `cassandra`→`list_keyspaces.html`、`neptune-db`→`list_neptunedata.html`、`sdb`→`list_simpledb.html`、ほかは同名。api 側の `docdb`・`neptune` は `rds`、`keyspacesstreams` は `keyspaces`、`simpledbv2` は `simpledb`、`timestream-query`・`timestream-write` は `timestream`
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのコマンド（`dms` 等）のみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/` の `cassandra.md`・`odb.md`・`sdb.md`・`timestream.md` のポリシー例。転記元は Amazon Keyspaces・Oracle Database@AWS・SimpleDB・Timestream の各ガイド）。ほかの 8 ページには `No policy example` の記載
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（`smithy.api#examples` の例を含む。NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記（shapes に Smithy JSON の行範囲を引用）、Markdown 表への変換（Smithy JSON AST の変換と、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
