---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 8/8)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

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

## Related

- [README](README.md)
