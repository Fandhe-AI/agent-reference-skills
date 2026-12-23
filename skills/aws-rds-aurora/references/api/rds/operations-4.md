---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 4/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeDBClusterSnapshots`

- Returns information about DB cluster snapshots. This API action supports pagination.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshots`
- CLI: `aws rds describe-db-cluster-snapshots`
- boto3: `describe_db_cluster_snapshots` (client `rds`)
- IAM actions: `rds:DescribeDBClusterSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterSnapshots`, pageSize `MaxRecords`

Request (`DescribeDBClusterSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The ID of the DB cluster to retrieve the list of DB cluster snapshots for. This parameter can't be used in conjunction with the `DBClusterSnapshotIdentifier` parameter. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBCluster. |
| `DBClusterSnapshotIdentifier` | string | no |  | A specific DB cluster snapshot identifier to describe. This parameter can't be used in conjunction with the `DBClusterIdentifier` parameter. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBClusterSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `SnapshotType` | string | no |  | The type of DB cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB cluster snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB cluster snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB cluster snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB cluster snapshots that have been marked as public.<br>If you don't specify a `SnapshotType` value, then both automated and manual DB cluster snapshots are returned. You can include shared DB cluster snapshots with these results by enabling the `IncludeShared` parameter. You can include public DB cluster snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don't apply for `SnapshotType` values of `manual` or `automated`. The `IncludePublic` parameter doesn't apply when `SnapshotType` is set to `shared`. The `IncludeShared` parameter doesn't apply when `SnapshotType` is set to `public`. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB cluster snapshots to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs).<br>- `db-cluster-snapshot-id` - Accepts DB cluster snapshot identifiers.<br>- `snapshot-type` - Accepts types of DB cluster snapshots.<br>- `engine` - Accepts names of database engines. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `IncludeShared` | boolean | no |  | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB cluster snapshot from another Amazon Web Services account by the `ModifyDBClusterSnapshotAttribute` API action. |
| `IncludePublic` | boolean | no |  | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB cluster snapshot as public by using the ModifyDBClusterSnapshotAttribute API action. |
| `DbClusterResourceId` | string | no |  | A specific DB cluster resource ID to describe. |

Response (`DBClusterSnapshotMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterSnapshots` | list<[DBClusterSnapshot](shapes-3.md#dbclustersnapshot)> |  | Provides a list of DB cluster snapshots for the user. |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterSnapshots`, lines 16697-16757 of the model file, verbatim): To describe a DB cluster snapshot for a DB cluster

```json
          {
            "title": "To describe a DB cluster snapshot for a DB cluster",
            "documentation": "The following example retrieves the details for the DB cluster snapshots for the specified DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster"
            },
            "output": {
              "DBClusterSnapshots": [
                {
                  "AvailabilityZones": [
                    "us-east-1a",
                    "us-east-1b",
                    "us-east-1e"
                  ],
                  "DBClusterSnapshotIdentifier": "myclustersnapshotcopy",
                  "DBClusterIdentifier": "mydbcluster",
                  "SnapshotCreateTime": "2019-06-04T09:16:42.649Z",
                  "Engine": "aurora-mysql",
                  "AllocatedStorage": 0,
                  "Status": "available",
                  "Port": 0,
                  "VpcId": "vpc-6594f31c",
                  "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                  "MasterUsername": "myadmin",
                  "EngineVersion": "5.7.mysql_aurora.2.04.2",
                  "LicenseModel": "aurora-mysql",
                  "SnapshotType": "manual",
                  "PercentProgress": 100,
                  "StorageEncrypted": true,
                  "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                  "DBClusterSnapshotArn": "arn:aws:rds:us-east-1:814387698303:cluster-snapshot:myclustersnapshotcopy",
                  "IAMDatabaseAuthenticationEnabled": false
                },
                {
                  "AvailabilityZones": [
                    "us-east-1a",
                    "us-east-1b",
                    "us-east-1e"
                  ],
                  "DBClusterSnapshotIdentifier": "rds:mydbcluster-2019-06-20-09-16",
                  "DBClusterIdentifier": "mydbcluster",
                  "SnapshotCreateTime": "2019-06-20T09:16:26.569Z",
                  "Engine": "aurora-mysql",
                  "AllocatedStorage": 0,
                  "Status": "available",
                  "Port": 0,
                  "VpcId": "vpc-6594f31c",
                  "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                  "MasterUsername": "myadmin",
                  "EngineVersion": "5.7.mysql_aurora.2.04.2",
                  "LicenseModel": "aurora-mysql",
                  "SnapshotType": "automated",
                  "PercentProgress": 100,
                  "StorageEncrypted": true,
                  "KmsKeyId": "arn:aws:kms:us-east-1:814387698303:key/AKIAIOSFODNN7EXAMPLE",
                  "DBClusterSnapshotArn": "arn:aws:rds:us-east-1:123456789012:cluster-snapshot:rds:mydbcluster-2019-06-20-09-16",
                  "IAMDatabaseAuthenticationEnabled": false
                }
              ]
            }
          }
```

### `DescribeDBClusters`

- Describes existing Amazon Aurora DB clusters and Multi-AZ DB clusters. This API supports pagination.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.<br>This operation can also return information for Amazon Neptune DB instances and Amazon DocumentDB instances.
- HTTP: `POST /` with `Action=DescribeDBClusters`
- CLI: `aws rds describe-db-clusters`
- boto3: `describe_db_clusters` (client `rds`)
- IAM actions: `rds:DescribeDBClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusters`, pageSize `MaxRecords`

Request (`DescribeDBClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The user-supplied DB cluster identifier or the Amazon Resource Name (ARN) of the DB cluster. If this parameter is specified, information for only the specific DB cluster is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DB cluster identifier. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB clusters to describe.<br>Supported Filters:<br>- `clone-group-id` - Accepts clone group identifiers. The results list only includes information about the DB clusters associated with these clone groups.<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB clusters identified by these ARNs.<br>- `db-cluster-resource-id` - Accepts DB cluster resource identifiers. The results list will only include information about the DB clusters identified by these DB cluster resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB clusters associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB clusters for these engines. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100 |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `IncludeShared` | boolean | no |  | Specifies whether the output includes information about clusters shared from other Amazon Web Services accounts. |

Response (`DBClusterMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBClusters` request. |
| `DBClusters` | list<[DBCluster](shapes-3.md#dbcluster)> |  | Contains a list of DB clusters for the user. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusters`, lines 16976-17067 of the model file, verbatim): To describe a DB cluster

```json
          {
            "title": "To describe a DB cluster",
            "documentation": "The following example retrieves the details of the specified DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster"
            },
            "output": {
              "DBClusters": [
                {
                  "AllocatedStorage": 1,
                  "AvailabilityZones": [
                    "us-east-1a",
                    "us-east-1b",
                    "us-east-1e"
                  ],
                  "BackupRetentionPeriod": 1,
                  "DatabaseName": "mydbcluster",
                  "DBClusterIdentifier": "mydbcluster",
                  "DBClusterParameterGroup": "default.aurora-mysql5.7",
                  "DBSubnetGroup": "default",
                  "Status": "available",
                  "EarliestRestorableTime": "2019-06-19T09:16:28.210Z",
                  "Endpoint": "mydbcluster.cluster-cnpexample.us-east-1.rds.amazonaws.com",
                  "ReaderEndpoint": "mydbcluster.cluster-ro-cnpexample.us-east-1.rds.amazonaws.com",
                  "MultiAZ": true,
                  "Engine": "aurora-mysql",
                  "EngineVersion": "5.7.mysql_aurora.2.04.2",
                  "LatestRestorableTime": "2019-06-20T22:38:14.908Z",
                  "Port": 3306,
                  "MasterUsername": "myadmin",
                  "PreferredBackupWindow": "09:09-09:39",
                  "PreferredMaintenanceWindow": "sat:04:09-sat:04:39",
                  "ReadReplicaIdentifiers": [],
                  "DBClusterMembers": [
                    {
                      "DBInstanceIdentifier": "dbinstance3",
                      "IsClusterWriter": false,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    },
                    {
                      "DBInstanceIdentifier": "dbinstance1",
                      "IsClusterWriter": false,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    },
                    {
                      "DBInstanceIdentifier": "dbinstance2",
                      "IsClusterWriter": false,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    },
                    {
                      "DBInstanceIdentifier": "mydbcluster",
                      "IsClusterWriter": false,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    },
                    {
                      "DBInstanceIdentifier": "mydbcluster-us-east-1b",
                      "IsClusterWriter": false,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    },
                    {
                      "DBInstanceIdentifier": "mydbcluster",
                      "IsClusterWriter": true,
                      "DBClusterParameterGroupStatus": "in-sync",
                      "PromotionTier": 1
                    }
                  ],
                  "VpcSecurityGroups": [
                    {
                      "VpcSecurityGroupId": "sg-0b9130572daf3dc16",
                      "Status": "active"
                    }
                  ],
                  "HostedZoneId": "Z2R2ITUGPM61AM",
                  "StorageEncrypted": true,
                  "KmsKeyId": "arn:aws:kms:us-east-1:814387698303:key/AKIAIOSFODNN7EXAMPLE",
                  "DbClusterResourceId": "cluster-AKIAIOSFODNN7EXAMPLE",
                  "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:mydbcluster",
                  "AssociatedRoles": [],
                  "IAMDatabaseAuthenticationEnabled": false,
                  "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                  "EngineMode": "provisioned",
                  "DeletionProtection": false,
                  "HttpEndpointEnabled": false
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeDBClusters`, lines 17068-17129 of the model file, verbatim): To describe an Aurora DB cluster without VPC networking

```json
          {
            "title": "To describe an Aurora DB cluster without VPC networking",
            "documentation": "The following example retrieves the details of the specified Aurora PostgreSQL DB cluster configured without VPC networking and with internet access gateway enabled. IAM database authentication is required when VPC networking is disabled and internet access gateway is enabled.",
            "input": {
              "DBClusterIdentifier": "my-vpcless-cluster"
            },
            "output": {
              "DBClusters": [
                {
                  "AllocatedStorage": 1,
                  "AvailabilityZones": [
                    "us-east-1d",
                    "us-east-1a",
                    "us-east-1c"
                  ],
                  "BackupRetentionPeriod": 1,
                  "DBClusterIdentifier": "my-vpcless-cluster",
                  "DBClusterParameterGroup": "default.aurora-postgresql17",
                  "Status": "available",
                  "EarliestRestorableTime": "2026-03-09T20:53:39.652Z",
                  "MultiAZ": false,
                  "Engine": "aurora-postgresql",
                  "EngineVersion": "17.4",
                  "LatestRestorableTime": "2026-03-09T20:53:39.652Z",
                  "Port": 5432,
                  "MasterUsername": "postgres",
                  "PreferredBackupWindow": "07:13-07:43",
                  "PreferredMaintenanceWindow": "mon:07:55-mon:08:25",
                  "UpgradeRolloutOrder": "second",
                  "ReadReplicaIdentifiers": [],
                  "DBClusterMembers": [],
                  "VpcSecurityGroups": [],
                  "StorageEncrypted": false,
                  "StorageEncryptionType": "sse-rds",
                  "DbClusterResourceId": "cluster-AHX35HFI2YV26F3XVXVVO3MEHU",
                  "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-vpcless-cluster",
                  "AssociatedRoles": [],
                  "IAMDatabaseAuthenticationEnabled": true,
                  "VPCNetworkingEnabled": false,
                  "InternetAccessGatewayEnabled": true,
                  "ClusterCreateTime": "2026-03-09T20:53:24.054Z",
                  "EngineMode": "provisioned",
                  "AutoMinorVersionUpgrade": true,
                  "DeletionProtection": false,
                  "HttpEndpointEnabled": false,
                  "ActivityStreamStatus": "stopped",
                  "CopyTagsToSnapshot": false,
                  "CrossAccountClone": false,
                  "DomainMemberships": [],
                  "TagList": [],
                  "ServerlessV2ScalingConfiguration": {
                    "MinCapacity": 1.0,
                    "MaxCapacity": 128.0
                  },
                  "ServerlessV2PlatformVersion": "3",
                  "DatabaseInsightsMode": "standard",
                  "LocalWriteForwardingStatus": "disabled",
                  "EngineLifecycleSupport": "open-source-rds-extended-support"
                }
              ]
            }
          }
```

### `DescribeDBEngineVersions`

- Describes the properties of specific versions of DB engines.
- HTTP: `POST /` with `Action=DescribeDBEngineVersions`
- CLI: `aws rds describe-db-engine-versions`
- boto3: `describe_db_engine_versions` (client `rds`)
- IAM actions: `rds:DescribeDBEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBEngineVersions`, pageSize `MaxRecords`

Request (`DescribeDBEngineVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The database engine to return version details for.<br>Valid Values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `custom-oracle-ee`<br>- `custom-oracle-ee-cdb`<br>- `custom-oracle-se2`<br>- `custom-oracle-se2-cdb`<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web`<br>- `sqlserver-dev-ee` |
| `EngineVersion` | string | no |  | A specific database engine version to return details for.<br>Example: `5.1.49` |
| `DBParameterGroupFamily` | string | no |  | The name of a specific DB parameter group family to return details for.<br>Constraints:<br>- If supplied, must match an existing DB parameter group family. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB engine versions to describe.<br>Supported filters:<br>- `db-parameter-group-family` - Accepts parameter groups family names. The results list only includes information about the DB engine versions for these parameter group families.<br>- `engine` - Accepts engine names. The results list only includes information about the DB engine versions for these engines.<br>- `engine-mode` - Accepts DB engine modes. The results list only includes information about the DB engine versions for these engine modes. Valid DB engine modes are the following:<br>- `global`<br>- `multimaster`<br>- `parallelquery`<br>- `provisioned`<br>- `serverless`<br>- `engine-version` - Accepts engine versions. The results list only includes information about the DB engine versions for these engine versions.<br>- `status` - Accepts engine version statuses. The results list only includes information about the DB engine versions for these statuses. Valid statuses are the following:<br>- `available`<br>- `deprecated` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DefaultOnly` | boolean | no |  | Specifies whether to return only the default version of the specified engine or the engine and major version combination. |
| `ListSupportedCharacterSets` | boolean | no |  | Specifies whether to list the supported character sets for each engine version.<br>If this parameter is enabled and the requested engine supports the `CharacterSetName` parameter for `CreateDBInstance`, the response includes a list of supported character sets for each engine version.<br>For RDS Custom, the default is not to list supported character sets. If you enable this parameter, RDS Custom returns no results. |
| `ListSupportedTimezones` | boolean | no |  | Specifies whether to list the supported time zones for each engine version.<br>If this parameter is enabled and the requested engine supports the `TimeZone` parameter for `CreateDBInstance`, the response includes a list of supported time zones for each engine version.<br>For RDS Custom, the default is not to list supported time zones. If you enable this parameter, RDS Custom returns no results. |
| `IncludeAll` | boolean | no |  | Specifies whether to also list the engine versions that aren't available. The default is to list only available engine versions. |

Response (`DBEngineVersionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBEngineVersions` | list<[DBEngineVersion](shapes-3.md#dbengineversion)> |  | A list of `DBEngineVersion` elements. |

Example from the model (`smithy.api#examples` of `DescribeDBEngineVersions`, lines 17319-17352 of the model file, verbatim): To describe the DB engine versions for the MySQL DB engine

```json
          {
            "title": "To describe the DB engine versions for the MySQL DB engine",
            "documentation": "The following example displays details about each of the DB engine versions for the specified DB engine.",
            "input": {
              "Engine": "mysql"
            },
            "output": {
              "DBEngineVersions": [
                {
                  "Engine": "mysql",
                  "EngineVersion": "5.7.33",
                  "DBParameterGroupFamily": "mysql5.7",
                  "DBEngineDescription": "MySQL Community Edition",
                  "DBEngineVersionDescription": "MySQL 5.7.33",
                  "ValidUpgradeTarget": [
                    {
                      "Engine": "mysql",
                      "EngineVersion": "5.7.34",
                      "Description": "MySQL 5.7.34",
                      "AutoUpgrade": false,
                      "IsMajorVersionUpgrade": false
                    },
                    {
                      "Engine": "mysql",
                      "EngineVersion": "5.7.36",
                      "Description": "MySQL 5.7.36",
                      "AutoUpgrade": false,
                      "IsMajorVersionUpgrade": false
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeDBInstanceAutomatedBackups`

- Displays backups for both current and deleted instances. For example, use this operation to find details about automated backups for previously deleted instances. Current instances with retention periods greater than zero (0) are returned for both the `DescribeDBInstanceAutomatedBackups` and `DescribeDBInstances` operations.<br>All parameters are optional.
- HTTP: `POST /` with `Action=DescribeDBInstanceAutomatedBackups`
- CLI: `aws rds describe-db-instance-automated-backups`
- boto3: `describe_db_instance_automated_backups` (client `rds`)
- IAM actions: `rds:DescribeDBInstanceAutomatedBackups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBInstanceAutomatedBackups`, pageSize `MaxRecords`

Request (`DescribeDBInstanceAutomatedBackupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbiResourceId` | string | no |  | The resource ID of the DB instance that is the source of the automated backup. This parameter isn't case-sensitive. |
| `DBInstanceIdentifier` | string | no |  | (Optional) The user-supplied instance identifier. If this parameter is specified, it must match the identifier of an existing DB instance. It returns information from the specific DB instance's automated backup. This parameter isn't case-sensitive. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies which resources to return based on status.<br>Supported filters are the following:<br>- `status`<br>- `active` - Automated backups for current instances.<br>- `creating` - Automated backups that are waiting for the first automated snapshot to be available.<br>- `retained` - Automated backups for deleted instances and after backup replication is stopped.<br>- `db-instance-id` - Accepts DB instance identifiers and Amazon Resource Names (ARNs). The results list includes only information about the DB instance automated backups identified by these ARNs.<br>- `dbi-resource-id` - Accepts DB resource identifiers and Amazon Resource Names (ARNs). The results list includes only information about the DB instance resources identified by these ARNs.<br>Returns all resources by default. The status for each resource is specified in the response. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | The pagination token provided in the previous request. If this parameter is specified the response includes only records beyond the marker, up to `MaxRecords`. |
| `DBInstanceAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) of the replicated automated backups, for example, `arn:aws:rds:us-east-1:123456789012:auto-backup:ab-L2IJCEXJP7XQ7HOJ4SIEXAMPLE`.<br>This setting doesn't apply to RDS Custom. |

Response (`DBInstanceAutomatedBackupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBInstanceAutomatedBackups` | list<[DBInstanceAutomatedBackup](shapes-3.md#dbinstanceautomatedbackup)> |  | A list of `DBInstanceAutomatedBackup` instances. |

Errors: [`DBInstanceAutomatedBackupNotFoundFault`](shapes-1.md#dbinstanceautomatedbackupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBInstanceAutomatedBackups`, lines 17460-17494 of the model file, verbatim): To describe the automated backups for a DB instance

```json
          {
            "title": "To describe the automated backups for a DB instance",
            "documentation": "The following example displays details about the automated backups for the specified DB instance. The details include replicated automated backups in other AWS Regions.",
            "input": {
              "DBInstanceIdentifier": "new-orcl-db"
            },
            "output": {
              "DBInstanceAutomatedBackups": [
                {
                  "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db",
                  "DbiResourceId": "db-JKIB2GFQ5RV7REPLZA4EXAMPLE",
                  "Region": "us-east-1",
                  "DBInstanceIdentifier": "new-orcl-db",
                  "RestoreWindow": {
                    "EarliestTime": "2020-12-07T21:05:20.939Z",
                    "LatestTime": "2020-12-07T21:05:20.939Z"
                  },
                  "AllocatedStorage": 20,
                  "Status": "replicating",
                  "Port": 1521,
                  "InstanceCreateTime": "2020-12-04T15:28:31Z",
                  "MasterUsername": "admin",
                  "Engine": "oracle-se2",
                  "EngineVersion": "12.1.0.2.v21",
                  "LicenseModel": "bring-your-own-license",
                  "OptionGroupName": "default:oracle-se2-12-1",
                  "Encrypted": false,
                  "StorageType": "gp2",
                  "IAMDatabaseAuthenticationEnabled": false,
                  "BackupRetentionPeriod": 14,
                  "DBInstanceAutomatedBackupsArn": "arn:aws:rds:us-west-2:123456789012:auto-backup:ab-jkib2gfq5rv7replzadausbrktni2bn4example"
                }
              ]
            }
          }
```

### `DescribeDBInstances`

- Describes provisioned RDS instances. This API supports pagination.<br>Note:<br>This operation can also return information for Amazon Neptune DB instances and Amazon DocumentDB instances.
- HTTP: `POST /` with `Action=DescribeDBInstances`
- CLI: `aws rds describe-db-instances`
- boto3: `describe_db_instances` (client `rds`)
- IAM actions: `rds:DescribeDBInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBInstances`, pageSize `MaxRecords`

Request (`DescribeDBInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The user-supplied instance identifier or the Amazon Resource Name (ARN) of the DB instance. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DB instance. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB instances to describe.<br>Supported Filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs). The results list only includes information about the DB instances identified by these ARNs.<br>- `dbi-resource-id` - Accepts DB instance resource identifiers. The results list only includes information about the DB instances identified by these DB instance resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB instances associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB instances for these engines. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBInstances` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBInstanceMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |
| `DBInstances` | list<[DBInstance](shapes-3.md#dbinstance)> |  | A list of `DBInstance` instances. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBInstances`, lines 17565-17587 of the model file, verbatim): To describe a DB instance

```json
          {
            "title": "To describe a DB instance",
            "documentation": "The following example retrieves details about the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "mydbinstancecf"
            },
            "output": {
              "DBInstances": [
                {
                  "DBInstanceIdentifier": "mydbinstancecf",
                  "DBInstanceClass": "db.t3.small",
                  "Engine": "mysql",
                  "DBInstanceStatus": "available",
                  "MasterUsername": "admin",
                  "Endpoint": {
                    "Address": "mydbinstancecf.abcexample.us-east-1.rds.amazonaws.com",
                    "Port": 3306,
                    "HostedZoneId": "Z2R2ITUGPM61AM"
                  }
                }
              ]
            }
          }
```

### `DescribeDBLogFiles`

- Returns a list of DB log files for the DB instance.<br>This command doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=DescribeDBLogFiles`
- CLI: `aws rds describe-db-log-files`
- boto3: `describe_db_log_files` (client `rds`)
- IAM actions: `rds:DescribeDBLogFiles`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DescribeDBLogFiles`, pageSize `MaxRecords`

Request (`DescribeDBLogFilesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The customer-assigned name of the DB instance that contains the log files you want to list.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `FilenameContains` | string | no |  | Filters the available log files for log file names that contain the specified string. |
| `FileLastWritten` | long | no |  | Filters the available log files for files written since the specified date, in POSIX timestamp format with milliseconds. |
| `FileSize` | long | no |  | Filters the available log files for files larger than the specified size. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a pagination token called a marker is included in the response so you can retrieve the remaining results. |
| `Marker` | string | no |  | The pagination token provided in the previous request. If this parameter is specified the response includes only records beyond the marker, up to MaxRecords. |

Response (`DescribeDBLogFilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DescribeDBLogFiles` | list<[DescribeDBLogFilesDetails](shapes-1.md#describedblogfilesdetails)> |  | The DB log files returned. |
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBLogFiles` request. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBInstanceNotReadyFault`](shapes-1.md#dbinstancenotreadyfault)

Example from the model (`smithy.api#examples` of `DescribeDBLogFiles`, lines 17797-17837 of the model file, verbatim): To describe the log files for a DB instance

```json
          {
            "title": "To describe the log files for a DB instance",
            "documentation": "The following example retrieves details about the log files for the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "test-instance"
            },
            "output": {
              "DescribeDBLogFiles": [
                {
                  "Size": 0,
                  "LastWritten": 1533060000000,
                  "LogFileName": "error/mysql-error-running.log"
                },
                {
                  "Size": 2683,
                  "LastWritten": 1532994300000,
                  "LogFileName": "error/mysql-error-running.log.0"
                },
                {
                  "Size": 107,
                  "LastWritten": 1533057300000,
                  "LogFileName": "error/mysql-error-running.log.18"
                },
                {
                  "Size": 13105,
                  "LastWritten": 1532991000000,
                  "LogFileName": "error/mysql-error-running.log.23"
                },
                {
                  "Size": 0,
                  "LastWritten": 1533061200000,
                  "LogFileName": "error/mysql-error.log"
                },
                {
                  "Size": 3519,
                  "LastWritten": 1532989252000,
                  "LogFileName": "mysqlUpgrade"
                }
              ]
            }
          }
```

### `DescribeDBMajorEngineVersions`

- Describes the properties of specific major versions of DB engines.
- HTTP: `POST /` with `Action=DescribeDBMajorEngineVersions`
- CLI: `aws rds describe-db-major-engine-versions`
- boto3: `describe_db_major_engine_versions` (client `rds`)
- IAM actions: `rds:DescribeDBMajorEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBMajorEngineVersions`, pageSize `MaxRecords`

Request (`DescribeDBMajorEngineVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no | length 1..50 | The database engine to return major version details for.<br>Valid Values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `custom-sqlserver-ee`<br>- `custom-sqlserver-se`<br>- `custom-sqlserver-web`<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `MajorEngineVersion` | string | no | length 1..50 | A specific database major engine version to return details for.<br>Example: `8.4` |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100 |

Response (`DescribeDBMajorEngineVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBMajorEngineVersions` | list<[DBMajorEngineVersion](shapes-3.md#dbmajorengineversion)> |  | A list of `DBMajorEngineVersion` elements. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

### `DescribeDBParameterGroups`

- Returns a list of `DBParameterGroup` descriptions. If a `DBParameterGroupName` is specified, the list will contain only the description of the specified DB parameter group.
- HTTP: `POST /` with `Action=DescribeDBParameterGroups`
- CLI: `aws rds describe-db-parameter-groups`
- boto3: `describe_db_parameter_groups` (client `rds`)
- IAM actions: `rds:DescribeDBParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBParameterGroups`, pageSize `MaxRecords`

Request (`DescribeDBParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | The name of a specific DB parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBParameterGroups` | list<[DBParameterGroup](shapes-1.md#dbparametergroup)> |  | A list of `DBParameterGroup` instances. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBParameterGroups`, lines 18042-18073 of the model file, verbatim): To describe your DB parameter groups

```json
          {
            "title": "To describe your DB parameter groups",
            "documentation": "The following example retrieves details about your DB parameter groups.",
            "output": {
              "DBParameterGroups": [
                {
                  "DBParameterGroupName": "default.aurora-mysql5.7",
                  "DBParameterGroupFamily": "aurora-mysql5.7",
                  "Description": "Default parameter group for aurora-mysql5.7",
                  "DBParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:pg:default.aurora-mysql5.7"
                },
                {
                  "DBParameterGroupName": "default.aurora-postgresql9.6",
                  "DBParameterGroupFamily": "aurora-postgresql9.6",
                  "Description": "Default parameter group for aurora-postgresql9.6",
                  "DBParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:pg:default.aurora-postgresql9.6"
                },
                {
                  "DBParameterGroupName": "default.aurora5.6",
                  "DBParameterGroupFamily": "aurora5.6",
                  "Description": "Default parameter group for aurora5.6",
                  "DBParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:pg:default.aurora5.6"
                },
                {
                  "DBParameterGroupName": "default.mariadb10.1",
                  "DBParameterGroupFamily": "mariadb10.1",
                  "Description": "Default parameter group for mariadb10.1",
                  "DBParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:pg:default.mariadb10.1"
                }
              ]
            }
          }
```

### `DescribeDBParameters`

- Returns the detailed parameter list for a particular DB parameter group.
- HTTP: `POST /` with `Action=DescribeDBParameters`
- CLI: `aws rds describe-db-parameters`
- boto3: `describe_db_parameters` (client `rds`)
- IAM actions: `rds:DescribeDBParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeDBParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of a specific DB parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBParameterGroup. |
| `Source` | string | no |  | The parameter types to return.<br>Default: All parameter types returned<br>Valid Values: `user \| system \| engine-default` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB parameters to describe.<br>The only supported filter is `parameter-name`. The results list only includes information about the DB parameters with these names. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> |  | A list of `Parameter` values. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBParameters`, lines 18132-18162 of the model file, verbatim): To describe the parameters in a DB parameter group

```json
          {
            "title": "To describe the parameters in a DB parameter group",
            "documentation": "The following example retrieves the details of the specified DB parameter group.",
            "input": {
              "DBParameterGroupName": "mydbpg"
            },
            "output": {
              "Parameters": [
                {
                  "ParameterName": "allow-suspicious-udfs",
                  "Description": "Controls whether user-defined functions that have only an xxx symbol for the main function can be loaded",
                  "Source": "engine-default",
                  "ApplyType": "static",
                  "DataType": "boolean",
                  "AllowedValues": "0,1",
                  "IsModifiable": false,
                  "ApplyMethod": "pending-reboot"
                },
                {
                  "ParameterName": "auto_generate_certs",
                  "Description": "Controls whether the server autogenerates SSL key and certificate files in the data directory, if they do not already exist.",
                  "Source": "engine-default",
                  "ApplyType": "static",
                  "DataType": "boolean",
                  "AllowedValues": "0,1",
                  "IsModifiable": false,
                  "ApplyMethod": "pending-reboot"
                }
              ]
            }
          }
```

### `DescribeDBProxies`

- Returns information about DB proxies.
- HTTP: `POST /` with `Action=DescribeDBProxies`
- CLI: `aws rds describe-db-proxies`
- boto3: `describe_db_proxies` (client `rds`)
- IAM actions: `rds:DescribeDBProxies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBProxies`, pageSize `MaxRecords`

Request (`DescribeDBProxiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy. If you omit this parameter, the output includes information about all DB proxies owned by your Amazon Web Services account ID. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter is not currently supported. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`DescribeDBProxiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxies` | list<[DBProxy](shapes-3.md#dbproxy)> |  | A return value representing an arbitrary number of `DBProxy` data structures. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault)

### `DescribeDBProxyEndpoints`

- Returns information about DB proxy endpoints.
- HTTP: `POST /` with `Action=DescribeDBProxyEndpoints`
- CLI: `aws rds describe-db-proxy-endpoints`
- boto3: `describe_db_proxy_endpoints` (client `rds`)
- IAM actions: `rds:DescribeDBProxyEndpoints`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBProxyEndpoints`, pageSize `MaxRecords`

Request (`DescribeDBProxyEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy whose endpoints you want to describe. If you omit this parameter, the output includes information about all DB proxy endpoints associated with all your DB proxies. |
| `DBProxyEndpointName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of a DB proxy endpoint to describe. If you omit this parameter, the output includes information about all DB proxy endpoints associated with the specified proxy. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter is not currently supported. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`DescribeDBProxyEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyEndpoints` | list<[DBProxyEndpoint](shapes-1.md#dbproxyendpoint)> |  | The list of `ProxyEndpoint` objects returned by the API operation. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault)

### `DescribeDBProxyTargetGroups`

- Returns information about DB proxy target groups, represented by `DBProxyTargetGroup` data structures.
- HTTP: `POST /` with `Action=DescribeDBProxyTargetGroups`
- CLI: `aws rds describe-db-proxy-target-groups`
- boto3: `describe_db_proxy_target_groups` (client `rds`)
- IAM actions: `rds:DescribeDBProxyTargetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TargetGroups`, pageSize `MaxRecords`

Request (`DescribeDBProxyTargetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxy` associated with the target group. |
| `TargetGroupName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxyTargetGroup` to describe. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter is not currently supported. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`DescribeDBProxyTargetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetGroups` | list<[DBProxyTargetGroup](shapes-1.md#dbproxytargetgroup)> |  | An arbitrary number of `DBProxyTargetGroup` objects, containing details of the corresponding target groups. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `DescribeDBProxyTargets`

- Returns information about `DBProxyTarget` objects. This API supports pagination.
- HTTP: `POST /` with `Action=DescribeDBProxyTargets`
- CLI: `aws rds describe-db-proxy-targets`
- boto3: `describe_db_proxy_targets` (client `rds`)
- IAM actions: `rds:DescribeDBProxyTargets`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Targets`, pageSize `MaxRecords`

Request (`DescribeDBProxyTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxyTarget` to describe. |
| `TargetGroupName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxyTargetGroup` to describe. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter is not currently supported. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`DescribeDBProxyTargetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Targets` | list<[DBProxyTarget](shapes-3.md#dbproxytarget)> |  | An arbitrary number of `DBProxyTarget` objects, containing details of the corresponding targets. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`DBProxyTargetNotFoundFault`](shapes-1.md#dbproxytargetnotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `DescribeDBRecommendations`

- Describes the recommendations to resolve the issues for your DB instances, DB clusters, and DB parameter groups.
- HTTP: `POST /` with `Action=DescribeDBRecommendations`
- CLI: `aws rds describe-db-recommendations`
- boto3: `describe_db_recommendations` (client `rds`)
- IAM actions: `rds:DescribeDBRecommendations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBRecommendations`, pageSize `MaxRecords`

Request (`DescribeDBRecommendationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastUpdatedAfter` | timestamp | no |  | A filter to include only the recommendations that were updated after this specified time. |
| `LastUpdatedBefore` | timestamp | no |  | A filter to include only the recommendations that were updated before this specified time. |
| `Locale` | string | no |  | The language that you choose to return the list of recommendations.<br>Valid values:<br>- `en`<br>- `en_UK`<br>- `de`<br>- `es`<br>- `fr`<br>- `id`<br>- `it`<br>- `ja`<br>- `ko`<br>- `pt_BR`<br>- `zh_TW`<br>- `zh_CN` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more recommendations to describe.<br>Supported Filters:<br>- `recommendation-id` - Accepts a list of recommendation identifiers. The results list only includes the recommendations whose identifier is one of the specified filter values.<br>- `status` - Accepts a list of recommendation statuses.<br>Valid values:<br>- `active` - The recommendations which are ready for you to apply.<br>- `pending` - The applied or scheduled recommendations which are in progress.<br>- `resolved` - The recommendations which are completed.<br>- `dismissed` - The recommendations that you dismissed.<br>The results list only includes the recommendations whose status is one of the specified filter values.<br>- `severity` - Accepts a list of recommendation severities. The results list only includes the recommendations whose severity is one of the specified filter values.<br>Valid values:<br>- `high`<br>- `medium`<br>- `low`<br>- `informational`<br>- `type-id` - Accepts a list of recommendation type identifiers. The results list only includes the recommendations whose type is one of the specified filter values.<br>- `dbi-resource-id` - Accepts a list of database resource identifiers. The results list only includes the recommendations that generated for the specified databases.<br>- `cluster-resource-id` - Accepts a list of cluster resource identifiers. The results list only includes the recommendations that generated for the specified clusters.<br>- `pg-arn` - Accepts a list of parameter group ARNs. The results list only includes the recommendations that generated for the specified parameter groups.<br>- `cluster-pg-arn` - Accepts a list of cluster parameter group ARNs. The results list only includes the recommendations that generated for the specified cluster parameter groups. |
| `MaxRecords` | integer | no |  | The maximum number of recommendations to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBRecommendations` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBRecommendationsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBRecommendations` | list<[DBRecommendation](shapes-2.md#dbrecommendation)> |  | A list of recommendations which is returned from `DescribeDBRecommendations` API request. |
| `Marker` | string |  | An optional pagination token provided by a previous `DBRecommendationsMessage` request. This token can be used later in a `DescribeDBRecomendations` request. |

### `DescribeDBSecurityGroups`

- Returns a list of `DBSecurityGroup` descriptions. If a `DBSecurityGroupName` is specified, the list will contain only the descriptions of the specified DB security group.<br>Note:<br>EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 User Guide, the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/), and [Moving a DB instance not in a VPC into a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DescribeDBSecurityGroups`
- CLI: `aws rds describe-db-security-groups`
- boto3: `describe_db_security_groups` (client `rds`)
- IAM actions: `rds:DescribeDBSecurityGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSecurityGroups`, pageSize `MaxRecords`

Request (`DescribeDBSecurityGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | no |  | The name of the DB security group to return details for. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBSecurityGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBSecurityGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSecurityGroups` | list<[DBSecurityGroup](shapes-2.md#dbsecuritygroup)> |  | A list of `DBSecurityGroup` instances. |

Errors: [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBSecurityGroups`, lines 18631-18638 of the model file, verbatim): To list DB security group settings

```json
          {
            "title": "To list DB security group settings",
            "documentation": "This example lists settings for the specified security group.",
            "input": {
              "DBSecurityGroupName": "mydbsecuritygroup"
            },
            "output": {}
          }
```

### `DescribeDBShardGroups`

- Describes existing Aurora Limitless Database DB shard groups.
- HTTP: `POST /` with `Action=DescribeDBShardGroups`
- CLI: `aws rds describe-db-shard-groups`
- boto3: `describe_db_shard_groups` (client `rds`)
- IAM actions: `rds:DescribeDBShardGroups`

Request (`DescribeDBShardGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The user-supplied DB shard group identifier. If this parameter is specified, information for only the specific DB shard group is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DB shard group identifier. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB shard groups to describe. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBShardGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100 |

Response (`DescribeDBShardGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBShardGroups` | list<[DBShardGroup](shapes-3.md#dbshardgroup)> |  | Contains a list of DB shard groups for the user. |
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBClusters` request. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault)

### `DescribeDBSnapshotAttributes`

- Returns a list of DB snapshot attribute names and values for a manual DB snapshot.<br>When sharing snapshots with other Amazon Web Services accounts, `DescribeDBSnapshotAttributes` returns the `restore` attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the manual DB snapshot. If `all` is included in the list of values for the `restore` attribute, then the manual DB snapshot is public and can be copied or restored by all Amazon Web Services accounts.<br>To add or remove access for an Amazon Web Services account to copy or restore a manual DB snapshot, or to make the manual DB snapshot public or private, use the `ModifyDBSnapshotAttribute` API action.
- HTTP: `POST /` with `Action=DescribeDBSnapshotAttributes`
- CLI: `aws rds describe-db-snapshot-attributes`
- boto3: `describe_db_snapshot_attributes` (client `rds`)
- IAM actions: `rds:DescribeDBSnapshotAttributes`

Request (`DescribeDBSnapshotAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | yes |  | The identifier for the DB snapshot to describe the attributes for. |

Response (`DescribeDBSnapshotAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshotAttributesResult` | [DBSnapshotAttributesResult](shapes-1.md#dbsnapshotattributesresult) |  |  |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBSnapshotAttributes`, lines 18769-18789 of the model file, verbatim): To describe the attribute names and values for a DB snapshot

```json
          {
            "title": "To describe the attribute names and values for a DB snapshot",
            "documentation": "The following example describes the attribute names and values for a DB snapshot.",
            "input": {
              "DBSnapshotIdentifier": "mydbsnapshot"
            },
            "output": {
              "DBSnapshotAttributesResult": {
                "DBSnapshotIdentifier": "mydbsnapshot",
                "DBSnapshotAttributes": [
                  {
                    "AttributeName": "restore",
                    "AttributeValues": [
                      "123456789012",
                      "210987654321"
                    ]
                  }
                ]
              }
            }
          }
```

### `DescribeDBSnapshotTenantDatabases`

- Describes the tenant databases that exist in a DB snapshot. This command only applies to RDS for Oracle DB instances in the multi-tenant configuration.<br>You can use this command to inspect the tenant databases within a snapshot before restoring it. You can't directly interact with the tenant databases in a DB snapshot. If you restore a snapshot that was taken from DB instance using the multi-tenant configuration, you restore all its tenant databases.
- HTTP: `POST /` with `Action=DescribeDBSnapshotTenantDatabases`
- CLI: `aws rds describe-db-snapshot-tenant-databases`
- boto3: `describe_db_snapshot_tenant_databases` (client `rds`)
- IAM actions: `rds:DescribeDBSnapshotTenantDatabases`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSnapshotTenantDatabases`, pageSize `MaxRecords`

Request (`DescribeDBSnapshotTenantDatabasesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The ID of the DB instance used to create the DB snapshots. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing `DBInstance`. |
| `DBSnapshotIdentifier` | string | no |  | The ID of a DB snapshot that contains the tenant databases to describe. This value is stored as a lowercase string.<br>Constraints:<br>- If you specify this parameter, the value must match the ID of an existing DB snapshot.<br>- If you specify an automatic snapshot, you must also specify `SnapshotType`. |
| `SnapshotType` | string | no |  | The type of DB snapshots to be returned. You can specify one of the following values:<br>- `automated` – All DB snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` – All DB snapshots that have been taken by my Amazon Web Services account.<br>- `shared` – All manual DB snapshots that have been shared to my Amazon Web Services account.<br>- `public` – All DB snapshots that have been marked as public.<br>- `awsbackup` – All DB snapshots managed by the Amazon Web Services Backup service. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more tenant databases to describe.<br>Supported filters:<br>- `tenant-db-name` - Tenant database names. The results list only includes information about the tenant databases that match these tenant DB names.<br>- `tenant-database-resource-id` - Tenant database resource identifiers. The results list only includes information about the tenant databases contained within the DB snapshots.<br>- `dbi-resource-id` - DB instance resource identifiers. The results list only includes information about snapshots containing tenant databases contained within the DB instances identified by these resource identifiers.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs).<br>- `db-snapshot-id` - Accepts DB snapshot identifiers.<br>- `snapshot-type` - Accepts types of DB snapshots. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBSnapshotTenantDatabases` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DbiResourceId` | string | no |  | A specific DB resource identifier to describe. |

Response (`DBSnapshotTenantDatabasesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSnapshotTenantDatabases` | list<[DBSnapshotTenantDatabase](shapes-3.md#dbsnapshottenantdatabase)> |  | A list of DB snapshot tenant databases. |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `DescribeDBSnapshots`

- Returns information about DB snapshots. This API action supports pagination.
- HTTP: `POST /` with `Action=DescribeDBSnapshots`
- CLI: `aws rds describe-db-snapshots`
- boto3: `describe_db_snapshots` (client `rds`)
- IAM actions: `rds:DescribeDBSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSnapshots`, pageSize `MaxRecords`

Request (`DescribeDBSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The ID of the DB instance to retrieve the list of DB snapshots for. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `DBSnapshotIdentifier` | string | no |  | A specific DB snapshot identifier to describe. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `SnapshotType` | string | no |  | The type of snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB snapshots that have been marked as public.<br>- `awsbackup` - Return the DB snapshots managed by the Amazon Web Services Backup service.<br>For information about Amazon Web Services Backup, see the [Amazon Web Services Backup Developer Guide.](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)<br>The `awsbackup` type does not apply to Aurora.<br>If you don't specify a `SnapshotType` value, then both automated and manual snapshots are returned. Shared and public DB snapshots are not included in the returned results by default. You can include shared snapshots with these results by enabling the `IncludeShared` parameter. You can include public snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don't apply for `SnapshotType` values of `manual` or `automated`. The `IncludePublic` parameter doesn't apply when `SnapshotType` is set to `shared`. The `IncludeShared` parameter doesn't apply when `SnapshotType` is set to `public`. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB snapshots to describe.<br>Supported filters:<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs).<br>- `db-snapshot-id` - Accepts DB snapshot identifiers.<br>- `dbi-resource-id` - Accepts identifiers of source DB instances.<br>- `snapshot-type` - Accepts types of DB snapshots.<br>- `engine` - Accepts names of database engines. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `IncludeShared` | boolean | no |  | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB snapshot from another Amazon Web Services account by using the `ModifyDBSnapshotAttribute` API action.<br>This setting doesn't apply to RDS Custom. |
| `IncludePublic` | boolean | no |  | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB snapshot as public by using the ModifyDBSnapshotAttribute API.<br>This setting doesn't apply to RDS Custom. |
| `DbiResourceId` | string | no |  | A specific DB resource ID to describe. |

Response (`DBSnapshotMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSnapshots` | list<[DBSnapshot](shapes-3.md#dbsnapshot)> |  | A list of `DBSnapshot` instances. |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBSnapshots`, lines 18910-18944 of the model file, verbatim): To describe a DB snapshot for a DB instance

```json
          {
            "title": "To describe a DB snapshot for a DB instance",
            "documentation": "The following example retrieves the details of a DB snapshot for a DB instance.",
            "input": {
              "DBSnapshotIdentifier": "mydbsnapshot"
            },
            "output": {
              "DBSnapshots": [
                {
                  "DBSnapshotIdentifier": "mydbsnapshot",
                  "DBInstanceIdentifier": "mysqldb",
                  "SnapshotCreateTime": "2018-02-08T22:28:08.598Z",
                  "Engine": "mysql",
                  "AllocatedStorage": 20,
                  "Status": "available",
                  "Port": 3306,
                  "AvailabilityZone": "us-east-1f",
                  "VpcId": "vpc-6594f31c",
                  "InstanceCreateTime": "2018-02-08T22:24:55.973Z",
                  "MasterUsername": "mysqladmin",
                  "EngineVersion": "5.6.37",
                  "LicenseModel": "general-public-license",
                  "SnapshotType": "manual",
                  "OptionGroupName": "default:mysql-5-6",
                  "PercentProgress": 100,
                  "StorageType": "gp2",
                  "Encrypted": false,
                  "DBSnapshotArn": "arn:aws:rds:us-east-1:123456789012:snapshot:mydbsnapshot",
                  "IAMDatabaseAuthenticationEnabled": false,
                  "ProcessorFeatures": [],
                  "DbiResourceId": "db-AKIAIOSFODNN7EXAMPLE"
                }
              ]
            }
          }
```

### `DescribeDBSubnetGroups`

- Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only the descriptions of the specified DBSubnetGroup.<br>For an overview of CIDR ranges, go to the [Wikipedia Tutorial](http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).
- HTTP: `POST /` with `Action=DescribeDBSubnetGroups`
- CLI: `aws rds describe-db-subnet-groups`
- boto3: `describe_db_subnet_groups` (client `rds`)
- IAM actions: `rds:DescribeDBSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSubnetGroups`, pageSize `MaxRecords`

Request (`DescribeDBSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group to return details for. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeDBSubnetGroups request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBSubnetGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSubnetGroups` | list<[DBSubnetGroup](shapes-3.md#dbsubnetgroup)> |  | A list of `DBSubnetGroup` instances. |

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBSubnetGroups`, lines 19166-19210 of the model file, verbatim): To describe a DB subnet group

```json
          {
            "title": "To describe a DB subnet group",
            "documentation": "The following example retrieves the details of the specified DB subnet group.",
            "output": {
              "DBSubnetGroups": [
                {
                  "DBSubnetGroupName": "mydbsubnetgroup",
                  "DBSubnetGroupDescription": "My DB Subnet Group",
                  "VpcId": "vpc-971c12ee",
                  "SubnetGroupStatus": "Complete",
                  "Subnets": [
                    {
                      "SubnetIdentifier": "subnet-d8c8e7f4",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1a"
                      },
                      "SubnetStatus": "Active"
                    },
                    {
                      "SubnetIdentifier": "subnet-718fdc7d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1f"
                      },
                      "SubnetStatus": "Active"
                    },
                    {
                      "SubnetIdentifier": "subnet-cbc8e7e7",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1a"
                      },
                      "SubnetStatus": "Active"
                    },
                    {
                      "SubnetIdentifier": "subnet-0ccde220",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1a"
                      },
                      "SubnetStatus": "Active"
                    }
                  ],
                  "DBSubnetGroupArn": "arn:aws:rds:us-east-1:123456789012:subgrp:mydbsubnetgroup"
                }
              ]
            }
          }
```

### `DescribeEngineDefaultClusterParameters`

- Returns the default engine and system parameter information for the cluster database engine.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=DescribeEngineDefaultClusterParameters`
- CLI: `aws rds describe-engine-default-cluster-parameters`
- boto3: `describe_engine_default_cluster_parameters` (client `rds`)
- IAM actions: `rds:DescribeEngineDefaultClusterParameters`
- Paginated: inputToken `Marker`, outputToken `EngineDefaults.Marker`, items `EngineDefaults.Parameters`, pageSize `MaxRecords`

Request (`DescribeEngineDefaultClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | yes |  | The name of the DB cluster parameter group family to return engine parameter information for. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeEngineDefaultClusterParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultClusterParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-2.md#enginedefaults) |  |  |

Example from the model (`smithy.api#examples` of `DescribeEngineDefaultClusterParameters`, lines 19264-19287 of the model file, verbatim): To describe the default engine and system parameter information for the Aurora database engine

```json
          {
            "title": "To describe the default engine and system parameter information for the Aurora database engine",
            "documentation": "The following example retrieves the details of the default engine and system parameter information for Aurora DB clusters with MySQL 5.7 compatibility.",
            "input": {
              "DBParameterGroupFamily": "aurora-mysql5.7"
            },
            "output": {
              "EngineDefaults": {
                "Parameters": [
                  {
                    "ParameterName": "aurora_load_from_s3_role",
                    "Description": "IAM role ARN used to load data from AWS S3",
                    "Source": "engine-default",
                    "ApplyType": "dynamic",
                    "DataType": "string",
                    "IsModifiable": true,
                    "SupportedEngineModes": [
                      "provisioned"
                    ]
                  }
                ]
              }
            }
          }
```

### `DescribeEngineDefaultParameters`

- Returns the default engine and system parameter information for the specified database engine.
- HTTP: `POST /` with `Action=DescribeEngineDefaultParameters`
- CLI: `aws rds describe-engine-default-parameters`
- boto3: `describe_engine_default_parameters` (client `rds`)
- IAM actions: `rds:DescribeEngineDefaultParameters`
- Paginated: inputToken `Marker`, outputToken `EngineDefaults.Marker`, items `EngineDefaults.Parameters`, pageSize `MaxRecords`

Request (`DescribeEngineDefaultParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | yes |  | The name of the DB parameter group family.<br>Valid Values:<br>- `aurora-mysql5.7`<br>- `aurora-mysql8.0`<br>- `aurora-postgresql10`<br>- `aurora-postgresql11`<br>- `aurora-postgresql12`<br>- `aurora-postgresql13`<br>- `aurora-postgresql14`<br>- `custom-oracle-ee-19`<br>- `custom-oracle-ee-cdb-19`<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb10.2`<br>- `mariadb10.3`<br>- `mariadb10.4`<br>- `mariadb10.5`<br>- `mariadb10.6`<br>- `mysql5.7`<br>- `mysql8.0`<br>- `oracle-ee-19`<br>- `oracle-ee-cdb-19`<br>- `oracle-ee-cdb-21`<br>- `oracle-se2-19`<br>- `oracle-se2-cdb-19`<br>- `oracle-se2-cdb-21`<br>- `postgres10`<br>- `postgres11`<br>- `postgres12`<br>- `postgres13`<br>- `postgres14`<br>- `sqlserver-ee-11.0`<br>- `sqlserver-ee-12.0`<br>- `sqlserver-ee-13.0`<br>- `sqlserver-ee-14.0`<br>- `sqlserver-ee-15.0`<br>- `sqlserver-ex-11.0`<br>- `sqlserver-ex-12.0`<br>- `sqlserver-ex-13.0`<br>- `sqlserver-ex-14.0`<br>- `sqlserver-ex-15.0`<br>- `sqlserver-se-11.0`<br>- `sqlserver-se-12.0`<br>- `sqlserver-se-13.0`<br>- `sqlserver-se-14.0`<br>- `sqlserver-se-15.0`<br>- `sqlserver-web-11.0`<br>- `sqlserver-web-12.0`<br>- `sqlserver-web-13.0`<br>- `sqlserver-web-14.0`<br>- `sqlserver-web-15.0` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more parameters to describe.<br>The only supported filter is `parameter-name`. The results list only includes information about the parameters with these names. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeEngineDefaultParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-2.md#enginedefaults) |  |  |

Example from the model (`smithy.api#examples` of `DescribeEngineDefaultParameters`, lines 19354-19375 of the model file, verbatim): To describe the default engine and system parameter information for the database engine

```json
          {
            "title": "To describe the default engine and system parameter information for the database engine",
            "documentation": "The following example retrieves details for the default engine and system parameter information for MySQL 5.7 DB instances.",
            "input": {
              "DBParameterGroupFamily": "mysql5.7"
            },
            "output": {
              "EngineDefaults": {
                "Parameters": [
                  {
                    "ParameterName": "allow-suspicious-udfs",
                    "Description": "Controls whether user-defined functions that have only an xxx symbol for the main function can be loaded",
                    "Source": "engine-default",
                    "ApplyType": "static",
                    "DataType": "boolean",
                    "AllowedValues": "0,1",
                    "IsModifiable": false
                  }
                ]
              }
            }
          }
```

### `DescribeEventCategories`

- Displays a list of categories for all event source types, or, if specified, for a specified source type. You can also see this list in the "Amazon RDS event categories and event messages" section of the [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Messages.html) or the [Amazon Aurora User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Events.Messages.html).
- HTTP: `POST /` with `Action=DescribeEventCategories`
- CLI: `aws rds describe-event-categories`
- boto3: `describe_event_categories` (client `rds`)
- IAM actions: `rds:DescribeEventCategories`

Request (`DescribeEventCategoriesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The type of source that is generating the events. For RDS Proxy events, specify `db-proxy`.<br>Valid Values: `db-instance` \| `db-cluster` \| `db-parameter-group` \| `db-security-group` \| `db-snapshot` \| `db-cluster-snapshot` \| `db-proxy` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |

Response (`EventCategoriesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventCategoriesMapList` | list<[EventCategoriesMap](shapes-1.md#eventcategoriesmap)> |  | A list of `EventCategoriesMap` data types. |

Example from the model (`smithy.api#examples` of `DescribeEventCategories`, lines 19442-19508 of the model file, verbatim): To describe event categories

```json
          {
            "title": "To describe event categories",
            "documentation": "The following example retrieves details about the event categories for all available event sources.",
            "input": {
              "SourceType": "",
              "Filters": []
            },
            "output": {
              "EventCategoriesMapList": [
                {
                  "SourceType": "db-instance",
                  "EventCategories": [
                    "deletion",
                    "read replica",
                    "failover",
                    "restoration",
                    "maintenance",
                    "low storage",
                    "configuration change",
                    "backup",
                    "creation",
                    "availability",
                    "recovery",
                    "failure",
                    "backtrack",
                    "notification"
                  ]
                },
                {
                  "SourceType": "db-security-group",
                  "EventCategories": [
                    "configuration change",
                    "failure"
                  ]
                },
                {
                  "SourceType": "db-parameter-group",
                  "EventCategories": [
                    "configuration change"
                  ]
                },
                {
                  "SourceType": "db-snapshot",
                  "EventCategories": [
                    "deletion",
                    "creation",
                    "restoration",
                    "notification"
                  ]
                },
                {
                  "SourceType": "db-cluster",
                  "EventCategories": [
                    "failover",
                    "failure",
                    "notification"
                  ]
                },
                {
                  "SourceType": "db-cluster-snapshot",
                  "EventCategories": [
                    "backup"
                  ]
                }
              ]
            }
          }
```

### `DescribeEventSubscriptions`

- Lists all the subscription descriptions for a customer account. The description for a subscription includes `SubscriptionName`, `SNSTopicARN`, `CustomerID`, `SourceType`, `SourceID`, `CreationTime`, and `Status`.<br>If you specify a `SubscriptionName`, lists the description for that subscription.
- HTTP: `POST /` with `Action=DescribeEventSubscriptions`
- CLI: `aws rds describe-event-subscriptions`
- boto3: `describe_event_subscriptions` (client `rds`)
- IAM actions: `rds:DescribeEventSubscriptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EventSubscriptionsList`, pageSize `MaxRecords`

Request (`DescribeEventSubscriptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | no |  | The name of the RDS event notification subscription you want to describe. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

Response (`EventSubscriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `EventSubscriptionsList` | list<[EventSubscription](shapes-1.md#eventsubscription)> |  | A list of EventSubscriptions data types. |

Errors: [`SubscriptionNotFoundFault`](shapes-3.md#subscriptionnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeEventSubscriptions`, lines 19549-19570 of the model file, verbatim): To describe event subscriptions

```json
          {
            "title": "To describe event subscriptions",
            "documentation": "This example describes all of the Amazon RDS event subscriptions for the current AWS account.",
            "output": {
              "EventSubscriptionsList": [
                {
                  "EventCategoriesList": [
                    "backup",
                    "recovery"
                  ],
                  "Enabled": true,
                  "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                  "Status": "creating",
                  "SourceType": "db-instance",
                  "CustomerAwsId": "123456789012",
                  "SubscriptionCreationTime": "2018-07-31 23:22:01.893",
                  "CustSubscriptionId": "my-instance-events",
                  "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `DescribeDBEngineVersions`: the model description of `Filters` says "deprecated" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
