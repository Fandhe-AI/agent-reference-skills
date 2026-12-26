---
name: aws-databases-other
description: >
  AWS (Amazon Web Services) の CloudDirectory・Database Migration Service (DMS)・DocumentDB・docdb-elastic・ElastiCache・Keyspaces・keyspacesstreams・MemoryDB・neptune・neptune-graph・neptunedata・odb・simpledbv2・timestream-influxdb の API。CreateDirectory・CreateReplicationTask・CreateDBCluster・CreateCloudVmCluster・StartDBCluster・CreateGraph・GetRecords・CreateKeyspace・StartDomainExport・CreateDbInstance、IAM・boto3・CLI
user-invocable: false
---

# aws-databases-other

AWS のその他のデータベース系スキル。16 モデルの全 operation・型を収録。参照本文は英語（Smithy モデル等からの生成物）。

- 収録済み: `clouddirectory` の 66 operation と、データ型・エラー型
- 収録済み: `database-migration-service` の 119 operation と、データ型・エラー型
- 収録済み: `docdb-elastic` の 19 operation と、データ型・エラー型
- 収録済み: `docdb` の 56 operation と、データ型・エラー型。`IAM actions` は `rds:` 接頭辞で、`DescribeServerlessV2PlatformVersions` だけ not listed
- 収録済み: `elasticache` の 77 operation と、データ型・エラー型。`PrepareMigration`・`StopMigration` の `IAM actions` は not listed
- 収録済み: `keyspaces` 19・`keyspacesstreams` 4・`memorydb` 45 operation と、データ型・エラー型。`IAM actions` は `keyspaces`・`keyspacesstreams` が `cassandra:` 接頭辞、`memorydb` が `memorydb:` 接頭辞で、`keyspaces` の `ListTagsForResource` だけ not listed
- 収録済み: `neptune-graph` の 34 operation と、データ型・エラー型。`IAM actions` は `neptune-graph:` 接頭辞で、`ExecuteQuery`・`GetQuery` は not listed
- 収録済み: `neptune` の 71 operation（README の `AddRoleToDBCluster` から `SwitchoverGlobalCluster` まで）と、データ型・エラー型。`IAM actions` は `rds:` 接頭辞で、`DescribeServerlessV2PlatformVersions` だけ not listed
- 収録済み: `neptunedata` の 48 operation（README の `CancelGremlinQuery` から `StartMLModelTransformJob` まで）と、データ型・エラー型。`IAM actions` は全 operation が not listed（一部は `Also named in the description` 行に `neptune-db:` の権限名）
- 収録済み: `odb` の 88 operation と、データ型・エラー型。`IAM actions` は `odb:` 接頭辞
- 収録済み: `simpledbv2` の 3 operation（`GetExport`・`ListExports`・`StartDomainExport`）と、データ型・エラー型。`IAM actions` は `sdb:` 接頭辞
- 収録済み: `timestream-influxdb` の 24 operation と、データ型・エラー型。`IAM actions` は `timestream-influxdb:` 接頭辞
- 収録済み: `timestream-query` の 15 operation と、データ型・エラー型。`IAM actions` は `timestream:` 接頭辞
- 収録済み: `timestream-write` の 19 operation と、データ型・エラー型。`IAM actions` は `timestream:` 接頭辞
- 収録済み: IAM アクションのページ（`references/iam-actions/` の 12 prefix。`cassandra`・`clouddirectory`・`dms`・`docdb-elastic`・`elasticache`・`memorydb`・`neptune-db`・`neptune-graph`・`odb`・`sdb`・`timestream`・`timestream-influxdb`）
- 未収録: 手書きガイド（範囲は未定）

## ディレクトリ構成

```text
skills/aws-databases-other/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      clouddirectory/  # operations-1〜2・shapes-1〜2
      database-migration-service/  # operations-1〜4・shapes-1〜2
      docdb-elastic/  # operations-1・shapes-1
      docdb/  # operations-1・shapes-1
      elasticache/  # operations-1〜4・shapes-1〜2
      keyspaces/  # operations-1・shapes-1
      keyspacesstreams/  # operations-1・shapes-1
      memorydb/  # operations-1・shapes-1
      neptune-graph/  # operations-1・shapes-1
      neptune/  # operations-1〜2・shapes-1
      neptunedata/  # operations-1・shapes-1
      odb/  # operations-1〜2・shapes-1〜2
      simpledbv2/  # operations-1・shapes-1
      timestream-influxdb/  # operations-1・shapes-1
      timestream-query/  # operations-1・shapes-1
      timestream-write/  # operations-1・shapes-1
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
| directory・schema・facet・object・index・typed link・policy の作成・付け外し・取得、batch 読み書き（`CreateDirectory`・`CreateSchema`・`ApplySchema`・`BatchRead`・`BatchWrite`・`PublishSchema` 等）、データ型・エラー型 | api (clouddirectory) | [clouddirectory](references/api/clouddirectory/README.md) |
| DMS (Database Migration Service) の replication instance・replication task・endpoint・data provider・migration project・event subscription・Fleet Advisor・タグ・証明書・metadata model の作成・削除・変更・取得（`CreateReplicationInstance`・`CreateReplicationTask`・`CreateEndpoint`・`DescribeReplicationTasks`・`ModifyEndpoint`・`ImportCertificate` 等）、開始・停止・検査（`StartReplicationTask`・`StopReplicationTask`・`TestConnection`・`RefreshSchemas`・`ReloadTables`）、データ型・エラー型 | api (database-migration-service) | [database-migration-service](references/api/database-migration-service/README.md) |
| DocumentDB elastic cluster と snapshot の作成・削除・取得・一覧・開始・停止・更新、pending maintenance action、タグ（`CreateCluster`・`GetCluster`・`ListClusters`・`UpdateCluster`・`CreateClusterSnapshot`・`RestoreClusterFromSnapshot`・`ApplyPendingMaintenanceAction`・`TagResource` 等）、データ型・エラー型 | api (docdb-elastic) | [docdb-elastic](references/api/docdb-elastic/README.md) |
| DocumentDB (`docdb`) の cluster・instance・global cluster・parameter group・snapshot・subnet group・event subscription・pending maintenance・タグの操作（`CreateDBCluster`・`CreateDBInstance`・`ModifyDBCluster`・`RestoreDBClusterFromSnapshot`・`FailoverGlobalCluster`・`DescribeDBClusters` 等）、データ型・エラー型 | api (docdb) | [docdb](references/api/docdb/README.md) |
| ElastiCache の cache cluster・replication group・serverless cache・snapshot・parameter group・user・user group の作成・削除・取得・変更・タグ付け（`CreateCacheCluster`・`CreateReplicationGroup`・`CreateServerlessCache`・`DescribeCacheClusters`・`ModifyReplicationGroup`・`AddTagsToResource` 等）、フェイルオーバー・migration・reserved node・再起動（`FailoverGlobalReplicationGroup`・`TestFailover`・`StartMigration`・`RebootCacheCluster` 等）、データ型・エラー型 | api (elasticache) | [elasticache](references/api/elasticache/README.md) |
| Amazon Keyspaces の keyspace・table・UDT・PITR・auto scaling（`CreateKeyspace`・`RestoreTable` 等）、型 | api (keyspaces) | [keyspaces](references/api/keyspaces/README.md) |
| Amazon Keyspaces Streams（CDC）の stream・shard iterator・record（`GetRecords` 等）、型 | api (keyspacesstreams) | [keyspacesstreams](references/api/keyspacesstreams/README.md) |
| MemoryDB の cluster・ACL・user・snapshot・shard フェイルオーバー（`CreateACL`・`FailoverShard` 等）、型 | api (memorydb) | [memorydb](references/api/memorydb/README.md) |
| Neptune Analytics（`neptune-graph`）の graph・graph snapshot・import / export task・private graph endpoint・query・タグ（`CreateGraph`・`ExecuteQuery`・`StartImportTask`・`CreateGraphSnapshot` 等）、型 | api (neptune-graph) | [neptune-graph](references/api/neptune-graph/README.md) |
| Neptune（`neptune`）の DB cluster・instance・global cluster・endpoint・snapshot・parameter group・event subscription・タグ（`AddRoleToDBCluster`・`CreateDBCluster`・`ModifyDBClusterEndpoint`・`StartDBCluster`・`FailoverGlobalCluster` 等）、型 | api (neptune) | [neptune](references/api/neptune/README.md) |
| Neptune Data API（`neptunedata`）の Gremlin・openCypher・SPARQL query の実行・取消・状況取得、bulk loader job、Neptune ML job・endpoint、statistics、stream（`ExecuteGremlinQuery`・`ExecuteOpenCypherQuery`・`StartLoaderJob`・`GetEngineStatus`・`StartMLModelTrainingJob` 等）、データ型・エラー型 | api (neptunedata) | [neptunedata](references/api/neptunedata/README.md) |
| `odb`（Oracle Database@AWS）の ODB network・Cloud VM cluster・Autonomous Database 等の operation（`CreateOdbNetwork`・`CreateCloudVmCluster`・`CreateAutonomousDatabase`・`ListCloudVmClusters`・`UpdateOdbPeeringConnection` 等、`operations-1.md`・`operations-2.md`）、データ型・エラー型 | api (odb) | [odb](references/api/odb/README.md) |
| SimpleDB（`simpledbv2`）の domain export（`GetExport`・`ListExports`・`StartDomainExport`）、型 | api (simpledbv2) | [simpledbv2](references/api/simpledbv2/README.md) |
| Timestream for InfluxDB（`timestream-influxdb`）の DB instance・DB cluster・DB parameter group・DB backup・タグ・reboot・restore（`CreateDbInstance`・`CreateDbCluster`・`RestoreFromDbBackup`・`RebootDbInstance`・`ListDbInstancesForCluster` 等）、型 | api (timestream-influxdb) | [timestream-influxdb](references/api/timestream-influxdb/README.md) |
| Timestream の Query（`timestream-query`）の query 実行・準備、scheduled query、account settings（`Query`・`PrepareQuery`・`CreateScheduledQuery`・`ExecuteScheduledQuery`・`UpdateAccountSettings` 等）、型 | api (timestream-query) | [timestream-query](references/api/timestream-query/README.md) |
| Timestream の Write（`timestream-write`）の database・table・batch load task・書き込み（`WriteRecords`・`CreateDatabase`・`CreateTable`・`CreateBatchLoadTask` 等）、型 | api (timestream-write) | [timestream-write](references/api/timestream-write/README.md) |
| IAM のアクション・リソース型・condition key（12 prefix: `cassandra:`・`clouddirectory:`・`dms:`・`docdb-elastic:`・`elasticache:`・`memorydb:`・`neptune-db:`・`neptune-graph:`・`odb:`・`sdb:`・`timestream:`・`timestream-influxdb:`）。api との対応は `keyspaces`・`keyspacesstreams`→`cassandra:`、`simpledbv2`→`sdb:`、`timestream-query`・`timestream-write`→`timestream:`、`neptunedata`→`neptune-db:`（api 側は not listed） | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- DynamoDB は `aws-dynamodb`、RDS・Aurora は `aws-rds-aurora`、Redshift は `aws-analytics`
- IAM ポリシー本体は `aws-iam`、サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のデータベースは `gcp-databases-nosql`・`gcp-databases-relational`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`
- `IAM actions` 行と `references/iam-actions/` の 12 ページ: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/` の `list_<service>.html`）の `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）。ページ名と `list_` 名の対応は `cassandra`→`list_keyspaces.html`、`neptune-db`→`list_neptunedata.html`、`sdb`→`list_simpledb.html`、ほかは同名。api 側の `docdb`・`neptune` は `rds`、`keyspacesstreams` は `keyspaces`、`simpledbv2` は `simpledb`、`timestream-query`・`timestream-write` は `timestream`
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json`から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の各モデルのコマンド（`dms` 等）のみ
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/` の 12 ページすべてのポリシー例。転記元は各サービスのガイドで、各ページの Notes の `Source:` 行に記載。`clouddirectory.md` は VPC エンドポイントポリシー）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（`smithy.api#examples` の例を含む。NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記（shapes に Smithy JSON の行範囲を引用）、Markdown 表への変換（Smithy JSON AST の変換と、`smithy.api#documentation` の HTML の Markdown 化を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
