---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 8/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddDBClusterToDBClusterGroup`

- Adds an Aurora DB cluster to a DB cluster group.<br>The DB cluster must use the same database engine as the DB cluster group. The DB cluster's maintenance window can't overlap the backup window of the DB cluster group, and its backup retention period must be at least the backup retention period of the DB cluster group.
- HTTP: `POST /` with `Action=AddDBClusterToDBClusterGroup`
- CLI: `aws rds add-db-cluster-to-db-cluster-group`
- boto3: `add_db_cluster_to_db_cluster_group` (client `rds`)
- IAM actions: `rds:AddDBClusterToDBClusterGroup`

Request (`AddDBClusterToDBClusterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group to add the DB cluster to. |
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster to add to the DB cluster group. |
| `DBClusterGroupUpgradeWave` | integer | no | range 1..10 | The upgrade wave to assign to the DB cluster in the DB cluster group. When the DB cluster group is upgraded, Amazon RDS upgrades its member DB clusters in waves, in ascending order of wave number. To change the wave later, use `ModifyDBCluster`.<br>Default: `1`<br>Constraints: Must be a value from 1 to 10. |

Response: none

Errors: [`DBClusterGroupMemberQuotaExceededFault`](shapes-3.md#dbclustergroupmemberquotaexceededfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `AddDBClusterToDBClusterGroup`, lines 163-171 of the model file, verbatim): To add a DB cluster to a DB cluster group

```json
          {
            "title": "To add a DB cluster to a DB cluster group",
            "documentation": "The following example adds a DB cluster to a DB cluster group and assigns it to upgrade wave 2.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "DBClusterIdentifier": "mydbcluster3",
              "DBClusterGroupUpgradeWave": 2
            }
          }
```

### `CreateBranch`

- Creates a branch of an Amazon Aurora PostgreSQL DB cluster, called the root DB cluster of the branch. Amazon Relational Database Service (Amazon RDS) creates the branch as an isolated, writable copy of the DB cluster with its own endpoint, for development and testing.<br>Every branch has a time to live (TTL). When the TTL ends, Amazon RDS deletes the branch.<br>A DB cluster can have up to 50 branches, or up to 10 branches for a free plan account. Branches that are being deleted count toward this quota. For the quota on branches per account, see [Quotas for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_Limits.html) in the Amazon Aurora User Guide.<br>CreateBranch returns the branch with the status `creating`.
- HTTP: `POST /` with `Action=CreateBranch`
- CLI: `aws rds create-branch`
- boto3: `create_branch` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateBranch`

Request (`CreateBranchMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..63 | The name of the branch. The name must be unique among the branches of the root DB cluster.<br>Branch names aren't case-sensitive. Amazon RDS keeps the name in the case that you specify, but a DB cluster can't have two branches whose names differ only in case.<br>The following constraints apply to this parameter:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>Example: `my-feature-branch` |
| `ScalingConfiguration` | [BranchScalingConfiguration](shapes-3.md#branchscalingconfiguration) | no |  | The capacity settings of the branch. |
| `SourceBranchName` | string | no | length 1..255 | The name or Amazon Resource Name (ARN) of the branch to create the branch from. The source branch must belong to the DB cluster that you specify in `SourceDBClusterIdentifier`.<br>If you don't specify this parameter, Amazon RDS creates the branch from the DB cluster.<br>The following constraints apply to this parameter:<br>- A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.<br>- A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.<br>- The source branch must be available.<br>- The source branch can't itself have been created from a branch.<br>- The source branch must expire in at least 3600 seconds (1 hour).<br>- Can't be specified with `TtlSeconds`. |
| `SourceDBClusterIdentifier` | string | yes | length 1..255 | The identifier of the DB cluster to create the branch from. If you specify `SourceBranchName`, this is the root DB cluster of the source branch.<br>You can specify either of the following:<br>- The name of the DB cluster.<br>- The Amazon Resource Name (ARN) of the DB cluster.<br>You can't specify the DB cluster of a branch.<br>The following constraints apply to this parameter:<br>- Must match the identifier of an existing DB cluster.<br>- The DB cluster and its writer DB instance must be available.<br>- A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the branch. |
| `TtlSeconds` | long | no |  | The number of seconds after the branch is created that Amazon RDS deletes it.<br>Default: 86400 (24 hours)<br>The following constraints apply to this parameter:<br>- Must be a value from 3600 (1 hour) to 7776000 (90 days).<br>- Can't be specified with `SourceBranchName`. A branch created from a branch expires when its source branch expires. |

Response (`CreateBranchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Branch` | [Branch](shapes-4.md#branch) |  |  |

Errors: [`BranchAlreadyExistsFault`](shapes-3.md#branchalreadyexistsfault), [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`BranchQuotaExceededFault`](shapes-3.md#branchquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InsufficientCapacityFault`](shapes-3.md#insufficientcapacityfault), [`InvalidBranchSourceFault`](shapes-3.md#invalidbranchsourcefault), [`InvalidBranchStateFault`](shapes-3.md#invalidbranchstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault)

Example from the model (`smithy.api#examples` of `CreateBranch`, lines 4944-4995 of the model file, verbatim): Example&ndash;To create a branch of a DB cluster

```json
          {
            "title": "Example&ndash;To create a branch of a DB cluster",
            "documentation": "The following AWS CLI example creates a branch named my-branch of the Aurora PostgreSQL DB cluster my-cluster. Amazon RDS deletes the branch after 24 hours (86400 seconds).",
            "input": {
              "BranchName": "my-branch",
              "SourceDBClusterIdentifier": "my-cluster",
              "TtlSeconds": 86400,
              "Tags": [
                {
                  "Key": "team",
                  "Value": "dev"
                }
              ]
            },
            "output": {
              "Branch": {
                "BranchArn": "arn:aws:rds:aa-example-1:111122223333:branch:br-0a1b2c3d4eEXAMPLE",
                "BranchCreateTime": "2026-12-02T17:20:20.629Z",
                "BranchExpiryTime": "2026-12-03T17:20:20.629Z",
                "BranchName": "my-branch",
                "BranchResourceId": "br-0a1b2c3d4eEXAMPLE",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "DBSubnetGroup": "default",
                "Endpoint": "0a1b2c3d4eEXAMPLE.branch.aa-example-1.rds.amazonaws.com",
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.9",
                "IAMDatabaseAuthenticationEnabled": false,
                "InternetAccessGatewayEnabled": false,
                "Port": 5432,
                "RootArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                "ScalingConfiguration": {
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "SourceArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                "Status": "creating",
                "TagList": [
                  {
                    "Key": "team",
                    "Value": "dev"
                  }
                ],
                "TtlSeconds": 86400,
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-0a1b2c3d4eEXAMPLE",
                    "Status": "active"
                  }
                ]
              }
            }
          }
```

### `CreateDBClusterGroup`

- Creates a DB cluster group. A DB cluster group is a set of Aurora DB clusters that Amazon RDS backs up, restores, and upgrades together. After you create a DB cluster group, use `AddDBClusterToDBClusterGroup` to add DB clusters to it.
- HTTP: `POST /` with `Action=CreateDBClusterGroup`
- CLI: `aws rds create-db-cluster-group`
- boto3: `create_db_cluster_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterGroup`, `rds:CreateDBClusterGroupAutomatedBackup`

Request (`CreateDBClusterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier for the new DB cluster group. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all DB cluster groups owned by your Amazon Web Services account in the current Amazon Web Services Region. |
| `Engine` | string | yes |  | The database engine to use for the DB cluster group. All member DB clusters must use this engine.<br>Valid Values:<br>- `aurora-mysql` - Aurora MySQL-Compatible Edition<br>- `aurora-postgresql` - Aurora PostgreSQL-Compatible Edition |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Default: A 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week, which doesn't overlap the preferred backup window.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.<br>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `hh24:mi-hh24:mi`<br>Default: A 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, which doesn't overlap the preferred maintenance window.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the DB cluster group are retained.<br>Default: 1<br>Constraints: Must be a value from 1 to 35. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled. |
| `EnableRouting` | boolean | no |  | Specifies whether to enable routing for the DB cluster group. When routing is enabled, Amazon RDS creates a routing endpoint that applications connect to instead of connecting to each member DB cluster.<br>When you enable routing, you must specify `VpcSubnetIds` in `RoutingEndpointConfiguration`, and you must specify `AdminUsername` and `AdminUserPassword`.<br>Default: `false` |
| `RoutingEndpointConfiguration` | [RoutingEndpointConfiguration](shapes-4.md#routingendpointconfiguration) | no |  | The settings of the routing endpoint. Specify this parameter only when `EnableRouting` is `true`, and include `VpcSubnetIds`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB cluster group. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster group. |
| `AdminUsername` | string | no |  | The name of the admin user that the routing endpoint uses to connect to the member DB clusters.<br>If you specify `AdminUsername`, you must also specify `AdminUserPassword`.<br>Default: None. An admin user is required when you enable routing. |
| `AdminUserPassword` | string | no | sensitive | The password for the admin user that the routing endpoint uses to connect to the member DB clusters.<br>If you specify `AdminUserPassword`, you must also specify `AdminUsername`.<br>Default: None. An admin user is required when you enable routing. |

Response (`CreateDBClusterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroup` | [DBClusterGroup](shapes-4.md#dbclustergroup) |  |  |

Errors: [`DBClusterGroupAlreadyExistsFault`](shapes-3.md#dbclustergroupalreadyexistsfault), [`DBClusterGroupQuotaExceededFault`](shapes-3.md#dbclustergroupquotaexceededfault), [`InsufficientAvailableIPsInSubnetFault`](shapes-2.md#insufficientavailableipsinsubnetfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet)

### `CreateDBClusterGroupSnapshot`

- Creates a snapshot of a DB cluster group. The snapshot contains a consistent snapshot of each member DB cluster.
- HTTP: `POST /` with `Action=CreateDBClusterGroupSnapshot`
- CLI: `aws rds create-db-cluster-group-snapshot`
- boto3: `create_db_cluster_group_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterGroupSnapshot`

Request (`CreateDBClusterGroupSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group to create a snapshot of. |
| `DBClusterGroupSnapshotIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9:][a-zA-Z0-9:\-]*$` | The identifier of the DB cluster group snapshot. This parameter is stored as a lowercase string. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB cluster group snapshot. |

Response (`CreateDBClusterGroupSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupSnapshot` | [DBClusterGroupSnapshot](shapes-4.md#dbclustergroupsnapshot) |  | The DB cluster group snapshot. |

Errors: [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterGroupSnapshotAlreadyExistsFault`](shapes-3.md#dbclustergroupsnapshotalreadyexistsfault), [`DBClusterGroupSnapshotQuotaExceededFault`](shapes-3.md#dbclustergroupsnapshotquotaexceededfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault)

Example from the model (`smithy.api#examples` of `CreateDBClusterGroupSnapshot`, lines 6191-6213 of the model file, verbatim): To create a DB cluster group snapshot

```json
          {
            "title": "To create a DB cluster group snapshot",
            "documentation": "The following example creates a manual snapshot of a DB cluster group and its member DB clusters. The response doesn't list the member DB cluster snapshots yet. To see them, use DescribeDBClusterGroupSnapshots.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot"
            },
            "output": {
              "DBClusterGroupSnapshot": {
                "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot",
                "DBClusterGroupSnapshotArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group-snapshot:clustergroupsnapshot-0123456789abcdef0123456789abcdef",
                "DBClusterGroupIdentifier": "mydbclustergroup",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "SnapshotType": "manual",
                "Status": "creating",
                "SnapshotCreateTime": "2026-11-30T20:54:14.648Z",
                "PreferredBackupWindow": "03:00-03:30",
                "DBClusterGroupMemberSnapshots": [],
                "TagList": []
              }
            }
          }
```

### `CreateDataGroup`

- Creates a data group in an Aurora DB cluster. A data group is a container for one or more databases in an Aurora DB cluster that you manage as a single unit.<br>Creating a data group is asynchronous. The data group has the status `creating` until it becomes `active`.
- HTTP: `POST /` with `Action=CreateDataGroup`
- CLI: `aws rds create-data-group`
- boto3: `create_data_group` (client `rds`)
- IAM actions: `rds:AddTagsToDataGroup`, `rds:AddTagsToResource`, `rds:CreateDataGroup`

Request (`CreateDataGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster to create the data group in. |
| `DataGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*$` | The name of the data group. The name must be unique within the DB cluster.<br>Constraints:<br>- For Aurora PostgreSQL, must contain from 1 to 36 letters or numbers.<br>- First character must be a letter.<br>- The name isn't case-sensitive. Amazon RDS stores it in lowercase. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for the key to use to encrypt the data group. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a KMS key, the data group uses the same encryption as the DB cluster. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key-value pairs that contains additional contextual information about the data. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide.<br>You can only include this parameter if you specify the `KmsKeyId` parameter. |
| `EnableEndpoint` | boolean | no |  | Specifies whether to create an endpoint for the data group. The data group endpoint stays the same when the data group moves to another DB cluster.<br>If you enable the endpoint, you must also specify `DataGroupEndpointName`. |
| `DataGroupEndpointName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*$` | The name of the data group endpoint. The name must be unique in your Amazon Web Services account in the current Amazon Web Services Region.<br>Specify this parameter only when `EnableEndpoint` is `true`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the data group. |

Response (`CreateDataGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroup` | [DataGroup](shapes-4.md#datagroup) |  |  |

Errors: [`DataGroupEndpointAlreadyExistsFault`](shapes-3.md#datagroupendpointalreadyexistsfault), [`DataGroupEndpointNameRequiredFault`](shapes-3.md#datagroupendpointnamerequiredfault), [`DataGroupEndpointQuotaExceededFault`](shapes-3.md#datagroupendpointquotaexceededfault), [`DataGroupNameInUseFault`](shapes-3.md#datagroupnameinusefault), [`DataGroupQuotaExceededFault`](shapes-3.md#datagroupquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `CreateDataGroup`, lines 8656-8699 of the model file, verbatim): To create a data group in a DB cluster

```json
          {
            "title": "To create a data group in a DB cluster",
            "documentation": "The following AWS CLI example creates a data group named tenanta in the Aurora PostgreSQL DB cluster my-cluster. The data group is encrypted with its own AWS KMS key and has an endpoint named tenantaep.",
            "input": {
              "DBClusterIdentifier": "my-cluster",
              "DataGroupName": "tenanta",
              "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "AdditionalEncryptionContext": {
                "team": "dev"
              },
              "EnableEndpoint": true,
              "DataGroupEndpointName": "tenantaep",
              "Tags": [
                {
                  "Key": "tenant",
                  "Value": "a"
                }
              ]
            },
            "output": {
              "DataGroup": {
                "DBClusterIdentifier": "my-cluster",
                "DataGroupName": "tenanta",
                "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "DataGroupArn": "arn:aws:rds:aa-example-1:111122223333:data-group:dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "AdditionalEncryptionContext": {
                  "team": "dev"
                },
                "Status": "creating",
                "Endpoint": "tenantaep.abcdefghijkl.data-group.aa-example-1.rds.amazonaws.com",
                "ReaderEndpoint": "tenantaep.ro-abcdefghijkl.data-group.aa-example-1.rds.amazonaws.com",
                "HostedZoneId": "Z2R2ITUGPM61AM",
                "TagList": [
                  {
                    "Key": "tenant",
                    "Value": "a"
                  }
                ],
                "DataGroupCreateTime": "2026-12-02T17:20:20.629Z",
                "StorageEncryptionType": "sse-kms"
              }
            }
          }
```

### `DeleteBranch`

- Deletes a branch. Amazon RDS sets the status of the branch to `deleting` and deletes it asynchronously.<br>You can't delete a branch that other branches were created from. Delete those branches first.
- HTTP: `POST /` with `Action=DeleteBranch`
- CLI: `aws rds delete-branch`
- boto3: `delete_branch` (client `rds`)
- IAM actions: `rds:DeleteBranch`

Request (`DeleteBranchMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..255 | The name or Amazon Resource Name (ARN) of the branch to delete. The branch must belong to the DB cluster that you specify in `DBClusterIdentifier`.<br>The following constraints apply to this parameter:<br>- A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.<br>- A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region. |
| `DBClusterIdentifier` | string | yes | length 1..255 | The name of the root DB cluster of the branch.<br>Constraints: Must match the name of an existing DB cluster. |

Response (`DeleteBranchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Branch` | [Branch](shapes-4.md#branch) |  |  |

Errors: [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidBranchStateFault`](shapes-3.md#invalidbranchstatefault)

Example from the model (`smithy.api#examples` of `DeleteBranch`, lines 16578-16622 of the model file, verbatim): Example&ndash;To delete a branch of a DB cluster

```json
          {
            "title": "Example&ndash;To delete a branch of a DB cluster",
            "documentation": "The following AWS CLI example deletes the branch my-branch of the DB cluster my-cluster.",
            "input": {
              "BranchName": "my-branch",
              "DBClusterIdentifier": "my-cluster"
            },
            "output": {
              "Branch": {
                "BranchArn": "arn:aws:rds:aa-example-1:111122223333:branch:br-0a1b2c3d4eEXAMPLE",
                "BranchCreateTime": "2026-12-02T17:20:20.629Z",
                "BranchExpiryTime": "2026-12-03T17:20:20.629Z",
                "BranchName": "my-branch",
                "BranchResourceId": "br-0a1b2c3d4eEXAMPLE",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "DBSubnetGroup": "default",
                "Endpoint": "0a1b2c3d4eEXAMPLE.branch.aa-example-1.rds.amazonaws.com",
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.9",
                "IAMDatabaseAuthenticationEnabled": false,
                "InternetAccessGatewayEnabled": false,
                "Port": 5432,
                "RootArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                "ScalingConfiguration": {
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "SourceArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                "Status": "deleting",
                "TagList": [
                  {
                    "Key": "team",
                    "Value": "dev"
                  }
                ],
                "TtlSeconds": 86400,
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-0a1b2c3d4eEXAMPLE",
                    "Status": "active"
                  }
                ]
              }
            }
          }
```

### `DeleteDBClusterGroup`

- Deletes a DB cluster group. You can't delete a DB cluster group that has deletion protection enabled.<br>Remove all DB clusters from the DB cluster group with `RemoveDBClusterFromDBClusterGroup` before you delete it.
- HTTP: `POST /` with `Action=DeleteDBClusterGroup`
- CLI: `aws rds delete-db-cluster-group`
- boto3: `delete_db_cluster_group` (client `rds`)
- IAM actions: `rds:DeleteDBClusterGroup`, `rds:DeleteDBClusterGroupAutomatedBackup`

Request (`DeleteDBClusterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group to delete. |
| `DeleteAutomatedBackups` | boolean | no |  | Specifies whether to remove the automated backups of the DB cluster group immediately after you delete the DB cluster group. If you keep them, Amazon RDS retains them and you can restore from them with `RestoreDBClusterGroupToPointInTime`.<br>The default is to remove the automated backups immediately after the DB cluster group is deleted. |

Response (`DeleteDBClusterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroup` | [DBClusterGroup](shapes-4.md#dbclustergroup) |  |  |

Errors: [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterGroup`, lines 16967-16994 of the model file, verbatim): To delete a DB cluster group

```json
          {
            "title": "To delete a DB cluster group",
            "documentation": "The following example deletes a DB cluster group that has no member DB clusters and keeps its automated backups.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "DeleteAutomatedBackups": false
            },
            "output": {
              "DBClusterGroup": {
                "DBClusterGroupIdentifier": "mydbclustergroup",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "Status": "deleting",
                "DBClusterGroupCreateTime": "2026-11-30T18:11:06.854Z",
                "BackupRetentionPeriod": 7,
                "PreferredBackupWindow": "03:00-03:30",
                "PreferredMaintenanceWindow": "Sun:05:00-Sun:05:30",
                "DeletionProtection": false,
                "CopyTagsToSnapshot": false,
                "DBClusterGroupMembers": [],
                "TagList": [],
                "RoutingEnabled": false,
                "EarliestRestorableTime": "2026-11-30T18:19:40.926Z",
                "LatestRestorableTime": "2026-12-01T09:05:12.000Z"
              }
            }
          }
```

### `DeleteDBClusterGroupAutomatedBackup`

- Deletes the automated backups of a DB cluster group.
- HTTP: `POST /` with `Action=DeleteDBClusterGroupAutomatedBackup`
- CLI: `aws rds delete-db-cluster-group-automated-backup`
- boto3: `delete_db_cluster_group_automated_backup` (client `rds`)
- IAM actions: `rds:DeleteDBClusterGroupAutomatedBackup`

Request (`DeleteDBClusterGroupAutomatedBackupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupResourceId` | string | yes | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the DB cluster group whose automated backups you want to delete. The resource ID identifies the backups even after the DB cluster group is deleted. |

Response (`DeleteDBClusterGroupAutomatedBackupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupAutomatedBackup` | [DBClusterGroupAutomatedBackup](shapes-4.md#dbclustergroupautomatedbackup) |  | The automated backup of the DB cluster group. |

Errors: [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault), [`InvalidDBClusterGroupAutomatedBackupStateFault`](shapes-3.md#invaliddbclustergroupautomatedbackupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterGroupAutomatedBackup`, lines 17017-17039 of the model file, verbatim): To delete the retained automated backups of a deleted DB cluster group

```json
          {
            "title": "To delete the retained automated backups of a deleted DB cluster group",
            "documentation": "The following example deletes the automated backups that Amazon RDS kept after you deleted their DB cluster group.",
            "input": {
              "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef"
            },
            "output": {
              "DBClusterGroupAutomatedBackup": {
                "DBClusterGroupIdentifier": "mydbclustergroup",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupAutomatedBackupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group-auto-backup:cgab-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "Region": "aa-example-1",
                "Status": "deleting",
                "RestoreWindow": {
                  "EarliestTime": "2026-11-30T18:19:40.926Z",
                  "LatestTime": "2026-12-01T09:05:12.000Z"
                },
                "TagList": []
              }
            }
          }
```

### `DeleteDBClusterGroupSnapshot`

- Deletes a DB cluster group snapshot.
- HTTP: `POST /` with `Action=DeleteDBClusterGroupSnapshot`
- CLI: `aws rds delete-db-cluster-group-snapshot`
- boto3: `delete_db_cluster_group_snapshot` (client `rds`)
- IAM actions: `rds:DeleteDBClusterGroupSnapshot`

Request (`DeleteDBClusterGroupSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupSnapshotIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9:][a-zA-Z0-9:\-]*$` | The identifier of the DB cluster group snapshot to delete. |

Response (`DeleteDBClusterGroupSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupSnapshot` | [DBClusterGroupSnapshot](shapes-4.md#dbclustergroupsnapshot) |  | The DB cluster group snapshot. |

Errors: [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault), [`InvalidDBClusterGroupSnapshotStateFault`](shapes-3.md#invaliddbclustergroupsnapshotstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBClusterGroupSnapshot`, lines 17120-17157 of the model file, verbatim): To delete a DB cluster group snapshot

```json
          {
            "title": "To delete a DB cluster group snapshot",
            "documentation": "The following example deletes a manual DB cluster group snapshot.",
            "input": {
              "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot"
            },
            "output": {
              "DBClusterGroupSnapshot": {
                "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot",
                "DBClusterGroupSnapshotArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group-snapshot:clustergroupsnapshot-0123456789abcdef0123456789abcdef",
                "DBClusterGroupIdentifier": "mydbclustergroup",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "SnapshotType": "manual",
                "Status": "deleting",
                "SnapshotCreateTime": "2026-11-30T20:54:14.648Z",
                "PreferredBackupWindow": "03:00-03:30",
                "DBClusterGroupMemberSnapshots": [
                  {
                    "DBClusterIdentifier": "mydbcluster1",
                    "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY1",
                    "EngineVersion": "8.4.mysql_aurora.8.4.900",
                    "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "StorageEncryptionType": "sse-kms"
                  },
                  {
                    "DBClusterIdentifier": "mydbcluster2",
                    "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY2",
                    "EngineVersion": "8.4.mysql_aurora.8.4.900",
                    "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "StorageEncryptionType": "sse-kms"
                  }
                ],
                "TagList": [],
                "SnapshotDatabaseTime": "2026-11-30T20:50:00.000Z"
              }
            }
          }
```

### `DeleteDataGroup`

- Deletes a data group. Before you delete a data group, drop the databases in it.<br>You can delete a data group only when its status is `active`, `create-failed`, or `inaccessible-encryption-credentials`.
- HTTP: `POST /` with `Action=DeleteDataGroup`
- CLI: `aws rds delete-data-group`
- boto3: `delete_data_group` (client `rds`)
- IAM actions: `rds:DeleteDataGroup`

Request (`DeleteDataGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | yes | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The data group to delete. You can specify:<br>- The data group identifier.<br>- The data group ARN. |

Response (`DeleteDataGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroup` | [DataGroup](shapes-4.md#datagroup) |  |  |

Errors: [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`InvalidDataGroupStateFault`](shapes-4.md#invaliddatagroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `DeleteDataGroup`, lines 17943-17973 of the model file, verbatim): To delete a data group

```json
          {
            "title": "To delete a data group",
            "documentation": "The following AWS CLI example deletes the data group dg-a1b2c3d4-5678-90ab-cdef-0123456789ab.",
            "input": {
              "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab"
            },
            "output": {
              "DataGroup": {
                "DBClusterIdentifier": "my-cluster",
                "DataGroupName": "tenanta",
                "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "DataGroupArn": "arn:aws:rds:aa-example-1:111122223333:data-group:dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "AdditionalEncryptionContext": {
                  "team": "dev"
                },
                "Status": "deleting",
                "Endpoint": "tenantaep.abcdefghijkl.data-group.aa-example-1.rds.amazonaws.com",
                "ReaderEndpoint": "tenantaep.ro-abcdefghijkl.data-group.aa-example-1.rds.amazonaws.com",
                "HostedZoneId": "Z2R2ITUGPM61AM",
                "TagList": [
                  {
                    "Key": "tenant",
                    "Value": "a"
                  }
                ],
                "DataGroupCreateTime": "2026-12-02T17:20:20.629Z",
                "StorageEncryptionType": "sse-kms"
              }
            }
          }
```

### `DescribeBranches`

- Describes branches. You can describe one branch, the branches of a DB cluster, or all of your branches in the Amazon Web Services Region.<br>Results are paginated. If more results are available, the response includes a `Marker`. To get the next page, call `DescribeBranches` again with that `Marker`.
- HTTP: `POST /` with `Action=DescribeBranches`
- CLI: `aws rds describe-branches`
- boto3: `describe_branches` (client `rds`)
- IAM actions: `rds:DescribeBranches`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Branches`, pageSize `MaxRecords`
- Read-only

Request (`DescribeBranchesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | no | length 1..255 | The branch to describe. If you specify it, the response includes only that branch.<br>Specify either the Amazon Resource Name (ARN) of the branch, or the name of the branch together with `DBClusterIdentifier`.<br>The following constraints apply to this parameter:<br>- A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.<br>- A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region. |
| `DBClusterIdentifier` | string | no | length 1..255 | The name or Amazon Resource Name (ARN) of a root DB cluster. If you specify it, the response includes only branches of that DB cluster.<br>Constraints: A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more branches to describe.<br>Supported Filters:<br>- `root-db-cluster-identifier` – Accepts DB cluster names and DB cluster Amazon Resource Names (ARNs). The results list only includes branches of these DB clusters.<br>- `source-branch` – Accepts branch names and branch ARNs. The results list only includes branches created from these branches.<br>- `status` – Accepts branch statuses. The results list only includes branches with these statuses. For the valid values, see `Status` in `Branch`.<br>Each filter accepts up to 100 values. |
| `Marker` | string | no | length 1..340 | An optional pagination token from a previous `DescribeBranches` response. If you specify it, the response includes only records beyond the marker, up to the value that you specify in `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the `MaxRecords` value that you specify, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100 |

Response (`DescribeBranchesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Branches` | list<[Branch](shapes-4.md#branch)> |  | A list of branches. |
| `Marker` | string | length 1..340 | A pagination token. To get the next page of results, specify it as `Marker` in your next `DescribeBranches` request. |

Errors: [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeBranches`, lines 18788-18834 of the model file, verbatim): Example&ndash;To describe a branch of a DB cluster

```json
          {
            "title": "Example&ndash;To describe a branch of a DB cluster",
            "documentation": "The following AWS CLI example describes the branch my-branch of the DB cluster my-cluster.",
            "input": {
              "BranchName": "my-branch",
              "DBClusterIdentifier": "my-cluster"
            },
            "output": {
              "Branches": [
                {
                  "BranchArn": "arn:aws:rds:aa-example-1:111122223333:branch:br-0a1b2c3d4eEXAMPLE",
                  "BranchCreateTime": "2026-12-02T17:20:20.629Z",
                  "BranchExpiryTime": "2026-12-03T17:20:20.629Z",
                  "BranchName": "my-branch",
                  "BranchResourceId": "br-0a1b2c3d4eEXAMPLE",
                  "DBClusterParameterGroup": "default.aurora-postgresql17",
                  "DBSubnetGroup": "default",
                  "Endpoint": "0a1b2c3d4eEXAMPLE.branch.aa-example-1.rds.amazonaws.com",
                  "Engine": "aurora-postgresql",
                  "EngineVersion": "17.9",
                  "IAMDatabaseAuthenticationEnabled": false,
                  "InternetAccessGatewayEnabled": false,
                  "Port": 5432,
                  "RootArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                  "ScalingConfiguration": {
                    "MaxCapacity": 16.0,
                    "SecondsUntilAutoPause": 300
                  },
                  "SourceArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
                  "Status": "available",
                  "TagList": [
                    {
                      "Key": "team",
                      "Value": "dev"
                    }
                  ],
                  "TtlSeconds": 86400,
                  "VpcSecurityGroups": [
                    {
                      "VpcSecurityGroupId": "sg-0a1b2c3d4eEXAMPLE",
                      "Status": "active"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeDBClusterGroupAutomatedBackupMembers`

- Returns the DB clusters that were members of a DB cluster group at a specified point in time, from the automated backups of the DB cluster group, and the time interval during which each DB cluster was a member. Use this operation to find the DB clusters that you can restore to that point in time.<br>You must specify `RestoreToTime`, and either `DBClusterGroupIdentifier` or `DBClusterGroupResourceId`.
- HTTP: `POST /` with `Action=DescribeDBClusterGroupAutomatedBackupMembers`
- CLI: `aws rds describe-db-cluster-group-automated-backup-members`
- boto3: `describe_db_cluster_group_automated_backup_members` (client `rds`)
- IAM actions: `rds:DescribeDBClusterGroupAutomatedBackupMembers`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DBClusterGroupAutomatedBackupMembers`
- Read-only

Request (`DescribeDBClusterGroupAutomatedBackupMembersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group. |
| `DBClusterGroupResourceId` | string | no | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the DB cluster group. Use the resource ID for a DB cluster group that was deleted. |
| `DBClusterResourceId` | string | no | length 1..64; pattern `^cluster-[A-Z0-9]+$` | The resource ID of a DB cluster. If you specify it, Amazon RDS returns only the backup members for that DB cluster. |
| `RestoreToTime` | timestamp | no |  | The point in time for which to list the member DB clusters, in Universal Coordinated Time (UTC). Amazon RDS returns the DB clusters that were members of the DB cluster group at that time.<br>This parameter is required.<br>Constraints: Must be within the restore window of the automated backups of the DB cluster group. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: If you don't specify this parameter, the response includes up to 100 records.<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeDBClusterGroupAutomatedBackupMembers` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDBClusterGroupAutomatedBackupMembersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupAutomatedBackupMembers` | list<[DBClusterGroupAutomatedBackupMember](shapes-4.md#dbclustergroupautomatedbackupmember)> |  | A list of the DB clusters that are covered by the automated backups of the DB cluster group. |
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeDBClusterGroupAutomatedBackupMembers` request. |

Errors: [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterGroupAutomatedBackupMembers`, lines 19522-19547 of the model file, verbatim): To list the member DB clusters of a DB cluster group at a point in time

```json
          {
            "title": "To list the member DB clusters of a DB cluster group at a point in time",
            "documentation": "The following example lists the DB clusters that were members of a DB cluster group at the specified time, from its automated backups.",
            "input": {
              "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
              "RestoreToTime": "2026-12-01T09:00:00.000Z"
            },
            "output": {
              "DBClusterGroupAutomatedBackupMembers": [
                {
                  "DBClusterIdentifier": "mydbcluster1",
                  "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY1",
                  "EngineVersion": "8.4.mysql_aurora.8.4.900",
                  "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "EnableIAMDatabaseAuthentication": false
                },
                {
                  "DBClusterIdentifier": "mydbcluster2",
                  "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY2",
                  "EngineVersion": "8.4.mysql_aurora.8.4.900",
                  "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "EnableIAMDatabaseAuthentication": false
                }
              ]
            }
          }
```

### `DescribeDBClusterGroupAutomatedBackups`

- Returns the automated backups of DB cluster groups, including retained automated backups of deleted DB cluster groups.
- HTTP: `POST /` with `Action=DescribeDBClusterGroupAutomatedBackups`
- CLI: `aws rds describe-db-cluster-group-automated-backups`
- boto3: `describe_db_cluster_group_automated_backups` (client `rds`)
- IAM actions: `rds:DescribeDBClusterGroupAutomatedBackups`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DBClusterGroupAutomatedBackups`
- Read-only

Request (`DescribeDBClusterGroupAutomatedBackupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The user-supplied identifier of the DB cluster group. If you specify it, Amazon RDS returns the automated backups of DB cluster groups with this identifier, including retained automated backups of deleted DB cluster groups.<br>You can't specify both `DBClusterGroupIdentifier` and `DBClusterGroupResourceId`. |
| `DBClusterGroupResourceId` | string | no | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the DB cluster group. Use the resource ID for a DB cluster group that was deleted. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more automated backups to describe. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: If you don't specify this parameter, the response includes up to 100 records.<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeDBClusterGroupAutomatedBackups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDBClusterGroupAutomatedBackupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupAutomatedBackups` | list<[DBClusterGroupAutomatedBackup](shapes-4.md#dbclustergroupautomatedbackup)> |  | A list of automated backups of DB cluster groups. |
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeDBClusterGroupAutomatedBackups` request. |

Errors: [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterGroupAutomatedBackups`, lines 19638-19662 of the model file, verbatim): To describe the automated backups of a DB cluster group

```json
          {
            "title": "To describe the automated backups of a DB cluster group",
            "documentation": "The following example retrieves the automated backups of a DB cluster group, including the time range you can restore to.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup"
            },
            "output": {
              "DBClusterGroupAutomatedBackups": [
                {
                  "DBClusterGroupIdentifier": "mydbclustergroup",
                  "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                  "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                  "DBClusterGroupAutomatedBackupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group-auto-backup:cgab-0123456789abcdef0123456789abcdef",
                  "Engine": "aurora-mysql",
                  "Region": "aa-example-1",
                  "Status": "active",
                  "RestoreWindow": {
                    "EarliestTime": "2026-11-30T18:19:40.926Z",
                    "LatestTime": "2026-12-01T09:05:12.000Z"
                  },
                  "TagList": []
                }
              ]
            }
          }
```

### `DescribeDBClusterGroupSnapshots`

- Returns information about DB cluster group snapshots.
- HTTP: `POST /` with `Action=DescribeDBClusterGroupSnapshots`
- CLI: `aws rds describe-db-cluster-group-snapshots`
- boto3: `describe_db_cluster_group_snapshots` (client `rds`)
- IAM actions: `rds:DescribeDBClusterGroupSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DBClusterGroupSnapshots`
- Read-only

Request (`DescribeDBClusterGroupSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of a DB cluster group. If you specify it, Amazon RDS returns only snapshots of that DB cluster group. |
| `DBClusterGroupSnapshotIdentifier` | string | no | length 1..255; pattern `^[a-zA-Z0-9:][a-zA-Z0-9:\-]*$` | The identifier of a DB cluster group snapshot. If you specify it, Amazon RDS returns only information about that snapshot. |
| `SnapshotType` | [DBClusterGroupSnapshotType](shapes-3.md#dbclustergroupsnapshottype) | no |  | The type of DB cluster group snapshots to return.<br>Valid Values:<br>- `manual` - Snapshots that you created.<br>- `automated` - Snapshots that Amazon RDS created as automated backups.<br>- `awsbackup` - Snapshots that Amazon Web Services Backup created. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: If you don't specify this parameter, the response includes up to 100 records.<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterGroupSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB cluster group snapshots to describe. |

Response (`DescribeDBClusterGroupSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroupSnapshots` | list<[DBClusterGroupSnapshot](shapes-4.md#dbclustergroupsnapshot)> |  | A list of DB cluster group snapshots. |
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBClusterGroupSnapshots` request. |

Errors: [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterGroupSnapshots`, lines 19747-19787 of the model file, verbatim): To describe the manual snapshots of a DB cluster group

```json
          {
            "title": "To describe the manual snapshots of a DB cluster group",
            "documentation": "The following example retrieves the manual snapshots of a DB cluster group.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "SnapshotType": "manual"
            },
            "output": {
              "DBClusterGroupSnapshots": [
                {
                  "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot",
                  "DBClusterGroupSnapshotArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group-snapshot:clustergroupsnapshot-0123456789abcdef0123456789abcdef",
                  "DBClusterGroupIdentifier": "mydbclustergroup",
                  "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                  "Engine": "aurora-mysql",
                  "SnapshotType": "manual",
                  "Status": "available",
                  "SnapshotCreateTime": "2026-11-30T20:54:14.648Z",
                  "PreferredBackupWindow": "03:00-03:30",
                  "DBClusterGroupMemberSnapshots": [
                    {
                      "DBClusterIdentifier": "mydbcluster1",
                      "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY1",
                      "EngineVersion": "8.4.mysql_aurora.8.4.900",
                      "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                      "StorageEncryptionType": "sse-kms"
                    },
                    {
                      "DBClusterIdentifier": "mydbcluster2",
                      "DBClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXY2",
                      "EngineVersion": "8.4.mysql_aurora.8.4.900",
                      "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                      "StorageEncryptionType": "sse-kms"
                    }
                  ],
                  "TagList": [],
                  "SnapshotDatabaseTime": "2026-11-30T20:50:00.000Z"
                }
              ]
            }
          }
```

### `DescribeDBClusterGroups`

- Returns information about DB cluster groups.
- HTTP: `POST /` with `Action=DescribeDBClusterGroups`
- CLI: `aws rds describe-db-cluster-groups`
- boto3: `describe_db_cluster_groups` (client `rds`)
- IAM actions: `rds:DescribeDBClusterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DBClusterGroups`
- Read-only

Request (`DescribeDBClusterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of a DB cluster group. If you specify it, Amazon RDS returns only information about that DB cluster group. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB cluster groups to describe. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: If you don't specify this parameter, the response includes up to 100 records.<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDBClusterGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroups` | list<[DBClusterGroup](shapes-4.md#dbclustergroup)> |  | A list of DB cluster groups. |
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBClusterGroups` request. |

Errors: [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterGroups`, lines 19878-19941 of the model file, verbatim): To describe a DB cluster group

```json
          {
            "title": "To describe a DB cluster group",
            "documentation": "The following example retrieves the details of a DB cluster group.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup"
            },
            "output": {
              "DBClusterGroups": [
                {
                  "DBClusterGroupIdentifier": "mydbclustergroup",
                  "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                  "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                  "Engine": "aurora-mysql",
                  "Status": "available",
                  "DBClusterGroupCreateTime": "2026-11-30T18:11:06.854Z",
                  "BackupRetentionPeriod": 7,
                  "PreferredBackupWindow": "03:00-03:30",
                  "PreferredMaintenanceWindow": "Sun:05:00-Sun:05:30",
                  "DeletionProtection": false,
                  "CopyTagsToSnapshot": false,
                  "DBClusterGroupMembers": [
                    {
                      "DBClusterArn": "arn:aws:rds:aa-example-1:111122223333:cluster:mydbcluster1"
                    },
                    {
                      "DBClusterArn": "arn:aws:rds:aa-example-1:111122223333:cluster:mydbcluster2"
                    }
                  ],
                  "TagList": [],
                  "RoutingEnabled": true,
                  "AdminUsername": "admin",
                  "RoutingEndpointConfigurationInfo": {
                    "Endpoint": "mydbclustergroup.rw-abcdefghijkl.db-cluster-group.aa-example-1.rds.amazonaws.com",
                    "ReaderEndpoint": "mydbclustergroup.ro-abcdefghijkl.db-cluster-group.aa-example-1.rds.amazonaws.com",
                    "Port": 3306,
                    "NetworkType": "IPV4",
                    "VpcId": "vpc-0123456789abcdef0",
                    "VpcSubnetIds": [
                      "subnet-0123456789abcdef0",
                      "subnet-0123456789abcdef1",
                      "subnet-0123456789abcdef2"
                    ],
                    "VpcSecurityGroupIds": [
                      "sg-0123456789abcdef0"
                    ],
                    "Status": "available",
                    "Parameters": {
                      "autocommit": "1",
                      "enable_cloudwatch_logs_exports": "",
                      "long_query_time": "10",
                      "server_audit_events": "CONNECT,QUERY",
                      "server_audit_excl_users": "",
                      "server_audit_incl_users": "",
                      "sql_mode": "",
                      "time_zone": "+00:00",
                      "transaction_isolation": "REPEATABLE-READ"
                    }
                  },
                  "EarliestRestorableTime": "2026-11-30T18:19:40.926Z",
                  "LatestRestorableTime": "2026-12-01T09:05:12.000Z"
                }
              ]
            }
          }
```

### `StartExportTask`

- Starts an export of DB snapshot or DB cluster data to Amazon S3. The provided IAM role must have access to the S3 bucket.<br>You can't export snapshot data from RDS Custom DB instances. For more information, see [Supported Regions and DB engines for exporting snapshots to S3 in Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RDS_Fea_Regions_DB-eng.Feature.ExportSnapshotToS3.html).<br>For more information on exporting DB snapshot data, see [Exporting DB snapshot data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.html) in the Amazon RDS User Guide or [Exporting DB cluster snapshot data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-export-snapshot.html) in the Amazon Aurora User Guide.<br>For more information on exporting DB cluster data, see [Exporting DB cluster data to Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/export-cluster-data.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=StartExportTask`
- CLI: `aws rds start-export-task`
- boto3: `start_export_task` (client `rds`)
- IAM actions: `rds:StartExportTask`, `iam:PassRole`

Request (`StartExportTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportTaskIdentifier` | string | yes |  | A unique identifier for the export task. This ID isn't an identifier for the Amazon S3 bucket where the data is to be exported. |
| `SourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the snapshot or cluster to export to Amazon S3. |
| `S3BucketName` | string | yes |  | The name of the Amazon S3 bucket to export the snapshot or cluster data to. |
| `IamRoleArn` | string | yes |  | The name of the IAM role to use for writing to the Amazon S3 bucket when exporting a snapshot or cluster.<br>In the IAM policy attached to your IAM role, include the following required actions to allow the transfer of files from Amazon RDS or Amazon Aurora to an S3 bucket:<br>- s3:PutObject\*<br>- s3:GetObject\*<br>- s3:ListBucket<br>- s3:DeleteObject\*<br>- s3:GetBucketLocation<br>In the policy, include the resources to identify the S3 bucket and objects in the bucket. The following list of resources shows the Amazon Resource Name (ARN) format for accessing S3:<br>- `arn:aws:s3:::your-s3-bucket`<br>- `arn:aws:s3:::your-s3-bucket/*` |
| `KmsKeyId` | string | yes |  | The ID of the Amazon Web Services KMS key to use to encrypt the data exported to Amazon S3. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. The caller of this operation must be authorized to run the following operations. These can be set in the Amazon Web Services KMS key policy:<br>- kms:CreateGrant<br>- kms:DescribeKey |
| `S3Prefix` | string | no |  | The Amazon S3 bucket prefix to use as the file name and path of the exported data. |
| `ExportOnly` | list<string> | no |  | The data to be exported from the snapshot or cluster. If this parameter isn't provided, all of the data is exported.<br>Valid Values:<br>- `database` - Export all the data from a specified database.<br>- `database.table` table-name - Export a table of the snapshot or cluster. This format is valid only for RDS for MySQL, RDS for MariaDB, and Aurora MySQL.<br>- `database.schema` schema-name - Export a database schema of the snapshot or cluster. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL.<br>- `database.schema.table` table-name - Export a table of the database schema. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL. |

Response (`ExportTask`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportTaskIdentifier` | string |  | A unique identifier for the snapshot or cluster export task. This ID isn't an identifier for the Amazon S3 bucket where the data is exported. |
| `SourceArn` | string |  | The Amazon Resource Name (ARN) of the snapshot or cluster exported to Amazon S3. |
| `ExportOnly` | list<string> |  | The data exported from the snapshot or cluster.<br>Valid Values:<br>- `database` - Export all the data from a specified database.<br>- `database.table` table-name - Export a table of the snapshot or cluster. This format is valid only for RDS for MySQL, RDS for MariaDB, and Aurora MySQL.<br>- `database.schema` schema-name - Export a database schema of the snapshot or cluster. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL.<br>- `database.schema.table` table-name - Export a table of the database schema. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL. |
| `SnapshotTime` | timestamp |  | The time when the snapshot was created. |
| `TaskStartTime` | timestamp |  | The time when the snapshot or cluster export task started. |
| `TaskEndTime` | timestamp |  | The time when the snapshot or cluster export task ended. |
| `S3Bucket` | string |  | The Amazon S3 bucket where the snapshot or cluster is exported to. |
| `S3Prefix` | string |  | The Amazon S3 bucket prefix that is the file name and path of the exported data. |
| `IamRoleArn` | string |  | The name of the IAM role that is used to write to Amazon S3 when exporting a snapshot or cluster. |
| `KmsKeyId` | string |  | The key identifier of the Amazon Web Services KMS key that is used to encrypt the data when it's exported to Amazon S3. The KMS key identifier is its key ARN, key ID, alias ARN, or alias name. The IAM role used for the export must have encryption and decryption permissions to use this KMS key. |
| `Status` | string |  | The progress status of the export task. The status can be one of the following:<br>- `CANCELED`<br>- `CANCELING`<br>- `COMPLETE`<br>- `FAILED`<br>- `IN_PROGRESS`<br>- `STARTING` |
| `PercentProgress` | integer |  | The progress of the snapshot or cluster export task as a percentage. |
| `TotalExtractedDataInGB` | integer |  | The total amount of data exported, in gigabytes. |
| `FailureCause` | string |  | The reason the export failed, if it failed. |
| `WarningMessage` | string |  | A warning about the snapshot or cluster export task. |
| `SourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) |  | The type of source for the export. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`ExportTaskAlreadyExistsFault`](shapes-1.md#exporttaskalreadyexistsfault), [`IamRoleMissingPermissionsFault`](shapes-2.md#iamrolemissingpermissionsfault), [`IamRoleNotFoundFault`](shapes-2.md#iamrolenotfoundfault), [`InvalidExportOnlyFault`](shapes-2.md#invalidexportonlyfault), [`InvalidExportSourceStateFault`](shapes-2.md#invalidexportsourcestatefault), [`InvalidS3BucketFault`](shapes-2.md#invalids3bucketfault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `StartExportTask`, lines 34274-34295 of the model file, verbatim): To export a snapshot to Amazon S3

```json
          {
            "title": "To export a snapshot to Amazon S3",
            "documentation": "The following example exports a DB snapshot named db5-snapshot-test to the Amazon S3 bucket named mybucket.",
            "input": {
              "ExportTaskIdentifier": "my-s3-export",
              "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-test",
              "S3BucketName": "mybucket",
              "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/ExportRole",
              "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/abcd0000-7fca-4128-82f2-aabbccddeeff"
            },
            "output": {
              "ExportTaskIdentifier": "my-s3-export",
              "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-test",
              "SnapshotTime": "2020-03-27T20:48:42.023Z",
              "S3Bucket": "mybucket",
              "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/ExportRole",
              "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/abcd0000-7fca-4128-82f2-aabbccddeeff",
              "Status": "STARTING",
              "PercentProgress": 0,
              "TotalExtractedDataInGB": 0
            }
          }
```

### `StopActivityStream`

- Stops a database activity stream that was started using the Amazon Web Services console, the `start-activity-stream` CLI command, or the `StartActivityStream` operation.<br>For more information, see [Monitoring Amazon Aurora with Database Activity Streams](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/DBActivityStreams.html) in the Amazon Aurora User Guide or [Monitoring Amazon RDS with Database Activity Streams](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DBActivityStreams.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=StopActivityStream`
- CLI: `aws rds stop-activity-stream`
- boto3: `stop_activity_stream` (client `rds`)
- IAM actions: `rds:StopActivityStream`

Request (`StopActivityStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the DB cluster for the database activity stream. For example, `arn:aws:rds:us-east-1:12345667890:cluster:das-cluster`. |
| `ApplyImmediately` | boolean | no |  | Specifies whether or not the database activity stream is to stop as soon as possible, regardless of the maintenance window for the database. |

Response (`StopActivityStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Web Services KMS key identifier used for encrypting messages in the database activity stream.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `KinesisStreamName` | string |  | The name of the Amazon Kinesis data stream used for the database activity stream. |
| `Status` | [ActivityStreamStatus](shapes-1.md#activitystreamstatus) |  | The status of the database activity stream. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StopActivityStream`, lines 34387-34399 of the model file, verbatim): To stop a database activity stream

```json
          {
            "title": "To stop a database activity stream",
            "documentation": "The following example stops an activity stream in an Aurora cluster named my-pg-cluster.",
            "input": {
              "ResourceArn": "arn:aws:rds:us-east-1:1234567890123:cluster:my-pg-cluster",
              "ApplyImmediately": true
            },
            "output": {
              "KmsKeyId": "arn:aws:kms:us-east-1:1234567890123:key/a12c345d-6ef7-890g-h123-456i789jk0l1",
              "KinesisStreamName": "aws-rds-das-cluster-0ABCDEFGHI1JKLM2NOPQ3R4S",
              "Status": "stopping"
            }
          }
```

### `StopDBCluster`

- Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Aurora retains the DB cluster's metadata, including its endpoints and DB parameter groups. Aurora also retains the transaction logs so you can do a point-in-time restore if necessary.<br>For more information, see [Stopping and Starting an Aurora Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-cluster-stop-start.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=StopDBCluster`
- CLI: `aws rds stop-db-cluster`
- boto3: `stop_db_cluster` (client `rds`)
- IAM actions: `rds:StopDBCluster`

Request (`StopDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the Amazon Aurora DB cluster to be stopped. This parameter is stored as a lowercase string. |

Response (`StopDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBShardGroupStateFault`](shapes-2.md#invaliddbshardgroupstatefault)

Example from the model (`smithy.api#examples` of `StopDBCluster`, lines 34476-34495 of the model file, verbatim): To stop a DB cluster

```json
          {
            "title": "To stop a DB cluster",
            "documentation": "The following example stops a DB cluster and its DB instances.",
            "input": {
              "DBClusterIdentifier": "mydbcluster"
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1a",
                  "us-east-1e",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 1,
                "DatabaseName": "mydb",
                "DBClusterIdentifier": "mydbcluster"
              }
            }
          }
```

### `StopDBInstance`

- Stops an Amazon RDS DB instance temporarily. When you stop a DB instance, Amazon RDS retains the DB instance's metadata, including its endpoint, DB parameter group, and option group membership. Amazon RDS also retains the transaction logs so you can do a point-in-time restore if necessary. The instance restarts automatically after 7 days.<br>For more information, see [Stopping an Amazon RDS DB Instance Temporarily](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_StopInstance.html) in the Amazon RDS User Guide.<br>Note:<br>This command doesn't apply to RDS Custom, Aurora MySQL, and Aurora PostgreSQL. For Aurora clusters, use `StopDBCluster` instead.
- HTTP: `POST /` with `Action=StopDBInstance`
- CLI: `aws rds stop-db-instance`
- boto3: `stop_db_instance` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:StopDBInstance`

Request (`StopDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The user-supplied instance identifier. |
| `DBSnapshotIdentifier` | string | no |  | The user-supplied instance identifier of the DB Snapshot created immediately before the DB instance is stopped. |
| `DetachFromDBCapacityReservation` | boolean | no |  | Specifies whether the DB instance stops using its DB capacity reservation when the DB instance stops. When you specify `true`, the DB instance belongs to no reservation after it stops, and a later start launches it outside the reservation.<br>By default, a stopped DB instance keeps its DB capacity reservation, and a later start returns the DB instance to the same reservation.<br>Every stop releases the unit of reserved capacity that the DB instance holds, for either value of this parameter. Another DB instance can then use that capacity. This parameter controls the reservation that the DB instance belongs to, and it does not control the release of the capacity.<br>If the DB instance uses no DB capacity reservation, this parameter has no effect.<br>Important:<br>Amazon RDS holds no capacity for a stopped DB instance. When the reservation has no available capacity in the Availability Zone of the DB instance, a later start waits for capacity in that Availability Zone. When the DB instance belongs to no reservation, a later start can fail because the Amazon Web Services Region has insufficient capacity for the DB instance class. |

Response (`StopDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `StopDBInstance`, lines 34557-34568 of the model file, verbatim): To stop a DB instance

```json
          {
            "title": "To stop a DB instance",
            "documentation": "The following example stops the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "test-instance"
            },
            "output": {
              "DBInstance": {
                "DBInstanceStatus": "stopping"
              }
            }
          }
```

### `StopDBInstanceAutomatedBackupsReplication`

- Stops automated backup replication for a DB instance.<br>This command doesn't apply to RDS Custom, Aurora MySQL, and Aurora PostgreSQL.<br>For more information, see [Replicating Automated Backups to Another Amazon Web Services Region](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReplicateBackups.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=StopDBInstanceAutomatedBackupsReplication`
- CLI: `aws rds stop-db-instance-automated-backups-replication`
- boto3: `stop_db_instance_automated_backups_replication` (client `rds`)
- IAM actions: `rds:StopDBInstanceAutomatedBackupsReplication`

Request (`StopDBInstanceAutomatedBackupsReplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the source DB instance for which to stop replicating automate backups, for example, `arn:aws:rds:us-west-2:123456789012:db:mydatabase`. |

Response (`StopDBInstanceAutomatedBackupsReplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstanceAutomatedBackup` | [DBInstanceAutomatedBackup](shapes-3.md#dbinstanceautomatedbackup) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `StopDBInstanceAutomatedBackupsReplication`, lines 34591-34623 of the model file, verbatim): To stop replicating automated backups

```json
          {
            "title": "To stop replicating automated backups",
            "documentation": "The following example ends replication of automated backups. Replicated backups are retained according to the set backup retention period.",
            "input": {
              "SourceDBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db"
            },
            "output": {
              "DBInstanceAutomatedBackup": {
                "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db",
                "DbiResourceId": "db-JKIB2GFQ5RV7REPLZA4EXAMPLE",
                "Region": "us-east-1",
                "DBInstanceIdentifier": "new-orcl-db",
                "RestoreWindow": {
                  "EarliestTime": "2020-12-04T23:13:21.030Z",
                  "LatestTime": "2020-12-07T19:59:57Z"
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
                "BackupRetentionPeriod": 7,
                "DBInstanceAutomatedBackupsArn": "arn:aws:rds:us-west-2:123456789012:auto-backup:ab-jkib2gfq5rv7replzadausbrktni2bn4example"
              }
            }
          }
```

### `SwitchoverBlueGreenDeployment`

- Switches over a blue/green deployment.<br>Before you switch over, production traffic is routed to the databases in the blue environment. After you switch over, production traffic is routed to the databases in the green environment.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=SwitchoverBlueGreenDeployment`
- CLI: `aws rds switchover-blue-green-deployment`
- boto3: `switchover_blue_green_deployment` (client `rds`)
- IAM actions: `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `rds:ModifyGlobalCluster`, `rds:PromoteReadReplica`, `rds:PromoteReadReplicaDBCluster`, `rds:SwitchoverBlueGreenDeployment`

Request (`SwitchoverBlueGreenDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenDeploymentIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The resource ID of the blue/green deployment.<br>Constraints:<br>- Must match an existing blue/green deployment resource ID. |
| `SwitchoverTimeout` | integer | no | range 30.. | The amount of time, in seconds, for the switchover to complete.<br>Default: 300<br>If the switchover takes longer than the specified duration, then any changes are rolled back, and no changes are made to the environments. |

Response (`SwitchoverBlueGreenDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueGreenDeployment` | [BlueGreenDeployment](shapes-3.md#bluegreendeployment) |  |  |

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault), [`InvalidBlueGreenDeploymentStateFault`](shapes-2.md#invalidbluegreendeploymentstatefault)

Example from the model (`smithy.api#examples` of `SwitchoverBlueGreenDeployment`, lines 34979-35036 of the model file, verbatim): To switch a blue/green deployment for an RDS DB instance

```json
          {
            "title": "To switch a blue/green deployment for an RDS DB instance",
            "documentation": "The following example promotes the specified green environment as the new production environment.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
              "SwitchoverTimeout": 300
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake",
                "BlueGreenDeploymentName": "bgd-cli-test-instance",
                "Source": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                "Target": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-blhi1e",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-blhi1e",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1-green-k5fv7u",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2-green-ggsh8m",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3-green-o2vwm0",
                    "Status": "AVAILABLE"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CONFIGURE_BACKUPS",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATING_TOPOLOGY_OF_SOURCE",
                    "Status": "COMPLETED"
                  }
                ],
                "Status": "SWITCHOVER_IN_PROGRESS",
                "CreateTime": "2022-02-25T22:33:22.225Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `SwitchoverBlueGreenDeployment`, lines 35037-35104 of the model file, verbatim): To promote a blue/green deployment for an Aurora MySQL DB cluster

```json
          {
            "title": "To promote a blue/green deployment for an Aurora MySQL DB cluster",
            "documentation": "The following example promotes the specified green environment as the new production environment.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
              "SwitchoverTimeout": 300
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
                "BlueGreenDeploymentName": "my-blue-green-deployment",
                "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                "Target": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3ud8z6",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3ud8z6",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1-green-bvxc73",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2-green-7wc4ie",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3-green-p4xxkz",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint-green-np1ikl",
                    "Status": "AVAILABLE"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint",
                    "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint-green-miszlf",
                    "Status": "AVAILABLE"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATE_DB_INSTANCES_FOR_CLUSTER",
                    "Status": "COMPLETED"
                  },
                  {
                    "Name": "CREATE_CUSTOM_ENDPOINTS",
                    "Status": "COMPLETED"
                  }
                ],
                "Status": "SWITCHOVER_IN_PROGRESS",
                "CreateTime": "2022-02-25T22:38:49.522Z"
              }
            }
          }
```

### `SwitchoverGlobalCluster`

- Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database cluster. Switchover operations were previously called "managed planned failovers."<br>Aurora promotes the specified secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary (read-only) cluster, maintaining the orginal replication topology. All secondary clusters are synchronized with the primary at the beginning of the process so the new primary continues operations for the Aurora global database without losing any data. Your database is unavailable for a short time while the primary and selected secondary clusters are assuming their new roles. For more information about switching over an Aurora global database, see [Performing switchovers for Amazon Aurora global databases](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html#aurora-global-database-disaster-recovery.managed-failover) in the Amazon Aurora User Guide.<br>Note:<br>This operation is intended for controlled environments, for operations such as "regional rotation" or to fall back to the original primary after a global database failover.
- HTTP: `POST /` with `Action=SwitchoverGlobalCluster`
- CLI: `aws rds switchover-global-cluster`
- boto3: `switchover_global_cluster` (client `rds`)
- IAM actions: `rds:SwitchoverGlobalCluster`

Request (`SwitchoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the global database cluster to switch over. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing global database cluster (Aurora global database). |
| `TargetDbClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the secondary Aurora DB cluster to promote to the new primary for the global database cluster. Use the Amazon Resource Name (ARN) for the identifier so that Aurora can locate the cluster in its Amazon Web Services Region. |

Response (`SwitchoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault)

### `SwitchoverReadReplica`

- Switches over an Oracle standby database in an Oracle Data Guard environment, making it the new primary database. Issue this command in the Region that hosts the current standby database.
- HTTP: `POST /` with `Action=SwitchoverReadReplica`
- CLI: `aws rds switchover-read-replica`
- boto3: `switchover_read_replica` (client `rds`)
- IAM actions: `rds:SwitchoverReadReplica`

Request (`SwitchoverReadReplicaMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier of the current standby database. This value is stored as a lowercase string.<br>Constraints:<br>- Must match the identiﬁer of an existing Oracle read replica DB instance. |

Response (`SwitchoverReadReplicaResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Interim update: the sections `AddDBClusterToDBClusterGroup`, `CreateBranch`, `CreateDBClusterGroup`, `CreateDBClusterGroupSnapshot`, `CreateDataGroup`, `DeleteBranch`, `DeleteDBClusterGroup`, `DeleteDBClusterGroupAutomatedBackup`, `DeleteDBClusterGroupSnapshot`, `DeleteDataGroup`, `DescribeBranches`, `DescribeDBClusterGroupAutomatedBackupMembers`, `DescribeDBClusterGroupAutomatedBackups`, `DescribeDBClusterGroupSnapshots`, `DescribeDBClusterGroups` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
