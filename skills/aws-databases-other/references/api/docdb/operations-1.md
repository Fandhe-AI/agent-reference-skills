---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/docdb/service/2014-10-31/docdb-2014-10-31.json
---

# Amazon DocumentDB with MongoDB compatibility operations (docdb)

## Signature / Usage

Operations of `docdb` (sdkId `DocDB`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddSourceIdentifierToSubscription`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=AddSourceIdentifierToSubscription&Version=2014-10-31
```

## Options / Props

### `AddSourceIdentifierToSubscription`

- Adds a source identifier to an existing event notification subscription.
- HTTP: `POST /` with `Action=AddSourceIdentifierToSubscription`
- CLI: `aws docdb add-source-identifier-to-subscription`
- boto3: `add_source_identifier_to_subscription` (client `docdb`)
- IAM actions: `rds:AddSourceIdentifierToSubscription`

Request (`AddSourceIdentifierToSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the Amazon DocumentDB event notification subscription that you want to add a source identifier to. |
| `SourceIdentifier` | string | yes |  | The identifier of the event source to be added:<br>- If the source type is an instance, a `DBInstanceIdentifier` must be provided.<br>- If the source type is a security group, a `DBSecurityGroupName` must be provided.<br>- If the source type is a parameter group, a `DBParameterGroupName` must be provided.<br>- If the source type is a snapshot, a `DBSnapshotIdentifier` must be provided. |

Response (`AddSourceIdentifierToSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `AddTagsToResource`

- Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to track costs that are associated with Amazon DocumentDB resources or in a `Condition` statement in an Identity and Access Management (IAM) policy for Amazon DocumentDB.
- HTTP: `POST /` with `Action=AddTagsToResource`
- CLI: `aws docdb add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`

Request (`AddTagsToResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon DocumentDB resource that the tags are added to. This value is an Amazon Resource Name . |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to be assigned to the Amazon DocumentDB resource. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ApplyPendingMaintenanceAction`

- Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).
- HTTP: `POST /` with `Action=ApplyPendingMaintenanceAction`
- CLI: `aws docdb apply-pending-maintenance-action`
- boto3: `apply_pending_maintenance_action` (client `docdb`)
- IAM actions: `rds:ApplyPendingMaintenanceAction`

Request (`ApplyPendingMaintenanceActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | yes |  | The Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to. |
| `ApplyAction` | string | yes |  | The pending maintenance action to apply to this resource.<br>Valid values: `system-update`, `db-upgrade`, `serverless-platform-version-update` |
| `OptInType` | string | yes |  | A value that specifies the type of opt-in request or undoes an opt-in request. An opt-in request of type `immediate` can't be undone.<br>Valid values:<br>- `immediate` - Apply the maintenance action immediately.<br>- `next-maintenance` - Apply the maintenance action during the next maintenance window for the resource.<br>- `undo-opt-in` - Cancel any existing `next-maintenance` opt-in requests. |

Response (`ApplyPendingMaintenanceActionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePendingMaintenanceActions` | [ResourcePendingMaintenanceActions](shapes-1.md#resourcependingmaintenanceactions) |  |  |

Errors: [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`ResourceNotFoundFault`](shapes-1.md#resourcenotfoundfault)

### `CopyDBClusterParameterGroup`

- Copies the specified cluster parameter group.
- HTTP: `POST /` with `Action=CopyDBClusterParameterGroup`
- CLI: `aws docdb copy-db-cluster-parameter-group`
- boto3: `copy_db_cluster_parameter_group` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup`

Request (`CopyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterParameterGroupIdentifier` | string | yes |  | The identifier or Amazon Resource Name (ARN) for the source cluster parameter group.<br>Constraints:<br>- Must specify a valid cluster parameter group.<br>- If the source cluster parameter group is in the same Amazon Web Services Region as the copy, specify a valid parameter group identifier; for example, `my-db-cluster-param-group`, or a valid ARN.<br>- If the source parameter group is in a different Amazon Web Services Region than the copy, specify a valid cluster parameter group ARN; for example, `arn:aws:rds:us-east-1:123456789012:sample-cluster:sample-parameter-group`. |
| `TargetDBClusterParameterGroupIdentifier` | string | yes |  | The identifier for the copied cluster parameter group.<br>Constraints:<br>- Cannot be null, empty, or blank.<br>- Must contain from 1 to 255 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster-param-group1` |
| `TargetDBClusterParameterGroupDescription` | string | yes |  | A description for the copied cluster parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags that are to be assigned to the parameter group. |

Response (`CopyDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CopyDBClusterSnapshot`

- Copies a snapshot of a cluster.<br>To copy a cluster snapshot from a shared manual cluster snapshot, `SourceDBClusterSnapshotIdentifier` must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region.<br>To cancel the copy operation after it is in progress, delete the target cluster snapshot identified by `TargetDBClusterSnapshotIdentifier` while that cluster snapshot is in the copying status.
- HTTP: `POST /` with `Action=CopyDBClusterSnapshot`
- CLI: `aws docdb copy-db-cluster-snapshot`
- boto3: `copy_db_cluster_snapshot` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot`

Request (`CopyDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the cluster snapshot to copy. This parameter is not case sensitive.<br>Constraints:<br>- Must specify a valid cluster snapshot in the available state.<br>- If the source cluster snapshot is in the same Amazon Web Services Region as the copy, specify a valid snapshot identifier.<br>- If the source cluster snapshot is in a different Amazon Web Services Region or owned by another Amazon Web Services account, specify the snapshot ARN.<br>Example: `my-cluster-snapshot1` |
| `TargetDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the new cluster snapshot to create from the source cluster snapshot. This parameter is not case sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster-snapshot2` |
| `KmsKeyId` | string | no |  | The KMS key ID for an encrypted cluster snapshot. The KMS key ID is the Amazon Resource Name (ARN), KMS key identifier, or the KMS key alias for the KMS encryption key.<br>If you copy an encrypted cluster snapshot from your Amazon Web Services account, you can specify a value for `KmsKeyId` to encrypt the copy with a new KMS encryption key. If you don't specify a value for `KmsKeyId`, then the copy of the cluster snapshot is encrypted with the same KMS key as the source cluster snapshot.<br>If you copy an encrypted cluster snapshot that is shared from another Amazon Web Services account, then you must specify a value for `KmsKeyId`.<br>To copy an encrypted cluster snapshot to another Amazon Web Services Region, set `KmsKeyId` to the KMS key ID that you want to use to encrypt the copy of the cluster snapshot in the destination Region. KMS encryption keys are specific to the Amazon Web Services Region that they are created in, and you can't use encryption keys from one Amazon Web Services Region in another Amazon Web Services Region.<br>If you copy an unencrypted cluster snapshot and specify a value for the `KmsKeyId` parameter, an error is returned. |
| `PreSignedUrl` | string | no |  | The URL that contains a Signature Version 4 signed request for the`CopyDBClusterSnapshot` API action in the Amazon Web Services Region that contains the source cluster snapshot to copy. You must use the `PreSignedUrl` parameter when copying a cluster snapshot from another Amazon Web Services Region.<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a pre-signed URL that is a valid request for the operation that can be executed in the source Amazon Web Services Region.<br>The presigned URL must be a valid request for the `CopyDBClusterSnapshot` API action that can be executed in the source Amazon Web Services Region that contains the cluster snapshot to be copied. The presigned URL request must contain the following parameter values:<br>- `SourceRegion` - The ID of the region that contains the snapshot to be copied.<br>- `SourceDBClusterSnapshotIdentifier` - The identifier for the the encrypted cluster snapshot to be copied. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are copying an encrypted cluster snapshot from the us-east-1 Amazon Web Services Region, then your `SourceDBClusterSnapshotIdentifier` looks something like the following: `arn:aws:rds:us-east-1:12345678012:sample-cluster:sample-cluster-snapshot`.<br>- `TargetDBClusterSnapshotIdentifier` - The identifier for the new cluster snapshot to be created. This parameter isn't case sensitive. |
| `CopyTags` | boolean | no |  | Set to `true` to copy all tags from the source cluster snapshot to the target cluster snapshot, and otherwise `false`. The default is `false`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the cluster snapshot. |

Response (`CopyDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `CreateDBCluster`

- Creates a new Amazon DocumentDB cluster.
- HTTP: `POST /` with `Action=CreateDBCluster`
- CLI: `aws docdb create-db-cluster`
- boto3: `create_db_cluster` (client `docdb`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `iam:PassRole`

Request (`CreateDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | A list of Amazon EC2 Availability Zones that instances in the cluster can be created in. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. You must specify a minimum value of 1.<br>Default: 1<br>Constraints:<br>- Must be a value from 1 to 35. |
| `DBClusterIdentifier` | string | yes |  | The cluster identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster` |
| `DBClusterParameterGroupName` | string | no |  | The name of the cluster parameter group to associate with this cluster. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this cluster. |
| `DBSubnetGroupName` | string | no |  | A subnet group to associate with this cluster.<br>Constraints: Must match the name of an existing `DBSubnetGroup`. Must not be default.<br>Example: `mySubnetgroup` |
| `Engine` | string | yes |  | The name of the database engine to be used for this cluster.<br>Valid values: `docdb` |
| `EngineVersion` | string | no |  | The version number of the database engine to use. Amazon DocumentDB resolves the value of this parameter as follows:<br>- If you omit this parameter or specify `8.0`, Amazon DocumentDB uses the newest available 8.0 minor version in the Amazon Web Services Region.<br>- If you specify `5.0`, Amazon DocumentDB uses the 5.0 long-term support (LTS) minor version. This resolution moves only when a new 5.0 LTS minor version is declared.<br>- If you specify a fully qualified version, such as `8.0.1` or `5.0.2`, Amazon DocumentDB uses exactly that version.<br>For production workloads, explicitly declare this parameter with a fully qualified engine version rather than relying on resolution. A fully qualified version keeps the engine version of the cluster independent of the Amazon Web Services Region in which you create it and of the minor versions that are available when the request is made. This matters most for requests issued by scripts, automation, infrastructure-as-code templates, and pinned SDK clients. |
| `Port` | integer | no |  | The port number on which the instances in the cluster accept connections. |
| `MasterUsername` | string | no |  | The name of the master user for the cluster.<br>Constraints:<br>- Must be from 1 to 63 letters or numbers.<br>- The first character must be a letter.<br>- Cannot be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no |  | The password for the master database user. This password can contain any printable ASCII character except forward slash (/), double quote ("), or the "at" symbol (@).<br>Constraints: Must contain from 8 to 100 characters. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the cluster. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the cluster is encrypted. |
| `KmsKeyId` | string | no |  | The KMS key identifier for an encrypted cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a cluster using the same Amazon Web Services account that owns the KMS encryption key that is used to encrypt the new cluster, you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>If an encryption key is not specified in `KmsKeyId`:<br>- If the `StorageEncrypted` parameter is `true`, Amazon DocumentDB uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Regions. |
| `PreSignedUrl` | string | no |  | Not currently supported. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | A list of log types that need to be enabled for exporting to Amazon CloudWatch Logs. You can enable audit logs or profiler logs. For more information, see [Auditing Amazon DocumentDB Events](https://docs.aws.amazon.com/documentdb/latest/devguide/event-auditing.html) and [Profiling Amazon DocumentDB Operations](https://docs.aws.amazon.com/documentdb/latest/devguide/profiling.html). |
| `DeletionProtection` | boolean | no |  | Specifies whether this cluster can be deleted. If `DeletionProtection` is enabled, the cluster cannot be deleted unless it is modified and `DeletionProtection` is disabled. `DeletionProtection` protects clusters from being accidentally deleted. |
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the new global cluster. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard`<br>Note:<br>When you create an Amazon DocumentDB cluster with the storage type set to `iopt1`, the storage type is returned in the response. The storage type isn't returned when you set it to `standard`. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of an Amazon DocumentDB Serverless cluster. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>Constraint: You can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager. This setting is valid only if the master user password is managed by Amazon DocumentDB in Amazon Web Services Secrets Manager for the DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `NetworkType` | string | no |  | The network type of the cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [DocumentDB clusters in a VPC](https://docs.aws.amazon.com/documentdb/latest/devguide/vpc-clusters.html) in the Amazon DocumentDB Developer Guide.<br>Valid Values: `IPV4` \| `DUAL` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy them. |

Response (`CreateDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-1.md#networktypenotsupported), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `CreateDBClusterParameterGroup`

- Creates a new cluster parameter group.<br>Parameters in a cluster parameter group apply to all of the instances in a cluster.<br>A cluster parameter group is initially created with the default parameters for the database engine used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the `default.docdb3.6` cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster parameter group and you want to modify a value in it, you must first [create a new parameter group](https://docs.aws.amazon.com/documentdb/latest/devguide/cluster_parameter_group-create.html) or [copy an existing parameter group](https://docs.aws.amazon.com/documentdb/latest/devguide/cluster_parameter_group-copy.html), modify it, and then apply the modified parameter group to your cluster. For the new cluster parameter group and associated settings to take effect, you must then reboot the instances in the cluster without failover. For more information, see [Modifying Amazon DocumentDB Cluster Parameter Groups](https://docs.aws.amazon.com/documentdb/latest/devguide/cluster_parameter_group-modify.html).
- HTTP: `POST /` with `Action=CreateDBClusterParameterGroup`
- CLI: `aws docdb create-db-cluster-parameter-group`
- boto3: `create_db_cluster_parameter_group` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup`

Request (`CreateDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the cluster parameter group.<br>Constraints:<br>- Must not match the name of an existing `DBClusterParameterGroup`.<br>Note:<br>This value is stored as a lowercase string. |
| `DBParameterGroupFamily` | string | yes |  | The cluster parameter group family name. |
| `Description` | string | yes |  | The description for the cluster parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the cluster parameter group. |

Response (`CreateDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

### `CreateDBClusterSnapshot`

- Creates a snapshot of a cluster.
- HTTP: `POST /` with `Action=CreateDBClusterSnapshot`
- CLI: `aws docdb create-db-cluster-snapshot`
- boto3: `create_db_cluster_snapshot` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`

Request (`CreateDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the cluster snapshot. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster-snapshot1` |
| `DBClusterIdentifier` | string | yes |  | The identifier of the cluster to create a snapshot for. This parameter is not case sensitive.<br>Constraints:<br>- Must match the identifier of an existing `DBCluster`.<br>Example: `my-cluster` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the cluster snapshot. |

Response (`CreateDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `CreateDBInstance`

- Creates a new instance.
- HTTP: `POST /` with `Action=CreateDBInstance`
- CLI: `aws docdb create-db-instance`
- boto3: `create_db_instance` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole`

Request (`CreateDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `DBInstanceClass` | string | yes |  | The compute and memory capacity of the instance; for example, `db.r5.large`. |
| `Engine` | string | yes |  | The name of the database engine to be used for this instance.<br>Valid value: `docdb` |
| `AvailabilityZone` | string | no |  | The Amazon EC2 Availability Zone that the instance is created in.<br>Default: A random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region.<br>Example: `us-east-1d` |
| `PreferredMaintenanceWindow` | string | no |  | The time range each week during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `AutoMinorVersionUpgrade` | boolean | no |  | This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor version upgrades regardless of the value set.<br>Default: `false` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the instance. You can assign up to 10 tags to an instance. |
| `DBClusterIdentifier` | string | yes |  | The identifier of the cluster that the instance will belong to. |
| `CopyTagsToSnapshot` | boolean | no |  | A value that indicates whether to copy tags from the DB instance to snapshots of the DB instance. By default, tags are not copied. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after a failure of the existing primary instance.<br>Default: 1<br>Valid values: 0-15 |
| `EnablePerformanceInsights` | boolean | no |  | A value that indicates whether to enable Performance Insights for the DB Instance. For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/documentdb/latest/devguide/performance-insights.html). |
| `PerformanceInsightsKMSKeyId` | string | no |  | The KMS key identifier for encryption of Performance Insights data.<br>The KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you do not specify a value for PerformanceInsightsKMSKeyId, then Amazon DocumentDB uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services region. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>For more information, see [Updating Your Amazon DocumentDB TLS Certificates](https://docs.aws.amazon.com/documentdb/latest/devguide/ca_cert_rotation.html) and [Encrypting Data in Transit](https://docs.aws.amazon.com/documentdb/latest/devguide/security.encryption.ssl.html) in the Amazon DocumentDB Developer Guide. |

Response (`CreateDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InstanceQuotaExceededFault`](shapes-1.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-1.md#insufficientdbinstancecapacityfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-1.md#storagetypenotsupportedfault)

### `CreateDBSubnetGroup`

- Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones in the Amazon Web Services Region.
- HTTP: `POST /` with `Action=CreateDBSubnetGroup`
- CLI: `aws docdb create-db-subnet-group`
- boto3: `create_db_subnet_group` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup`

Request (`CreateDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the subnet group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 letters, numbers, periods, underscores, spaces, or hyphens. Must not be default.<br>Example: `mySubnetgroup` |
| `DBSubnetGroupDescription` | string | yes |  | The description for the subnet group. |
| `SubnetIds` | list<string> | yes |  | The Amazon EC2 subnet IDs for the subnet group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the subnet group. |

Response (`CreateDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupAlreadyExistsFault`](shapes-1.md#dbsubnetgroupalreadyexistsfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupQuotaExceededFault`](shapes-1.md#dbsubnetgroupquotaexceededfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet)

### `CreateEventSubscription`

- Creates an Amazon DocumentDB event notification subscription. This action requires a topic Amazon Resource Name (ARN) created by using the Amazon DocumentDB console, the Amazon SNS console, or the Amazon SNS API. To obtain an ARN with Amazon SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the Amazon SNS console.<br>You can specify the type of source (`SourceType`) that you want to be notified of. You can also provide a list of Amazon DocumentDB sources (`SourceIds`) that trigger the events, and you can provide a list of event categories (`EventCategories`) for events that you want to be notified of. For example, you can specify `SourceType = db-instance`, `SourceIds = mydbinstance1, mydbinstance2` and `EventCategories = Availability, Backup`.<br>If you specify both the `SourceType` and `SourceIds` (such as `SourceType = db-instance` and `SourceIdentifier = myDBInstance1`), you are notified of all the `db-instance` events for the specified source. If you specify a `SourceType` but do not specify a `SourceIdentifier`, you receive notice of the events for that source type for all your Amazon DocumentDB sources. If you do not specify either the `SourceType` or the `SourceIdentifier`, you are notified of events generated from all Amazon DocumentDB sources belonging to your customer account.
- HTTP: `POST /` with `Action=CreateEventSubscription`
- CLI: `aws docdb create-event-subscription`
- boto3: `create_event_subscription` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateEventSubscription`

Request (`CreateEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the subscription.<br>Constraints: The name must be fewer than 255 characters. |
| `SnsTopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. Amazon SNS creates the ARN when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by an instance, you would set this parameter to `db-instance`. If this value is not specified, all events are returned.<br>Valid values: `db-instance`, `db-cluster`, `db-parameter-group`, `db-security-group`, `db-cluster-snapshot` |
| `EventCategories` | list<string> | no |  | A list of event categories for a `SourceType` that you want to subscribe to. |
| `SourceIds` | list<string> | no |  | The list of identifiers of the event sources for which events are returned. If not specified, then all sources are included in the response. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens.<br>Constraints:<br>- If `SourceIds` are provided, `SourceType` must also be provided.<br>- If the source type is an instance, a `DBInstanceIdentifier` must be provided.<br>- If the source type is a security group, a `DBSecurityGroupName` must be provided.<br>- If the source type is a parameter group, a `DBParameterGroupName` must be provided.<br>- If the source type is a snapshot, a `DBSnapshotIdentifier` must be provided. |
| `Enabled` | boolean | no |  | A Boolean value; set to `true` to activate the subscription, set to `false` to create the subscription but not active it. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the event subscription. |

Response (`CreateEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-1.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-1.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-1.md#snstopicarnnotfoundfault), [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionAlreadyExistFault`](shapes-1.md#subscriptionalreadyexistfault), [`SubscriptionCategoryNotFoundFault`](shapes-1.md#subscriptioncategorynotfoundfault)

### `CreateGlobalCluster`

- Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary clusters. Global clusters uses storage-based fast replication across regions with latencies less than one second, using dedicated infrastructure with no impact to your workload’s performance.<br>You can create a global cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing cluster during the create operation, and this cluster becomes the primary of the global cluster.<br>Note:<br>This action only applies to Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=CreateGlobalCluster`
- CLI: `aws docdb create-global-cluster`
- boto3: `create_global_cluster` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateGlobalCluster`

Request (`CreateGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the new global cluster. |
| `SourceDBClusterIdentifier` | string | no |  | The Amazon Resource Name (ARN) to use as the primary cluster of the global cluster. This parameter is optional. |
| `Engine` | string | no |  | The name of the database engine to be used for this cluster. |
| `EngineVersion` | string | no |  | The engine version of the global cluster. |
| `DeletionProtection` | boolean | no |  | The deletion protection setting for the new global cluster. The global cluster can't be deleted when deletion protection is enabled. |
| `DatabaseName` | string | no |  | The name for your database of up to 64 alpha-numeric characters. If you do not provide a name, Amazon DocumentDB will not create a database in the global cluster you are creating. |
| `StorageEncrypted` | boolean | no |  | The storage encryption setting for the new global cluster. |

Response (`CreateGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterAlreadyExistsFault`](shapes-1.md#globalclusteralreadyexistsfault), [`GlobalClusterQuotaExceededFault`](shapes-1.md#globalclusterquotaexceededfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `DeleteDBCluster`

- Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.
- HTTP: `POST /` with `Action=DeleteDBCluster`
- CLI: `aws docdb delete-db-cluster`
- boto3: `delete_db_cluster` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance`

Request (`DeleteDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The cluster identifier for the cluster to be deleted. This parameter isn't case sensitive.<br>Constraints:<br>- Must match an existing `DBClusterIdentifier`. |
| `SkipFinalSnapshot` | boolean | no |  | Determines whether a final cluster snapshot is created before the cluster is deleted. If `true` is specified, no cluster snapshot is created. If `false` is specified, a cluster snapshot is created before the DB cluster is deleted.<br>Note:<br>If `SkipFinalSnapshot` is `false`, you must specify a `FinalDBSnapshotIdentifier` parameter.<br>Default: `false` |
| `FinalDBSnapshotIdentifier` | string | no |  | The cluster snapshot identifier of the new cluster snapshot created when `SkipFinalSnapshot` is set to `false`.<br>Note:<br>Specifying this parameter and also setting the `SkipFinalShapshot` parameter to `true` results in an error.<br>Constraints:<br>- Must be from 1 to 255 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |

Response (`DeleteDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `DeleteDBClusterParameterGroup`

- Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated with any clusters.
- HTTP: `POST /` with `Action=DeleteDBClusterParameterGroup`
- CLI: `aws docdb delete-db-cluster-parameter-group`
- boto3: `delete_db_cluster_parameter_group` (client `docdb`)
- IAM actions: `rds:DeleteDBClusterParameterGroup`

Request (`DeleteDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the cluster parameter group.<br>Constraints:<br>- Must be the name of an existing cluster parameter group.<br>- You can't delete a default cluster parameter group.<br>- Cannot be associated with any clusters. |

Response: none

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `DeleteDBClusterSnapshot`

- Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated.<br>Note:<br>The cluster snapshot must be in the `available` state to be deleted.
- HTTP: `POST /` with `Action=DeleteDBClusterSnapshot`
- CLI: `aws docdb delete-db-cluster-snapshot`
- boto3: `delete_db_cluster_snapshot` (client `docdb`)
- IAM actions: `rds:DeleteDBClusterSnapshot`

Request (`DeleteDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier of the cluster snapshot to delete.<br>Constraints: Must be the name of an existing cluster snapshot in the `available` state. |

Response (`DeleteDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-1.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault)

### `DeleteDBInstance`

- Deletes a previously provisioned instance.
- HTTP: `POST /` with `Action=DeleteDBInstance`
- CLI: `aws docdb delete-db-instance`
- boto3: `delete_db_instance` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase`

Request (`DeleteDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The instance identifier for the instance to be deleted. This parameter isn't case sensitive.<br>Constraints:<br>- Must match the name of an existing instance. |

Response (`DeleteDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault)

### `DeleteDBSubnetGroup`

- Deletes a subnet group.<br>Note:<br>The specified database subnet group must not be associated with any DB instances.
- HTTP: `POST /` with `Action=DeleteDBSubnetGroup`
- CLI: `aws docdb delete-db-subnet-group`
- boto3: `delete_db_subnet_group` (client `docdb`)
- IAM actions: `rds:DeleteDBSubnetGroup`

Request (`DeleteDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name of the database subnet group to delete.<br>Note:<br>You can't delete the default subnet group.<br>Constraints:<br>Must match the name of an existing `DBSubnetGroup`. Must not be default.<br>Example: `mySubnetgroup` |

Response: none

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidDBSubnetStateFault`](shapes-1.md#invaliddbsubnetstatefault)

### `DeleteEventSubscription`

- Deletes an Amazon DocumentDB event notification subscription.
- HTTP: `POST /` with `Action=DeleteEventSubscription`
- CLI: `aws docdb delete-event-subscription`
- boto3: `delete_event_subscription` (client `docdb`)
- IAM actions: `rds:DeleteEventSubscription`

Request (`DeleteEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the Amazon DocumentDB event notification subscription that you want to delete. |

Response (`DeleteEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`InvalidEventSubscriptionStateFault`](shapes-1.md#invalideventsubscriptionstatefault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `DeleteGlobalCluster`

- Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before attempting to delete a global cluster.<br>Note:<br>This action only applies to Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=DeleteGlobalCluster`
- CLI: `aws docdb delete-global-cluster`
- boto3: `delete_global_cluster` (client `docdb`)
- IAM actions: `rds:DeleteGlobalCluster`

Request (`DeleteGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the global cluster being deleted. |

Response (`DeleteGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `DescribeCertificates`

- Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web Services account.
- HTTP: `POST /` with `Action=DescribeCertificates`
- CLI: `aws docdb describe-certificates`
- boto3: `describe_certificates` (client `docdb`)
- IAM actions: `rds:DescribeCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Certificates`, pageSize `MaxRecords`

Request (`DescribeCertificatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | The user-supplied certificate identifier. If this parameter is specified, information for only the specified certificate is returned. If this parameter is omitted, a list of up to `MaxRecords` certificates is returned. This parameter is not case sensitive.<br>Constraints<br>- Must match an existing `CertificateIdentifier`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints:<br>- Minimum: 20<br>- Maximum: 100 |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeCertificates` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CertificateMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> |  | A list of certificates for this Amazon Web Services account. |
| `Marker` | string |  | An optional pagination token provided if the number of records retrieved is greater than `MaxRecords`. If this parameter is specified, the marker specifies the next record in the list. Including the value of `Marker` in the next call to `DescribeCertificates` results in the next page of certificates. |

Errors: [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault)

### `DescribeDBClusterParameterGroups`

- Returns a list of `DBClusterParameterGroup` descriptions. If a `DBClusterParameterGroupName` parameter is specified, the list contains only the description of the specified cluster parameter group.
- HTTP: `POST /` with `Action=DescribeDBClusterParameterGroups`
- CLI: `aws docdb describe-db-cluster-parameter-groups`
- boto3: `describe_db_cluster_parameter_groups` (client `docdb`)
- IAM actions: `rds:DescribeDBClusterParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterParameterGroups`, pageSize `MaxRecords`

Request (`DescribeDBClusterParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | The name of a specific cluster parameter group to return details for.<br>Constraints:<br>- If provided, must match the name of an existing `DBClusterParameterGroup`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterParameterGroups` | list<[DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup)> |  | A list of cluster parameter groups. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBClusterParameters`

- Returns the detailed parameter list for a particular cluster parameter group.
- HTTP: `POST /` with `Action=DescribeDBClusterParameters`
- CLI: `aws docdb describe-db-cluster-parameters`
- boto3: `describe_db_cluster_parameters` (client `docdb`)
- IAM actions: `rds:DescribeDBClusterParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeDBClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of a specific cluster parameter group to return parameter details for.<br>Constraints:<br>- If provided, must match the name of an existing `DBClusterParameterGroup`. |
| `Source` | string | no |  | A value that indicates to return only parameters for a specific source. Parameter sources can be `engine`, `service`, or `customer`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | Provides a list of parameters for the cluster parameter group. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

### `DescribeDBClusterSnapshotAttributes`

- Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot.<br>When you share snapshots with other Amazon Web Services accounts, `DescribeDBClusterSnapshotAttributes` returns the `restore` attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the manual cluster snapshot. If `all` is included in the list of values for the `restore` attribute, then the manual cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshotAttributes`
- CLI: `aws docdb describe-db-cluster-snapshot-attributes`
- boto3: `describe_db_cluster_snapshot_attributes` (client `docdb`)
- IAM actions: `rds:DescribeDBClusterSnapshotAttributes`

Request (`DescribeDBClusterSnapshotAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the cluster snapshot to describe the attributes for. |

Response (`DescribeDBClusterSnapshotAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

### `DescribeDBClusterSnapshots`

- Returns information about cluster snapshots. This API operation supports pagination.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshots`
- CLI: `aws docdb describe-db-cluster-snapshots`
- boto3: `describe_db_cluster_snapshots` (client `docdb`)
- IAM actions: `rds:DescribeDBClusterSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterSnapshots`, pageSize `MaxRecords`

Request (`DescribeDBClusterSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The ID of the cluster to retrieve the list of cluster snapshots for. This parameter can't be used with the `DBClusterSnapshotIdentifier` parameter. This parameter is not case sensitive.<br>Constraints:<br>- If provided, must match the identifier of an existing `DBCluster`. |
| `DBClusterSnapshotIdentifier` | string | no |  | A specific cluster snapshot identifier to describe. This parameter can't be used with the `DBClusterIdentifier` parameter. This value is stored as a lowercase string.<br>Constraints:<br>- If provided, must match the identifier of an existing `DBClusterSnapshot`.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `SnapshotType` | string | no |  | The type of cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account.<br>- `manual` - Return all cluster snapshots that you have manually created for your Amazon Web Services account.<br>- `shared` - Return all manual cluster snapshots that have been shared to your Amazon Web Services account.<br>- `public` - Return all cluster snapshots that have been marked as public.<br>If you don't specify a `SnapshotType` value, then both automated and manual cluster snapshots are returned. You can include shared cluster snapshots with these results by setting the `IncludeShared` parameter to `true`. You can include public cluster snapshots with these results by setting the`IncludePublic` parameter to `true`.<br>The `IncludeShared` and `IncludePublic` parameters don't apply for `SnapshotType` values of `manual` or `automated`. The `IncludePublic` parameter doesn't apply when `SnapshotType` is set to `shared`. The `IncludeShared` parameter doesn't apply when `SnapshotType` is set to `public`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `IncludeShared` | boolean | no |  | Set to `true` to include shared manual cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore, and otherwise `false`. The default is `false`. |
| `IncludePublic` | boolean | no |  | Set to `true` to include manual cluster snapshots that are public and can be copied or restored by any Amazon Web Services account, and otherwise `false`. The default is `false`. |

Response (`DBClusterSnapshotMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterSnapshots` | list<[DBClusterSnapshot](shapes-1.md#dbclustersnapshot)> |  | Provides a list of cluster snapshots. |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

### `DescribeDBClusters`

- Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages operational technology that is shared with Amazon RDS and Amazon Neptune. Use the `filterName=engine,Values=docdb` filter parameter to return only Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=DescribeDBClusters`
- CLI: `aws docdb describe-db-clusters`
- boto3: `describe_db_clusters` (client `docdb`)
- IAM actions: `rds:DescribeDBClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusters`, pageSize `MaxRecords`

Request (`DescribeDBClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The user-provided cluster identifier. If this parameter is specified, information from only the specific cluster is returned. This parameter isn't case sensitive.<br>Constraints:<br>- If provided, must match an existing `DBClusterIdentifier`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more clusters to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts cluster identifiers and cluster Amazon Resource Names (ARNs). The results list only includes information about the clusters identified by these ARNs. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusters` | list<[DBCluster](shapes-1.md#dbcluster)> |  | A list of clusters. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

### `DescribeDBEngineVersions`

- Returns a list of the available engines.
- HTTP: `POST /` with `Action=DescribeDBEngineVersions`
- CLI: `aws docdb describe-db-engine-versions`
- boto3: `describe_db_engine_versions` (client `docdb`)
- IAM actions: `rds:DescribeDBEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBEngineVersions`, pageSize `MaxRecords`

Request (`DescribeDBEngineVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The database engine to return. |
| `EngineVersion` | string | no |  | The database engine version to return.<br>Example: `3.6.0` |
| `DBParameterGroupFamily` | string | no |  | The name of a specific parameter group family to return details for.<br>Constraints:<br>- If provided, must match an existing `DBParameterGroupFamily`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DefaultOnly` | boolean | no |  | Indicates that only the default version of the specified engine or engine and major version combination is returned. |
| `ListSupportedCharacterSets` | boolean | no |  | If this parameter is specified and the requested engine supports the `CharacterSetName` parameter for `CreateDBInstance`, the response includes a list of supported character sets for each engine version. |
| `ListSupportedTimezones` | boolean | no |  | If this parameter is specified and the requested engine supports the `TimeZone` parameter for `CreateDBInstance`, the response includes a list of supported time zones for each engine version. |

Response (`DBEngineVersionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBEngineVersions` | list<[DBEngineVersion](shapes-1.md#dbengineversion)> |  | Detailed information about one or more engine versions. |

### `DescribeDBInstances`

- Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.
- HTTP: `POST /` with `Action=DescribeDBInstances`
- CLI: `aws docdb describe-db-instances`
- boto3: `describe_db_instances` (client `docdb`)
- IAM actions: `rds:DescribeDBInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBInstances`, pageSize `MaxRecords`

Request (`DescribeDBInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The user-provided instance identifier. If this parameter is specified, information from only the specific instance is returned. This parameter isn't case sensitive.<br>Constraints:<br>- If provided, must match the identifier of an existing `DBInstance`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more instances to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts cluster identifiers and cluster Amazon Resource Names (ARNs). The results list includes only the information about the instances that are associated with the clusters that are identified by these ARNs.<br>- `db-instance-id` - Accepts instance identifiers and instance ARNs. The results list includes only the information about the instances that are identified by these ARNs. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBInstanceMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBInstances` | list<[DBInstance](shapes-1.md#dbinstance)> |  | Detailed information about one or more instances. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault)

### `DescribeDBSubnetGroups`

- Returns a list of `DBSubnetGroup` descriptions. If a `DBSubnetGroupName` is specified, the list will contain only the descriptions of the specified `DBSubnetGroup`.
- HTTP: `POST /` with `Action=DescribeDBSubnetGroups`
- CLI: `aws docdb describe-db-subnet-groups`
- boto3: `describe_db_subnet_groups` (client `docdb`)
- IAM actions: `rds:DescribeDBSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBSubnetGroups`, pageSize `MaxRecords`

Request (`DescribeDBSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the subnet group to return details for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBSubnetGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBSubnetGroups` | list<[DBSubnetGroup](shapes-1.md#dbsubnetgroup)> |  | Detailed information about one or more subnet groups. |

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault)

### `DescribeEngineDefaultClusterParameters`

- Returns the default engine and system parameter information for the cluster database engine.
- HTTP: `POST /` with `Action=DescribeEngineDefaultClusterParameters`
- CLI: `aws docdb describe-engine-default-cluster-parameters`
- boto3: `describe_engine_default_cluster_parameters` (client `docdb`)
- IAM actions: `rds:DescribeEngineDefaultClusterParameters`

Request (`DescribeEngineDefaultClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | yes |  | The name of the cluster parameter group family to return the engine parameter information for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultClusterParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-1.md#enginedefaults) |  |  |

### `DescribeEventCategories`

- Displays a list of categories for all event source types, or, if specified, for a specified source type.
- HTTP: `POST /` with `Action=DescribeEventCategories`
- CLI: `aws docdb describe-event-categories`
- boto3: `describe_event_categories` (client `docdb`)
- IAM actions: `rds:DescribeEventCategories`

Request (`DescribeEventCategoriesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The type of source that is generating the events.<br>Valid values: `db-instance`, `db-parameter-group`, `db-security-group` |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |

Response (`EventCategoriesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventCategoriesMapList` | list<[EventCategoriesMap](shapes-1.md#eventcategoriesmap)> |  | A list of event category maps. |

### `DescribeEventSubscriptions`

- Lists all the subscription descriptions for a customer account. The description for a subscription includes `SubscriptionName`, `SNSTopicARN`, `CustomerID`, `SourceType`, `SourceID`, `CreationTime`, and `Status`.<br>If you specify a `SubscriptionName`, lists the description for that subscription.
- HTTP: `POST /` with `Action=DescribeEventSubscriptions`
- CLI: `aws docdb describe-event-subscriptions`
- boto3: `describe_event_subscriptions` (client `docdb`)
- IAM actions: `rds:DescribeEventSubscriptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EventSubscriptionsList`, pageSize `MaxRecords`

Request (`DescribeEventSubscriptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | no |  | The name of the Amazon DocumentDB event notification subscription that you want to describe. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`EventSubscriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `EventSubscriptionsList` | list<[EventSubscription](shapes-1.md#eventsubscription)> |  | A list of event subscriptions. |

Errors: [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `DescribeEvents`

- Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14 days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group by providing the name as a parameter. By default, the events of the past hour are returned.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws docdb describe-events`
- boto3: `describe_events` (client `docdb`)
- IAM actions: `rds:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of the event source for which events are returned. If not specified, then all sources are included in the response.<br>Constraints:<br>- If `SourceIdentifier` is provided, `SourceType` must also be provided.<br>- If the source type is `DBInstance`, a `DBInstanceIdentifier` must be provided.<br>- If the source type is `DBSecurityGroup`, a `DBSecurityGroupName` must be provided.<br>- If the source type is `DBParameterGroup`, a `DBParameterGroupName` must be provided.<br>- If the source type is `DBSnapshot`, a `DBSnapshotIdentifier` must be provided.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format.<br>Example: 2009-07-08T18:00Z |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format.<br>Example: 2009-07-08T18:00Z |
| `Duration` | integer | no |  | The number of minutes to retrieve events for.<br>Default: 60 |
| `EventCategories` | list<string> | no |  | A list of event categories that trigger notifications for an event notification subscription. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`EventsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Events` | list<[Event](shapes-1.md#event)> |  | Detailed information about one or more events. |

### `DescribeGlobalClusters`

- Returns information about Amazon DocumentDB global clusters. This API supports pagination.<br>Note:<br>This action only applies to Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=DescribeGlobalClusters`
- CLI: `aws docdb describe-global-clusters`
- boto3: `describe_global_clusters` (client `docdb`)
- IAM actions: `rds:DescribeGlobalClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `GlobalClusters`, pageSize `MaxRecords`

Request (`DescribeGlobalClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The user-supplied cluster identifier. If this parameter is specified, information from only the specific cluster is returned. This parameter isn't case-sensitive. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more global DB clusters to describe.<br>Supported filters: `db-cluster-id` accepts cluster identifiers and cluster Amazon Resource Names (ARNs). The results list will only include information about the clusters identified by these ARNs. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeGlobalClusters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`GlobalClustersMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  |  |
| `GlobalClusters` | list<[GlobalCluster](shapes-1.md#globalcluster)> |  |  |

Errors: [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault)

### `DescribeOrderableDBInstanceOptions`

- Returns a list of orderable instance options for the specified engine.
- HTTP: `POST /` with `Action=DescribeOrderableDBInstanceOptions`
- CLI: `aws docdb describe-orderable-db-instance-options`
- boto3: `describe_orderable_db_instance_options` (client `docdb`)
- IAM actions: `rds:DescribeOrderableDBInstanceOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OrderableDBInstanceOptions`, pageSize `MaxRecords`

Request (`DescribeOrderableDBInstanceOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes |  | The name of the engine to retrieve instance options for. |
| `EngineVersion` | string | no |  | The engine version filter value. Specify this parameter to show only the available offerings that match the specified engine version. |
| `DBInstanceClass` | string | no |  | The instance class filter value. Specify this parameter to show only the available offerings that match the specified instance class. |
| `LicenseModel` | string | no |  | The license model filter value. Specify this parameter to show only the available offerings that match the specified license model. |
| `Vpc` | boolean | no |  | The virtual private cloud (VPC) filter value. Specify this parameter to show only the available VPC or non-VPC offerings. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`OrderableDBInstanceOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrderableDBInstanceOptions` | list<[OrderableDBInstanceOption](shapes-1.md#orderabledbinstanceoption)> |  | The options that are available for a particular orderable instance. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

### `DescribePendingMaintenanceActions`

- Returns a list of resources (for example, instances) that have at least one pending maintenance action.
- HTTP: `POST /` with `Action=DescribePendingMaintenanceActions`
- CLI: `aws docdb describe-pending-maintenance-actions`
- boto3: `describe_pending_maintenance_actions` (client `docdb`)
- IAM actions: `rds:DescribePendingMaintenanceActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PendingMaintenanceActions`, pageSize `MaxRecords`

Request (`DescribePendingMaintenanceActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The ARN of a resource to return pending maintenance actions for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | A filter that specifies one or more resources to return pending maintenance actions for.<br>Supported filters:<br>- `db-cluster-id` - Accepts cluster identifiers and cluster Amazon Resource Names (ARNs). The results list includes only pending maintenance actions for the clusters identified by these ARNs.<br>- `db-instance-id` - Accepts instance identifiers and instance ARNs. The results list includes only pending maintenance actions for the DB instances identified by these ARNs. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`PendingMaintenanceActionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PendingMaintenanceActions` | list<[ResourcePendingMaintenanceActions](shapes-1.md#resourcependingmaintenanceactions)> |  | The maintenance actions to be applied. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`ResourceNotFoundFault`](shapes-1.md#resourcenotfoundfault)

### `DescribeServerlessV2PlatformVersions`

- Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.
- HTTP: `POST /` with `Action=DescribeServerlessV2PlatformVersions`
- CLI: `aws docdb describe-serverless-v2-platform-versions`
- boto3: `describe_serverless_v2_platform_versions` (client `docdb`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ServerlessV2PlatformVersions`, pageSize `MaxRecords`

Request (`DescribeServerlessV2PlatformVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | A specific platform version to return details for.<br>Example: `3` |
| `Engine` | string | no |  | The database engine to return platform version details for. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter isn't currently supported. |
| `DefaultOnly` | boolean | no |  | Specifies whether to return only the default platform versions for each engine. The default platform version is the version used for new DB clusters. |
| `IncludeAll` | boolean | no |  | Specifies whether to also include platform versions that are no longer in use. If you don't specify a value, the response includes only active platform versions. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ServerlessV2PlatformVersionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ServerlessV2PlatformVersions` | list<[ServerlessV2PlatformVersionInfo](shapes-1.md#serverlessv2platformversioninfo)> |  | A list of `ServerlessV2PlatformVersionInfo` elements. |

### `FailoverDBCluster`

- Forces a failover for a cluster.<br>A failover for a cluster promotes one of the Amazon DocumentDB replicas (read-only instances) in the cluster to be the primary instance (the cluster writer).<br>If the primary instance fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force a failover when you want to simulate a failure of a primary instance for testing.
- HTTP: `POST /` with `Action=FailoverDBCluster`
- CLI: `aws docdb failover-db-cluster`
- boto3: `failover_db_cluster` (client `docdb`)
- IAM actions: `rds:FailoverDBCluster`

Request (`FailoverDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | A cluster identifier to force a failover for. This parameter is not case sensitive.<br>Constraints:<br>- Must match the identifier of an existing `DBCluster`. |
| `TargetDBInstanceIdentifier` | string | no |  | The name of the instance to promote to the primary instance.<br>You must specify the instance identifier for an Amazon DocumentDB replica in the cluster. For example, `mydbcluster-replica1`. |

Response (`FailoverDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `FailoverGlobalCluster`

- Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing over a global cluster occurs.<br>Use this operation to respond to an unplanned event, such as a regional disaster in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a transactionally consistent state.
- HTTP: `POST /` with `Action=FailoverGlobalCluster`
- CLI: `aws docdb failover-global-cluster`
- boto3: `failover_global_cluster` (client `docdb`)
- IAM actions: `rds:FailoverGlobalCluster`

Request (`FailoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the Amazon DocumentDB global cluster to apply this operation. The identifier is the unique key assigned by the user when the cluster is created. In other words, it's the name of the global cluster.<br>Constraints:<br>- Must match the identifier of an existing global cluster.<br>- Minimum length of 1. Maximum length of 255.<br>Pattern: `[A-Za-z][0-9A-Za-z-:._]*` |
| `TargetDbClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the secondary Amazon DocumentDB cluster that you want to promote to the primary for the global cluster. Use the Amazon Resource Name (ARN) for the identifier so that Amazon DocumentDB can locate the cluster in its Amazon Web Services region.<br>Constraints:<br>- Must match the identifier of an existing secondary cluster.<br>- Minimum length of 1. Maximum length of 255.<br>Pattern: `[A-Za-z][0-9A-Za-z-:._]*` |
| `AllowDataLoss` | boolean | no |  | Specifies whether to allow data loss for this global cluster operation. Allowing data loss triggers a global failover operation.<br>If you don't specify `AllowDataLoss`, the global cluster operation defaults to a switchover.<br>Constraints:<br>- Can't be specified together with the `Switchover` parameter. |
| `Switchover` | boolean | no |  | Specifies whether to switch over this global database cluster.<br>Constraints:<br>- Can't be specified together with the `AllowDataLoss` parameter. |

Response (`FailoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `ListTagsForResource`

- Lists all tags on an Amazon DocumentDB resource.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws docdb list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `docdb`)
- IAM actions: `rds:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon DocumentDB resource with tags to be listed. This value is an Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | This parameter is not currently supported. |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> |  | A list of one or more tags. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ModifyDBCluster`

- Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.
- HTTP: `POST /` with `Action=ModifyDBCluster`
- CLI: `aws docdb modify-db-cluster`
- boto3: `modify_db_cluster` (client `docdb`)
- IAM actions: `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The cluster identifier for the cluster that is being modified. This parameter is not case sensitive.<br>Constraints:<br>- Must match the identifier of an existing `DBCluster`. |
| `NewDBClusterIdentifier` | string | no |  | The new cluster identifier for the cluster when renaming a cluster. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster2` |
| `ApplyImmediately` | boolean | no |  | A value that specifies whether the changes in this request and any pending changes are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the cluster. If this parameter is set to `false`, changes to the cluster are applied during the next maintenance window.<br>The `ApplyImmediately` parameter affects only the `NewDBClusterIdentifier` and `MasterUserPassword` values. If you set this parameter value to `false`, the changes to the `NewDBClusterIdentifier` and `MasterUserPassword` values are applied during the next maintenance window. All other changes are applied immediately, regardless of the value of the `ApplyImmediately` parameter.<br>Default: `false` |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. You must specify a minimum value of 1.<br>Default: 1<br>Constraints:<br>- Must be a value from 1 to 35. |
| `DBClusterParameterGroupName` | string | no |  | The name of the cluster parameter group to use for the cluster. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of virtual private cloud (VPC) security groups that the cluster will belong to. |
| `Port` | integer | no |  | The port number on which the cluster accepts connections.<br>Constraints: Must be a value from `1150` to `65535`.<br>Default: The same port as the original cluster. |
| `MasterUserPassword` | string | no |  | The password for the master database user. This password can contain any printable ASCII character except forward slash (/), double quote ("), or the "at" symbol (@).<br>Constraints: Must contain from 8 to 100 characters. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `CloudwatchLogsExportConfiguration` | [CloudwatchLogsExportConfiguration](shapes-1.md#cloudwatchlogsexportconfiguration) | no |  | The configuration setting for the log types to be enabled for export to Amazon CloudWatch Logs for a specific instance or cluster. The `EnableLogTypes` and `DisableLogTypes` arrays determine which logs are exported (or not exported) to CloudWatch Logs. |
| `EngineVersion` | string | no |  | The version number of the database engine to which you want to upgrade. Changing this parameter results in an outage. The change is applied during the next maintenance window unless `ApplyImmediately` is enabled.<br>To list all of the available engine versions for Amazon DocumentDB use the following command:<br>`aws docdb describe-db-engine-versions --engine docdb --query "DBEngineVersions[].EngineVersion"` |
| `AllowMajorVersionUpgrade` | boolean | no |  | A value that indicates whether major version upgrades are allowed.<br>Constraints:<br>- You must allow major version upgrades when specifying a value for the `EngineVersion` parameter that is a different major version than the cluster's current version.<br>- Since some parameters are version specific, changing them requires executing a new `ModifyDBCluster` API call after the in-place MVU completes.<br>Note:<br>Performing an MVU directly impacts the following parameters:<br>- `MasterUserPassword`<br>- `NewDBClusterIdentifier`<br>- `VpcSecurityGroupIds`<br>- `Port` |
| `DeletionProtection` | boolean | no |  | Specifies whether this cluster can be deleted. If `DeletionProtection` is enabled, the cluster cannot be deleted unless it is modified and `DeletionProtection` is disabled. `DeletionProtection` protects clusters from being accidentally deleted. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard` |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of an Amazon DocumentDB Serverless cluster. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager. If the cluster doesn't manage the master user password with Amazon Web Services Secrets Manager, you can turn on this management. In this case, you can't specify `MasterUserPassword`. If the cluster already manages the master user password with Amazon Web Services Secrets Manager, and you specify that the master user password is not managed with Amazon Web Services Secrets Manager, then you must specify `MasterUserPassword`. In this case, Amazon DocumentDB deletes the secret and uses the new password for the master user specified by `MasterUserPassword`. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if both of the following conditions are met:<br>- The cluster doesn't manage the master user password in Amazon Web Services Secrets Manager. If the cluster already manages the master user password in Amazon Web Services Secrets Manager, you can't change the KMS key that is used to encrypt the secret.<br>- You are enabling `ManageMasterUserPassword` to manage the master user password in Amazon Web Services Secrets Manager. If you are turning on `ManageMasterUserPassword` and don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `RotateMasterUserPassword` | boolean | no |  | Specifies whether to rotate the secret managed by Amazon Web Services Secrets Manager for the master user password.<br>This setting is valid only if the master user password is managed by Amazon DocumentDB in Amazon Web Services Secrets Manager for the cluster. The secret value contains the updated password.<br>Constraint: You must apply the change immediately when rotating the master user password. |
| `NetworkType` | string | no |  | The network type of the cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [DocumentDB clusters in a VPC](https://docs.aws.amazon.com/documentdb/latest/devguide/vpc-clusters.html) in the Amazon DocumentDB Developer Guide.<br>Valid Values: `IPV4` \| `DUAL` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy them. |

Response (`ModifyDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-1.md#invaliddbsecuritygroupstatefault), [`InvalidDBSubnetGroupStateFault`](shapes-1.md#invaliddbsubnetgroupstatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NetworkTypeNotSupported`](shapes-1.md#networktypenotsupported), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `ModifyDBClusterParameterGroup`

- Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Note:<br>Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot or maintenance window before the change can take effect.<br>Important:<br>After you create a cluster parameter group, you should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter group is used as the default for a new cluster. This step is especially important for parameters that are critical when creating the default database for a cluster, such as the character set for the default database defined by the `character_set_database` parameter.
- HTTP: `POST /` with `Action=ModifyDBClusterParameterGroup`
- CLI: `aws docdb modify-db-cluster-parameter-group`
- boto3: `modify_db_cluster_parameter_group` (client `docdb`)
- IAM actions: `rds:ModifyDBClusterParameterGroup`

Request (`ModifyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the cluster parameter group to modify. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | yes |  | A list of parameters in the cluster parameter group to modify. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of a cluster parameter group.<br>Constraints:<br>- Must be from 1 to 255 letters or numbers.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `ModifyDBClusterSnapshotAttribute`

- Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot.<br>To share a manual cluster snapshot with other Amazon Web Services accounts, specify `restore` as the `AttributeName`, and use the `ValuesToAdd` parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to restore the manual cluster snapshot. Use the value `all` to make the manual cluster snapshot public, which means that it can be copied or restored by all Amazon Web Services accounts. Do not add the `all` value for any manual cluster snapshots that contain private information that you don't want available to all Amazon Web Services accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon Web Services account IDs for the `ValuesToAdd` parameter. You can't use `all` as a value for that parameter in this case.
- HTTP: `POST /` with `Action=ModifyDBClusterSnapshotAttribute`
- CLI: `aws docdb modify-db-cluster-snapshot-attribute`
- boto3: `modify_db_cluster_snapshot_attribute` (client `docdb`)
- IAM actions: `rds:ModifyDBClusterSnapshotAttribute`

Request (`ModifyDBClusterSnapshotAttributeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the cluster snapshot to modify the attributes for. |
| `AttributeName` | string | yes |  | The name of the cluster snapshot attribute to modify.<br>To manage authorization for other Amazon Web Services accounts to copy or restore a manual cluster snapshot, set this value to `restore`. |
| `ValuesToAdd` | list<string> | no |  | A list of cluster snapshot attributes to add to the attribute specified by `AttributeName`.<br>To authorize other Amazon Web Services accounts to copy or restore a manual cluster snapshot, set this list to include one or more Amazon Web Services account IDs. To make the manual cluster snapshot restorable by any Amazon Web Services account, set it to `all`. Do not add the `all` value for any manual cluster snapshots that contain private information that you don't want to be available to all Amazon Web Services accounts. |
| `ValuesToRemove` | list<string> | no |  | A list of cluster snapshot attributes to remove from the attribute specified by `AttributeName`.<br>To remove authorization for other Amazon Web Services accounts to copy or restore a manual cluster snapshot, set this list to include one or more Amazon Web Services account identifiers. To remove authorization for any Amazon Web Services account to copy or restore the cluster snapshot, set it to `all` . If you specify `all`, an Amazon Web Services account whose account ID is explicitly added to the `restore` attribute can still copy or restore a manual cluster snapshot. |

Response (`ModifyDBClusterSnapshotAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`SharedSnapshotQuotaExceededFault`](shapes-1.md#sharedsnapshotquotaexceededfault)

### `ModifyDBInstance`

- Modifies settings for an instance. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.
- HTTP: `POST /` with `Action=ModifyDBInstance`
- CLI: `aws docdb modify-db-instance`
- boto3: `modify_db_instance` (client `docdb`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The instance identifier. This value is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing `DBInstance`. |
| `DBInstanceClass` | string | no |  | The new compute and memory capacity of the instance; for example, `db.r5.large`. Not all instance classes are available in all Amazon Web Services Regions.<br>If you modify the instance class, an outage occurs during the change. The change is applied during the next maintenance window, unless `ApplyImmediately` is specified as `true` for this request.<br>Default: Uses existing setting. |
| `ApplyImmediately` | boolean | no |  | Specifies whether the modifications in this request and any pending modifications are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the instance.<br>If this parameter is set to `false`, changes to the instance are applied during the next maintenance window. Some parameter changes can cause an outage and are applied on the next reboot.<br>Default: `false` |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range (in UTC) during which system maintenance can occur, which might result in an outage. Changing this parameter doesn't result in an outage except in the following situation, and the change is asynchronously applied as soon as possible. If there are pending actions that cause a reboot, and the maintenance window is changed to include the current time, changing this parameter causes a reboot of the instance. If you are moving this window to the current time, there must be at least 30 minutes between the current time and end of the window to ensure that pending changes are applied.<br>Default: Uses existing setting.<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Must be at least 30 minutes. |
| `AutoMinorVersionUpgrade` | boolean | no |  | This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor version upgrades regardless of the value set. |
| `NewDBInstanceIdentifier` | string | no |  | The new instance identifier for the instance when renaming an instance. When you change the instance identifier, an instance reboot occurs immediately if you set `Apply Immediately` to `true`. It occurs during the next maintenance window if you set `Apply Immediately` to `false`. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `CACertificateIdentifier` | string | no |  | Indicates the certificate that needs to be associated with the instance. |
| `CopyTagsToSnapshot` | boolean | no |  | A value that indicates whether to copy all tags from the DB instance to snapshots of the DB instance. By default, tags are not copied. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after a failure of the existing primary instance.<br>Default: 1<br>Valid values: 0-15 |
| `EnablePerformanceInsights` | boolean | no |  | A value that indicates whether to enable Performance Insights for the DB Instance. For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/documentdb/latest/devguide/performance-insights.html). |
| `PerformanceInsightsKMSKeyId` | string | no |  | The KMS key identifier for encryption of Performance Insights data.<br>The KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you do not specify a value for PerformanceInsightsKMSKeyId, then Amazon DocumentDB uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services region. |
| `CertificateRotationRestart` | boolean | no |  | Specifies whether the DB instance is restarted when you rotate your SSL/TLS certificate.<br>By default, the DB instance is restarted when you rotate your SSL/TLS certificate. The certificate is not updated until the DB instance is restarted.<br>Important:<br>Set this parameter only if you are not using SSL/TLS to connect to the DB instance.<br>If you are using SSL/TLS to connect to the DB instance, see [Updating Your Amazon DocumentDB TLS Certificates](https://docs.aws.amazon.com/documentdb/latest/devguide/ca_cert_rotation.html) and [Encrypting Data in Transit](https://docs.aws.amazon.com/documentdb/latest/devguide/security.encryption.ssl.html) in the Amazon DocumentDB Developer Guide. |

Response (`ModifyDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBUpgradeDependencyFailureFault`](shapes-1.md#dbupgradedependencyfailurefault), [`InsufficientDBInstanceCapacityFault`](shapes-1.md#insufficientdbinstancecapacityfault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-1.md#invaliddbsecuritygroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-1.md#storagetypenotsupportedfault)

### `ModifyDBSubnetGroup`

- Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two Availability Zones in the Amazon Web Services Region.
- HTTP: `POST /` with `Action=ModifyDBSubnetGroup`
- CLI: `aws docdb modify-db-subnet-group`
- boto3: `modify_db_subnet_group` (client `docdb`)
- IAM actions: `rds:ModifyDBSubnetGroup`

Request (`ModifyDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the subnet group. This value is stored as a lowercase string. You can't modify the default subnet group.<br>Constraints: Must match the name of an existing `DBSubnetGroup`. Must not be default.<br>Example: `mySubnetgroup` |
| `DBSubnetGroupDescription` | string | no |  | The description for the subnet group. |
| `SubnetIds` | list<string> | yes |  | The Amazon EC2 subnet IDs for the subnet group. |

Response (`ModifyDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`SubnetAlreadyInUse`](shapes-1.md#subnetalreadyinuse)

### `ModifyEventSubscription`

- Modifies an existing Amazon DocumentDB event notification subscription.
- HTTP: `POST /` with `Action=ModifyEventSubscription`
- CLI: `aws docdb modify-event-subscription`
- boto3: `modify_event_subscription` (client `docdb`)
- IAM actions: `rds:ModifyEventSubscription`

Request (`ModifyEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the Amazon DocumentDB event notification subscription. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by an instance, set this parameter to `db-instance`. If this value is not specified, all events are returned.<br>Valid values: `db-instance`, `db-parameter-group`, `db-security-group` |
| `EventCategories` | list<string> | no |  | A list of event categories for a `SourceType` that you want to subscribe to. |
| `Enabled` | boolean | no |  | A Boolean value; set to `true` to activate the subscription. |

Response (`ModifyEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-1.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-1.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-1.md#snstopicarnnotfoundfault), [`SubscriptionCategoryNotFoundFault`](shapes-1.md#subscriptioncategorynotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `ModifyGlobalCluster`

- Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new values in the request.<br>Note:<br>This action only applies to Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=ModifyGlobalCluster`
- CLI: `aws docdb modify-global-cluster`
- boto3: `modify_global_cluster` (client `docdb`)
- IAM actions: `rds:ModifyGlobalCluster`

Request (`ModifyGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier for the global cluster being modified. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing global cluster. |
| `NewGlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The new identifier for a global cluster when you modify a global cluster. This value is stored as a lowercase string.<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>The first character must be a letter<br>Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-cluster2` |
| `DeletionProtection` | boolean | no |  | Indicates if the global cluster has deletion protection enabled. The global cluster can't be deleted when deletion protection is enabled. |

Response (`ModifyGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `RebootDBInstance`

- You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the instance for the changes to take effect.<br>Rebooting an instance restarts the database engine service. Rebooting an instance results in a momentary outage, during which the instance status is set to rebooting.
- HTTP: `POST /` with `Action=RebootDBInstance`
- CLI: `aws docdb reboot-db-instance`
- boto3: `reboot_db_instance` (client `docdb`)
- IAM actions: `rds:RebootDBInstance`

Request (`RebootDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing `DBInstance`. |
| `ForceFailover` | boolean | no |  | When `true`, the reboot is conducted through a Multi-AZ failover.<br>Constraint: You can't specify `true` if the instance is not configured for Multi-AZ. |

Response (`RebootDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `RemoveFromGlobalCluster`

- Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone cluster with read-write capability instead of being read-only and receiving data from a primary in a different region.<br>Note:<br>This action only applies to Amazon DocumentDB clusters.
- HTTP: `POST /` with `Action=RemoveFromGlobalCluster`
- CLI: `aws docdb remove-from-global-cluster`
- boto3: `remove_from_global_cluster` (client `docdb`)
- IAM actions: `rds:RemoveFromGlobalCluster`

Request (`RemoveFromGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier to detach from the Amazon DocumentDB global cluster. |
| `DbClusterIdentifier` | string | yes |  | The Amazon Resource Name (ARN) identifying the cluster that was detached from the Amazon DocumentDB global cluster. |

Response (`RemoveFromGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `RemoveSourceIdentifierFromSubscription`

- Removes a source identifier from an existing Amazon DocumentDB event notification subscription.
- HTTP: `POST /` with `Action=RemoveSourceIdentifierFromSubscription`
- CLI: `aws docdb remove-source-identifier-from-subscription`
- boto3: `remove_source_identifier_from_subscription` (client `docdb`)
- IAM actions: `rds:RemoveSourceIdentifierFromSubscription`

Request (`RemoveSourceIdentifierFromSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the Amazon DocumentDB event notification subscription that you want to remove a source identifier from. |
| `SourceIdentifier` | string | yes |  | The source identifier to be removed from the subscription, such as the instance identifier for an instance, or the name of a security group. |

Response (`RemoveSourceIdentifierFromSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `RemoveTagsFromResource`

- Removes metadata tags from an Amazon DocumentDB resource.
- HTTP: `POST /` with `Action=RemoveTagsFromResource`
- CLI: `aws docdb remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `docdb`)
- IAM actions: `rds:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon DocumentDB resource that the tags are removed from. This value is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | yes |  | The tag key (name) of the tag to be removed. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ResetDBClusterParameterGroup`

- Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters, submit a list of the following: `ParameterName` and `ApplyMethod`. To reset the entire cluster parameter group, specify the `DBClusterParameterGroupName` and `ResetAllParameters` parameters.<br>When you reset the entire group, dynamic parameters are updated immediately and static parameters are set to `pending-reboot` to take effect on the next DB instance reboot.
- HTTP: `POST /` with `Action=ResetDBClusterParameterGroup`
- CLI: `aws docdb reset-db-cluster-parameter-group`
- boto3: `reset_db_cluster_parameter_group` (client `docdb`)
- IAM actions: `rds:ResetDBClusterParameterGroup`

Request (`ResetDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the cluster parameter group to reset. |
| `ResetAllParameters` | boolean | no |  | A value that is set to `true` to reset all parameters in the cluster parameter group to their default values, and `false` otherwise. You can't use this parameter if there is a list of parameter names specified for the `Parameters` parameter. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of parameter names in the cluster parameter group to reset to the default values. You can't use this parameter if the `ResetAllParameters` parameter is set to `true`. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of a cluster parameter group.<br>Constraints:<br>- Must be from 1 to 255 letters or numbers.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `RestoreDBClusterFromSnapshot`

- Creates a new cluster from a snapshot or cluster snapshot.<br>If a snapshot is specified, the target cluster is created from the source DB snapshot with a default configuration and default security group.<br>If a cluster snapshot is specified, the target cluster is created from the source cluster restore point with the same configuration as the original source DB cluster, except that the new cluster is created with the default security group.
- HTTP: `POST /` with `Action=RestoreDBClusterFromSnapshot`
- CLI: `aws docdb restore-db-cluster-from-snapshot`
- boto3: `restore_db_cluster_from_snapshot` (client `docdb`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole`

Request (`RestoreDBClusterFromSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of Amazon EC2 Availability Zones that instances in the restored DB cluster can be created in. |
| `DBClusterIdentifier` | string | yes |  | The name of the cluster to create from the snapshot or cluster snapshot. This parameter isn't case sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-snapshot-id` |
| `SnapshotIdentifier` | string | yes |  | The identifier for the snapshot or cluster snapshot to restore from.<br>You can use either the name or the Amazon Resource Name (ARN) to specify a cluster snapshot. However, you can use only the ARN to specify a snapshot.<br>Constraints:<br>- Must match the identifier of an existing snapshot. |
| `Engine` | string | yes |  | The database engine to use for the new cluster.<br>Default: The same as source.<br>Constraint: Must be compatible with the engine of the source. |
| `EngineVersion` | string | no |  | The version of the database engine to use for the new cluster. |
| `Port` | integer | no |  | The port number on which the new cluster accepts connections.<br>Constraints: Must be a value from `1150` to `65535`.<br>Default: The same port as the original cluster. |
| `DBSubnetGroupName` | string | no |  | The name of the subnet group to use for the new cluster.<br>Constraints: If provided, must match the name of an existing `DBSubnetGroup`.<br>Example: `mySubnetgroup` |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of virtual private cloud (VPC) security groups that the new cluster will belong to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the restored cluster. |
| `KmsKeyId` | string | no |  | The KMS key identifier to use when restoring an encrypted cluster from a DB snapshot or cluster snapshot.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a cluster with the same Amazon Web Services account that owns the KMS encryption key used to encrypt the new cluster, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>If you do not specify a value for the `KmsKeyId` parameter, then the following occurs:<br>- If the snapshot or cluster snapshot in `SnapshotIdentifier` is encrypted, then the restored cluster is encrypted using the KMS key that was used to encrypt the snapshot or the cluster snapshot.<br>- If the snapshot or the cluster snapshot in `SnapshotIdentifier` is not encrypted, then the restored DB cluster is not encrypted. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | A list of log types that must be enabled for exporting to Amazon CloudWatch Logs. |
| `DeletionProtection` | boolean | no |  | Specifies whether this cluster can be deleted. If `DeletionProtection` is enabled, the cluster cannot be deleted unless it is modified and `DeletionProtection` is disabled. `DeletionProtection` protects clusters from being accidentally deleted. |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with this DB cluster.<br>Type: String. Required: No.<br>If this argument is omitted, the default DB cluster parameter group is used. If supplied, must match the name of an existing default DB cluster parameter group. The string must consist of from 1 to 255 letters, numbers or hyphens. Its first character must be a letter, and it cannot end with a hyphen or contain two consecutive hyphens. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of an Amazon DocumentDB Serverless cluster. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard` |
| `NetworkType` | string | no |  | The network type of the cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [DocumentDB clusters in a VPC](https://docs.aws.amazon.com/documentdb/latest/devguide/vpc-clusters.html) in the Amazon DocumentDB Developer Guide.<br>Valid Values: `IPV4` \| `DUAL` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The default is not to copy them. |

Response (`RestoreDBClusterFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-1.md#insufficientdbclustercapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBSnapshotStateFault`](shapes-1.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-1.md#invalidrestorefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-1.md#networktypenotsupported), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `RestoreDBClusterToPointInTime`

- Restores a cluster to an arbitrary point in time. Users can restore to any point in time before `LatestRestorableTime` for up to `BackupRetentionPeriod` days. The target cluster is created from the source cluster with the same configuration as the original cluster, except that the new cluster is created with the default security group.
- HTTP: `POST /` with `Action=RestoreDBClusterToPointInTime`
- CLI: `aws docdb restore-db-cluster-to-point-in-time`
- boto3: `restore_db_cluster_to_point_in_time` (client `docdb`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole`

Request (`RestoreDBClusterToPointInTimeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the new cluster to be created.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `RestoreType` | string | no |  | The type of restore to be performed. You can specify one of the following values:<br>- `full-copy` - The new DB cluster is restored as a full copy of the source DB cluster.<br>- `copy-on-write` - The new DB cluster is restored as a clone of the source DB cluster.<br>Constraints: You can't specify `copy-on-write` if the engine version of the source DB cluster is earlier than 1.11.<br>If you don't specify a `RestoreType` value, then the new DB cluster is restored as a full copy of the source DB cluster. |
| `SourceDBClusterIdentifier` | string | yes |  | The identifier of the source cluster from which to restore.<br>Constraints:<br>- Must match the identifier of an existing `DBCluster`. |
| `RestoreToTime` | timestamp | no |  | The date and time to restore the cluster to.<br>Valid values: A time in Universal Coordinated Time (UTC) format.<br>Constraints:<br>- Must be before the latest restorable time for the instance.<br>- Must be specified if the `UseLatestRestorableTime` parameter is not provided.<br>- Cannot be specified if the `UseLatestRestorableTime` parameter is `true`.<br>- Cannot be specified if the `RestoreType` parameter is `copy-on-write`.<br>Example: `2015-03-07T23:45:00Z` |
| `UseLatestRestorableTime` | boolean | no |  | A value that is set to `true` to restore the cluster to the latest restorable backup time, and `false` otherwise.<br>Default: `false`<br>Constraints: Cannot be specified if the `RestoreToTime` parameter is provided. |
| `Port` | integer | no |  | The port number on which the new cluster accepts connections.<br>Constraints: Must be a value from `1150` to `65535`.<br>Default: The default port for the engine. |
| `DBSubnetGroupName` | string | no |  | The subnet group name to use for the new cluster.<br>Constraints: If provided, must match the name of an existing `DBSubnetGroup`.<br>Example: `mySubnetgroup` |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the new cluster belongs to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the restored cluster. |
| `KmsKeyId` | string | no |  | The KMS key identifier to use when restoring an encrypted cluster from an encrypted cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a cluster with the same Amazon Web Services account that owns the KMS encryption key used to encrypt the new cluster, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>You can restore to a new cluster and encrypt the new cluster with an KMS key that is different from the KMS key used to encrypt the source cluster. The new DB cluster is encrypted with the KMS key identified by the `KmsKeyId` parameter.<br>If you do not specify a value for the `KmsKeyId` parameter, then the following occurs:<br>- If the cluster is encrypted, then the restored cluster is encrypted using the KMS key that was used to encrypt the source cluster.<br>- If the cluster is not encrypted, then the restored cluster is not encrypted.<br>If `DBClusterIdentifier` refers to a cluster that is not encrypted, then the restore request is rejected. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | A list of log types that must be enabled for exporting to Amazon CloudWatch Logs. |
| `DeletionProtection` | boolean | no |  | Specifies whether this cluster can be deleted. If `DeletionProtection` is enabled, the cluster cannot be deleted unless it is modified and `DeletionProtection` is disabled. `DeletionProtection` protects clusters from being accidentally deleted. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of an Amazon DocumentDB Serverless cluster. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard` |
| `NetworkType` | string | no |  | The network type of the cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [DocumentDB clusters in a VPC](https://docs.aws.amazon.com/documentdb/latest/devguide/vpc-clusters.html) in the Amazon DocumentDB Developer Guide.<br>Valid Values: `IPV4` \| `DUAL` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The default is not to copy them. |

Response (`RestoreDBClusterToPointInTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-1.md#insufficientdbclustercapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBSnapshotStateFault`](shapes-1.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-1.md#invalidrestorefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-1.md#networktypenotsupported), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `StartDBCluster`

- Restarts the stopped cluster that is specified by `DBClusterIdentifier`. For more information, see [Stopping and Starting an Amazon DocumentDB Cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/db-cluster-stop-start.html).
- HTTP: `POST /` with `Action=StartDBCluster`
- CLI: `aws docdb start-db-cluster`
- boto3: `start_db_cluster` (client `docdb`)
- IAM actions: `rds:StartDBCluster`

Request (`StartDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The identifier of the cluster to restart. Example: `docdb-2019-05-28-15-24-52` |

Response (`StartDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `StopDBCluster`

- Stops the running cluster that is specified by `DBClusterIdentifier`. The cluster must be in the available state. For more information, see [Stopping and Starting an Amazon DocumentDB Cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/db-cluster-stop-start.html).
- HTTP: `POST /` with `Action=StopDBCluster`
- CLI: `aws docdb stop-db-cluster`
- boto3: `stop_db_cluster` (client `docdb`)
- IAM actions: `rds:StopDBCluster`

Request (`StopDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The identifier of the cluster to stop. Example: `docdb-2019-05-28-15-24-52` |

Response (`StopDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `SwitchoverGlobalCluster`

- Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB cluster in the global database cluster.
- HTTP: `POST /` with `Action=SwitchoverGlobalCluster`
- CLI: `aws docdb switchover-global-cluster`
- boto3: `switchover_global_cluster` (client `docdb`)
- IAM actions: `rds:SwitchoverGlobalCluster`

Request (`SwitchoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the Amazon DocumentDB global database cluster to switch over. The identifier is the unique key assigned by the user when the cluster is created. In other words, it's the name of the global cluster. This parameter isn’t case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing global cluster (Amazon DocumentDB global database).<br>- Minimum length of 1. Maximum length of 255.<br>Pattern: `[A-Za-z][0-9A-Za-z-:._]*` |
| `TargetDbClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the secondary Amazon DocumentDB cluster to promote to the new primary for the global database cluster. Use the Amazon Resource Name (ARN) for the identifier so that Amazon DocumentDB can locate the cluster in its Amazon Web Services region.<br>Constraints:<br>- Must match the identifier of an existing secondary cluster.<br>- Minimum length of 1. Maximum length of 255.<br>Pattern: `[A-Za-z][0-9A-Za-z-:._]*` |

Response (`SwitchoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/docdb/service/2014-10-31/docdb-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/docdb/2014-10-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/docdb/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
