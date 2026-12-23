---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service data types (rds) (part 4/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rds`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json#L27364-L27380 (shape `InvalidDBClusterGroupStateFault`, lines 27364-27380 of the model file, verbatim):

```json
    "com.amazonaws.rds#InvalidDBClusterGroupStateFault": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.rds#ExceptionMessage"
        }
      },
      "traits": {
        "aws.protocols#awsQueryError": {
          "code": "InvalidDBClusterGroupState",
          "httpResponseCode": 400
        },
        "smithy.api#documentation": "<p>The DB cluster group isn't in a valid state.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### Branch

- Kind: structure
- Contains the details of a branch of an Aurora PostgreSQL DB cluster.<br>This data type is used as a response element in the `CreateBranch`, `DeleteBranch`, and `DescribeBranches` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchArn` | string | no |  | The Amazon Resource Name (ARN) of the branch. |
| `BranchCreateTime` | timestamp | no |  | The time when the branch was created, in Universal Coordinated Time (UTC). |
| `BranchExpiryTime` | timestamp | no |  | The time when the branch expires, in Universal Coordinated Time (UTC). Amazon RDS deletes the branch at this time. |
| `BranchName` | string | no | length 1..63 | The name of the branch. |
| `BranchResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier of the branch. |
| `DBClusterParameterGroup` | string | no |  | The name of the DB cluster parameter group of the branch. |
| `DBSubnetGroup` | string | no |  | The name of the DB subnet group of the branch. |
| `Endpoint` | string | no |  | The DNS address of the branch. Connect to the branch at this address. |
| `Engine` | string | no |  | The database engine of the branch. |
| `EngineVersion` | string | no |  | The version of the database engine of the branch. |
| `HttpEndpointEnabled` | boolean | no |  | Indicates whether you can use the RDS Data API through the HTTP endpoint of the branch. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled for the branch. |
| `InternetAccessGatewayEnabled` | boolean | no |  | Indicates whether the branch has internet-based connectivity enabled through an internet access gateway. With an internet access gateway, you connect to the branch over the internet without a VPC. |
| `Port` | integer | no |  | The port that the branch listens on. |
| `RootArn` | string | no |  | The Amazon Resource Name (ARN) of the root DB cluster of the branch. |
| `ScalingConfiguration` | [BranchScalingConfiguration](shapes-3.md#branchscalingconfiguration) | no |  | The capacity settings of the branch. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) of the source of the branch: the root DB cluster, or the branch that the branch was created from. |
| `Status` | [BranchStatus](shapes-3.md#branchstatus) | no |  | The status of the branch.<br>The branch status can be one of the following values:<br>creating<br>The branch is being created.<br>available<br>The branch is ready for use.<br>deleting<br>The branch is being deleted.<br>failed<br>The branch couldn't be created.<br>insufficient-capacity<br>The branch couldn't be created because there wasn't enough capacity. Delete the branch and try again later.<br>incompatible-network<br>The branch couldn't be created because of the network configuration of the source DB cluster. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags assigned to the branch. |
| `TtlSeconds` | long | no |  | The time to live (TTL) of the branch, in seconds after the branch was created. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | The VPC security groups of the branch. |

### DBClusterGroup

- Kind: structure
- Describes a DB cluster group, including its settings, status, member DB clusters, and routing endpoint.<br>This data type is used as a response element in the `CreateDBClusterGroup`, `DeleteDBClusterGroup`, `DescribeDBClusterGroups`, `ModifyDBClusterGroup`, `RestoreDBClusterGroupFromSnapshot`, and `RestoreDBClusterGroupToPointInTime` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group. |
| `DBClusterGroupResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the DB cluster group. |
| `DBClusterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster group. |
| `Status` | [DBClusterGroupStatus](shapes-3.md#dbclustergroupstatus) | no |  | The status of the DB cluster group.<br>Valid Values:<br>- `creating` - Amazon RDS is creating the DB cluster group.<br>- `available` - The DB cluster group is ready to use.<br>- `modifying` - Amazon RDS is applying a change to the DB cluster group.<br>- `upgrading` - Amazon RDS is upgrading the DB cluster group.<br>- `deleting` - Amazon RDS is deleting the DB cluster group.<br>- `incompatible-restore` - Amazon RDS couldn't restore the DB cluster group. |
| `Engine` | string | no |  | The database engine used by the DB cluster group. |
| `MinEngineVersion` | string | no |  | The lowest engine version among the member DB clusters of the DB cluster group. |
| `MaxEngineVersion` | string | no |  | The highest engine version among the member DB clusters of the DB cluster group. |
| `PendingModifiedValues` | [DBClusterGroupPendingModifiedValues](shapes-3.md#dbclustergrouppendingmodifiedvalues) | no |  | Changes to the DB cluster group that are pending. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether tags are copied from the DB cluster group to snapshots of the DB cluster group. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created, in Universal Coordinated Time (UTC). |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the DB cluster group are retained. |
| `EarliestRestorableTime` | timestamp | no |  | The earliest time to which the DB cluster group can be restored with point-in-time restore. |
| `LatestRestorableTime` | timestamp | no |  | The latest time to which the DB cluster group can be restored with point-in-time restore. |
| `DBClusterGroupCreateTime` | timestamp | no |  | The time when the DB cluster group was created, in Universal Coordinated Time (UTC). |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. |
| `RoutingEnabled` | boolean | no |  | Specifies whether routing is enabled for the DB cluster group. |
| `RoutingEndpointConfigurationInfo` | [RoutingEndpointConfigurationInfo](shapes-4.md#routingendpointconfigurationinfo) | no |  | The details of the routing endpoint of the DB cluster group. This element is returned only when routing is enabled. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags assigned to the DB cluster group. |
| `DBClusterGroupMembers` | list<[DBClusterGroupMember](shapes-3.md#dbclustergroupmember)> | no |  | The DB clusters that are members of the DB cluster group. |
| `AdminUsername` | string | no |  | The name of the admin user that the routing endpoint uses to connect to the member DB clusters. |

### DBClusterGroupAutomatedBackup

- Kind: structure
- Contains the details of the automated backups of a DB cluster group, including the restore window, retention period, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | [DBClusterGroupEngine](shapes-3.md#dbclustergroupengine) | no |  | The database engine used by the DB cluster group. |
| `DBClusterGroupAutomatedBackupArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group-auto-backup:cgab-[a-f0-9]+$` | The Amazon Resource Name (ARN) for the automated backups of the DB cluster group. |
| `DBClusterGroupArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group:clustergroup-[a-f0-9]+$` | The Amazon Resource Name (ARN) for the DB cluster group. |
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group. |
| `DBClusterGroupResourceId` | string | no | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the DB cluster group. |
| `RestoreWindow` | [RestoreWindow](shapes-2.md#restorewindow) | no |  | The earliest and latest times to which you can restore the DB cluster group from these automated backups. |
| `Region` | string | no | length 1..32; pattern `^[a-z]{2,4}(-[a-z]+)*-\d+$` | The Amazon Web Services Region of the automated backups. |
| `Status` | [DBClusterGroupAutomatedBackupStatus](shapes-3.md#dbclustergroupautomatedbackupstatus) | no |  | The status of the automated backups.<br>Valid Values:<br>- `creating` - Amazon RDS is creating the automated backups.<br>- `active` - Amazon RDS is backing up the DB cluster group.<br>- `retained` - The DB cluster group was deleted and Amazon RDS kept its automated backups.<br>- `deleting` - Amazon RDS is deleting the automated backups.<br>The status is `retained` for the automated backups of a deleted DB cluster group. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which the automated backups are retained. |
| `PreferredBackupWindow` | string | no | length 1..32; pattern `^[0-9:\-]+$` | The daily time range during which automated backups are created, in Universal Coordinated Time (UTC). |
| `DBClusterGroupCreateTime` | timestamp | no |  | The time when the DB cluster group was created, in Universal Coordinated Time (UTC). |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags assigned to the automated backups of the DB cluster group. |

### DBClusterGroupAutomatedBackupMember

- Kind: structure
- Contains the details of a DB cluster that is covered by the automated backups of a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster. |
| `DBClusterResourceId` | string | no | length 1..64; pattern `^cluster-[A-Z0-9]+$` | The resource ID of the DB cluster. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key identifier for the encrypted DB cluster. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect the storage of the DB cluster. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether mapping of Identity and Access Management (IAM) accounts to database accounts is enabled for the DB cluster. |
| `EngineVersion` | string | no | length 1..64; pattern `^[a-z0-9_.-]+$` | The engine version of the DB cluster. |
| `MembershipInterval` | [MembershipInterval](shapes-4.md#membershipinterval) | no |  | The time interval during which the DB cluster was a member of the DB cluster group. |

### DBClusterGroupMemberSnapshot

- Kind: structure
- Contains the details of the snapshot of a member DB cluster in a DB cluster group snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster. |
| `DBClusterResourceId` | string | no | length 1..64; pattern `^cluster-[A-Z0-9]+$` | The resource ID of the DB cluster. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for the encrypted DB cluster snapshot. |
| `EngineVersion` | string | no | length 1..64; pattern `^[a-z0-9_.-]+$` | The engine version of the DB cluster. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect the storage of the DB cluster snapshot. |

### DBClusterGroupSnapshot

- Kind: structure
- Contains the details of a DB cluster group snapshot, including its type, status, and the snapshots of its member DB clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupSnapshotIdentifier` | string | no | length 1..255; pattern `^[a-zA-Z0-9:][a-zA-Z0-9:\-]*$` | The identifier of the DB cluster group snapshot. |
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group that the snapshot was created from. |
| `DBClusterGroupResourceId` | string | no | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the DB cluster group that the snapshot was created from. |
| `DBClusterGroupSnapshotArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group-snapshot:[a-zA-Z0-9:\-]+$` | The Amazon Resource Name (ARN) for the DB cluster group snapshot. |
| `SnapshotType` | [DBClusterGroupSnapshotType](shapes-3.md#dbclustergroupsnapshottype) | no |  | The type of the DB cluster group snapshot.<br>Valid Values:<br>- `manual` - You created the snapshot.<br>- `automated` - Amazon RDS created the snapshot as an automated backup.<br>- `awsbackup` - Amazon Web Services Backup created the snapshot. |
| `SnapshotCreateTime` | timestamp | no |  | The time when the snapshot was taken, in Universal Coordinated Time (UTC). |
| `Engine` | [DBClusterGroupEngine](shapes-3.md#dbclustergroupengine) | no |  | The database engine of the DB cluster group that the snapshot was created from. |
| `Status` | [DBClusterGroupSnapshotStatus](shapes-3.md#dbclustergroupsnapshotstatus) | no |  | The status of the DB cluster group snapshot.<br>Valid Values:<br>- `creating` - Amazon RDS is creating the snapshot.<br>- `available` - The snapshot is ready to use.<br>- `deleting` - Amazon RDS is deleting the snapshot.<br>- `failed` - Amazon RDS couldn't create the snapshot. |
| `SnapshotDatabaseTime` | timestamp | no |  | The point in time that the data in the snapshot reflects, in Universal Coordinated Time (UTC). |
| `DBClusterGroupMemberSnapshots` | list<[DBClusterGroupMemberSnapshot](shapes-4.md#dbclustergroupmembersnapshot)> | no |  | The snapshots of the member DB clusters. |
| `BackupRetentionPeriod` | integer | no |  | The backup retention period of the DB cluster group when the snapshot was taken. |
| `PreferredBackupWindow` | string | no | length 1..32; pattern `^[0-9:\-]+$` | The preferred backup window of the DB cluster group when the snapshot was taken. |
| `AdminUsername` | string | no |  | The name of the admin user of the DB cluster group when the snapshot was taken. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags assigned to the DB cluster group snapshot. |

### DBClusterSnapshotDataGroup

- Kind: structure
- Describes a data group in a DB cluster snapshot.<br>This data type is used as a response element in the `DescribeDBClusterSnapshotDataGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier of the DB cluster snapshot. |
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster that the snapshot was created from. |
| `DataGroupName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*$` | The name of the data group. |
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the data group. |
| `DBClusterSnapshotCreateTime` | timestamp | no |  | The time when the DB cluster snapshot was created, in Universal Coordinated Time (UTC). |
| `KmsKeyId` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:kms:[a-z0-9-]*:[0-9]*:key/.*$` | The Amazon Web Services KMS key ARN for the key used to encrypt the data group. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | The encryption context for the data group. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the data group. Possible values:<br>- `none` – The data group isn't encrypted.<br>- `sse-rds` – The data group is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |

### DataGroup

- Kind: structure
- Describes a data group. A data group is a container for one or more databases in an Aurora DB cluster that you manage as a single unit.<br>This data type is used as a response element in the `CreateDataGroup`, `DeleteDataGroup`, `DescribeDataGroups`, `ModifyDataGroup`, and `MoveDataGroup` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster that contains the data group. |
| `TargetDBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster that the data group is moving to. This value is returned only while a move is pending. |
| `DataGroupName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*$` | The name of the data group. |
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the data group. |
| `DataGroupArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) for the data group. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for the key used to encrypt the data group. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | The encryption context for the data group. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Status` | [DataGroupStatus](shapes-3.md#datagroupstatus) | no |  | The status of the data group.<br>Valid Values:<br>- `creating` – Amazon RDS is creating the data group.<br>- `create-failed` – Amazon RDS couldn't create the data group. This status is final. Delete the data group and create it again.<br>- `active` – The data group is ready to use.<br>- `modifying` – Amazon RDS is modifying the data group.<br>- `preparing-for-move` – Amazon RDS is preparing to move the data group to the target DB cluster. Schema changes (DDL) are refused until the move ends or is canceled. You can run `cancel-move`.<br>- `ready-to-move` – The data group is ready to move. You can run `execute-move` or `cancel-move`.<br>- `move-in-progress` – Amazon RDS is moving the data group to the target DB cluster. Writes to the data group are refused. You can't cancel the move.<br>- `cancelling-move` – Amazon RDS is canceling the move.<br>- `restoring` – Amazon RDS is restoring the data group in a restored DB cluster. The data group becomes `active` after the DB cluster has an available writer DB instance.<br>- `inaccessible-encryption-credentials` – Amazon RDS can't access the KMS key for the data group. This status is final. Enabling the KMS key again doesn't recover the data group. You can delete the data group, or restore the DB cluster from a backup.<br>- `deleting` – Amazon RDS is deleting the data group. |
| `Endpoint` | string | no |  | The writer endpoint of the data group. This value is returned only when the data group endpoint is enabled. |
| `ReaderEndpoint` | string | no |  | The reader endpoint of the data group. This value is returned only when the data group endpoint is enabled. |
| `HostedZoneId` | string | no |  | The ID of the Amazon Route 53 hosted zone of the data group endpoint. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags assigned to the data group. |
| `DataGroupCreateTime` | timestamp | no |  | The time when the data group was created, in Universal Coordinated Time (UTC). |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the data group. Possible values:<br>- `none` – The data group isn't encrypted.<br>- `sse-rds` – The data group is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |

### DataGroupRestoreWindow

- Kind: structure
- Describes a time range to which you can restore a data group from an automated backup of a DB cluster.<br>This data type is used as a response element in the `DescribeDataGroupRestoreWindows` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the data group. |
| `DBClusterAutomatedBackupsArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:rds(-[a-z]+)?:[a-z0-9-]*:[0-9]*:cluster-auto-backup:.*$` | The Amazon Resource Name (ARN) of the automated backup that contains the data group. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:kms:[a-z0-9-]*:[0-9]*:key/.*$` | The Amazon Web Services KMS key ARN for the key used to encrypt the data group. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the data group. Possible values:<br>- `none` – The data group isn't encrypted.<br>- `sse-rds` – The data group is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | The encryption context for the data group. |
| `RestoreWindow` | [RestoreWindow](shapes-2.md#restorewindow) | no |  | The earliest and latest times to which you can restore the data group from the automated backup. |

### InvalidDBClusterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster group isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDataGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The data group isn't in a valid state for the requested operation. Wait until the data group is in a valid state and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MemberClusterOverride

- Kind: structure
- Settings for a specific DB cluster that is created when you restore a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterResourceId` | string | yes | length 1..64; pattern `^cluster-[A-Z0-9]+$` | The resource ID of the source DB cluster that these settings apply to. |
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster that is created from the source DB cluster.<br>Default: The identifier of the source DB cluster, followed by a hyphen and the last five characters of the identifier of the restored DB cluster group, in lowercase. If that identifier is already in use, Amazon RDS appends `-1`, `-2`, and so on. |
| `ProvisioningConfiguration` | [MemberClusterProvisioningConfiguration](shapes-4.md#memberclusterprovisioningconfiguration) | no |  | The settings to use for this DB cluster instead of `MemberClusterProvisioningConfiguration`. |

### MemberClusterProvisioningConfiguration

- Kind: structure
- Settings for the DB clusters that are created when you restore a DB cluster group.<br>A setting in `MemberClusterOverride` takes precedence over the same setting in `MemberClusterProvisioningConfiguration`. A setting that you specify in neither has the default that Amazon RDS uses when it restores a single DB cluster from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster.<br>Default: `false` |
| `DBSubnetGroupName` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._ ]*$` | The name of the DB subnet group to use for the DB cluster.<br>Constraints: If supplied, must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster has deletion protection enabled. The DB cluster can't be deleted when deletion protection is enabled.<br>Default: `false` |
| `EngineLifecycleSupport` | string | no |  | The life cycle type for the DB cluster.<br>Valid Values:<br>- `open-source-rds-extended-support` - The DB cluster is enrolled in Amazon RDS Extended Support.<br>- `open-source-rds-extended-support-disabled` - The DB cluster isn't enrolled in Amazon RDS Extended Support.<br>Default: `open-source-rds-extended-support` |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier to use to encrypt the DB cluster.<br>Default: The KMS key that encrypts the source. For `RestoreDBClusterGroupFromSnapshot`, that's the key of the member DB cluster snapshot. For `RestoreDBClusterGroupToPointInTime`, it's the key of the source DB cluster. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB cluster. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster. |

### MembershipInterval

- Kind: structure
- The time interval during which a DB cluster was a member of a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | timestamp | no |  | The time when the DB cluster joined the DB cluster group. |
| `End` | timestamp | no |  | The time when the DB cluster left the DB cluster group. This element is absent if the DB cluster is still a member. |

### MoveDataGroupOperation

- Kind: enum

| Value | Description |
|---|---|
| `prepare-move` |  |
| `execute-move` |  |
| `cancel-move` |  |

### RoutingEndpointConfiguration

- Kind: structure
- The settings of the routing endpoint of a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSubnetIds` | list<string> | no |  | The IDs of the subnets in which to create the routing endpoint. Specify subnets in at least two Availability Zones of the same VPC. |
| `VpcSecurityGroupIds` | list<string> | no |  | The IDs of the VPC security groups to associate with the routing endpoint. The default is the default security group for the VPC. |
| `NetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the routing endpoint.<br>Default: `IPV4` |
| `Parameters` | map<string, string> | no | length ..100 | The routing parameters to set, as name-value pairs. The valid names depend on the database engine of the DB cluster group. For any parameter that you don't specify, Amazon RDS uses the default value for the engine. |

### RoutingEndpointConfigurationInfo

- Kind: structure
- Contains the details of the routing endpoint of a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSubnetIds` | list<string> | no |  | The IDs of the subnets in which the routing endpoint is created. |
| `VpcSecurityGroupIds` | list<string> | no |  | The IDs of the VPC security groups that are associated with the routing endpoint. |
| `NetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the routing endpoint. |
| `Status` | [RoutingEndpointStatus](shapes-4.md#routingendpointstatus) | no |  | The status of the routing endpoint.<br>Valid Values:<br>- `creating` - Amazon RDS is creating the routing endpoint.<br>- `available` - The routing endpoint is ready to use.<br>- `modifying` - Amazon RDS is applying a change to the routing endpoint.<br>- `deleting` - Amazon RDS is deleting the routing endpoint.<br>- `incompatible-network` - Amazon RDS can't use the network settings of the routing endpoint, for example because a subnet or security group no longer exists.<br>- `insufficient-resource-limits` - Amazon RDS can't create or update the routing endpoint because an Amazon Web Services account quota was reached. |
| `Endpoint` | string | no |  | The DNS address of the router endpoint. |
| `ReaderEndpoint` | string | no |  | The DNS address of the reader router endpoint. |
| `Port` | integer | no |  | The port on which the routing endpoint accepts connections. |
| `VpcId` | string | no |  | The ID of the VPC of the routing endpoint. |
| `Parameters` | map<string, string> | no | length ..100 | The routing parameters of the routing endpoint, as name-value pairs. Includes parameters set to their default values. |

### RoutingEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `modifying` |  |
| `incompatible-network` |  |
| `insufficient-resource-limits` |  |
| `creating` |  |
| `deleting` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
