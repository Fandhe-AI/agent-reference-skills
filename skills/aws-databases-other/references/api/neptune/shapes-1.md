---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune/service/2014-10-31/neptune-2014-10-31.json
---

# Amazon Neptune data types (neptune)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `neptune`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune/service/2014-10-31/neptune-2014-10-31.json#L1731-L1744 (shape `AvailabilityZone`, lines 1731-1744 of the model file, verbatim):

```json
    "com.amazonaws.neptune#AvailabilityZone": {
      "type": "structure",
      "members": {
        "Name": {
          "target": "com.amazonaws.neptune#String",
          "traits": {
            "smithy.api#documentation": "<p>The name of the availability zone.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies an Availability Zone.</p>"
      }
    },
```

## Options / Props

### ApplyMethod

- Kind: enum

| Value | Description |
|---|---|
| `immediate` |  |
| `pending-reboot` |  |

### AuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Specified CIDRIP or EC2 security group is not authorized for the specified DB security group.<br>Neptune may not also be authorized via IAM to perform necessary actions on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### AvailabilityZone

- Kind: structure
- Specifies an Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the availability zone. |

### CertificateNotFoundFault

- Kind: structure (error, client, HTTP 404)
- CertificateIdentifier does not refer to an existing certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### CharacterSet

- Kind: structure
- Specifies a character set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CharacterSetName` | string | no |  | The name of the character set. |
| `CharacterSetDescription` | string | no |  | The description of the character set. |

### CloudwatchLogsExportConfiguration

- Kind: structure
- The configuration setting for the log types to be enabled for export to CloudWatch Logs for a specific DB instance or DB cluster.<br>The `EnableLogTypes` and `DisableLogTypes` arrays determine which logs will be exported (or not exported) to CloudWatch Logs.<br>Valid log types are: `audit` (to publish audit logs) and `slowquery` (to publish slow-query logs). See [Publishing Neptune logs to Amazon CloudWatch logs](https://docs.aws.amazon.com/neptune/latest/userguide/cloudwatch-logs.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableLogTypes` | list<string> | no |  | The list of log types to enable. |
| `DisableLogTypes` | list<string> | no |  | The list of log types to disable. |

### ClusterPendingModifiedValues

- Kind: structure
- This data type is used as a response element in the `ModifyDBCluster` operation and contains changes that will be applied during the next maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PendingCloudwatchLogsExports` | [PendingCloudwatchLogsExports](shapes-1.md#pendingcloudwatchlogsexports) | no |  | This `PendingCloudwatchLogsExports` structure specifies pending changes to which CloudWatch logs are enabled and which are disabled. |
| `DBClusterIdentifier` | string | no |  | The DBClusterIdentifier value for the DB cluster. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | A value that indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `EngineVersion` | string | no |  | The database engine version. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `StorageType` | string | no |  | The pending change in storage type for the DB cluster. Valid Values:<br>- `standard` – ( the default ) Configures cost-effective database storage for applications with moderate to small I/O usage.<br>- `iopt1` – Enables [I/O-Optimized storage](https://docs.aws.amazon.com/neptune/latest/userguide/storage-types.html#provisioned-iops-storage) that's designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low I/O latency and consistent I/O throughput.<br>Neptune I/O-Optimized storage is only available starting with engine release 1.3.0.0. |
| `AllocatedStorage` | integer | no |  | The allocated storage size in gibibytes (GiB) for database engines. For Neptune, `AllocatedStorage` always returns 1, because Neptune DB cluster storage size isn't fixed, but instead automatically adjusts as needed. |
| `Iops` | integer | no |  | The Provisioned IOPS (I/O operations per second) value. This setting is only for Multi-AZ DB clusters. |
| `NetworkType` | string | no |  | The pending change in network type for the DB cluster.<br>Valid Values: `IPV4`, `DUAL` |

### DBCluster

- Kind: structure
- Contains the details of an Amazon Neptune DB cluster.<br>This data type is used as a response element in the DescribeDBClusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocatedStorage` | integer | no |  | `AllocatedStorage` always returns 1, because Neptune DB cluster storage size is not fixed, but instead automatically adjusts as needed. |
| `AvailabilityZones` | list<string> | no |  | Provides the list of EC2 Availability Zones that instances in the DB cluster can be created in. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the number of days for which automatic DB snapshots are retained. |
| `CharacterSetName` | string | no |  | Not supported by Neptune. |
| `DatabaseName` | string | no |  | Contains the name of the initial database of this DB cluster that was provided at create time, if one was specified when the DB cluster was created. This same name is returned for the life of the DB cluster. |
| `DBClusterIdentifier` | string | no |  | Contains a user-supplied DB cluster identifier. This identifier is the unique key that identifies a DB cluster. |
| `DBClusterParameterGroup` | string | no |  | Specifies the name of the DB cluster parameter group for the DB cluster. |
| `DBSubnetGroup` | string | no |  | Specifies information on the subnet group associated with the DB cluster, including the name, description, and subnets in the subnet group. |
| `Status` | string | no |  | Specifies the current state of this DB cluster. |
| `PercentProgress` | string | no |  | Specifies the progress of the operation as a percentage. |
| `EarliestRestorableTime` | timestamp | no |  | Specifies the earliest time to which a database can be restored with point-in-time restore. |
| `Endpoint` | string | no |  | Specifies the connection endpoint for the primary instance of the DB cluster. |
| `ReaderEndpoint` | string | no |  | The reader endpoint for the DB cluster. The reader endpoint for a DB cluster load-balances connections across the Read Replicas that are available in a DB cluster. As clients request new connections to the reader endpoint, Neptune distributes the connection requests among the Read Replicas in the DB cluster. This functionality can help balance your read workload across multiple Read Replicas in your DB cluster.<br>If a failover occurs, and the Read Replica that you are connected to is promoted to be the primary instance, your connection is dropped. To continue sending your read workload to other Read Replicas in the cluster, you can then reconnect to the reader endpoint. |
| `MultiAZ` | boolean | no |  | Specifies whether the DB cluster has instances in multiple Availability Zones. |
| `Engine` | string | no |  | Provides the name of the database engine to be used for this DB cluster. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `LatestRestorableTime` | timestamp | no |  | Specifies the latest time to which a database can be restored with point-in-time restore. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `MasterUsername` | string | no |  | Not supported by Neptune. |
| `DBClusterOptionGroupMemberships` | list<[DBClusterOptionGroupStatus](shapes-1.md#dbclusteroptiongroupstatus)> | no |  | Not supported by Neptune. |
| `PreferredBackupWindow` | string | no |  | Specifies the daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `ReplicationSourceIdentifier` | string | no |  | Not supported by Neptune. |
| `ReadReplicaIdentifiers` | list<string> | no |  | Contains one or more identifiers of the Read Replicas associated with this DB cluster. |
| `DBClusterMembers` | list<[DBClusterMember](shapes-1.md#dbclustermember)> | no |  | Provides the list of instances that make up the DB cluster. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-1.md#vpcsecuritygroupmembership)> | no |  | Provides a list of VPC security groups that the DB cluster belongs to. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is true, the Amazon KMS key identifier for the encrypted DB cluster. |
| `DbClusterResourceId` | string | no |  | The Amazon Region-unique, immutable identifier for the DB cluster. This identifier is found in Amazon CloudTrail log entries whenever the Amazon KMS key for the DB cluster is accessed. |
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster. |
| `AssociatedRoles` | list<[DBClusterRole](shapes-1.md#dbclusterrole)> | no |  | Provides a list of the Amazon Identity and Access Management (IAM) roles that are associated with the DB cluster. IAM roles that are associated with a DB cluster grant permission for the DB cluster to access other Amazon services on your behalf. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | True if mapping of Amazon Identity and Access Management (IAM) accounts to database accounts is enabled, and otherwise false. |
| `CloneGroupId` | string | no |  | Identifies the clone group to which the DB cluster is associated. |
| `ClusterCreateTime` | timestamp | no |  | Specifies the time when the DB cluster was created, in Universal Coordinated Time (UTC). |
| `CopyTagsToSnapshot` | boolean | no |  | If set to `true`, tags are copied to any snapshot of the DB cluster that is created. |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of the log types that this DB cluster is configured to export to CloudWatch Logs. Valid log types are: `audit` (to publish audit logs to CloudWatch) and slowquery (to publish slow-query logs to CloudWatch). See [Publishing Neptune logs to Amazon CloudWatch logs](https://docs.aws.amazon.com/neptune/latest/userguide/cloudwatch-logs.html). |
| `PendingModifiedValues` | [ClusterPendingModifiedValues](shapes-1.md#clusterpendingmodifiedvalues) | no |  | This data type is used as a response element in the `ModifyDBCluster` operation and contains changes that will be applied during the next maintenance window. |
| `DeletionProtection` | boolean | no |  | Indicates whether or not the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. |
| `CrossAccountClone` | boolean | no |  | If set to `true`, the DB cluster can be cloned across accounts. |
| `AutomaticRestartTime` | timestamp | no |  | Time at which the DB cluster will be automatically restarted. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfigurationInfo](shapes-1.md#serverlessv2scalingconfigurationinfo) | no |  | Shows the scaling configuration for a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `ServerlessV2PlatformVersion` | string | no |  | The serverless platform version used by the Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a global database. |
| `IOOptimizedNextAllowedModificationTime` | timestamp | no |  | The next time you can modify the DB cluster to use the `iopt1` storage type. |
| `StorageType` | string | no |  | The storage type used by the DB cluster.<br>Valid Values:<br>- `standard` – ( the default ) Provides cost-effective database storage for applications with moderate to small I/O usage.<br>- `iopt1` – Enables [I/O-Optimized storage](https://docs.aws.amazon.com/neptune/latest/userguide/storage-types.html#provisioned-iops-storage) that's designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low I/O latency and consistent I/O throughput.<br>Neptune I/O-Optimized storage is only available starting with engine release 1.3.0.0. |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4` – The DB cluster uses only IPv4 addresses for communication.<br>- `DUAL` – The DB cluster uses both IPv4 and IPv6 addresses for communication. |

### DBClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- User already has a DB cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterEndpoint

- Kind: structure
- This data type represents the information you need to connect to an Amazon Neptune DB cluster. This data type is used as a response element in the following actions:<br>- `CreateDBClusterEndpoint`<br>- `DescribeDBClusterEndpoints`<br>- `ModifyDBClusterEndpoint`<br>- `DeleteDBClusterEndpoint`<br>For the data structure that represents Amazon Neptune DB instance endpoints, see `Endpoint`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | no |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string | no |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string | no |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string | no |  | The DNS address of the endpoint. |
| `Status` | string | no |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that cannot be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string | no |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string | no |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string | no |  | The Amazon Resource Name (ARN) for the endpoint. |

### DBClusterEndpointAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified custom endpoint cannot be created because it already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterEndpointNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified custom endpoint doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterEndpointQuotaExceededFault

- Kind: structure (error, client, HTTP 403)
- The cluster already has the maximum number of custom endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterMember

- Kind: structure
- Contains information about an instance that is part of a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | Specifies the instance identifier for this member of the DB cluster. |
| `IsClusterWriter` | boolean | no |  | Value that is `true` if the cluster member is the primary instance for the DB cluster and `false` otherwise. |
| `DBClusterParameterGroupStatus` | string | no |  | Specifies the status of the DB cluster parameter group for this member of the DB cluster. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which a Read Replica is promoted to the primary instance after a failure of the existing primary instance. |

### DBClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBClusterIdentifier does not refer to an existing DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterOptionGroupStatus

- Kind: structure
- Not supported by Neptune.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterOptionGroupName` | string | no |  | Not supported by Neptune. |
| `Status` | string | no |  | Not supported by Neptune. |

### DBClusterParameterGroup

- Kind: structure
- Contains the details of an Amazon Neptune DB cluster parameter group.<br>This data type is used as a response element in the DescribeDBClusterParameterGroups action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | Provides the name of the DB cluster parameter group. |
| `DBParameterGroupFamily` | string | no |  | Provides the name of the DB parameter group family that this DB cluster parameter group is compatible with. |
| `Description` | string | no |  | Provides the customer-specified description for this DB cluster parameter group. |
| `DBClusterParameterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster parameter group. |

### DBClusterParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBClusterParameterGroupName does not refer to an existing DB Cluster parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 403)
- User attempted to create a new DB cluster and the user has already reached the maximum allowed DB cluster quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterRole

- Kind: structure
- Describes an Amazon Identity and Access Management (IAM) role that is associated with a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that is associated with the DB cluster. |
| `Status` | string | no |  | Describes the state of association between the IAM role and the DB cluster. The Status property returns one of the following values:<br>- `ACTIVE` - the IAM role ARN is associated with the DB cluster and can be used to access other Amazon services on your behalf.<br>- `PENDING` - the IAM role ARN is being associated with the DB cluster.<br>- `INVALID` - the IAM role ARN is associated with the DB cluster, but the DB cluster is unable to assume the IAM role in order to access other Amazon services on your behalf. |
| `FeatureName` | string | no |  | The name of the feature associated with the Amazon Identity and Access Management (IAM) role. For the list of supported feature names, see DescribeDBEngineVersions. |

### DBClusterRoleAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified IAM role Amazon Resource Name (ARN) is already associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterRoleNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified IAM role Amazon Resource Name (ARN) is not associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterRoleQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of IAM roles that can be associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterSnapshot

- Kind: structure
- Contains the details for an Amazon Neptune DB cluster snapshot<br>This data type is used as a response element in the DescribeDBClusterSnapshots action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of EC2 Availability Zones that instances in the DB cluster snapshot can be restored in. |
| `DBClusterSnapshotIdentifier` | string | no |  | Specifies the identifier for a DB cluster snapshot. Must match the identifier of an existing snapshot.<br>After you restore a DB cluster using a `DBClusterSnapshotIdentifier`, you must specify the same `DBClusterSnapshotIdentifier` for any future updates to the DB cluster. When you specify this property for an update, the DB cluster is not restored from the snapshot again, and the data in the database is not changed.<br>However, if you don't specify the `DBClusterSnapshotIdentifier`, an empty DB cluster is created, and the original DB cluster is deleted. If you specify a property that is different from the previous snapshot restore property, the DB cluster is restored from the snapshot specified by the `DBClusterSnapshotIdentifier`, and the original DB cluster is deleted. |
| `DBClusterIdentifier` | string | no |  | Specifies the DB cluster identifier of the DB cluster that this DB cluster snapshot was created from. |
| `SnapshotCreateTime` | timestamp | no |  | Provides the time when the snapshot was taken, in Universal Coordinated Time (UTC). |
| `Engine` | string | no |  | Specifies the name of the database engine. |
| `AllocatedStorage` | integer | no |  | Specifies the allocated storage size in gibibytes (GiB). |
| `Status` | string | no |  | Specifies the status of this DB cluster snapshot. |
| `Port` | integer | no |  | Specifies the port that the DB cluster was listening on at the time of the snapshot. |
| `VpcId` | string | no |  | Provides the VPC ID associated with the DB cluster snapshot. |
| `ClusterCreateTime` | timestamp | no |  | Specifies the time when the DB cluster was created, in Universal Coordinated Time (UTC). |
| `MasterUsername` | string | no |  | Not supported by Neptune. |
| `EngineVersion` | string | no |  | Provides the version of the database engine for this DB cluster snapshot. |
| `LicenseModel` | string | no |  | Provides the license model information for this DB cluster snapshot. |
| `SnapshotType` | string | no |  | Provides the type of the DB cluster snapshot. |
| `PercentProgress` | integer | no |  | Specifies the percentage of the estimated data that has been transferred. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster snapshot is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is true, the Amazon KMS key identifier for the encrypted DB cluster snapshot. |
| `DBClusterSnapshotArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster snapshot. |
| `SourceDBClusterSnapshotArn` | string | no |  | If the DB cluster snapshot was copied from a source DB cluster snapshot, the Amazon Resource Name (ARN) for the source DB cluster snapshot, otherwise, a null value. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | True if mapping of Amazon Identity and Access Management (IAM) accounts to database accounts is enabled, and otherwise false. |
| `StorageType` | string | no |  | The storage type associated with the DB cluster snapshot. |

### DBClusterSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- User already has a DB cluster snapshot with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBClusterSnapshotAttribute

- Kind: structure
- Contains the name and values of a manual DB cluster snapshot attribute.<br>Manual DB cluster snapshot attributes are used to authorize other Amazon accounts to restore a manual DB cluster snapshot. For more information, see the ModifyDBClusterSnapshotAttribute API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the manual DB cluster snapshot attribute.<br>The attribute named `restore` refers to the list of Amazon accounts that have permission to copy or restore the manual DB cluster snapshot. For more information, see the ModifyDBClusterSnapshotAttribute API action. |
| `AttributeValues` | list<string> | no |  | The value(s) for the manual DB cluster snapshot attribute.<br>If the `AttributeName` field is set to `restore`, then this element returns a list of IDs of the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot. If a value of `all` is in the list, then the manual DB cluster snapshot is public and available for any Amazon account to copy or restore. |

### DBClusterSnapshotAttributesResult

- Kind: structure
- Contains the results of a successful call to the DescribeDBClusterSnapshotAttributes API action.<br>Manual DB cluster snapshot attributes are used to authorize other Amazon accounts to copy or restore a manual DB cluster snapshot. For more information, see the ModifyDBClusterSnapshotAttribute API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier of the manual DB cluster snapshot that the attributes apply to. |
| `DBClusterSnapshotAttributes` | list<[DBClusterSnapshotAttribute](shapes-1.md#dbclustersnapshotattribute)> | no |  | The list of attributes and values for the manual DB cluster snapshot. |

### DBClusterSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBClusterSnapshotIdentifier does not refer to an existing DB cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBEngineVersion

- Kind: structure
- This data type is used as a response element in the action DescribeDBEngineVersions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the database engine. |
| `EngineVersion` | string | no |  | The version number of the database engine. |
| `DBParameterGroupFamily` | string | no |  | The name of the DB parameter group family for the database engine. |
| `DBEngineDescription` | string | no |  | The description of the database engine. |
| `DBEngineVersionDescription` | string | no |  | The description of the database engine version. |
| `DefaultCharacterSet` | [CharacterSet](shapes-1.md#characterset) | no |  | (Not supported by Neptune) |
| `SupportedCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> | no |  | (Not supported by Neptune) |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-1.md#upgradetarget)> | no |  | A list of engine versions that this database engine version can be upgraded to. |
| `SupportedTimezones` | list<[Timezone](shapes-1.md#timezone)> | no |  | A list of the time zones supported by this engine for the `Timezone` parameter of the `CreateDBInstance` action. |
| `ExportableLogTypes` | list<string> | no |  | The types of logs that the database engine has available for export to CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean | no |  | A value that indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs. |
| `SupportsReadReplica` | boolean | no |  | Indicates whether the database engine version supports read replicas. |
| `SupportsGlobalDatabases` | boolean | no |  | A value that indicates whether you can use Aurora global databases with a specific DB engine version. |

### DBInstance

- Kind: structure
- Contains the details of an Amazon Neptune DB instance.<br>This data type is used as a response element in the DescribeDBInstances action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | Contains a user-supplied database identifier. This identifier is the unique key that identifies a DB instance. |
| `DBInstanceClass` | string | no |  | Contains the name of the compute and memory capacity class of the DB instance. |
| `Engine` | string | no |  | Provides the name of the database engine to be used for this DB instance. |
| `DBInstanceStatus` | string | no |  | Specifies the current state of this database. |
| `MasterUsername` | string | no |  | Not supported by Neptune. |
| `DBName` | string | no |  | The database name. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | Specifies the connection endpoint. |
| `AllocatedStorage` | integer | no |  | Not supported by Neptune. |
| `InstanceCreateTime` | timestamp | no |  | Provides the date and time the DB instance was created. |
| `PreferredBackupWindow` | string | no |  | Specifies the daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the number of days for which automatic DB snapshots are retained. |
| `DBSecurityGroups` | list<[DBSecurityGroupMembership](shapes-1.md#dbsecuritygroupmembership)> | no |  | Provides List of DB security group elements containing only `DBSecurityGroup.Name` and `DBSecurityGroup.Status` subelements. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-1.md#vpcsecuritygroupmembership)> | no |  | Provides a list of VPC security group elements that the DB instance belongs to. |
| `DBParameterGroups` | list<[DBParameterGroupStatus](shapes-1.md#dbparametergroupstatus)> | no |  | Provides the list of DB parameter groups applied to this DB instance. |
| `AvailabilityZone` | string | no |  | Specifies the name of the Availability Zone the DB instance is located in. |
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) | no |  | Specifies information on the subnet group associated with the DB instance, including the name, description, and subnets in the subnet group. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `PendingModifiedValues` | [PendingModifiedValues](shapes-1.md#pendingmodifiedvalues) | no |  | Specifies that changes to the DB instance are pending. This element is only included when changes are pending. Specific changes are identified by subelements. |
| `LatestRestorableTime` | timestamp | no |  | Specifies the latest time to which a database can be restored with point-in-time restore. |
| `MultiAZ` | boolean | no |  | Specifies if the DB instance is a Multi-AZ deployment. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates that minor version patches are applied automatically. |
| `ReadReplicaSourceDBInstanceIdentifier` | string | no |  | Contains the identifier of the source DB instance if this DB instance is a Read Replica. |
| `ReadReplicaDBInstanceIdentifiers` | list<string> | no |  | Contains one or more identifiers of the Read Replicas associated with this DB instance. |
| `ReadReplicaDBClusterIdentifiers` | list<string> | no |  | Contains one or more identifiers of DB clusters that are Read Replicas of this DB instance. |
| `LicenseModel` | string | no |  | License model information for this DB instance. |
| `Iops` | integer | no |  | Specifies the Provisioned IOPS (I/O operations per second) value. |
| `OptionGroupMemberships` | list<[OptionGroupMembership](shapes-1.md#optiongroupmembership)> | no |  | (Not supported by Neptune) |
| `CharacterSetName` | string | no |  | (Not supported by Neptune) |
| `SecondaryAvailabilityZone` | string | no |  | If present, specifies the name of the secondary Availability Zone for a DB instance with multi-AZ support. |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB instance is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address. |
| `StatusInfos` | list<[DBInstanceStatusInfo](shapes-1.md#dbinstancestatusinfo)> | no |  | The status of a Read Replica. If the instance is not a Read Replica, this is blank. |
| `StorageType` | string | no |  | Specifies the storage type associated with the DB instance. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which the instance is associated for TDE encryption. |
| `DbInstancePort` | integer | no |  | Specifies the port that the DB instance listens on. If the DB instance is part of a DB cluster, this can be a different port than the DB cluster port. |
| `DBClusterIdentifier` | string | no |  | If the DB instance is a member of a DB cluster, contains the name of the DB cluster that the DB instance is a member of. |
| `StorageEncrypted` | boolean | no |  | Not supported: The encryption for DB instances is managed by the DB cluster. |
| `KmsKeyId` | string | no |  | Not supported: The encryption for DB instances is managed by the DB cluster. |
| `DbiResourceId` | string | no |  | The Amazon Region-unique, immutable identifier for the DB instance. This identifier is found in Amazon CloudTrail log entries whenever the Amazon KMS key for the DB instance is accessed. |
| `CACertificateIdentifier` | string | no |  | The identifier of the CA certificate for this DB instance. |
| `DomainMemberships` | list<[DomainMembership](shapes-1.md#domainmembership)> | no |  | Not supported |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether tags are copied from the DB instance to snapshots of the DB instance. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. |
| `EnhancedMonitoringResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log stream that receives the Enhanced Monitoring metrics data for the DB instance. |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits Neptune to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which a Read Replica is promoted to the primary instance after a failure of the existing primary instance. |
| `DBInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the DB instance. |
| `Timezone` | string | no |  | Not supported. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | True if Amazon Identity and Access Management (IAM) authentication is enabled, and otherwise false. |
| `PerformanceInsightsEnabled` | boolean | no |  | (Not supported by Neptune) |
| `PerformanceInsightsKMSKeyId` | string | no |  | (Not supported by Neptune) |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of log types that this DB instance is configured to export to CloudWatch Logs. |
| `DeletionProtection` | boolean | no |  | Indicates whether or not the DB instance has deletion protection enabled. The instance can't be deleted when deletion protection is enabled. See [Deleting a DB Instance](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-instances-delete.html). |
| `NetworkType` | string | no |  | The network type of the DB instance. Inherited from the DB cluster.<br>Valid Values: `IPV4`, `DUAL` |

### DBInstanceAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- User already has a DB instance with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBInstanceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBInstanceIdentifier does not refer to an existing DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBInstanceStatusInfo

- Kind: structure
- Provides a list of status information for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | string | no |  | This value is currently "read replication." |
| `Normal` | boolean | no |  | Boolean value that is true if the instance is operating normally, or false if the instance is in an error state. |
| `Status` | string | no |  | Status of the DB instance. For a StatusType of read replica, the values can be replicating, error, stopped, or terminated. |
| `Message` | string | no |  | Details of the error if there is an error for the instance. If the instance is not in an error state, this value is blank. |

### DBParameterGroup

- Kind: structure
- Contains the details of an Amazon Neptune DB parameter group.<br>This data type is used as a response element in the DescribeDBParameterGroups action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | Provides the name of the DB parameter group. |
| `DBParameterGroupFamily` | string | no |  | Provides the name of the DB parameter group family that this DB parameter group is compatible with. |
| `Description` | string | no |  | Provides the customer-specified description for this DB parameter group. |
| `DBParameterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB parameter group. |

### DBParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A DB parameter group with the same name exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBParameterGroupName does not refer to an existing DB parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed number of DB parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBParameterGroupStatus

- Kind: structure
- The status of the DB parameter group.<br>This data type is used as a response element in the following actions:<br>- CreateDBInstance<br>- DeleteDBInstance<br>- ModifyDBInstance<br>- RebootDBInstance

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group. |
| `ParameterApplyStatus` | string | no |  | The status of parameter updates. |

### DBSecurityGroupMembership

- Kind: structure
- Specifies membership in a designated DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | no |  | The name of the DB security group. |
| `Status` | string | no |  | The status of the DB security group. |

### DBSecurityGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBSecurityGroupName does not refer to an existing DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- DBSnapshotIdentifier is already used by an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBSnapshotIdentifier does not refer to an existing DB snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSubnetGroup

- Kind: structure
- Contains the details of an Amazon Neptune DB subnet group.<br>This data type is used as a response element in the DescribeDBSubnetGroups action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group. |
| `DBSubnetGroupDescription` | string | no |  | Provides the description of the DB subnet group. |
| `VpcId` | string | no |  | Provides the VpcId of the DB subnet group. |
| `SubnetGroupStatus` | string | no |  | Provides the status of the DB subnet group. |
| `Subnets` | list<[Subnet](shapes-1.md#subnet)> | no |  | Contains a list of Subnet elements. |
| `DBSubnetGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB subnet group. |
| `SupportedNetworkTypes` | list<string> | no |  | The network types supported by the DB subnet group.<br>Valid network types include `IPV4` and `DUAL`. A DB subnet group supports `DUAL` if all subnets in the group have both IPv4 and IPv6 CIDRs. |

### DBSubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- DBSubnetGroupName is already used by an existing DB subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSubnetGroupDoesNotCoverEnoughAZs

- Kind: structure (error, client, HTTP 400)
- Subnets in the DB subnet group should cover at least two Availability Zones unless there is only one Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- DBSubnetGroupName does not refer to an existing DB subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed number of DB subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBSubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed number of subnets in a DB subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DBUpgradeDependencyFailureFault

- Kind: structure (error, client, HTTP 400)
- The DB upgrade failed because a resource the DB depends on could not be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DomainMembership

- Kind: structure
- An Active Directory Domain membership record associated with a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | The identifier of the Active Directory Domain. |
| `Status` | string | no |  | The status of the DB instance's Active Directory Domain membership, such as joined, pending-join, failed etc). |
| `FQDN` | string | no |  | The fully qualified domain name of the Active Directory Domain. |
| `IAMRoleName` | string | no |  | The name of the IAM role to be used when making API calls to the Directory Service. |

### DomainNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Domain does not refer to an existing Active Directory Domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### DoubleRange

- Kind: structure
- A range of double values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | double | no |  | The minimum value in the range. |
| `To` | double | no |  | The maximum value in the range. |

### Endpoint

- Kind: structure
- Specifies a connection endpoint.<br>For the data structure that represents Amazon Neptune DB cluster endpoints, see `DBClusterEndpoint`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | Specifies the DNS address of the DB instance. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |

### EngineDefaults

- Kind: structure
- Contains the result of a successful invocation of the DescribeEngineDefaultParameters action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | no |  | Specifies the name of the DB parameter group family that the engine default parameters apply to. |
| `Marker` | string | no |  | An optional pagination token provided by a previous EngineDefaults request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | Contains a list of engine default parameters. |

### Event

- Kind: structure
- This data type is used as a response element in the DescribeEvents action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | Provides the identifier for the source of the event. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies the source type for this event. |
| `Message` | string | no |  | Provides the text of this event. |
| `EventCategories` | list<string> | no |  | Specifies the category for the event. |
| `Date` | timestamp | no |  | Specifies the date and time of the event. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) for the event. |

### EventCategoriesMap

- Kind: structure
- Contains the results of a successful invocation of the DescribeEventCategories action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The source type that the returned categories belong to |
| `EventCategories` | list<string> | no |  | The event categories for the specified source type |

### EventSubscription

- Kind: structure
- Contains the results of a successful invocation of the DescribeEventSubscriptions action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerAwsId` | string | no |  | The Amazon customer account associated with the event notification subscription. |
| `CustSubscriptionId` | string | no |  | The event notification subscription Id. |
| `SnsTopicArn` | string | no |  | The topic ARN of the event notification subscription. |
| `Status` | string | no |  | The status of the event notification subscription.<br>Constraints:<br>Can be one of the following: creating \| modifying \| deleting \| active \| no-permission \| topic-not-exist<br>The status "no-permission" indicates that Neptune no longer has permission to post to the SNS topic. The status "topic-not-exist" indicates that the topic was deleted after the subscription was created. |
| `SubscriptionCreationTime` | string | no |  | The time the event notification subscription was created. |
| `SourceType` | string | no |  | The source type for the event notification subscription. |
| `SourceIdsList` | list<string> | no |  | A list of source IDs for the event notification subscription. |
| `EventCategoriesList` | list<string> | no |  | A list of event categories for the event notification subscription. |
| `Enabled` | boolean | no |  | A Boolean value indicating if the subscription is enabled. True indicates the subscription is enabled. |
| `EventSubscriptionArn` | string | no |  | The Amazon Resource Name (ARN) for the event subscription. |

### EventSubscriptionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the number of events you can subscribe to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### FailoverState

- Kind: structure
- Contains the state of scheduled or in-process operations on a global cluster (Neptune global database). This data type is empty unless a switchover or failover operation is scheduled or is in progress on the Neptune global database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FailoverStatus](shapes-1.md#failoverstatus) | no |  | The current status of the global cluster. Possible values are as follows:<br>- pending  The service received a request to switch over or fail over the global cluster. The global cluster's primary DB cluster and the specified secondary DB cluster are being verified before the operation starts.<br>- failing-over  Neptune is promoting the chosen secondary Neptune DB cluster to become the new primary DB cluster to fail over the global cluster.<br>- cancelling  The request to switch over or fail over the global cluster was cancelled and the primary Neptune DB cluster and the selected secondary Neptune DB cluster are returning to their previous states.<br>- switching-over  This status covers the range of Neptune internal operations that take place during the switchover process, such as demoting the primary Neptune DB cluster, promoting the secondary Neptune DB cluster, and synchronizing replicas. |
| `FromDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Neptune DB cluster that is currently being demoted, and which is associated with this state. |
| `ToDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Neptune DB cluster that is currently being promoted, and which is associated with this state. |
| `IsDataLossAllowed` | boolean | no |  | Indicates whether the operation is a global switchover or a global failover. If data loss is allowed, then the operation is a global failover. Otherwise, it's a switchover. |

### FailoverStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `failing-over` |  |
| `cancelling` |  |

### Filter

- Kind: structure
- This type is not currently supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | This parameter is not currently supported. |
| `Values` | list<string> | yes |  | This parameter is not currently supported. |

### GlobalCluster

- Kind: structure
- Contains the details of an Amazon Neptune global database.<br>This data type is used as a response element for the CreateGlobalCluster, DescribeGlobalClusters, ModifyGlobalCluster, DeleteGlobalCluster, FailoverGlobalCluster, and RemoveFromGlobalCluster actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a global database. |
| `GlobalClusterResourceId` | string | no |  | An immutable identifier for the global database that is unique within all regions. This identifier is found in CloudTrail log entries whenever the KMS key for the DB cluster is accessed. |
| `GlobalClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the global database. |
| `Status` | string | no |  | Specifies the current state of this global database. |
| `Engine` | string | no |  | The Neptune database engine used by the global database (`"neptune"`). |
| `EngineVersion` | string | no |  | The Neptune engine version used by the global database. |
| `DatabaseName` | string | no |  | The default database name within the new global database cluster. |
| `StorageEncrypted` | boolean | no |  | The storage encryption setting for the global database. |
| `DeletionProtection` | boolean | no |  | The deletion protection setting for the global database. |
| `GlobalClusterMembers` | list<[GlobalClusterMember](shapes-1.md#globalclustermember)> | no |  | A list of cluster ARNs and instance ARNs for all the DB clusters that are part of the global database. |
| `FailoverState` | [FailoverState](shapes-1.md#failoverstate) | no |  | A data object containing all properties for the current state of an in-process or pending switchover or failover process for this global cluster (Neptune global database). This object is empty unless the `SwitchoverGlobalCluster` or `FailoverGlobalCluster` operation was called on this global cluster. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no |  | A list of global cluster tags. |

### GlobalClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The `GlobalClusterIdentifier` already exists. Choose a new global database identifier (unique name) to create a new global database cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### GlobalClusterMember

- Kind: structure
- A data structure with information about any primary and secondary clusters associated with an Neptune global database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for each Neptune cluster. |
| `Readers` | list<string> | no |  | The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the Neptune global database. |
| `IsWriter` | boolean | no |  | Specifies whether the Neptune cluster is the primary cluster (that is, has read-write capability) for the Neptune global database with which it is associated. |

### GlobalClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The `GlobalClusterIdentifier` doesn't refer to an existing global database cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### GlobalClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of global database clusters for this account is already at the maximum allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InstanceQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed number of DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InsufficientDBClusterCapacityFault

- Kind: structure (error, client, HTTP 403)
- The DB cluster does not have enough capacity for the current operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InsufficientDBInstanceCapacityFault

- Kind: structure (error, client, HTTP 400)
- Specified DB instance class is not available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InsufficientStorageClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- There is insufficient storage available for the current action. You may be able to resolve this error by updating your subnet group to use different Availability Zones that have more storage available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBClusterEndpointStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation cannot be performed on the endpoint while the endpoint is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBClusterSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The supplied value is not a valid DB cluster snapshot state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster is not in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBInstanceStateFault

- Kind: structure (error, client, HTTP 400)
- The specified DB instance is not in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB parameter group is in use or is in an invalid state. If you are attempting to delete the parameter group, you cannot delete it when the parameter group is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBSecurityGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the DB security group does not allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the DB snapshot does not allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBSubnetGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB subnet group cannot be deleted because it is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidDBSubnetStateFault

- Kind: structure (error, client, HTTP 400)
- The DB subnet is not in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidEventSubscriptionStateFault

- Kind: structure (error, client, HTTP 400)
- The event subscription is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidGlobalClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The global cluster is in an invalid state and can't perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidRestoreFault

- Kind: structure (error, client, HTTP 400)
- Cannot restore from vpc backup to non-vpc DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- The requested subnet is invalid, or multiple subnets were requested that are not all in a common VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- DB subnet group does not cover all Availability Zones after it is created because users' change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### KMSKeyNotAccessibleFault

- Kind: structure (error, client, HTTP 400)
- Error accessing KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### NetworkTypeNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- The specified NetworkType is not supported for the DB cluster, DB subnet group, or orderable DB instance option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### OptionGroupMembership

- Kind: structure
- Not supported by Neptune.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | no |  | Not supported by Neptune. |
| `Status` | string | no |  | Not supported by Neptune. |

### OptionGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The designated option group could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### OrderableDBInstanceOption

- Kind: structure
- Contains a list of available options for a DB instance.<br>This data type is used as a response element in the DescribeOrderableDBInstanceOptions action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The engine type of a DB instance. |
| `EngineVersion` | string | no |  | The engine version of a DB instance. |
| `DBInstanceClass` | string | no |  | The DB instance class for a DB instance. |
| `LicenseModel` | string | no |  | The license model for a DB instance. |
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | A list of Availability Zones for a DB instance. |
| `MultiAZCapable` | boolean | no |  | Indicates whether a DB instance is Multi-AZ capable. |
| `ReadReplicaCapable` | boolean | no |  | Indicates whether a DB instance can have a Read Replica. |
| `Vpc` | boolean | no |  | Indicates whether a DB instance is in a VPC. |
| `SupportsStorageEncryption` | boolean | no |  | Indicates whether a DB instance supports encrypted storage. |
| `StorageType` | string | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `SupportsIops` | boolean | no |  | Indicates whether a DB instance supports provisioned IOPS. |
| `SupportsEnhancedMonitoring` | boolean | no |  | Indicates whether a DB instance supports Enhanced Monitoring at intervals from 1 to 60 seconds. |
| `SupportsIAMDatabaseAuthentication` | boolean | no |  | Indicates whether a DB instance supports IAM database authentication. |
| `SupportsPerformanceInsights` | boolean | no |  | (Not supported by Neptune) |
| `MinStorageSize` | integer | no |  | Minimum storage size for a DB instance. |
| `MaxStorageSize` | integer | no |  | Maximum storage size for a DB instance. |
| `MinIopsPerDbInstance` | integer | no |  | Minimum total provisioned IOPS for a DB instance. |
| `MaxIopsPerDbInstance` | integer | no |  | Maximum total provisioned IOPS for a DB instance. |
| `MinIopsPerGib` | double | no |  | Minimum provisioned IOPS per GiB for a DB instance. |
| `MaxIopsPerGib` | double | no |  | Maximum provisioned IOPS per GiB for a DB instance. |
| `SupportsGlobalDatabases` | boolean | no |  | A value that indicates whether you can use Neptune global databases with a specific combination of other DB engine attributes. |
| `SupportedNetworkTypes` | list<string> | no |  | The network types supported by the orderable DB instance option. |

### Parameter

- Kind: structure
- Specifies a parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | Specifies the name of the parameter. |
| `ParameterValue` | string | no |  | Specifies the value of the parameter. |
| `Description` | string | no |  | Provides a description of the parameter. |
| `Source` | string | no |  | Indicates the source of the parameter value. |
| `ApplyType` | string | no |  | Specifies the engine specific parameters type. |
| `DataType` | string | no |  | Specifies the valid data type for the parameter. |
| `AllowedValues` | string | no |  | Specifies the valid range of values for the parameter. |
| `IsModifiable` | boolean | no |  | Indicates whether (`true`) or not (`false`) the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no |  | The earliest engine version to which the parameter can apply. |
| `ApplyMethod` | [ApplyMethod](shapes-1.md#applymethod) | no |  | Indicates when to apply parameter updates. |

### PendingCloudwatchLogsExports

- Kind: structure
- A list of the log types whose configuration is still pending. In other words, these log types are in the process of being activated or deactivated.<br>Valid log types are: `audit` (to publish audit logs) and `slowquery` (to publish slow-query logs). See [Publishing Neptune logs to Amazon CloudWatch logs](https://docs.aws.amazon.com/neptune/latest/userguide/cloudwatch-logs.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypesToEnable` | list<string> | no |  | Log types that are in the process of being deactivated. After they are deactivated, these log types aren't exported to CloudWatch Logs. |
| `LogTypesToDisable` | list<string> | no |  | Log types that are in the process of being enabled. After they are enabled, these log types are exported to CloudWatch Logs. |

### PendingMaintenanceAction

- Kind: structure
- Provides information about a pending maintenance action for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no |  | The type of pending maintenance action that is available for the resource. |
| `AutoAppliedAfterDate` | timestamp | no |  | The date of the maintenance window when the action is applied. The maintenance action is applied to the resource during its first maintenance window after this date. If this date is specified, any `next-maintenance` opt-in requests are ignored. |
| `ForcedApplyDate` | timestamp | no |  | The date when the maintenance action is automatically applied. The maintenance action is applied to the resource on this date regardless of the maintenance window for the resource. If this date is specified, any `immediate` opt-in requests are ignored. |
| `OptInStatus` | string | no |  | Indicates the type of opt-in request that has been received for the resource. |
| `CurrentApplyDate` | timestamp | no |  | The effective date when the pending maintenance action is applied to the resource. This date takes into account opt-in requests received from the ApplyPendingMaintenanceAction API, the `AutoAppliedAfterDate`, and the `ForcedApplyDate`. This value is blank if an opt-in request has not been received and nothing has been specified as `AutoAppliedAfterDate` or `ForcedApplyDate`. |
| `Description` | string | no |  | A description providing more detail about the maintenance action. |

### PendingModifiedValues

- Kind: structure
- This data type is used as a response element in the ModifyDBInstance action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceClass` | string | no |  | Contains the new `DBInstanceClass` for the DB instance that will be applied or is currently being applied. |
| `AllocatedStorage` | integer | no |  | Contains the new `AllocatedStorage` size for the DB instance that will be applied or is currently being applied. |
| `MasterUserPassword` | string | no |  | Not supported by Neptune. |
| `Port` | integer | no |  | Specifies the pending port for the DB instance. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the pending number of days for which automated backups are retained. |
| `MultiAZ` | boolean | no |  | Indicates that the Single-AZ DB instance is to change to a Multi-AZ deployment. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `LicenseModel` | string | no |  | Not supported by Neptune. |
| `Iops` | integer | no |  | Specifies the new Provisioned IOPS value for the DB instance that will be applied or is currently being applied. |
| `DBInstanceIdentifier` | string | no |  | Contains the new `DBInstanceIdentifier` for the DB instance that will be applied or is currently being applied. |
| `StorageType` | string | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `CACertificateIdentifier` | string | no |  | Specifies the identifier of the CA certificate for the DB instance. |
| `DBSubnetGroupName` | string | no |  | The new DB subnet group for the DB instance. |
| `PendingCloudwatchLogsExports` | [PendingCloudwatchLogsExports](shapes-1.md#pendingcloudwatchlogsexports) | no |  | This `PendingCloudwatchLogsExports` structure specifies pending changes to which CloudWatch logs are enabled and which are disabled. |

### ProvisionedIopsNotAvailableInAZFault

- Kind: structure (error, client, HTTP 400)
- Provisioned IOPS not available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### Range

- Kind: structure
- A range of integer values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The minimum value in the range. |
| `To` | integer | no |  | The maximum value in the range. |
| `Step` | integer | no |  | The step value for the range. For example, if you have a range of 5,000 to 10,000, with a step value of 1,000, the valid values start at 5,000 and step up by 1,000. Even though 7,500 is within the range, it isn't a valid value for the range. The valid values are 5,000, 6,000, 7,000, 8,000... |

### ResourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified resource ID was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### ResourcePendingMaintenanceActions

- Kind: structure
- Describes the pending maintenance actions for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The ARN of the resource that has pending maintenance actions. |
| `PendingMaintenanceActionDetails` | list<[PendingMaintenanceAction](shapes-1.md#pendingmaintenanceaction)> | no |  | A list that provides details about the pending maintenance actions for the resource. |

### SNSInvalidTopicFault

- Kind: structure (error, client, HTTP 400)
- The SNS topic is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SNSNoAuthorizationFault

- Kind: structure (error, client, HTTP 400)
- There is no SNS authorization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SNSTopicArnNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The ARN of the SNS topic could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### ServerlessV2FeaturesSupport

- Kind: structure
- Specifies any Neptune Serverless properties or limits that differ between serverless platform versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | Specifies the lower Neptune capacity unit (NCU) limit that a serverless platform version supports. |
| `MaxCapacity` | double | no |  | Specifies the upper Neptune capacity unit (NCU) limit that a serverless platform version supports. |

### ServerlessV2PlatformVersionInfo

- Kind: structure
- This data type is used as a response element in the `DescribeServerlessV2PlatformVersions` action. It describes the properties of a specific Neptune Serverless platform version.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | The version number of the serverless platform. |
| `ServerlessV2PlatformVersionDescription` | string | no |  | The description of the serverless platform. |
| `Engine` | string | no |  | The name of the database engine. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-1.md#serverlessv2featuressupport) | no |  | Specifies any Neptune Serverless properties or limits that differ between serverless platform versions. You can retrieve the platform version of an existing DB cluster and check whether that version supports certain serverless features before you attempt to use those features. |
| `Status` | string | no |  | The status of the serverless platform version. Valid statuses are the following:<br>- `enabled` - The platform version is in use.<br>- `disabled` - The platform version is not in use. |
| `IsDefault` | boolean | no |  | Indicates whether this platform version is the default version for the engine. The default platform version is the version used for new DB clusters. |

### ServerlessV2ScalingConfiguration

- Kind: structure
- Contains the scaling configuration of a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 8, 8.5, 9, and so on. |
| `MaxCapacity` | double | no |  | The maximum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 40, 40.5, 41, and so on. |

### ServerlessV2ScalingConfigurationInfo

- Kind: structure
- Shows the scaling configuration for a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 8, 8.5, 9, and so on. |
| `MaxCapacity` | double | no |  | The maximum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 40, 40.5, 41, and so on. |

### SharedSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of accounts that you can share a manual DB snapshot with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed number of DB snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The source could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `db-instance` |  |
| `db-parameter-group` |  |
| `db-security-group` |  |
| `db-snapshot` |  |
| `db-cluster` |  |
| `db-cluster-snapshot` |  |

### StorageQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would result in user exceeding the allowed amount of storage available across all DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### StorageTypeNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- StorageType specified cannot be associated with the DB Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### Subnet

- Kind: structure
- Specifies a subnet.<br>This data type is used as a response element in the DescribeDBSubnetGroups action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | Specifies the identifier of the subnet. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  | Specifies the EC2 Availability Zone that the subnet is in. |
| `SubnetStatus` | string | no |  | Specifies the status of the subnet. |

### SubnetAlreadyInUse

- Kind: structure (error, client, HTTP 400)
- The DB subnet is already in use in the Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SubscriptionAlreadyExistFault

- Kind: structure (error, client, HTTP 400)
- This subscription already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SubscriptionCategoryNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The designated subscription category could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### SubscriptionNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The designated subscription could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the details of the problem. |

### Tag

- Kind: structure
- Metadata assigned to an Amazon Neptune resource consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | A key is the required name of the tag. The string value can be from 1 to 128 Unicode characters in length and can't be prefixed with `aws:` or `rds:`. The string can only contain the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |
| `Value` | string | no |  | A value is the optional value of the tag. The string value can be from 1 to 256 Unicode characters in length and can't be prefixed with `aws:` or `rds:`. The string can only contain the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |

### Timezone

- Kind: structure
- A time zone associated with a DBInstance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimezoneName` | string | no |  | The name of the time zone. |

### UpgradeTarget

- Kind: structure
- The version of the database engine that a DB instance can be upgraded to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the upgrade target database engine. |
| `EngineVersion` | string | no |  | The version number of the upgrade target database engine. |
| `Description` | string | no |  | The version of the database engine that a DB instance can be upgraded to. |
| `AutoUpgrade` | boolean | no |  | A value that indicates whether the target version is applied to any source DB instances that have AutoMinorVersionUpgrade set to true. |
| `IsMajorVersionUpgrade` | boolean | no |  | A value that indicates whether a database engine is upgraded to a major version. |
| `SupportsGlobalDatabases` | boolean | no |  | A value that indicates whether you can use Neptune global databases with the target engine version. |

### ValidDBInstanceModificationsMessage

- Kind: structure
- Information about valid modifications that you can make to your DB instance. Contains the result of a successful call to the DescribeValidDBInstanceModifications action. You can use this information when you call ModifyDBInstance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Storage` | list<[ValidStorageOptions](shapes-1.md#validstorageoptions)> | no |  | Valid storage options for your DB instance. |

### ValidStorageOptions

- Kind: structure
- Not applicable. In Neptune the storage type is managed at the DB Cluster level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageType` | string | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `StorageSize` | list<[Range](shapes-1.md#range)> | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `ProvisionedIops` | list<[Range](shapes-1.md#range)> | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `IopsToStorageRatio` | list<[DoubleRange](shapes-1.md#doublerange)> | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |

### VpcSecurityGroupMembership

- Kind: structure
- This data type is used as a response element for queries on VPC security group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no |  | The name of the VPC security group. |
| `Status` | string | no |  | The status of the VPC security group. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune/service/2014-10-31/neptune-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
