---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptune/service/2014-10-31/neptune-2014-10-31.json
---

# Amazon Neptune operations (neptune) (part 1/2)

## Signature / Usage

Operations of `neptune` (sdkId `Neptune`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddRoleToDBCluster`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=AddRoleToDBCluster&Version=2014-10-31
```

## Options / Props

### `AddRoleToDBCluster`

- Associates an Identity and Access Management (IAM) role with an Neptune DB cluster.
- HTTP: `POST /` with `Action=AddRoleToDBCluster`
- CLI: `aws neptune add-role-to-db-cluster`
- boto3: `add_role_to_db_cluster` (client `neptune`)
- IAM actions: `rds:AddRoleToDBCluster`, `iam:PassRole`

Request (`AddRoleToDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to associate the IAM role with. |
| `RoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role to associate with the Neptune DB cluster, for example `arn:aws:iam::123456789012:role/NeptuneAccessRole`. |
| `FeatureName` | string | no |  | The name of the feature for the Neptune DB cluster that the IAM role is to be associated with. For the list of supported feature names, see DBEngineVersion. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterRoleAlreadyExistsFault`](shapes-1.md#dbclusterrolealreadyexistsfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `AddSourceIdentifierToSubscription`

- Adds a source identifier to an existing event notification subscription.
- HTTP: `POST /` with `Action=AddSourceIdentifierToSubscription`
- CLI: `aws neptune add-source-identifier-to-subscription`
- boto3: `add_source_identifier_to_subscription` (client `neptune`)
- IAM actions: `rds:AddSourceIdentifierToSubscription`

Request (`AddSourceIdentifierToSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the event notification subscription you want to add a source identifier to. |
| `SourceIdentifier` | string | yes |  | The identifier of the event source to be added.<br>Constraints:<br>- If the source type is a DB instance, then a `DBInstanceIdentifier` must be supplied.<br>- If the source type is a DB security group, a `DBSecurityGroupName` must be supplied.<br>- If the source type is a DB parameter group, a `DBParameterGroupName` must be supplied.<br>- If the source type is a DB snapshot, a `DBSnapshotIdentifier` must be supplied. |

Response (`AddSourceIdentifierToSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `AddTagsToResource`

- Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for Amazon Neptune.
- HTTP: `POST /` with `Action=AddTagsToResource`
- CLI: `aws neptune add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`

Request (`AddTagsToResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Neptune resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to be assigned to the Amazon Neptune resource. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ApplyPendingMaintenanceAction`

- Applies a pending maintenance action to a resource (for example, to a DB instance).
- HTTP: `POST /` with `Action=ApplyPendingMaintenanceAction`
- CLI: `aws neptune apply-pending-maintenance-action`
- boto3: `apply_pending_maintenance_action` (client `neptune`)
- IAM actions: `rds:ApplyPendingMaintenanceAction`

Request (`ApplyPendingMaintenanceActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | yes |  | The Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to. For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing). |
| `ApplyAction` | string | yes |  | The pending maintenance action to apply to this resource.<br>Valid values: `system-update`, `db-upgrade` |
| `OptInType` | string | yes |  | A value that specifies the type of opt-in request, or undoes an opt-in request. An opt-in request of type `immediate` can't be undone.<br>Valid values:<br>- `immediate` - Apply the maintenance action immediately.<br>- `next-maintenance` - Apply the maintenance action during the next maintenance window for the resource.<br>- `undo-opt-in` - Cancel any existing `next-maintenance` opt-in requests. |

Response (`ApplyPendingMaintenanceActionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePendingMaintenanceActions` | [ResourcePendingMaintenanceActions](shapes-1.md#resourcependingmaintenanceactions) |  |  |

Errors: [`ResourceNotFoundFault`](shapes-1.md#resourcenotfoundfault)

### `CopyDBClusterParameterGroup`

- Copies the specified DB cluster parameter group.
- HTTP: `POST /` with `Action=CopyDBClusterParameterGroup`
- CLI: `aws neptune copy-db-cluster-parameter-group`
- boto3: `copy_db_cluster_parameter_group` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup`

Request (`CopyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterParameterGroupIdentifier` | string | yes |  | The identifier or Amazon Resource Name (ARN) for the source DB cluster parameter group. For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing).<br>Constraints:<br>- Must specify a valid DB cluster parameter group.<br>- Must specify a valid DB cluster parameter group identifier, for example `my-db-cluster-param-group`, or a valid ARN.<br>- The source DB cluster parameter group must be in the same Amazon Region as the copy. Neptune does not support cross-Region copying of parameter groups. |
| `TargetDBClusterParameterGroupIdentifier` | string | yes |  | The identifier for the copied DB cluster parameter group.<br>Constraints:<br>- Cannot be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Example: `my-cluster-param-group1` |
| `TargetDBClusterParameterGroupDescription` | string | yes |  | A description for the copied DB cluster parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the copied DB cluster parameter group. |

Response (`CopyDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CopyDBClusterSnapshot`

- Copies a snapshot of a DB cluster.<br>To copy a DB cluster snapshot from a shared manual DB cluster snapshot, `SourceDBClusterSnapshotIdentifier` must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.
- HTTP: `POST /` with `Action=CopyDBClusterSnapshot`
- CLI: `aws neptune copy-db-cluster-snapshot`
- boto3: `copy_db_cluster_snapshot` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot`

Request (`CopyDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot to copy. This parameter is not case-sensitive. If the source DB cluster snapshot is in a different region or owned by another account, specify the snapshot ARN.<br>Constraints:<br>- Must specify a valid system snapshot in the "available" state.<br>- Specify a valid DB snapshot identifier.<br>Example: `my-cluster-snapshot1` |
| `TargetDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the new DB cluster snapshot to create from the source DB cluster snapshot. This parameter is not case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster-snapshot2` |
| `KmsKeyId` | string | no |  | The Amazon KMS key ID for an encrypted DB cluster snapshot. The KMS key ID is the Amazon Resource Name (ARN), KMS key identifier, or the KMS key alias for the KMS encryption key.<br>If you copy an encrypted DB cluster snapshot from your Amazon account, you can specify a value for `KmsKeyId` to encrypt the copy with a new KMS encryption key. If you don't specify a value for `KmsKeyId`, then the copy of the DB cluster snapshot is encrypted with the same KMS key as the source DB cluster snapshot.<br>If you copy an encrypted DB cluster snapshot that is shared from another Amazon account, then you must specify a value for `KmsKeyId`.<br>KMS encryption keys are specific to the Amazon Region that they are created in, and you can't use encryption keys from one Amazon Region in another Amazon Region.<br>You cannot encrypt an unencrypted DB cluster snapshot when you copy it. If you try to copy an unencrypted DB cluster snapshot and specify a value for the KmsKeyId parameter, an error is returned. |
| `PreSignedUrl` | string | no |  | Not currently supported. |
| `CopyTags` | boolean | no |  | True to copy all tags from the source DB cluster snapshot to the target DB cluster snapshot, and otherwise false. The default is false. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to assign to the new DB cluster snapshot copy. |

Response (`CopyDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `CopyDBParameterGroup`

- Copies the specified DB parameter group.
- HTTP: `POST /` with `Action=CopyDBParameterGroup`
- CLI: `aws neptune copy-db-parameter-group`
- boto3: `copy_db_parameter_group` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBParameterGroup`

Request (`CopyDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBParameterGroupIdentifier` | string | yes |  | The identifier or ARN for the source DB parameter group. For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing).<br>Constraints:<br>- Must specify a valid DB parameter group.<br>- Must specify a valid DB parameter group identifier, for example `my-db-param-group`, or a valid ARN.<br>- The source DB parameter group must be in the same Amazon Region as the copy. Neptune does not support cross-Region copying of parameter groups. |
| `TargetDBParameterGroupIdentifier` | string | yes |  | The identifier for the copied DB parameter group.<br>Constraints:<br>- Cannot be null, empty, or blank.<br>- Must contain from 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-db-parameter-group` |
| `TargetDBParameterGroupDescription` | string | yes |  | A description for the copied DB parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the copied DB parameter group. |

Response (`CopyDBParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroup` | [DBParameterGroup](shapes-1.md#dbparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CreateDBCluster`

- Creates a new Amazon Neptune DB cluster.<br>You can use the `ReplicationSourceIdentifier` parameter to create the DB cluster as a Read Replica of another DB cluster or Amazon Neptune DB instance.<br>Note that when you create a new cluster using `CreateDBCluster` directly, deletion protection is disabled by default (when you create a new production cluster in the console, deletion protection is enabled by default). You can only delete a DB cluster if its `DeletionProtection` field is set to `false`.
- HTTP: `POST /` with `Action=CreateDBCluster`
- CLI: `aws neptune create-db-cluster`
- boto3: `create_db_cluster` (client `neptune`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `iam:PassRole`

Request (`CreateDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | A list of EC2 Availability Zones that instances in the DB cluster can be created in. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. You must specify a minimum value of 1.<br>Default: 1<br>Constraints:<br>- Must be a value from 1 to 35 |
| `CharacterSetName` | string | no |  | (Not supported by Neptune) |
| `CopyTagsToSnapshot` | boolean | no |  | If set to `true`, tags are copied to any snapshot of the DB cluster that is created. |
| `DatabaseName` | string | no |  | Not supported by Neptune. |
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1` |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with this DB cluster. If this argument is omitted, the default is used.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB cluster. |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with this DB cluster.<br>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.<br>Example: `mySubnetgroup` |
| `Engine` | string | yes |  | The name of the database engine to be used for this DB cluster.<br>Valid Values: `neptune` |
| `EngineVersion` | string | no |  | The version number of the database engine to use for the new DB cluster.<br>Example: `1.2.1.0` |
| `Port` | integer | no |  | The port number on which the instances in the DB cluster accept connections.<br>Default: `8182` |
| `MasterUsername` | string | no |  | Not supported by Neptune. |
| `MasterUserPassword` | string | no |  | Not supported by Neptune. |
| `OptionGroupName` | string | no |  | (Not supported by Neptune) |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Region. To see the time blocks available, see [Neptune Maintenance Window](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-maintaining.html#manage-console-maintaining-window) in the Amazon Neptune User Guide.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Region, occurring on a random day of the week. To see the time blocks available, see [Neptune Maintenance Window](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-maintaining.html#manage-console-maintaining-window) in the Amazon Neptune User Guide.<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Constraints: Minimum 30-minute window. |
| `ReplicationSourceIdentifier` | string | no |  | The Amazon Resource Name (ARN) of the source DB instance or DB cluster if this DB cluster is created as a Read Replica. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to assign to the new DB cluster. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster is encrypted. |
| `KmsKeyId` | string | no |  | The Amazon KMS key identifier for an encrypted DB cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a DB cluster with the same Amazon account that owns the KMS encryption key used to encrypt the new DB cluster, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>If an encryption key is not specified in `KmsKeyId`:<br>- If `ReplicationSourceIdentifier` identifies an encrypted source, then Amazon Neptune will use the encryption key used to encrypt the source. Otherwise, Amazon Neptune will use your default encryption key.<br>- If the `StorageEncrypted` parameter is true and `ReplicationSourceIdentifier` is not specified, then Amazon Neptune will use your default encryption key.<br>Amazon KMS creates the default encryption key for your Amazon account. Your Amazon account has a different default encryption key for each Amazon Region.<br>If you create a Read Replica of an encrypted DB cluster in another Amazon Region, you must set `KmsKeyId` to a KMS key ID that is valid in the destination Amazon Region. This key is used to encrypt the Read Replica in that Amazon Region. |
| `PreSignedUrl` | string | no |  | This parameter is not currently supported. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | If set to `true`, enables Amazon Identity and Access Management (IAM) authentication for the entire DB cluster (this cannot be set at an instance level).<br>Default: `false`. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | A list of the log types that this DB cluster should export to CloudWatch Logs. Valid log types are: `audit` (to publish audit logs) and `slowquery` (to publish slow-query logs). See [Publishing Neptune logs to Amazon CloudWatch logs](https://docs.aws.amazon.com/neptune/latest/userguide/cloudwatch-logs.html). |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is enabled. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The ID of the Neptune global database to which this new DB cluster should be added. |
| `StorageType` | string | no |  | The storage type for the new DB cluster.<br>Valid Values:<br>- `standard` – ( the default ) Configures cost-effective database storage for applications with moderate to small I/O usage. When set to `standard`, the storage type is not returned in the response.<br>- `iopt1` – Enables [I/O-Optimized storage](https://docs.aws.amazon.com/neptune/latest/userguide/storage-types.html#provisioned-iops-storage) that's designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low I/O latency and consistent I/O throughput.<br>Neptune I/O-Optimized storage is only available starting with engine release 1.3.0.0. |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4` – ( the default ) The DB cluster uses only IPv4 addresses for communication.<br>- `DUAL` – The DB cluster uses both IPv4 and IPv6 addresses for communication. The DB subnet group associated with the cluster must support IPv6. |

Response (`CreateDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupportedFault`](shapes-1.md#networktypenotsupportedfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `CreateDBClusterEndpoint`

- Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.
- HTTP: `POST /` with `Action=CreateDBClusterEndpoint`
- CLI: `aws neptune create-db-cluster-endpoint`
- boto3: `create_db_cluster_endpoint` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterEndpoint`

Request (`CreateDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier to use for the new endpoint. This parameter is stored as a lowercase string. |
| `EndpointType` | string | yes |  | The type of the endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the Amazon Neptune resource. |

Response (`CreateDBClusterEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterEndpointIdentifier` | string |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string |  | The DNS address of the endpoint. |
| `Status` | string |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that cannot be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string |  | The Amazon Resource Name (ARN) for the endpoint. |

Errors: [`DBClusterEndpointAlreadyExistsFault`](shapes-1.md#dbclusterendpointalreadyexistsfault), [`DBClusterEndpointQuotaExceededFault`](shapes-1.md#dbclusterendpointquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `CreateDBClusterParameterGroup`

- Creates a new DB cluster parameter group.<br>Parameters in a DB cluster parameter group apply to all of the instances in a DB cluster.<br>A DB cluster parameter group is initially created with the default parameters for the database engine used by instances in the DB cluster. To provide custom values for any of the parameters, you must modify the group after creating it using ModifyDBClusterParameterGroup. Once you've created a DB cluster parameter group, you need to associate it with your DB cluster using ModifyDBCluster. When you associate a new DB cluster parameter group with a running DB cluster, you need to reboot the DB instances in the DB cluster without failover for the new DB cluster parameter group and associated settings to take effect.
- HTTP: `POST /` with `Action=CreateDBClusterParameterGroup`
- CLI: `aws neptune create-db-cluster-parameter-group`
- boto3: `create_db_cluster_parameter_group` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup`

Request (`CreateDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must match the name of an existing DBClusterParameterGroup.<br>Note:<br>This value is stored as a lowercase string. |
| `DBParameterGroupFamily` | string | yes |  | The DB cluster parameter group family name. A DB cluster parameter group can be associated with one and only one DB cluster parameter group family, and can be applied only to a DB cluster running a database engine and engine version compatible with that DB cluster parameter group family. |
| `Description` | string | yes |  | The description for the DB cluster parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the new DB cluster parameter group. |

Response (`CreateDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CreateDBClusterSnapshot`

- Creates a snapshot of a DB cluster.
- HTTP: `POST /` with `Action=CreateDBClusterSnapshot`
- CLI: `aws neptune create-db-cluster-snapshot`
- boto3: `create_db_cluster_snapshot` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`

Request (`CreateDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1-snapshot1` |
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster to create a snapshot for. This parameter is not case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DBCluster.<br>Example: `my-cluster1` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the DB cluster snapshot. |

Response (`CreateDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `CreateDBInstance`

- Creates a new DB instance.
- HTTP: `POST /` with `Action=CreateDBInstance`
- CLI: `aws neptune create-db-instance`
- boto3: `create_db_instance` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole`

Request (`CreateDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBName` | string | no |  | Not supported. |
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `AllocatedStorage` | integer | no |  | Not supported by Neptune. |
| `DBInstanceClass` | string | yes |  | The compute and memory capacity of the DB instance, for example, `db.m4.large`. Not all DB instance classes are available in all Amazon Regions. |
| `Engine` | string | yes |  | The name of the database engine to be used for this instance.<br>Valid Values: `neptune` |
| `MasterUsername` | string | no |  | Not supported by Neptune. |
| `MasterUserPassword` | string | no |  | Not supported by Neptune. |
| `DBSecurityGroups` | list<string> | no |  | A list of DB security groups to associate with this DB instance.<br>Default: The default DB security group for the database engine. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB instance.<br>Not applicable. The associated list of EC2 VPC security groups is managed by the DB cluster. For more information, see CreateDBCluster.<br>Default: The default EC2 VPC security group for the DB subnet group's VPC. |
| `AvailabilityZone` | string | no |  | The EC2 Availability Zone that the DB instance is created in<br>Default: A random, system-chosen Availability Zone in the endpoint's Amazon Region.<br>Example: `us-east-1d`<br>Constraint: The AvailabilityZone parameter can't be specified if the MultiAZ parameter is set to `true`. The specified Availability Zone must be in the same Amazon Region as the current endpoint. |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with this DB instance.<br>If there is no DB subnet group, then it is a non-VPC DB instance. |
| `PreferredMaintenanceWindow` | string | no |  | The time range each week during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Region, occurring on a random day of the week.<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Constraints: Minimum 30-minute window. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this DB instance. If this argument is omitted, the default DBParameterGroup for the specified engine is used.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained.<br>Not applicable. The retention period for automated backups is managed by the DB cluster. For more information, see CreateDBCluster.<br>Default: 1<br>Constraints:<br>- Must be a value from 0 to 35<br>- Cannot be set to 0 if the DB instance is a source to Read Replicas |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created.<br>Not applicable. The daily time range for creating automated backups is managed by the DB cluster. For more information, see CreateDBCluster. |
| `Port` | integer | no |  | The port number on which the database accepts connections.<br>Not applicable. The port is managed by the DB cluster. For more information, see CreateDBCluster.<br>Default: `8182`<br>Type: Integer |
| `MultiAZ` | boolean | no |  | Specifies if the DB instance is a Multi-AZ deployment. You can't set the AvailabilityZone parameter if the MultiAZ parameter is set to true. |
| `EngineVersion` | string | no |  | The version number of the database engine to use. Currently, setting this parameter has no effect. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates that minor engine upgrades are applied automatically to the DB instance during the maintenance window.<br>Default: `true` |
| `LicenseModel` | string | no |  | License model information for this DB instance.<br>Valid values: `license-included` \| `bring-your-own-license` \| `general-public-license` |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for the DB instance. |
| `OptionGroupName` | string | no |  | (Not supported by Neptune) |
| `CharacterSetName` | string | no |  | (Not supported by Neptune) |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB instance is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to assign to the new instance. |
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster that the instance will belong to.<br>For information on creating a DB cluster, see CreateDBCluster.<br>Type: String |
| `StorageType` | string | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB instance is encrypted.<br>Not applicable. The encryption for DB instances is managed by the DB cluster. For more information, see CreateDBCluster.<br>Default: false |
| `KmsKeyId` | string | no |  | The Amazon KMS key identifier for an encrypted DB instance.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a DB instance with the same Amazon account that owns the KMS encryption key used to encrypt the new DB instance, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>Not applicable. The KMS key identifier is managed by the DB cluster. For more information, see CreateDBCluster.<br>If the `StorageEncrypted` parameter is true, and you do not specify a value for the `KmsKeyId` parameter, then Amazon Neptune will use your default encryption key. Amazon KMS creates the default encryption key for your Amazon account. Your Amazon account has a different default encryption key for each Amazon Region. |
| `Domain` | string | no |  | Specify the Active Directory Domain to create the instance in. |
| `CopyTagsToSnapshot` | boolean | no |  | True to copy all tags from the DB instance to snapshots of the DB instance, and otherwise false. The default is false. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collecting Enhanced Monitoring metrics, specify 0. The default is 0.<br>If `MonitoringRoleArn` is specified, then you must also set `MonitoringInterval` to a value other than 0.<br>Valid Values: `0, 1, 5, 10, 15, 30, 60` |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits Neptune to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`.<br>If `MonitoringInterval` is set to a value other than 0, then you must supply a `MonitoringRoleArn` value. |
| `DomainIAMRoleName` | string | no |  | Specify the name of the IAM role to be used when making API calls to the Directory Service. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Read Replica is promoted to the primary instance after a failure of the existing primary instance.<br>Default: 1<br>Valid Values: 0 - 15 |
| `Timezone` | string | no |  | The time zone of the DB instance. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Not supported by Neptune (ignored). |
| `EnablePerformanceInsights` | boolean | no |  | (Not supported by Neptune) |
| `PerformanceInsightsKMSKeyId` | string | no |  | (Not supported by Neptune) |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of log types that need to be enabled for exporting to CloudWatch Logs. |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is disabled. See [Deleting a DB Instance](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-instances-delete.html).<br>DB instances in a DB cluster can be deleted even when deletion protection is enabled in their parent DB cluster. |

Response (`CreateDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InstanceQuotaExceededFault`](shapes-1.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-1.md#insufficientdbinstancecapacityfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`OptionGroupNotFoundFault`](shapes-1.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-1.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-1.md#storagetypenotsupportedfault)

### `CreateDBParameterGroup`

- Creates a new DB parameter group.<br>A DB parameter group is initially created with the default parameters for the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and associated settings to take effect.<br>Important:<br>After you create a DB parameter group, you should wait at least 5 minutes before creating your first DB instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for a new DB instance. This is especially important for parameters that are critical when creating the default database for a DB instance, such as the character set for the default database defined by the `character_set_database` parameter. You can use the Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB parameter group has been created or modified.
- HTTP: `POST /` with `Action=CreateDBParameterGroup`
- CLI: `aws neptune create-db-parameter-group`
- boto3: `create_db_parameter_group` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBParameterGroup`

Request (`CreateDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |
| `DBParameterGroupFamily` | string | yes |  | The DB parameter group family name. A DB parameter group can be associated with one and only one DB parameter group family, and can be applied only to a DB instance running a database engine and engine version compatible with that DB parameter group family. |
| `Description` | string | yes |  | The description for the DB parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the new DB parameter group. |

Response (`CreateDBParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroup` | [DBParameterGroup](shapes-1.md#dbparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CreateDBSubnetGroup`

- Creates a new DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the Amazon Region.
- HTTP: `POST /` with `Action=CreateDBSubnetGroup`
- CLI: `aws neptune create-db-subnet-group`
- boto3: `create_db_subnet_group` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup`

Request (`CreateDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the DB subnet group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 letters, numbers, periods, underscores, spaces, or hyphens. Must not be default.<br>Example: `mySubnetgroup` |
| `DBSubnetGroupDescription` | string | yes |  | The description for the DB subnet group. |
| `SubnetIds` | list<string> | yes |  | The EC2 Subnet IDs for the DB subnet group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the new DB subnet group. |

Response (`CreateDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupAlreadyExistsFault`](shapes-1.md#dbsubnetgroupalreadyexistsfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupQuotaExceededFault`](shapes-1.md#dbsubnetgroupquotaexceededfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet)

### `CreateEventSubscription`

- Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console.<br>You can specify the type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and EventCategories = Availability, Backup.<br>If you specify both the SourceType and SourceIds, such as SourceType = db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer account.
- HTTP: `POST /` with `Action=CreateEventSubscription`
- CLI: `aws neptune create-event-subscription`
- boto3: `create_event_subscription` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateEventSubscription`

Request (`CreateEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the subscription.<br>Constraints: The name must be less than 255 characters. |
| `SnsTopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by a DB instance, you would set this parameter to db-instance. if this value is not specified, all events are returned.<br>Valid values: `db-instance` \| `db-cluster` \| `db-parameter-group` \| `db-security-group` \| `db-snapshot` \| `db-cluster-snapshot` |
| `EventCategories` | list<string> | no |  | A list of event categories for a SourceType that you want to subscribe to. You can see a list of the categories for a given SourceType by using the DescribeEventCategories action. |
| `SourceIds` | list<string> | no |  | The list of identifiers of the event sources for which events are returned. If not specified, then all sources are included in the response. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens.<br>Constraints:<br>- If SourceIds are supplied, SourceType must also be provided.<br>- If the source type is a DB instance, then a `DBInstanceIdentifier` must be supplied.<br>- If the source type is a DB security group, a `DBSecurityGroupName` must be supplied.<br>- If the source type is a DB parameter group, a `DBParameterGroupName` must be supplied.<br>- If the source type is a DB snapshot, a `DBSnapshotIdentifier` must be supplied. |
| `Enabled` | boolean | no |  | A Boolean value; set to true to activate the subscription, set to false to create the subscription but not activate it. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be applied to the new event subscription. |

Response (`CreateEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-1.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-1.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-1.md#snstopicarnnotfoundfault), [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionAlreadyExistFault`](shapes-1.md#subscriptionalreadyexistfault), [`SubscriptionCategoryNotFoundFault`](shapes-1.md#subscriptioncategorynotfoundfault)

### `CreateGlobalCluster`

- Creates a Neptune global database spread across multiple Amazon Regions. The global database contains a single primary cluster with read-write capability, and read-only secondary clusters that receive data from the primary cluster through high-speed replication performed by the Neptune storage subsystem.<br>You can create a global database that is initially empty, and then add a primary cluster and secondary clusters to it, or you can specify an existing Neptune cluster during the create operation to become the primary cluster of the global database.
- HTTP: `POST /` with `Action=CreateGlobalCluster`
- CLI: `aws neptune create-global-cluster`
- boto3: `create_global_cluster` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateGlobalCluster`

Request (`CreateGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the new global database cluster. |
| `SourceDBClusterIdentifier` | string | no |  | (Optional) The Amazon Resource Name (ARN) of an existing Neptune DB cluster to use as the primary cluster of the new global database. |
| `Engine` | string | no |  | The name of the database engine to be used in the global database.<br>Valid values: `neptune` |
| `EngineVersion` | string | no |  | The Neptune engine version to be used by the global database.<br>Valid values: `1.2.0.0` or above. |
| `DeletionProtection` | boolean | no |  | The deletion protection setting for the new global database. The global database can't be deleted when deletion protection is enabled. |
| `DatabaseName` | string | no |  | The name for the new global database (up to 64 alpha-numeric characters). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to assign to the global cluster. |
| `StorageEncrypted` | boolean | no |  | The storage encryption setting for the new global database cluster. |

Response (`CreateGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterAlreadyExistsFault`](shapes-1.md#globalclusteralreadyexistsfault), [`GlobalClusterQuotaExceededFault`](shapes-1.md#globalclusterquotaexceededfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `DeleteDBCluster`

- The DeleteDBCluster action deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB cluster are deleted and can't be recovered. Manual DB cluster snapshots of the specified DB cluster are not deleted.<br>Note that the DB Cluster cannot be deleted if deletion protection is enabled. To delete it, you must first set its `DeletionProtection` field to `False`.
- HTTP: `POST /` with `Action=DeleteDBCluster`
- CLI: `aws neptune delete-db-cluster`
- boto3: `delete_db_cluster` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance`

Request (`DeleteDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier for the DB cluster to be deleted. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match an existing DBClusterIdentifier. |
| `SkipFinalSnapshot` | boolean | no |  | Determines whether a final DB cluster snapshot is created before the DB cluster is deleted. If `true` is specified, no DB cluster snapshot is created. If `false` is specified, a DB cluster snapshot is created before the DB cluster is deleted.<br>Note:<br>You must specify a `FinalDBSnapshotIdentifier` parameter if `SkipFinalSnapshot` is `false`.<br>Default: `false` |
| `FinalDBSnapshotIdentifier` | string | no |  | The DB cluster snapshot identifier of the new DB cluster snapshot created when `SkipFinalSnapshot` is set to `false`.<br>Note:<br>Specifying this parameter and also setting the `SkipFinalSnapshot` parameter to true results in an error.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |

Response (`DeleteDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `DeleteDBClusterEndpoint`

- Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.
- HTTP: `POST /` with `Action=DeleteDBClusterEndpoint`
- CLI: `aws neptune delete-db-cluster-endpoint`
- boto3: `delete_db_cluster_endpoint` (client `neptune`)
- IAM actions: `rds:DeleteDBClusterEndpoint`

Request (`DeleteDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier associated with the custom endpoint. This parameter is stored as a lowercase string. |

Response (`DeleteDBClusterEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterEndpointIdentifier` | string |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string |  | The DNS address of the endpoint. |
| `Status` | string |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that cannot be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string |  | The Amazon Resource Name (ARN) for the endpoint. |

Errors: [`DBClusterEndpointNotFoundFault`](shapes-1.md#dbclusterendpointnotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-1.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `DeleteDBClusterParameterGroup`

- Deletes a specified DB cluster parameter group. The DB cluster parameter group to be deleted can't be associated with any DB clusters.
- HTTP: `POST /` with `Action=DeleteDBClusterParameterGroup`
- CLI: `aws neptune delete-db-cluster-parameter-group`
- boto3: `delete_db_cluster_parameter_group` (client `neptune`)
- IAM actions: `rds:DeleteDBClusterParameterGroup`

Request (`DeleteDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be the name of an existing DB cluster parameter group.<br>- You can't delete a default DB cluster parameter group.<br>- Cannot be associated with any DB clusters. |

Response: none

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `DeleteDBClusterSnapshot`

- Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.<br>Note:<br>The DB cluster snapshot must be in the `available` state to be deleted.
- HTTP: `POST /` with `Action=DeleteDBClusterSnapshot`
- CLI: `aws neptune delete-db-cluster-snapshot`
- boto3: `delete_db_cluster_snapshot` (client `neptune`)
- IAM actions: `rds:DeleteDBClusterSnapshot`

Request (`DeleteDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot to delete.<br>Constraints: Must be the name of an existing DB cluster snapshot in the `available` state. |

Response (`DeleteDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault)

### `DeleteDBInstance`

- The DeleteDBInstance action deletes a previously provisioned DB instance. When you delete a DB instance, all automated backups for that instance are deleted and can't be recovered. Manual DB snapshots of the DB instance to be deleted by `DeleteDBInstance` are not deleted.<br>If you request a final DB snapshot the status of the Amazon Neptune DB instance is `deleting` until the DB snapshot is created. The API action `DescribeDBInstance` is used to monitor the status of this operation. The action can't be canceled or reverted once submitted.<br>Note that when a DB instance is in a failure state and has a status of `failed`, `incompatible-restore`, or `incompatible-network`, you can only delete it when the `SkipFinalSnapshot` parameter is set to `true`.<br>You can't delete a DB instance if it is the only instance in the DB cluster, or if it has deletion protection enabled.
- HTTP: `POST /` with `Action=DeleteDBInstance`
- CLI: `aws neptune delete-db-instance`
- boto3: `delete_db_instance` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase`

Request (`DeleteDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier for the DB instance to be deleted. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the name of an existing DB instance. |
| `SkipFinalSnapshot` | boolean | no |  | Determines whether a final DB snapshot is created before the DB instance is deleted. If `true` is specified, no DBSnapshot is created. If `false` is specified, a DB snapshot is created before the DB instance is deleted.<br>Note that when a DB instance is in a failure state and has a status of 'failed', 'incompatible-restore', or 'incompatible-network', it can only be deleted when the SkipFinalSnapshot parameter is set to "true".<br>Specify `true` when deleting a Read Replica.<br>Note:<br>The FinalDBSnapshotIdentifier parameter must be specified if SkipFinalSnapshot is `false`.<br>Default: `false` |
| `FinalDBSnapshotIdentifier` | string | no |  | The DBSnapshotIdentifier of the new DBSnapshot created when SkipFinalSnapshot is set to `false`.<br>Note:<br>Specifying this parameter and also setting the SkipFinalSnapshot parameter to true results in an error.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>- Cannot be specified when deleting a Read Replica. |

Response (`DeleteDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `DeleteDBParameterGroup`

- Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB instances.
- HTTP: `POST /` with `Action=DeleteDBParameterGroup`
- CLI: `aws neptune delete-db-parameter-group`
- boto3: `delete_db_parameter_group` (client `neptune`)
- IAM actions: `rds:DeleteDBParameterGroup`

Request (`DeleteDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must be the name of an existing DB parameter group<br>- You can't delete a default DB parameter group<br>- Cannot be associated with any DB instances |

Response: none

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `DeleteDBSubnetGroup`

- Deletes a DB subnet group.<br>Note:<br>The specified database subnet group must not be associated with any DB instances.
- HTTP: `POST /` with `Action=DeleteDBSubnetGroup`
- CLI: `aws neptune delete-db-subnet-group`
- boto3: `delete_db_subnet_group` (client `neptune`)
- IAM actions: `rds:DeleteDBSubnetGroup`

Request (`DeleteDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name of the database subnet group to delete.<br>Note:<br>You can't delete the default subnet group.<br>Constraints:<br>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.<br>Example: `mySubnetgroup` |

Response: none

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidDBSubnetStateFault`](shapes-1.md#invaliddbsubnetstatefault)

### `DeleteEventSubscription`

- Deletes an event notification subscription.
- HTTP: `POST /` with `Action=DeleteEventSubscription`
- CLI: `aws neptune delete-event-subscription`
- boto3: `delete_event_subscription` (client `neptune`)
- IAM actions: `rds:DeleteEventSubscription`

Request (`DeleteEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the event notification subscription you want to delete. |

Response (`DeleteEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`InvalidEventSubscriptionStateFault`](shapes-1.md#invalideventsubscriptionstatefault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `DeleteGlobalCluster`

- Deletes a global database. The primary and all secondary clusters must already be detached or deleted first.
- HTTP: `POST /` with `Action=DeleteGlobalCluster`
- CLI: `aws neptune delete-global-cluster`
- boto3: `delete_global_cluster` (client `neptune`)
- IAM actions: `rds:DeleteGlobalCluster`

Request (`DeleteGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the global database cluster being deleted. |

Response (`DeleteGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `DescribeDBClusterEndpoints`

- Returns information about endpoints for an Amazon Neptune DB cluster.<br>Note:<br>This operation can also return information for Amazon RDS clusters and Amazon DocDB clusters.
- HTTP: `POST /` with `Action=DescribeDBClusterEndpoints`
- CLI: `aws neptune describe-db-cluster-endpoints`
- boto3: `describe_db_cluster_endpoints` (client `neptune`)
- IAM actions: `rds:DescribeDBClusterEndpoints`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterEndpoints`, pageSize `MaxRecords`

Request (`DescribeDBClusterEndpointsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointIdentifier` | string | no |  | The identifier of the endpoint to describe. This parameter is stored as a lowercase string. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A set of name-value pairs that define which endpoints to include in the output. The filters are specified as name-value pairs, in the format `Name=endpoint_type,Values=endpoint_type1,endpoint_type2,...`. `Name` can be one of: `db-cluster-endpoint-type`, `db-cluster-endpoint-custom-type`, `db-cluster-endpoint-id`, `db-cluster-endpoint-status`. `Values` for the `db-cluster-endpoint-type` filter can be one or more of: `reader`, `writer`, `custom`. `Values` for the `db-cluster-endpoint-custom-type` filter can be one or more of: `reader`, `any`. `Values` for the `db-cluster-endpoint-status` filter can be one or more of: `available`, `creating`, `deleting`, `inactive`, `modifying`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterEndpoints` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterEndpointMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterEndpoints` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterEndpoints` | list<[DBClusterEndpoint](shapes-1.md#dbclusterendpoint)> |  | Contains the details of the endpoints associated with the cluster and matching any filter conditions. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

### `DescribeDBClusterParameterGroups`

- Returns a list of `DBClusterParameterGroup` descriptions. If a `DBClusterParameterGroupName` parameter is specified, the list will contain only the description of the specified DB cluster parameter group.
- HTTP: `POST /` with `Action=DescribeDBClusterParameterGroups`
- CLI: `aws neptune describe-db-cluster-parameter-groups`
- boto3: `describe_db_cluster_parameter_groups` (client `neptune`)
- IAM actions: `rds:DescribeDBClusterParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterParameterGroups`, pageSize `MaxRecords`

Request (`DescribeDBClusterParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | The name of a specific DB cluster parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterParameterGroups` | list<[DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup)> |  | A list of DB cluster parameter groups. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBClusterParameters`

- Returns the detailed parameter list for a particular DB cluster parameter group.
- HTTP: `POST /` with `Action=DescribeDBClusterParameters`
- CLI: `aws neptune describe-db-cluster-parameters`
- boto3: `describe_db_cluster_parameters` (client `neptune`)
- IAM actions: `rds:DescribeDBClusterParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeDBClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of a specific DB cluster parameter group to return parameter details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Source` | string | no |  | A value that indicates to return only parameters for a specific source. Parameter sources can be `engine`, `service`, or `customer`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | Provides a list of parameters for the DB cluster parameter group. |
| `Marker` | string |  | An optional pagination token provided by a previous DescribeDBClusterParameters request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBClusterSnapshotAttributes`

- Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot.<br>When sharing snapshots with other Amazon accounts, `DescribeDBClusterSnapshotAttributes` returns the `restore` attribute and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot. If `all` is included in the list of values for the `restore` attribute, then the manual DB cluster snapshot is public and can be copied or restored by all Amazon accounts.<br>To add or remove access for an Amazon account to copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use the ModifyDBClusterSnapshotAttribute API action.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshotAttributes`
- CLI: `aws neptune describe-db-cluster-snapshot-attributes`
- boto3: `describe_db_cluster_snapshot_attributes` (client `neptune`)
- IAM actions: `rds:DescribeDBClusterSnapshotAttributes`

Request (`DescribeDBClusterSnapshotAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the DB cluster snapshot to describe the attributes for. |

Response (`DescribeDBClusterSnapshotAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

### `DescribeDBClusterSnapshots`

- Returns information about DB cluster snapshots. This API action supports pagination.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshots`
- CLI: `aws neptune describe-db-cluster-snapshots`
- boto3: `describe_db_cluster_snapshots` (client `neptune`)
- IAM actions: `rds:DescribeDBClusterSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterSnapshots`, pageSize `MaxRecords`

Request (`DescribeDBClusterSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The ID of the DB cluster to retrieve the list of DB cluster snapshots for. This parameter can't be used in conjunction with the `DBClusterSnapshotIdentifier` parameter. This parameter is not case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBCluster. |
| `DBClusterSnapshotIdentifier` | string | no |  | A specific DB cluster snapshot identifier to describe. This parameter can't be used in conjunction with the `DBClusterIdentifier` parameter. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBClusterSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `SnapshotType` | string | no |  | The type of DB cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB cluster snapshots that have been automatically taken by Amazon Neptune for my Amazon account.<br>- `manual` - Return all DB cluster snapshots that have been taken by my Amazon account.<br>- `shared` - Return all manual DB cluster snapshots that have been shared to my Amazon account.<br>- `public` - Return all DB cluster snapshots that have been marked as public.<br>If you don't specify a `SnapshotType` value, then both automated and manual DB cluster snapshots are returned. You can include shared DB cluster snapshots with these results by setting the `IncludeShared` parameter to `true`. You can include public DB cluster snapshots with these results by setting the `IncludePublic` parameter to `true`.<br>The `IncludeShared` and `IncludePublic` parameters don't apply for `SnapshotType` values of `manual` or `automated`. The `IncludePublic` parameter doesn't apply when `SnapshotType` is set to `shared`. The `IncludeShared` parameter doesn't apply when `SnapshotType` is set to `public`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `IncludeShared` | boolean | no |  | True to include shared manual DB cluster snapshots from other Amazon accounts that this Amazon account has been given permission to copy or restore, and otherwise false. The default is `false`.<br>You can give an Amazon account permission to restore a manual DB cluster snapshot from another Amazon account by the ModifyDBClusterSnapshotAttribute API action. |
| `IncludePublic` | boolean | no |  | True to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon account, and otherwise false. The default is `false`. The default is false.<br>You can share a manual DB cluster snapshot as public by using the ModifyDBClusterSnapshotAttribute API action. |

Response (`DBClusterSnapshotMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous DescribeDBClusterSnapshots request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterSnapshots` | list<[DBClusterSnapshot](shapes-1.md#dbclustersnapshot)> |  | Provides a list of DB cluster snapshots for the user. |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

### `DescribeDBClusters`

- Returns information about provisioned DB clusters, and supports pagination.<br>Note:<br>This operation can also return information for Amazon RDS clusters and Amazon DocDB clusters.
- HTTP: `POST /` with `Action=DescribeDBClusters`
- CLI: `aws neptune describe-db-clusters`
- boto3: `describe_db_clusters` (client `neptune`)
- IAM actions: `rds:DescribeDBClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusters`, pageSize `MaxRecords`

Request (`DescribeDBClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The user-supplied DB cluster identifier. If this parameter is specified, information from only the specific DB cluster is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DBClusterIdentifier. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more DB clusters to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list will only include information about the DB clusters identified by these ARNs.<br>- `engine` - Accepts an engine name (such as `neptune`), and restricts the results list to DB clusters created by that engine.<br>For example, to invoke this API from the Amazon CLI and filter so that only Neptune DB clusters are returned, you could use the following command: |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeDBClusters request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token that can be used in a subsequent DescribeDBClusters request. |
| `DBClusters` | list<[DBCluster](shapes-1.md#dbcluster)> |  | Contains a list of DB clusters for the user. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

### `DescribeDBEngineVersions`

- Returns a list of the available DB engines.
- HTTP: `POST /` with `Action=DescribeDBEngineVersions`
- CLI: `aws neptune describe-db-engine-versions`
- boto3: `describe_db_engine_versions` (client `neptune`)
- IAM actions: `rds:DescribeDBEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBEngineVersions`, pageSize `MaxRecords`

Request (`DescribeDBEngineVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The database engine to return. |
| `EngineVersion` | string | no |  | The database engine version to return.<br>Example: `5.1.49` |
| `DBParameterGroupFamily` | string | no |  | The name of a specific DB parameter group family to return details for.<br>Constraints:<br>- If supplied, must match an existing DBParameterGroupFamily. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so that the following results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DefaultOnly` | boolean | no |  | Indicates that only the default version of the specified engine or engine and major version combination is returned. |
| `ListSupportedCharacterSets` | boolean | no |  | If this parameter is specified and the requested engine supports the `CharacterSetName` parameter for `CreateDBInstance`, the response includes a list of supported character sets for each engine version. |
| `ListSupportedTimezones` | boolean | no |  | If this parameter is specified and the requested engine supports the `TimeZone` parameter for `CreateDBInstance`, the response includes a list of supported time zones for each engine version. |

Response (`DBEngineVersionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBEngineVersions` | list<[DBEngineVersion](shapes-1.md#dbengineversion)> |  | A list of `DBEngineVersion` elements. |

### `DescribeDBInstances`

- Returns information about provisioned instances, and supports pagination.<br>Note:<br>This operation can also return information for Amazon RDS instances and Amazon DocDB instances.
- HTTP: `POST /` with `Action=DescribeDBInstances`
- CLI: `aws neptune describe-db-instances`
- boto3: `describe_db_instances` (client `neptune`)
- IAM actions: `rds:DescribeDBInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBInstances`, pageSize `MaxRecords`

Request (`DescribeDBInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The user-supplied instance identifier. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more DB instances to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list will only include information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `engine` - Accepts an engine name (such as `neptune`), and restricts the results list to DB instances created by that engine.<br>For example, to invoke this API from the Amazon CLI and filter so that only Neptune DB instances are returned, you could use the following command: |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBInstances` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBInstanceMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |
| `DBInstances` | list<[DBInstance](shapes-1.md#dbinstance)> |  | A list of DBInstance instances. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault)

### `DescribeDBParameterGroups`

- Returns a list of `DBParameterGroup` descriptions. If a `DBParameterGroupName` is specified, the list will contain only the description of the specified DB parameter group.
- HTTP: `POST /` with `Action=DescribeDBParameterGroups`
- CLI: `aws neptune describe-db-parameter-groups`
- boto3: `describe_db_parameter_groups` (client `neptune`)
- IAM actions: `rds:DescribeDBParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBParameterGroups`, pageSize `MaxRecords`

Request (`DescribeDBParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | The name of a specific DB parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBParameterGroups` | list<[DBParameterGroup](shapes-1.md#dbparametergroup)> |  | A list of DBParameterGroup instances. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBParameters`

- Returns the detailed parameter list for a particular DB parameter group.
- HTTP: `POST /` with `Action=DescribeDBParameters`
- CLI: `aws neptune describe-db-parameters`
- boto3: `describe_db_parameters` (client `neptune`)
- IAM actions: `rds:DescribeDBParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeDBParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of a specific DB parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBParameterGroup. |
| `Source` | string | no |  | The parameter types to return.<br>Default: All parameter types returned<br>Valid Values: `user \| system \| engine-default` |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of Parameter values. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBSubnetGroups`

- Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only the descriptions of the specified DBSubnetGroup.<br>For an overview of CIDR ranges, go to the [Wikipedia Tutorial](http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).
- HTTP: `POST /` with `Action=DescribeDBSubnetGroups`
- CLI: `aws neptune describe-db-subnet-groups`
- boto3: `describe_db_subnet_groups` (client `neptune`)
- IAM actions: `rds:DescribeDBSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSubnetGroups`, pageSize `MaxRecords`

Request (`DescribeDBSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group to return details for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeDBSubnetGroups request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBSubnetGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSubnetGroups` | list<[DBSubnetGroup](shapes-1.md#dbsubnetgroup)> |  | A list of DBSubnetGroup instances. |

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault)

### `DescribeEngineDefaultClusterParameters`

- Returns the default engine and system parameter information for the cluster database engine.
- HTTP: `POST /` with `Action=DescribeEngineDefaultClusterParameters`
- CLI: `aws neptune describe-engine-default-cluster-parameters`
- boto3: `describe_engine_default_cluster_parameters` (client `neptune`)
- IAM actions: `rds:DescribeEngineDefaultClusterParameters`

Request (`DescribeEngineDefaultClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | yes |  | The name of the DB cluster parameter group family to return engine parameter information for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeEngineDefaultClusterParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultClusterParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-1.md#enginedefaults) |  |  |

### `DescribeEngineDefaultParameters`

- Returns the default engine and system parameter information for the specified database engine.
- HTTP: `POST /` with `Action=DescribeEngineDefaultParameters`
- CLI: `aws neptune describe-engine-default-parameters`
- boto3: `describe_engine_default_parameters` (client `neptune`)
- IAM actions: `rds:DescribeEngineDefaultParameters`
- Paginated: inputToken `Marker`, outputToken `EngineDefaults.Marker`, items `EngineDefaults.Parameters`, pageSize `MaxRecords`

Request (`DescribeEngineDefaultParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | yes |  | The name of the DB parameter group family. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeEngineDefaultParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-1.md#enginedefaults) |  |  |

### `DescribeEventCategories`

- Displays a list of categories for all event source types, or, if specified, for a specified source type.
- HTTP: `POST /` with `Action=DescribeEventCategories`
- CLI: `aws neptune describe-event-categories`
- boto3: `describe_event_categories` (client `neptune`)
- IAM actions: `rds:DescribeEventCategories`

Request (`DescribeEventCategoriesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The type of source that is generating the events.<br>Valid values: db-instance \| db-parameter-group \| db-security-group \| db-snapshot |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |

Response (`EventCategoriesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventCategoriesMapList` | list<[EventCategoriesMap](shapes-1.md#eventcategoriesmap)> |  | A list of EventCategoriesMap data types. |

### `DescribeEventSubscriptions`

- Lists all the subscription descriptions for a customer account. The description for a subscription includes SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status.<br>If you specify a SubscriptionName, lists the description for that subscription.
- HTTP: `POST /` with `Action=DescribeEventSubscriptions`
- CLI: `aws neptune describe-event-subscriptions`
- boto3: `describe_event_subscriptions` (client `neptune`)
- IAM actions: `rds:DescribeEventSubscriptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EventSubscriptionsList`, pageSize `MaxRecords`

Request (`DescribeEventSubscriptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | no |  | The name of the event notification subscription you want to describe. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

Response (`EventSubscriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `EventSubscriptionsList` | list<[EventSubscription](shapes-1.md#eventsubscription)> |  | A list of EventSubscriptions data types. |

Errors: [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `DescribeEvents`

- Returns events related to DB instances, DB security groups, DB snapshots, and DB parameter groups for the past 14 days. Events specific to a particular DB instance, DB security group, database snapshot, or DB parameter group can be obtained by providing the name as a parameter. By default, the past hour of events are returned.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws neptune describe-events`
- boto3: `describe_events` (client `neptune`)
- IAM actions: `rds:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of the event source for which events are returned. If not specified, then all sources are included in the response.<br>Constraints:<br>- If SourceIdentifier is supplied, SourceType must also be provided.<br>- If the source type is `DBInstance`, then a `DBInstanceIdentifier` must be supplied.<br>- If the source type is `DBSecurityGroup`, a `DBSecurityGroupName` must be supplied.<br>- If the source type is `DBParameterGroup`, a `DBParameterGroupName` must be supplied.<br>- If the source type is `DBSnapshot`, a `DBSnapshotIdentifier` must be supplied.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: 2009-07-08T18:00Z |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: 2009-07-08T18:00Z |
| `Duration` | integer | no |  | The number of minutes to retrieve events for.<br>Default: 60 |
| `EventCategories` | list<string> | no |  | A list of event categories that trigger notifications for a event notification subscription. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeEvents request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`EventsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous Events request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |
| `Events` | list<[Event](shapes-1.md#event)> |  | A list of Event instances. |

### `DescribeGlobalClusters`

- Returns information about Neptune global database clusters. This API supports pagination.
- HTTP: `POST /` with `Action=DescribeGlobalClusters`
- CLI: `aws neptune describe-global-clusters`
- boto3: `describe_global_clusters` (client `neptune`)
- IAM actions: `rds:DescribeGlobalClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `GlobalClusters`, pageSize `MaxRecords`

Request (`DescribeGlobalClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The user-supplied DB cluster identifier. If this parameter is specified, only information about the specified DB cluster is returned. This parameter is not case-sensitive.<br>Constraints: If supplied, must match an existing DB cluster identifier. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination marker token is included in the response that you can use to retrieve the remaining results.<br>Default: `100`<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | (Optional) A pagination token returned by a previous call to `DescribeGlobalClusters`. If this parameter is specified, the response will only include records beyond the marker, up to the number specified by `MaxRecords`. |

Response (`GlobalClustersMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token. If this parameter is returned in the response, more records are available, which can be retrieved by one or more additional calls to `DescribeGlobalClusters`. |
| `GlobalClusters` | list<[GlobalCluster](shapes-1.md#globalcluster)> |  | The list of global clusters and instances returned by this request. |

Errors: [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault)

### `DescribeOrderableDBInstanceOptions`

- Returns a list of orderable DB instance options for the specified engine.
- HTTP: `POST /` with `Action=DescribeOrderableDBInstanceOptions`
- CLI: `aws neptune describe-orderable-db-instance-options`
- boto3: `describe_orderable_db_instance_options` (client `neptune`)
- IAM actions: `rds:DescribeOrderableDBInstanceOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OrderableDBInstanceOptions`, pageSize `MaxRecords`

Request (`DescribeOrderableDBInstanceOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes |  | The name of the engine to retrieve DB instance options for. |
| `EngineVersion` | string | no |  | The engine version filter value. Specify this parameter to show only the available offerings matching the specified engine version. |
| `DBInstanceClass` | string | no |  | The DB instance class filter value. Specify this parameter to show only the available offerings matching the specified DB instance class. |
| `LicenseModel` | string | no |  | The license model filter value. Specify this parameter to show only the available offerings matching the specified license model. |
| `Vpc` | boolean | no |  | The VPC filter value. Specify this parameter to show only the available VPC or non-VPC offerings. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

Response (`OrderableDBInstanceOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrderableDBInstanceOptions` | list<[OrderableDBInstanceOption](shapes-1.md#orderabledbinstanceoption)> |  | An OrderableDBInstanceOption structure containing information about orderable options for the DB instance. |
| `Marker` | string |  | An optional pagination token provided by a previous OrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

### `DescribePendingMaintenanceActions`

- Returns a list of resources (for example, DB instances) that have at least one pending maintenance action.
- HTTP: `POST /` with `Action=DescribePendingMaintenanceActions`
- CLI: `aws neptune describe-pending-maintenance-actions`
- boto3: `describe_pending_maintenance_actions` (client `neptune`)
- IAM actions: `rds:DescribePendingMaintenanceActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PendingMaintenanceActions`, pageSize `MaxRecords`

Request (`DescribePendingMaintenanceActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The ARN of a resource to return pending maintenance actions for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more resources to return pending maintenance actions for.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list will only include pending maintenance actions for the DB clusters identified by these ARNs.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance ARNs. The results list will only include pending maintenance actions for the DB instances identified by these ARNs. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribePendingMaintenanceActions` request. If this parameter is specified, the response includes only records beyond the marker, up to a number of records specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`PendingMaintenanceActionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PendingMaintenanceActions` | list<[ResourcePendingMaintenanceActions](shapes-1.md#resourcependingmaintenanceactions)> |  | A list of the pending maintenance actions for the resource. |
| `Marker` | string |  | An optional pagination token provided by a previous `DescribePendingMaintenanceActions` request. If this parameter is specified, the response includes only records beyond the marker, up to a number of records specified by `MaxRecords`. |

Errors: [`ResourceNotFoundFault`](shapes-1.md#resourcenotfoundfault)

### `DescribeServerlessV2PlatformVersions`

- Describes the properties of specific platform versions for Neptune Serverless.
- HTTP: `POST /` with `Action=DescribeServerlessV2PlatformVersions`
- CLI: `aws neptune describe-serverless-v2-platform-versions`
- boto3: `describe_serverless_v2_platform_versions` (client `neptune`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ServerlessV2PlatformVersions`, pageSize `MaxRecords`

Request (`DescribeServerlessV2PlatformVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | A specific platform version to return details for.<br>Example: `3` |
| `Engine` | string | no |  | The database engine to return platform version details for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter isn't currently supported. |
| `DefaultOnly` | boolean | no |  | Specifies whether to return only the default platform versions for each engine. The default platform version is the version used for new DB clusters. |
| `IncludeAll` | boolean | no |  | Specifies whether to also include platform versions which are no longer in use. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 20<br>Constraints: Minimum 1, maximum 200. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ServerlessV2PlatformVersionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ServerlessV2PlatformVersions` | list<[ServerlessV2PlatformVersionInfo](shapes-1.md#serverlessv2platformversioninfo)> |  | A list of ServerlessV2PlatformVersionInfo elements. |

### `DescribeValidDBInstanceModifications`

- You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB instance. You can use this information when you call ModifyDBInstance.
- HTTP: `POST /` with `Action=DescribeValidDBInstanceModifications`
- CLI: `aws neptune describe-valid-db-instance-modifications`
- boto3: `describe_valid_db_instance_modifications` (client `neptune`)
- IAM actions: `rds:DescribeValidDBInstanceModifications`

Request (`DescribeValidDBInstanceModificationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The customer identifier or the ARN of your DB instance. |

Response (`DescribeValidDBInstanceModificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ValidDBInstanceModificationsMessage` | [ValidDBInstanceModificationsMessage](shapes-1.md#validdbinstancemodificationsmessage) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `FailoverDBCluster`

- Forces a failover for a DB cluster.<br>A failover for a DB cluster promotes one of the Read Replicas (read-only instances) in the DB cluster to be the primary instance (the cluster writer).<br>Amazon Neptune will automatically fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint addresses when the failover is complete.
- HTTP: `POST /` with `Action=FailoverDBCluster`
- CLI: `aws neptune failover-db-cluster`
- boto3: `failover_db_cluster` (client `neptune`)
- IAM actions: `rds:FailoverDBCluster`

Request (`FailoverDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | A DB cluster identifier to force a failover for. This parameter is not case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DBCluster. |
| `TargetDBInstanceIdentifier` | string | no |  | The name of the instance to promote to the primary instance.<br>You must specify the instance identifier for an Read Replica in the DB cluster. For example, `mydbcluster-replica1`. |

Response (`FailoverDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `FailoverGlobalCluster`

- Initiates the failover process for a Neptune global database.<br>A failover for a Neptune global database promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write capabilities for the Neptune global database.<br>Note:<br>This action applies only to Neptune global databases. This action is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide outages, to test disaster recovery scenarios or to reconfigure the global database topology.
- HTTP: `POST /` with `Action=FailoverGlobalCluster`
- CLI: `aws neptune failover-global-cluster`
- boto3: `failover_global_cluster` (client `neptune`)
- IAM actions: `rds:FailoverGlobalCluster`

Request (`FailoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Identifier of the Neptune global database that should be failed over. The identifier is the unique key assigned by the user when the Neptune global database was created. In other words, it's the name of the global database that you want to fail over.<br>Constraints: Must match the identifier of an existing Neptune global database. |
| `TargetDbClusterIdentifier` | string | yes |  | The Amazon Resource Name (ARN) of the secondary Neptune DB cluster that you want to promote to primary for the global database. |
| `AllowDataLoss` | boolean | no |  | Specifies whether to allow data loss for this global database cluster operation. Allowing data loss triggers a global failover operation.<br>If you don't specify `AllowDataLoss`, the global database cluster operation defaults to a switchover.<br>Constraints: Can't be specified together with the `Switchover` parameter. |
| `Switchover` | boolean | no |  | Specifies whether to switch over this global database cluster.<br>Constraints: Can't be specified together with the `AllowDataLoss` parameter. |

Response (`FailoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `ListTagsForResource`

- Lists all tags on an Amazon Neptune resource.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws neptune list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `neptune`)
- IAM actions: `rds:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Neptune resource with tags to be listed. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> |  | List of tags returned by the ListTagsForResource operation. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ModifyDBCluster`

- Modify a setting for a DB cluster. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.
- HTTP: `POST /` with `Action=ModifyDBCluster`
- CLI: `aws neptune modify-db-cluster`
- boto3: `modify_db_cluster` (client `neptune`)
- IAM actions: `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier for the cluster being modified. This parameter is not case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DBCluster. |
| `NewDBClusterIdentifier` | string | no |  | The new DB cluster identifier for the DB cluster when renaming a DB cluster. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>- The first character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Example: `my-cluster2` |
| `ApplyImmediately` | boolean | no |  | A value that specifies whether the modifications in this request and any pending modifications are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the DB cluster. If this parameter is set to `false`, changes to the DB cluster are applied during the next maintenance window.<br>The `ApplyImmediately` parameter only affects `NewDBClusterIdentifier` values. If you set the `ApplyImmediately` parameter value to false, then changes to `NewDBClusterIdentifier` values are applied during the next maintenance window. All other changes are applied immediately, regardless of the value of the `ApplyImmediately` parameter.<br>Default: `false` |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. You must specify a minimum value of 1.<br>Default: 1<br>Constraints:<br>- Must be a value from 1 to 35 |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to use for the DB cluster. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the DB cluster will belong to. |
| `Port` | integer | no |  | The port number on which the DB cluster accepts connections.<br>Constraints: Value must be `1150-65535`<br>Default: The same port as the original DB cluster. |
| `MasterUserPassword` | string | no |  | Not supported by Neptune. |
| `OptionGroupName` | string | no |  | Not supported by Neptune. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Region.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Region, occurring on a random day of the week.<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Constraints: Minimum 30-minute window. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | True to enable mapping of Amazon Identity and Access Management (IAM) accounts to database accounts, and otherwise false.<br>Default: `false` |
| `CloudwatchLogsExportConfiguration` | [CloudwatchLogsExportConfiguration](shapes-1.md#cloudwatchlogsexportconfiguration) | no |  | The configuration setting for the log types to be enabled for export to CloudWatch Logs for a specific DB cluster. See [Using the CLI to publish Neptune audit logs to CloudWatch Logs](https://docs.aws.amazon.com/neptune/latest/userguide/cloudwatch-logs.html#cloudwatch-logs-cli). |
| `EngineVersion` | string | no |  | The version number of the database engine to which you want to upgrade. Changing this parameter results in an outage. The change is applied during the next maintenance window unless the `ApplyImmediately` parameter is set to true.<br>For a list of valid engine versions, see [Engine Releases for Amazon Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/engine-releases.html), or call DescribeDBEngineVersions. |
| `AllowMajorVersionUpgrade` | boolean | no |  | A value that indicates whether upgrades between different major versions are allowed.<br>Constraints: You must set the allow-major-version-upgrade flag when providing an `EngineVersion` parameter that uses a different major version than the DB cluster's current version. |
| `DBInstanceParameterGroupName` | string | no |  | The name of the DB parameter group to apply to all instances of the DB cluster.<br>Note:<br>When you apply a parameter group using `DBInstanceParameterGroupName`, parameter changes aren't applied during the next maintenance window but instead are applied immediately.<br>Default: The existing name setting<br>Constraints:<br>- The DB parameter group must be in the same DB parameter group family as the target DB cluster version.<br>- The `DBInstanceParameterGroupName` parameter is only valid in combination with the `AllowMajorVersionUpgrade` parameter. |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is disabled. |
| `CopyTagsToSnapshot` | boolean | no |  | If set to `true`, tags are copied to any snapshot of the DB cluster that is created. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>Valid Values:<br>- `standard` – ( the default ) Configures cost-effective database storage for applications with moderate to small I/O usage.<br>- `iopt1` – Enables [I/O-Optimized storage](https://docs.aws.amazon.com/neptune/latest/userguide/storage-types.html#provisioned-iops-storage) that's designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low I/O latency and consistent I/O throughput.<br>Neptune I/O-Optimized storage is only available starting with engine release 1.3.0.0. |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4` – The DB cluster uses only IPv4 addresses for communication.<br>- `DUAL` – The DB cluster uses both IPv4 and IPv6 addresses for communication. The DB subnet group associated with the cluster must support IPv6. |

Response (`ModifyDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-1.md#invaliddbsecuritygroupstatefault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NetworkTypeNotSupportedFault`](shapes-1.md#networktypenotsupportedfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-1.md#storagetypenotsupportedfault)

### `ModifyDBClusterEndpoint`

- Modifies the properties of an endpoint in an Amazon Neptune DB cluster.
- HTTP: `POST /` with `Action=ModifyDBClusterEndpoint`
- CLI: `aws neptune modify-db-cluster-endpoint`
- boto3: `modify_db_cluster_endpoint` (client `neptune`)
- IAM actions: `rds:ModifyDBClusterEndpoint`

Request (`ModifyDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier of the endpoint to modify. This parameter is stored as a lowercase string. |
| `EndpointType` | string | no |  | The type of the endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |

Response (`ModifyDBClusterEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterEndpointIdentifier` | string |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string |  | The DNS address of the endpoint. |
| `Status` | string |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that cannot be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string |  | The Amazon Resource Name (ARN) for the endpoint. |

Errors: [`DBClusterEndpointNotFoundFault`](shapes-1.md#dbclusterendpointnotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-1.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `ModifyDBClusterParameterGroup`

- Modifies the parameters of a DB cluster parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Note:<br>Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot without failover to the DB cluster associated with the parameter group before the change can take effect.<br>Important:<br>After you create a DB cluster parameter group, you should wait at least 5 minutes before creating your first DB cluster that uses that DB cluster parameter group as the default parameter group. This allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for a new DB cluster. This is especially important for parameters that are critical when creating the default database for a DB cluster, such as the character set for the default database defined by the `character_set_database` parameter. You can use the Parameter Groups option of the Amazon Neptune console or the DescribeDBClusterParameters command to verify that your DB cluster parameter group has been created or modified.
- HTTP: `POST /` with `Action=ModifyDBClusterParameterGroup`
- CLI: `aws neptune modify-db-cluster-parameter-group`
- boto3: `modify_db_cluster_parameter_group` (client `neptune`)
- IAM actions: `rds:ModifyDBClusterParameterGroup`

Request (`ModifyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group to modify. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | yes |  | A list of parameters in the DB cluster parameter group to modify. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `ModifyDBClusterSnapshotAttribute`

- Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot.<br>To share a manual DB cluster snapshot with other Amazon accounts, specify `restore` as the `AttributeName` and use the `ValuesToAdd` parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB cluster snapshot. Use the value `all` to make the manual DB cluster snapshot public, which means that it can be copied or restored by all Amazon accounts. Do not add the `all` value for any manual DB cluster snapshots that contain private information that you don't want available to all Amazon accounts. If a manual DB cluster snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the `ValuesToAdd` parameter. You can't use `all` as a value for that parameter in this case.<br>To view which Amazon accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot public or private, use the DescribeDBClusterSnapshotAttributes API action.
- HTTP: `POST /` with `Action=ModifyDBClusterSnapshotAttribute`
- CLI: `aws neptune modify-db-cluster-snapshot-attribute`
- boto3: `modify_db_cluster_snapshot_attribute` (client `neptune`)
- IAM actions: `rds:ModifyDBClusterSnapshotAttribute`

Request (`ModifyDBClusterSnapshotAttributeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the DB cluster snapshot to modify the attributes for. |
| `AttributeName` | string | yes |  | The name of the DB cluster snapshot attribute to modify.<br>To manage authorization for other Amazon accounts to copy or restore a manual DB cluster snapshot, set this value to `restore`. |
| `ValuesToAdd` | list<string> | no |  | A list of DB cluster snapshot attributes to add to the attribute specified by `AttributeName`.<br>To authorize other Amazon accounts to copy or restore a manual DB cluster snapshot, set this list to include one or more Amazon account IDs, or `all` to make the manual DB cluster snapshot restorable by any Amazon account. Do not add the `all` value for any manual DB cluster snapshots that contain private information that you don't want available to all Amazon accounts. |
| `ValuesToRemove` | list<string> | no |  | A list of DB cluster snapshot attributes to remove from the attribute specified by `AttributeName`.<br>To remove authorization for other Amazon accounts to copy or restore a manual DB cluster snapshot, set this list to include one or more Amazon account identifiers, or `all` to remove authorization for any Amazon account to copy or restore the DB cluster snapshot. If you specify `all`, an Amazon account whose account ID is explicitly added to the `restore` attribute can still copy or restore a manual DB cluster snapshot. |

Response (`ModifyDBClusterSnapshotAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`SharedSnapshotQuotaExceededFault`](shapes-1.md#sharedsnapshotquotaexceededfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptune/service/2014-10-31/neptune-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/neptune/2014-10-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
