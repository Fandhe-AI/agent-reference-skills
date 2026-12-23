---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 9/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeDBClusterSnapshotDataGroups`

- Returns information about the data groups in DB cluster snapshots.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshotDataGroups`
- CLI: `aws rds describe-db-cluster-snapshot-data-groups`
- boto3: `describe_db_cluster_snapshot_data_groups` (client `rds`)
- IAM actions: `rds:DescribeDBClusterSnapshotDataGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DBClusterSnapshotDataGroups`
- Read-only

Request (`DescribeDBClusterSnapshotDataGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier of a DB cluster snapshot. If you specify this parameter, Amazon RDS returns only the data groups in that DB cluster snapshot. |
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of a data group. If you specify this parameter, Amazon RDS returns only the DB cluster snapshots that contain that data group. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeDBClusterSnapshotDataGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDBClusterSnapshotDataGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotDataGroups` | list<[DBClusterSnapshotDataGroup](shapes-4.md#dbclustersnapshotdatagroup)> |  | A list of the data groups in DB cluster snapshots. |
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeDBClusterSnapshotDataGroups` request. |

Errors: [`DBClusterSnapshotDataGroupNotFoundFault`](shapes-3.md#dbclustersnapshotdatagroupnotfoundfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterSnapshotDataGroups`, lines 20290-20312 of the model file, verbatim): To describe the data groups in a DB cluster snapshot

```json
          {
            "title": "To describe the data groups in a DB cluster snapshot",
            "documentation": "The following AWS CLI example describes the data groups in the DB cluster snapshot my-cluster-snapshot.",
            "input": {
              "DBClusterSnapshotIdentifier": "my-cluster-snapshot"
            },
            "output": {
              "DBClusterSnapshotDataGroups": [
                {
                  "DBClusterSnapshotIdentifier": "my-cluster-snapshot",
                  "DBClusterIdentifier": "my-cluster",
                  "DataGroupName": "tenanta",
                  "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                  "DBClusterSnapshotCreateTime": "2026-12-02T18:05:42.117Z",
                  "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "AdditionalEncryptionContext": {
                    "team": "dev"
                  },
                  "StorageEncryptionType": "sse-kms"
                }
              ]
            }
          }
```

### `DescribeDataGroupRestoreWindows`

- Returns the times to which you can restore a data group.<br>Specify `DataGroupIdentifier` to return the restore windows of a data group. To return only the restore window that contains a specific time, also specify `RestoreToTime`. Or specify `DBClusterAutomatedBackupsArn` and `RestoreToTime` to return the data groups that an automated backup contains at that time.
- HTTP: `POST /` with `Action=DescribeDataGroupRestoreWindows`
- CLI: `aws rds describe-data-group-restore-windows`
- boto3: `describe_data_group_restore_windows` (client `rds`)
- IAM actions: `rds:DescribeDataGroupRestoreWindows`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DataGroupRestoreWindows`
- Read-only

Request (`DescribeDataGroupRestoreWindowsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The data group to return restore windows for. You can specify:<br>- The data group identifier.<br>- The data group ARN. |
| `DBClusterAutomatedBackupsArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:rds(-[a-z]+)?:[a-z0-9-]*:[0-9]*:cluster-auto-backup:.*$` | The Amazon Resource Name (ARN) of the automated backup of the DB cluster to return data group restore windows for.<br>If you specify this parameter, you must also specify `RestoreToTime`. |
| `RestoreToTime` | timestamp | no |  | The time to return restore windows for, in Universal Coordinated Time (UTC).<br>If you specify `DataGroupIdentifier`, Amazon RDS returns the restore window of the data group that contains this time. If you specify `DBClusterAutomatedBackupsArn`, Amazon RDS returns the data groups that the automated backup contains at this time.<br>Required if you specify `DBClusterAutomatedBackupsArn`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeDataGroupRestoreWindows` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDataGroupRestoreWindowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroupRestoreWindows` | list<[DataGroupRestoreWindow](shapes-4.md#datagrouprestorewindow)> |  | A list of data group restore windows. |
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeDataGroupRestoreWindows` request. |

Errors: [`DataGroupRestoreWindowNotFoundFault`](shapes-3.md#datagrouprestorewindownotfoundfault), [`DBClusterAutomatedBackupNotFoundFault`](shapes-1.md#dbclusterautomatedbackupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDataGroupRestoreWindows`, lines 22966-22989 of the model file, verbatim): To describe the restore window of a data group

```json
          {
            "title": "To describe the restore window of a data group",
            "documentation": "The following AWS CLI example describes the times that the data group dg-a1b2c3d4-5678-90ab-cdef-0123456789ab can be restored to.",
            "input": {
              "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab"
            },
            "output": {
              "DataGroupRestoreWindows": [
                {
                  "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                  "DBClusterAutomatedBackupsArn": "arn:aws:rds:aa-example-1:111122223333:cluster-auto-backup:cluster-backup-EXAMPLEa1b2c3d4e5f6a7b8c9d0",
                  "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "StorageEncryptionType": "sse-kms",
                  "AdditionalEncryptionContext": {
                    "team": "dev"
                  },
                  "RestoreWindow": {
                    "EarliestTime": "2026-12-02T17:20:20.629Z",
                    "LatestTime": "2026-12-03T09:45:00.000Z"
                  }
                }
              ]
            }
          }
```

### `DescribeDataGroups`

- Returns information about data groups.
- HTTP: `POST /` with `Action=DescribeDataGroups`
- CLI: `aws rds describe-data-groups`
- boto3: `describe_data_groups` (client `rds`)
- IAM actions: `rds:DescribeDataGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`, items `DataGroups`
- Read-only

Request (`DescribeDataGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | no | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The data group to describe. If you specify this parameter, Amazon RDS returns only information about that data group. You can specify:<br>- The data group identifier.<br>- The data group ARN. |
| `DBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of a DB cluster. If you specify this parameter, Amazon RDS returns only the data groups in that DB cluster. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more data groups to describe.<br>Supported Filters:<br>- `datagroup-id` – Accepts data group identifiers. The results list only includes information about the data groups identified by these identifiers.<br>- `datagroup-name` – Accepts data group names. The results list only includes information about the data groups with these names.<br>- `db-cluster-id` – Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the data groups in the DB clusters identified by these ARNs or identifiers.<br>- `target-db-cluster-id` – Accepts DB cluster identifiers and DB cluster ARNs. The results list only includes information about the data groups that are being moved to the DB clusters identified by these ARNs or identifiers.<br>- `datagroup-status` – Accepts data group statuses. The results list only includes information about the data groups with these statuses. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeDataGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeDataGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroups` | list<[DataGroup](shapes-4.md#datagroup)> |  | A list of data groups. |
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeDataGroups` request. |

Errors: [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDataGroups`, lines 23077-23109 of the model file, verbatim): To describe a data group

```json
          {
            "title": "To describe a data group",
            "documentation": "The following AWS CLI example describes the data group dg-a1b2c3d4-5678-90ab-cdef-0123456789ab.",
            "input": {
              "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab"
            },
            "output": {
              "DataGroups": [
                {
                  "DBClusterIdentifier": "my-cluster",
                  "DataGroupName": "tenanta",
                  "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                  "DataGroupArn": "arn:aws:rds:aa-example-1:111122223333:data-group:dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                  "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "AdditionalEncryptionContext": {
                    "team": "dev"
                  },
                  "Status": "active",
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
              ]
            }
          }
```

### `ModifyDBClusterGroup`

- Modifies the settings of a DB cluster group.
- HTTP: `POST /` with `Action=ModifyDBClusterGroup`
- CLI: `aws rds modify-db-cluster-group`
- boto3: `modify_db_cluster_group` (client `rds`)
- IAM actions: `rds:ModifyDBCluster`, `rds:ModifyDBClusterGroup`

Request (`ModifyDBClusterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group to modify. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.<br>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `hh24:mi-hh24:mi`<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group or the preferred maintenance window of any member DB cluster. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the DB cluster group are retained.<br>Constraints: Must be a value from 1 to 35. Can't be greater than the backup retention period of any member DB cluster. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled. |
| `EnableRouting` | boolean | no |  | Specifies whether to enable or disable routing for the DB cluster group.<br>When you enable routing, you must specify `VpcSubnetIds` in `RoutingEndpointConfiguration`. |
| `RoutingEndpointConfiguration` | [RoutingEndpointConfiguration](shapes-4.md#routingendpointconfiguration) | no |  | The settings of the routing endpoint. Specify this parameter with `EnableRouting` set to `true`, including `VpcSubnetIds`, or to change `Parameters` while routing is enabled. |
| `EngineVersion` | string | no |  | The engine version to upgrade the member DB clusters of the DB cluster group to. Until the upgrade is applied, the version is shown in the `PendingModifiedValues` of the DB cluster group. |
| `ApplyImmediately` | boolean | no |  | Specifies whether to apply the engine version upgrade as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the DB cluster group. If this parameter is disabled, the upgrade is applied during the next maintenance window.<br>Default: `false` |
| `AdminUsername` | string | no |  | The name of the admin user that the routing endpoint uses to connect to the member DB clusters.<br>If you specify `AdminUsername`, you must also specify `AdminUserPassword`.<br>Default: None. An admin user is required when you enable routing. |
| `AdminUserPassword` | string | no | sensitive | The password for the admin user that the routing endpoint uses to connect to the member DB clusters.<br>If you specify `AdminUserPassword`, you must also specify `AdminUsername`.<br>Default: None. An admin user is required when you enable routing. |

Response (`ModifyDBClusterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroup` | [DBClusterGroup](shapes-4.md#dbclustergroup) |  |  |

Errors: [`DBClusterGroupAlreadyExistsFault`](shapes-3.md#dbclustergroupalreadyexistsfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`InsufficientAvailableIPsInSubnetFault`](shapes-2.md#insufficientavailableipsinsubnetfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet)

Example from the model (`smithy.api#examples` of `ModifyDBClusterGroup`, lines 29362-29397 of the model file, verbatim): To change the backup settings of a DB cluster group

```json
          {
            "title": "To change the backup settings of a DB cluster group",
            "documentation": "The following example changes the backup retention period and the preferred backup window of a DB cluster group.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "BackupRetentionPeriod": 14,
              "PreferredBackupWindow": "04:00-04:30"
            },
            "output": {
              "DBClusterGroup": {
                "DBClusterGroupIdentifier": "mydbclustergroup",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "Status": "available",
                "DBClusterGroupCreateTime": "2026-11-30T18:11:06.854Z",
                "BackupRetentionPeriod": 14,
                "PreferredBackupWindow": "04:00-04:30",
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
                "RoutingEnabled": false,
                "EarliestRestorableTime": "2026-11-30T18:19:40.926Z",
                "LatestRestorableTime": "2026-12-01T09:05:12.000Z"
              }
            }
          }
```

### `ModifyDataGroup`

- Modifies the settings of a data group. You can enable the data group endpoint, rename it, or disable it.<br>You can modify a data group only when its status is `active`. To move a data group to another DB cluster, use `MoveDataGroup`.
- HTTP: `POST /` with `Action=ModifyDataGroup`
- CLI: `aws rds modify-data-group`
- boto3: `modify_data_group` (client `rds`)
- IAM actions: `rds:ModifyDataGroup`

Request (`ModifyDataGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | yes | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The data group to modify. You can specify:<br>- The data group identifier.<br>- The data group ARN. |
| `EnableEndpoint` | boolean | no |  | Specifies whether to enable the data group endpoint. To enable the endpoint, specify `true` and `DataGroupEndpointName`. To disable it, specify `false`. |
| `DataGroupEndpointName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*$` | The name of the data group endpoint. The name must be unique in your Amazon Web Services account in the current Amazon Web Services Region.<br>To rename an existing endpoint, specify the new name without `EnableEndpoint`. |

Response (`ModifyDataGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroup` | [DataGroup](shapes-4.md#datagroup) |  |  |

Errors: [`DataGroupEndpointAlreadyExistsFault`](shapes-3.md#datagroupendpointalreadyexistsfault), [`DataGroupEndpointNameRequiredFault`](shapes-3.md#datagroupendpointnamerequiredfault), [`DataGroupEndpointQuotaExceededFault`](shapes-3.md#datagroupendpointquotaexceededfault), [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDataGroupStateFault`](shapes-4.md#invaliddatagroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `ModifyDataGroup`, lines 31333-31365 of the model file, verbatim): To enable the endpoint of a data group

```json
          {
            "title": "To enable the endpoint of a data group",
            "documentation": "The following AWS CLI example enables an endpoint named tenantaep for the data group dg-a1b2c3d4-5678-90ab-cdef-0123456789ab.",
            "input": {
              "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
              "EnableEndpoint": true,
              "DataGroupEndpointName": "tenantaep"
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
                "Status": "modifying",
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

### `MoveDataGroup`

- Runs one step of moving a data group from its DB cluster to another Aurora DB cluster in the same Amazon Web Services account and Amazon Web Services Region.<br>A move has two steps. First, run `prepare-move`. When the data group status is `ready-to-move`, run `execute-move` with the same target DB cluster to complete the move. To cancel a move before you execute it, run `cancel-move`.
- HTTP: `POST /` with `Action=MoveDataGroup`
- CLI: `aws rds move-data-group`
- boto3: `move_data_group` (client `rds`)
- IAM actions: `rds:MoveDataGroup`

Request (`MoveDataGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | yes | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The data group to move. You can specify:<br>- The data group identifier.<br>- The data group ARN. |
| `MoveOperation` | [MoveDataGroupOperation](shapes-4.md#movedatagroupoperation) | yes |  | The move step to run.<br>Valid Values:<br>- `prepare-move` – Prepares the target DB cluster for the data group. The data group status changes to `preparing-for-move`, and then to `ready-to-move`.<br>- `execute-move` – Moves the data group to the target DB cluster. Specify the same `TargetDBClusterIdentifier` that you specified for `prepare-move`.<br>- `cancel-move` – Cancels a move before you execute it, when the data group status is `preparing-for-move` or `ready-to-move`. The data group returns to `active` on its current DB cluster. You can't cancel a move after the status is `move-in-progress`. |
| `TargetDBClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the DB cluster to move the data group to.<br>Required for `prepare-move` and `execute-move`. For `execute-move`, specify the same DB cluster that you specified for `prepare-move`. |

Response (`MoveDataGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataGroup` | [DataGroup](shapes-4.md#datagroup) |  |  |

Errors: [`DataGroupEndpointQuotaExceededFault`](shapes-3.md#datagroupendpointquotaexceededfault), [`DataGroupNameInUseFault`](shapes-3.md#datagroupnameinusefault), [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DataGroupQuotaExceededFault`](shapes-3.md#datagroupquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDataGroupStateFault`](shapes-4.md#invaliddatagroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `MoveDataGroup`, lines 31920-31953 of the model file, verbatim): To prepare to move a data group to another DB cluster

```json
          {
            "title": "To prepare to move a data group to another DB cluster",
            "documentation": "The following AWS CLI example prepares to move the data group dg-a1b2c3d4-5678-90ab-cdef-0123456789ab from the DB cluster my-cluster to the DB cluster my-target-cluster. Preparing the move typically takes a few minutes. When the data group status is ready-to-move, run the command again with the execute-move operation to complete the move.",
            "input": {
              "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
              "MoveOperation": "prepare-move",
              "TargetDBClusterIdentifier": "my-target-cluster"
            },
            "output": {
              "DataGroup": {
                "DBClusterIdentifier": "my-cluster",
                "TargetDBClusterIdentifier": "my-target-cluster",
                "DataGroupName": "tenanta",
                "DataGroupIdentifier": "dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "DataGroupArn": "arn:aws:rds:aa-example-1:111122223333:data-group:dg-a1b2c3d4-5678-90ab-cdef-0123456789ab",
                "KmsKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "AdditionalEncryptionContext": {
                  "team": "dev"
                },
                "Status": "preparing-for-move",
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

### `RemoveDBClusterFromDBClusterGroup`

- Removes a DB cluster from a DB cluster group. The DB cluster continues to run as a standalone DB cluster.
- HTTP: `POST /` with `Action=RemoveDBClusterFromDBClusterGroup`
- CLI: `aws rds remove-db-cluster-from-db-cluster-group`
- boto3: `remove_db_cluster_from_db_cluster_group` (client `rds`)
- IAM actions: `rds:RemoveDBClusterFromDBClusterGroup`

Request (`RemoveDBClusterFromDBClusterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group to remove the DB cluster from. |
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster to remove from the DB cluster group. |

Response: none

Errors: [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `RemoveDBClusterFromDBClusterGroup`, lines 34267-34274 of the model file, verbatim): To remove a DB cluster from a DB cluster group

```json
          {
            "title": "To remove a DB cluster from a DB cluster group",
            "documentation": "The following example removes a DB cluster from a DB cluster group.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup",
              "DBClusterIdentifier": "mydbcluster3"
            }
          }
```

### `RestoreDBClusterGroupFromSnapshot`

- Creates a new DB cluster group from a DB cluster group snapshot. Amazon RDS creates a DB cluster for each member DB cluster in the snapshot. The restored DB clusters have no DB instances. Add DB instances to them with `CreateDBInstance`.
- HTTP: `POST /` with `Action=RestoreDBClusterGroupFromSnapshot`
- CLI: `aws rds restore-db-cluster-group-from-snapshot`
- boto3: `restore_db_cluster_group_from_snapshot` (client `rds`)
- IAM actions: `rds:RestoreDBClusterGroupFromSnapshot`

Request (`RestoreDBClusterGroupFromSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier for the new DB cluster group. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all DB cluster groups owned by your Amazon Web Services account in the current Amazon Web Services Region. |
| `MemberClusterProvisioningConfiguration` | [MemberClusterProvisioningConfiguration](shapes-4.md#memberclusterprovisioningconfiguration) | no |  | The settings to use for every DB cluster that Amazon RDS creates in the restored DB cluster group. To use different settings for specific DB clusters, use `MemberClusterOverrides`. |
| `MemberClusterOverrides` | list<[MemberClusterOverride](shapes-4.md#memberclusteroverride)> | no |  | A list of per-DB cluster settings that override `MemberClusterProvisioningConfiguration` for specific source DB clusters. |
| `PreferredMaintenanceWindow` | string | no | length 1..32; pattern `^[a-zA-Z0-9:\-]+$` | The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Default: A 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week, which doesn't overlap the preferred backup window.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.<br>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them. |
| `PreferredBackupWindow` | string | no | length 1..32; pattern `^[0-9:\-]+$` | The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `hh24:mi-hh24:mi`<br>Default: The preferred backup window stored in the DB cluster group snapshot.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the restored DB cluster group are retained.<br>Default: The backup retention period stored in the DB cluster group snapshot.<br>Constraints: Must be a value from 1 to 35. Can't be greater than the backup retention period of any member DB cluster. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled. |
| `EnableRouting` | boolean | no |  | Specifies whether to enable routing for the DB cluster group. When routing is enabled, Amazon RDS creates a routing endpoint that applications connect to instead of connecting to each member DB cluster.<br>When you enable routing, you must specify `VpcSubnetIds` in `RoutingEndpointConfiguration`, and you must specify `AdminUsername` and `AdminUserPassword`.<br>Default: `false`, even when routing is enabled on the source DB cluster group. |
| `RoutingEndpointConfiguration` | [RoutingEndpointConfiguration](shapes-4.md#routingendpointconfiguration) | no |  | The settings of the routing endpoint. Specify this parameter only when `EnableRouting` is `true`, and include `VpcSubnetIds`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the restored DB cluster group. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster group. |
| `AdminUsername` | string | no |  | The name of the admin user that the routing endpoint uses to connect to the member DB clusters.<br>You can specify this parameter only when the source has no admin user. Otherwise, the restored DB cluster group uses the admin user of the source. |
| `AdminUserPassword` | string | no | sensitive | The password for the admin user. If you specify this parameter without `AdminUsername`, it changes the password of the admin user that the restored DB cluster group inherits from the source. |
| `DBClusterGroupSnapshotIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9:][a-zA-Z0-9:\-]*$` | The identifier of the DB cluster group snapshot to restore from. |

Response (`RestoreDBClusterGroupFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroup` | [DBClusterGroup](shapes-4.md#dbclustergroup) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterGroupAlreadyExistsFault`](shapes-3.md#dbclustergroupalreadyexistsfault), [`DBClusterGroupQuotaExceededFault`](shapes-3.md#dbclustergroupquotaexceededfault), [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientAvailableIPsInSubnetFault`](shapes-2.md#insufficientavailableipsinsubnetfault), [`InvalidDBClusterGroupSnapshotStateFault`](shapes-3.md#invaliddbclustergroupsnapshotstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `RestoreDBClusterGroupFromSnapshot`, lines 36145-36174 of the model file, verbatim): To restore a DB cluster group from a snapshot

```json
          {
            "title": "To restore a DB cluster group from a snapshot",
            "documentation": "The following example restores a new DB cluster group from a DB cluster group snapshot. Amazon RDS creates one DB cluster for each member DB cluster snapshot.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup-restored",
              "DBClusterGroupSnapshotIdentifier": "mydbclustergroup-snapshot",
              "MemberClusterProvisioningConfiguration": {
                "DBSubnetGroupName": "mydbsubnetgroup",
                "DeletionProtection": true
              }
            },
            "output": {
              "DBClusterGroup": {
                "DBClusterGroupIdentifier": "mydbclustergroup-restored",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "Status": "creating",
                "DBClusterGroupCreateTime": "2026-11-30T18:11:06.854Z",
                "BackupRetentionPeriod": 7,
                "PreferredBackupWindow": "03:00-03:30",
                "PreferredMaintenanceWindow": "Sun:05:00-Sun:05:30",
                "DeletionProtection": false,
                "CopyTagsToSnapshot": false,
                "DBClusterGroupMembers": [],
                "TagList": [],
                "RoutingEnabled": false
              }
            }
          }
```

### `RestoreDBClusterGroupToPointInTime`

- Restores a DB cluster group to a specified point in time. Amazon RDS creates a new DB cluster group and a new DB cluster for each DB cluster that was a member of the source DB cluster group at that time. The source DB cluster group is not affected. The restored DB clusters have no DB instances. Add DB instances to them with `CreateDBInstance`.
- HTTP: `POST /` with `Action=RestoreDBClusterGroupToPointInTime`
- CLI: `aws rds restore-db-cluster-group-to-point-in-time`
- boto3: `restore_db_cluster_group_to_point_in_time` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterGroupAutomatedBackup`, `rds:RestoreDBClusterGroupToPointInTime`, `rds:RestoreDBClusterToPointInTime`

Request (`RestoreDBClusterGroupToPointInTimeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier for the new DB cluster group. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all DB cluster groups owned by your Amazon Web Services account in the current Amazon Web Services Region. |
| `MemberClusterProvisioningConfiguration` | [MemberClusterProvisioningConfiguration](shapes-4.md#memberclusterprovisioningconfiguration) | no |  | The settings to use for every DB cluster that Amazon RDS creates in the restored DB cluster group. To use different settings for specific DB clusters, use `MemberClusterOverrides`. |
| `MemberClusterOverrides` | list<[MemberClusterOverride](shapes-4.md#memberclusteroverride)> | no |  | A list of per-DB cluster settings that override `MemberClusterProvisioningConfiguration` for specific source DB clusters. |
| `PreferredMaintenanceWindow` | string | no | length 1..32; pattern `^[a-zA-Z0-9:\-]+$` | The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Default: The preferred maintenance window of the source DB cluster group.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.<br>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them. |
| `PreferredBackupWindow` | string | no | length 1..32; pattern `^[0-9:\-]+$` | The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).<br>Format: `hh24:mi-hh24:mi`<br>Default: The preferred backup window of the source DB cluster group.<br>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the restored DB cluster group are retained.<br>Default: The backup retention period of the source DB cluster group.<br>Constraints: Must be a value from 1 to 35. Can't be greater than the backup retention period of any member DB cluster. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled. |
| `EnableRouting` | boolean | no |  | Specifies whether to enable routing for the DB cluster group. When routing is enabled, Amazon RDS creates a routing endpoint that applications connect to instead of connecting to each member DB cluster.<br>When you enable routing, you must specify `VpcSubnetIds` in `RoutingEndpointConfiguration`, and you must specify `AdminUsername` and `AdminUserPassword`.<br>Default: `false`, even when routing is enabled on the source DB cluster group. |
| `RoutingEndpointConfiguration` | [RoutingEndpointConfiguration](shapes-4.md#routingendpointconfiguration) | no |  | The settings of the routing endpoint. Specify this parameter only when `EnableRouting` is `true`, and include `VpcSubnetIds`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the restored DB cluster group. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster group. |
| `AdminUsername` | string | no |  | The name of the admin user that the routing endpoint uses to connect to the member DB clusters.<br>You can specify this parameter only when the source has no admin user. Otherwise, the restored DB cluster group uses the admin user of the source. |
| `AdminUserPassword` | string | no | sensitive | The password for the admin user. If you specify this parameter without `AdminUsername`, it changes the password of the admin user that the restored DB cluster group inherits from the source. |
| `SourceDBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the source DB cluster group. Specify either `SourceDBClusterGroupIdentifier` or `SourceDBClusterGroupResourceId`. |
| `SourceDBClusterGroupResourceId` | string | no | length 1..64; pattern `^clustergroup-[a-f0-9]+$` | The resource ID of the source DB cluster group. Use the resource ID to restore from the retained automated backups of a deleted DB cluster group. Specify either `SourceDBClusterGroupIdentifier` or `SourceDBClusterGroupResourceId`. |
| `RestoreToTime` | timestamp | no |  | The date and time to restore the DB cluster group to, in Universal Coordinated Time (UTC).<br>Constraints: Must be within the restore window of the source DB cluster group. Can't be specified if `UseLatestRestorableTime` is enabled. |
| `UseLatestRestorableTime` | boolean | no |  | Specifies whether to restore the DB cluster group to the latest restorable backup time. Can't be specified if `RestoreToTime` is specified. |

Response (`RestoreDBClusterGroupToPointInTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterGroup` | [DBClusterGroup](shapes-4.md#dbclustergroup) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterGroupAlreadyExistsFault`](shapes-3.md#dbclustergroupalreadyexistsfault), [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterGroupQuotaExceededFault`](shapes-3.md#dbclustergroupquotaexceededfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientAvailableIPsInSubnetFault`](shapes-2.md#insufficientavailableipsinsubnetfault), [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `RestoreDBClusterGroupToPointInTime`, lines 36335-36361 of the model file, verbatim): To restore a DB cluster group to a point in time

```json
          {
            "title": "To restore a DB cluster group to a point in time",
            "documentation": "The following example restores a new DB cluster group from the automated backups of a source DB cluster group, to the latest restorable time.",
            "input": {
              "DBClusterGroupIdentifier": "mydbclustergroup-pitr",
              "SourceDBClusterGroupIdentifier": "mydbclustergroup",
              "UseLatestRestorableTime": true
            },
            "output": {
              "DBClusterGroup": {
                "DBClusterGroupIdentifier": "mydbclustergroup-pitr",
                "DBClusterGroupResourceId": "clustergroup-0123456789abcdef0123456789abcdef",
                "DBClusterGroupArn": "arn:aws:rds:aa-example-1:111122223333:cluster-group:clustergroup-0123456789abcdef0123456789abcdef",
                "Engine": "aurora-mysql",
                "Status": "creating",
                "DBClusterGroupCreateTime": "2026-11-30T18:11:06.854Z",
                "BackupRetentionPeriod": 7,
                "PreferredBackupWindow": "03:00-03:30",
                "PreferredMaintenanceWindow": "Sun:05:00-Sun:05:30",
                "DeletionProtection": false,
                "CopyTagsToSnapshot": false,
                "DBClusterGroupMembers": [],
                "TagList": [],
                "RoutingEnabled": false
              }
            }
          }
```

### `ResyncIntegration`

- Resynchronizes the data in an integration with an Amazon S3 Tables target. You can resynchronize all tables in the integration, or specify individual tables to resynchronize.
- HTTP: `POST /` with `Action=ResyncIntegration`
- CLI: `aws rds resync-integration`
- boto3: `resync_integration` (client `rds`)
- IAM actions: `rds:ResyncIntegration`

Request (`ResyncIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_:\-\/]+$` | The unique identifier of the integration to resynchronize. |
| `Tables` | list<string> | no | length 1..100 | The tables to resynchronize. Each entry is `database.schema.table`, `database.schema.*`, or `database.*.*`. You can specify up to 99 entries. Specify either `Tables` or `FullResync`, but not both. |
| `FullResync` | boolean | no |  | Specifies whether to resynchronize all tables in the integration. Specify either `FullResync` or `Tables`, but not both. |

Response (`Integration`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:(cluster\|db):[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the database used as the source for replication. |
| `TargetArn` | string | length 20..2048 | The ARN of the Redshift data warehouse used as the target for replication. |
| `IntegrationName` | string | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the integration. |
| `IntegrationArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the integration. |
| `KMSKeyId` | string |  | The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key used to to encrypt the integration. |
| `AdditionalEncryptionContext` | map<string, string> |  | The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Status` | [IntegrationStatus](shapes-2.md#integrationstatus) |  | The current status of the integration. |
| `Tags` | list<[Tag](shapes-3.md#tag)> |  |  |
| `ErrorMessage` | string |  | A message describing any error that occurred for the integration. |
| `IntegrationCreateTime` | timestamp |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `DataFilter` | string | length 1..25600; pattern `^[a-zA-Z0-9_ "\\\-$,*.:?+\/]*$` | Data filters for the integration. These filters determine which tables from the source database are sent to the target Amazon Redshift data warehouse. |
| `Description` | string | length 0..1000; pattern `.*` | A description of the integration. |
| `DataRules` | string | length 1..2097152 | Data rules for the integration, provided as a JSON string. |
| `CreateTime` | timestamp |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `Errors` | list<[IntegrationError](shapes-2.md#integrationerror)> |  | Any errors associated with the integration. |
| `Statistics` | [IntegrationStatistics](shapes-3.md#integrationstatistics) |  | Replication statistics for the integration. The service returns this field only for integrations with an Amazon S3 Tables target, and only when you describe a single integration. |

Errors: [`IntegrationConflictOperationFault`](shapes-2.md#integrationconflictoperationfault), [`IntegrationNotFoundFault`](shapes-2.md#integrationnotfoundfault), [`InvalidIntegrationStateFault`](shapes-2.md#invalidintegrationstatefault)

Example from the model (`smithy.api#examples` of `ResyncIntegration`, lines 38413-38433 of the model file, verbatim): Example – To resync tables in an integration

```json
          {
            "title": "Example \u2013 To resync tables in an integration",
            "documentation": "The following AWS CLI example resyncs two tables in an integration with Amazon S3 Tables:",
            "input": {
              "IntegrationIdentifier": "5b9f3d79-7392-4a3e-EXAMPLE-58eaa1b53231",
              "Tables": [
                "mydb.public.orders",
                "mydb.public.customers"
              ]
            },
            "output": {
              "SourceArn": "arn:aws:rds:aa-example-1:111122223333:cluster:my-cluster",
              "IntegrationName": "my-integration",
              "IntegrationArn": "arn:aws:rds:aa-example-1:111122223333:integration:5b9f3d79-7392-4a3e-896c-58eaa1b53231",
              "TargetArn": "arn:aws:s3tables:aa-example-1:111122223333:bucket/amzn-s3-demo-table-bucket",
              "IntegrationCreateTime": "2023-12-28T17:20:20.629Z",
              "CreateTime": "2023-12-28T17:20:20.629Z",
              "KMSKeyId": "arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Status": "syncing"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `RestoreDBClusterGroupFromSnapshot`: `rds:RestoreDBClusterGroupFromSnapshot` (linked to https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_RestoreDBClusterGroupFromSnapshot.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/rds/2014-10-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
