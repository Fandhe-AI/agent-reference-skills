---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 1/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddRoleToDBCluster`

- Associates an Identity and Access Management (IAM) role with a DB cluster.
- HTTP: `POST /` with `Action=AddRoleToDBCluster`
- CLI: `aws rds add-role-to-db-cluster`
- boto3: `add_role_to_db_cluster` (client `rds`)
- IAM actions: `rds:AddRoleToDBCluster`, `iam:PassRole`

Request (`AddRoleToDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to associate the IAM role with. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]*:role/.*$` | The Amazon Resource Name (ARN) of the IAM role to associate with the Aurora DB cluster, for example `arn:aws:iam::123456789012:role/AuroraAccessRole`. |
| `FeatureName` | string | no |  | The name of the feature for the DB cluster that the IAM role is to be associated with. For information about supported feature names, see DBEngineVersion. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterRoleAlreadyExistsFault`](shapes-1.md#dbclusterrolealreadyexistsfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `AddRoleToDBCluster`, lines 160-167 of the model file, verbatim): To associate an AWS Identity and Access Management (IAM) role with a DB cluster

```json
          {
            "title": "To associate an AWS Identity and Access Management (IAM) role with a DB cluster",
            "documentation": "The following example associates a role with a DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster",
              "RoleArn": "arn:aws:iam::123456789012:role/RDSLoadFromS3"
            }
          }
```

### `AddRoleToDBInstance`

- Associates an Amazon Web Services Identity and Access Management (IAM) role with a DB instance.<br>Note:<br>To add a role to a DB instance, the status of the DB instance must be `available`.<br>This command doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=AddRoleToDBInstance`
- CLI: `aws rds add-role-to-db-instance`
- boto3: `add_role_to_db_instance` (client `rds`)
- IAM actions: `rds:AddRoleToDBInstance`, `iam:PassRole`

Request (`AddRoleToDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The name of the DB instance to associate the IAM role with. |
| `RoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role to associate with the DB instance, for example `arn:aws:iam::123456789012:role/AccessRole`. |
| `FeatureName` | string | yes |  | The name of the feature for the DB instance that the IAM role is to be associated with. For information about supported feature names, see DBEngineVersion. |

Response: none

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBInstanceRoleAlreadyExistsFault`](shapes-1.md#dbinstancerolealreadyexistsfault), [`DBInstanceRoleQuotaExceededFault`](shapes-1.md#dbinstancerolequotaexceededfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `AddRoleToDBInstance`, lines 226-234 of the model file, verbatim): To associate an AWS Identity and Access Management (IAM) role with a DB instance

```json
          {
            "title": "To associate an AWS Identity and Access Management (IAM) role with a DB instance",
            "documentation": "The following example adds the role to a DB instance named test-instance.",
            "input": {
              "DBInstanceIdentifier": "test-instance",
              "RoleArn": "arn:aws:iam::111122223333:role/rds-s3-integration-role",
              "FeatureName": "S3_INTEGRATION"
            }
          }
```

### `AddSourceIdentifierToSubscription`

- Adds a source identifier to an existing RDS event notification subscription.
- HTTP: `POST /` with `Action=AddSourceIdentifierToSubscription`
- CLI: `aws rds add-source-identifier-to-subscription`
- boto3: `add_source_identifier_to_subscription` (client `rds`)
- IAM actions: `rds:AddSourceIdentifierToSubscription`

Request (`AddSourceIdentifierToSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the RDS event notification subscription you want to add a source identifier to. |
| `SourceIdentifier` | string | yes |  | The identifier of the event source to be added.<br>Constraints:<br>- If the source type is a DB instance, a `DBInstanceIdentifier` value must be supplied.<br>- If the source type is a DB cluster, a `DBClusterIdentifier` value must be supplied.<br>- If the source type is a DB parameter group, a `DBParameterGroupName` value must be supplied.<br>- If the source type is a DB security group, a `DBSecurityGroupName` value must be supplied.<br>- If the source type is a DB snapshot, a `DBSnapshotIdentifier` value must be supplied.<br>- If the source type is a DB cluster snapshot, a `DBClusterSnapshotIdentifier` value must be supplied.<br>- If the source type is an RDS Proxy, a `DBProxyName` value must be supplied. |

Response (`AddSourceIdentifierToSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-2.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-3.md#subscriptionnotfoundfault)

Example from the model (`smithy.api#examples` of `AddSourceIdentifierToSubscription`, lines 289-316 of the model file, verbatim): To add a source identifier to a subscription

```json
          {
            "title": "To add a source identifier to a subscription",
            "documentation": "The following example adds another source identifier to an existing subscription.",
            "input": {
              "SubscriptionName": "my-instance-events",
              "SourceIdentifier": "test-instance-repl"
            },
            "output": {
              "EventSubscription": {
                "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
                "CustSubscriptionId": "my-instance-events",
                "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                "Enabled": false,
                "Status": "modifying",
                "EventCategoriesList": [
                  "backup",
                  "recovery"
                ],
                "CustomerAwsId": "123456789012",
                "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
                "SourceType": "db-instance",
                "SourceIdsList": [
                  "test-instance",
                  "test-instance-repl"
                ]
              }
            }
          }
```

### `AddTagsToResource`

- Adds metadata tags to an Amazon RDS resource. These tags can also be used with cost allocation reporting to track cost associated with Amazon RDS resources, or used in a Condition statement in an IAM policy for Amazon RDS.<br>For an overview on tagging your relational database resources, see [Tagging Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) or [Tagging Amazon Aurora and Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html).
- HTTP: `POST /` with `Action=AddTagsToResource`
- CLI: `aws rds add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `rds`)
- IAM actions: `rds:AddTagsToResource`

Request (`AddTagsToResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon RDS resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an RDS Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing). |
| `Tags` | list<[Tag](shapes-3.md#tag)> | yes |  | The tags to be assigned to the Amazon RDS resource. |

Response: none

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault), [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSnapshotTenantDatabaseNotFoundFault`](shapes-1.md#dbsnapshottenantdatabasenotfoundfault), [`IntegrationNotFoundFault`](shapes-2.md#integrationnotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-2.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`TenantDatabaseNotFoundFault`](shapes-3.md#tenantdatabasenotfoundfault)

Example from the model (`smithy.api#examples` of `AddTagsToResource`, lines 501-513 of the model file, verbatim): To add tags to a resource

```json
          {
            "title": "To add tags to a resource",
            "documentation": "This example adds a tag to an option group.",
            "input": {
              "ResourceName": "arn:aws:rds:us-east-1:992648334831:og:mymysqloptiongroup",
              "Tags": [
                {
                  "Key": "Staging",
                  "Value": "LocationDB"
                }
              ]
            }
          }
```

### `ApplyPendingMaintenanceAction`

- Applies a pending maintenance action to a resource (for example, to a DB instance).
- HTTP: `POST /` with `Action=ApplyPendingMaintenanceAction`
- CLI: `aws rds apply-pending-maintenance-action`
- boto3: `apply_pending_maintenance_action` (client `rds`)
- IAM actions: `rds:ApplyPendingMaintenanceAction`

Request (`ApplyPendingMaintenanceActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | yes |  | The RDS Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to. For information about creating an ARN, see [Constructing an RDS Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing). |
| `ApplyAction` | string | yes |  | The pending maintenance action to apply to this resource.<br>Valid Values:<br>- `ca-certificate-rotation`<br>- `db-upgrade`<br>- `hardware-maintenance`<br>- `os-upgrade`<br>- `serverless-platform-version-update`<br>- `system-update`<br>For more information about these actions, see [Maintenance actions for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_UpgradeDBInstance.Maintenance.html#maintenance-actions-aurora) or [Maintenance actions for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html#maintenance-actions-rds). |
| `OptInType` | string | yes |  | A value that specifies the type of opt-in request, or undoes an opt-in request. An opt-in request of type `immediate` can't be undone.<br>Valid Values:<br>- `immediate` - Apply the maintenance action immediately.<br>- `next-maintenance` - Apply the maintenance action during the next maintenance window for the resource.<br>- `undo-opt-in` - Cancel any existing `next-maintenance` opt-in requests. |

Response (`ApplyPendingMaintenanceActionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePendingMaintenanceActions` | [ResourcePendingMaintenanceActions](shapes-2.md#resourcependingmaintenanceactions) |  |  |

Errors: [`InvalidDBClusterGroupStateFault`](shapes-4.md#invaliddbclustergroupstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ApplyPendingMaintenanceAction`, lines 2505-2526 of the model file, verbatim): To apply pending maintenance actions

```json
          {
            "title": "To apply pending maintenance actions",
            "documentation": "The following example applies the pending maintenance actions for a DB cluster.",
            "input": {
              "ResourceIdentifier": "arn:aws:rds:us-east-1:123456789012:cluster:my-db-cluster",
              "ApplyAction": "system-update",
              "OptInType": "immediate"
            },
            "output": {
              "ResourcePendingMaintenanceActions": {
                "ResourceIdentifier": "arn:aws:rds:us-east-1:123456789012:cluster:my-db-cluster",
                "PendingMaintenanceActionDetails": [
                  {
                    "Action": "system-update",
                    "OptInStatus": "immediate",
                    "CurrentApplyDate": "2021-01-23T01:07:36.100Z",
                    "Description": "Upgrade to Aurora PostgreSQL 3.3.2"
                  }
                ]
              }
            }
          }
```

### `AuthorizeDBSecurityGroupIngress`

- Enables ingress to a DBSecurityGroup using one of two forms of authorization. First, EC2 or VPC security groups can be added to the DBSecurityGroup if the application using the database is running on EC2 or VPC instances. Second, IP ranges are available if the application accessing your database is running on the internet. Required parameters for this API are one of CIDR range, EC2SecurityGroupId for VPC, or (EC2SecurityGroupOwnerId and either EC2SecurityGroupName or EC2SecurityGroupId for non-VPC).<br>You can't authorize ingress from an EC2 security group in one Amazon Web Services Region to an Amazon RDS DB instance in another. You can't authorize ingress from a VPC security group in one VPC to an Amazon RDS DB instance in another.<br>For an overview of CIDR ranges, go to the [Wikipedia Tutorial](http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>Note:<br>EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 User Guide, the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/), and [Moving a DB instance not in a VPC into a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=AuthorizeDBSecurityGroupIngress`
- CLI: `aws rds authorize-db-security-group-ingress`
- boto3: `authorize_db_security_group_ingress` (client `rds`)
- IAM actions: `rds:AuthorizeDBSecurityGroupIngress`

Request (`AuthorizeDBSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | yes |  | The name of the DB security group to add authorization to. |
| `CIDRIP` | string | no |  | The IP range to authorize. |
| `EC2SecurityGroupName` | string | no |  | Name of the EC2 security group to authorize. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, `EC2SecurityGroupOwnerId` and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |
| `EC2SecurityGroupId` | string | no |  | Id of the EC2 security group to authorize. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, `EC2SecurityGroupOwnerId` and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |
| `EC2SecurityGroupOwnerId` | string | no |  | Amazon Web Services account number of the owner of the EC2 security group specified in the `EC2SecurityGroupName` parameter. The Amazon Web Services access key ID isn't an acceptable value. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, `EC2SecurityGroupOwnerId` and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |

Response (`AuthorizeDBSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSecurityGroup` | [DBSecurityGroup](shapes-2.md#dbsecuritygroup) |  |  |

Errors: [`AuthorizationAlreadyExistsFault`](shapes-1.md#authorizationalreadyexistsfault), [`AuthorizationQuotaExceededFault`](shapes-1.md#authorizationquotaexceededfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`InvalidDBSecurityGroupStateFault`](shapes-2.md#invaliddbsecuritygroupstatefault)

Example from the model (`smithy.api#examples` of `AuthorizeDBSecurityGroupIngress`, lines 2540-2550 of the model file, verbatim): To authorize DB security group integress

```json
          {
            "title": "To authorize DB security group integress",
            "documentation": "This example authorizes access to the specified security group by the specified CIDR block.",
            "input": {
              "DBSecurityGroupName": "mydbsecuritygroup",
              "CIDRIP": "203.0.113.5/32"
            },
            "output": {
              "DBSecurityGroup": {}
            }
          }
```

### `BacktrackDBCluster`

- Backtracks a DB cluster to a specific time, without creating a new DB cluster.<br>For more information on backtracking, see [Backtracking an Aurora DB Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html) in the Amazon Aurora User Guide.<br>Note:<br>This action applies only to Aurora MySQL DB clusters.
- HTTP: `POST /` with `Action=BacktrackDBCluster`
- CLI: `aws rds backtrack-db-cluster`
- boto3: `backtrack_db_cluster` (client `rds`)
- IAM actions: `rds:BacktrackDBCluster`

Request (`BacktrackDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the DB cluster to be backtracked. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1` |
| `BacktrackTo` | timestamp | yes |  | The timestamp of the time to backtrack the DB cluster to, specified in ISO 8601 format. For more information about ISO 8601, see the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Note:<br>If the specified time isn't a consistent time for the DB cluster, Aurora automatically chooses the nearest possible consistent time for the DB cluster.<br>Constraints:<br>- Must contain a valid ISO 8601 timestamp.<br>- Can't contain a timestamp set in the future.<br>Example: `2017-07-08T18:00Z` |
| `Force` | boolean | no |  | Specifies whether to force the DB cluster to backtrack when binary logging is enabled. Otherwise, an error occurs when binary logging is enabled. |
| `UseEarliestTimeOnPointInTimeUnavailable` | boolean | no |  | Specifies whether to backtrack the DB cluster to the earliest possible backtrack time when BacktrackTo is set to a timestamp earlier than the earliest backtrack time. When this parameter is disabled and BacktrackTo is set to a timestamp earlier than the earliest backtrack time, an error occurs. |

Response (`DBClusterBacktrack`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterIdentifier` | string |  | Contains a user-supplied DB cluster identifier. This identifier is the unique key that identifies a DB cluster. |
| `BacktrackIdentifier` | string |  | Contains the backtrack identifier. |
| `BacktrackTo` | timestamp |  | The timestamp of the time to which the DB cluster was backtracked. |
| `BacktrackedFrom` | timestamp |  | The timestamp of the time from which the DB cluster was backtracked. |
| `BacktrackRequestCreationTime` | timestamp |  | The timestamp of the time at which the backtrack was requested. |
| `Status` | string |  | The status of the backtrack. This property returns one of the following values:<br>- `applying` - The backtrack is currently being applied to or rolled back from the DB cluster.<br>- `completed` - The backtrack has successfully been applied to or rolled back from the DB cluster.<br>- `failed` - An error occurred while the backtrack was applied to or rolled back from the DB cluster.<br>- `pending` - The backtrack is currently pending application to or rollback from the DB cluster. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

### `CancelDBCapacityReservation`

- Cancels a DB capacity reservation. Amazon RDS changes the state of the reservation to `cancelled` and stops reporting available capacity for it. Amazon RDS then releases the reserved capacity.<br>A DB instance that uses the reservation keeps running. It continues on unreserved capacity, and Amazon RDS doesn't stop it or modify it. However, Amazon RDS no longer reserves capacity for the DB instance. If Amazon RDS later moves the DB instance to different hardware, for example during hardware maintenance, that move can fail when the Amazon Web Services Region has insufficient capacity for the DB instance class.<br>You can't cancel a reservation in the `active` state during a capacity commitment. The response of `DescribeDBCapacityReservations` reports the end of the commitment in `CommitmentInfo`.<br>Constraints:<br>- The reservation must be in the `active`, `assessing`, or `delayed` state.<br>- The reservation must not be past its end date.
- HTTP: `POST /` with `Action=CancelDBCapacityReservation`
- CLI: `aws rds cancel-db-capacity-reservation`
- boto3: `cancel_db_capacity_reservation` (client `rds`)
- IAM actions: `rds:CancelDBCapacityReservation`

Request (`CancelDBCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBCapacityReservationIdentifier` | string | yes | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to cancel. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. |

Response (`CancelDBCapacityReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCapacityReservation` | [DBCapacityReservation](shapes-3.md#dbcapacityreservation) |  | Contains the details of the canceled DB capacity reservation. |

Errors: [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault)

Example from the model (`smithy.api#examples` of `CancelDBCapacityReservation`, lines 3105-3134 of the model file, verbatim): To cancel a DB capacity reservation

```json
          {
            "title": "To cancel a DB capacity reservation",
            "documentation": "The following example cancels the specified DB capacity reservation. Amazon RDS releases the reserved capacity. A DB instance that uses the reservation keeps running on unreserved capacity.",
            "input": {
              "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a"
            },
            "output": {
              "DBCapacityReservation": {
                "DBCapacityReservationName": "my-mysql-reservation",
                "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                "DBCapacityReservationArn": "arn:aws:rds:us-east-1:123456789012:db-capacity-reservation:dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                "DBInstanceClass": "db.m5.large",
                "Engine": "mysql",
                "ReservedCapacityPerAvailabilityZone": 2,
                "AvailableCapacityPerAvailabilityZoneList": [
                  {
                    "AvailabilityZone": "us-east-1a",
                    "AvailableCapacity": 0
                  },
                  {
                    "AvailabilityZone": "us-east-1b",
                    "AvailableCapacity": 0
                  }
                ],
                "State": "cancelled",
                "CreateDate": "2026-09-10T18:22:41.612Z",
                "TagList": []
              }
            }
          }
```

### `CancelExportTask`

- Cancels an export task in progress that is exporting a snapshot or cluster to Amazon S3. Any data that has already been written to the S3 bucket isn't removed.
- HTTP: `POST /` with `Action=CancelExportTask`
- CLI: `aws rds cancel-export-task`
- boto3: `cancel_export_task` (client `rds`)
- IAM actions: `rds:CancelExportTask`

Request (`CancelExportTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportTaskIdentifier` | string | yes |  | The identifier of the snapshot or cluster export task to cancel. |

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

Errors: [`ExportTaskNotFoundFault`](shapes-1.md#exporttasknotfoundfault), [`InvalidExportTaskStateFault`](shapes-2.md#invalidexporttaskstatefault)

Example from the model (`smithy.api#examples` of `CancelExportTask`, lines 3187-3205 of the model file, verbatim): To cancel a snapshot export to Amazon S3

```json
          {
            "title": "To cancel a snapshot export to Amazon S3",
            "documentation": "The following example cancels an export task in progress that is exporting a snapshot to Amazon S3.",
            "input": {
              "ExportTaskIdentifier": "my-s3-export-1"
            },
            "output": {
              "ExportTaskIdentifier": "my-s3-export-1",
              "SourceArn": "arn:aws:rds:us-east-1:123456789012:snapshot:publisher-final-snapshot",
              "SnapshotTime": "2019-03-24T20:01:09.815Z",
              "S3Bucket": "mybucket",
              "S3Prefix": "",
              "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/export-snap-S3-role",
              "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/abcd0000-7bfd-4594-af38-aabbccddeeff",
              "Status": "CANCELING",
              "PercentProgress": 0,
              "TotalExtractedDataInGB": 0
            }
          }
```

### `CopyDBClusterParameterGroup`

- Copies the specified DB cluster parameter group.<br>Note:<br>You can't copy a default DB cluster parameter group. Instead, create a new custom DB cluster parameter group, which copies the default parameters and values for the specified DB cluster parameter group family.
- HTTP: `POST /` with `Action=CopyDBClusterParameterGroup`
- CLI: `aws rds copy-db-cluster-parameter-group`
- boto3: `copy_db_cluster_parameter_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup`

Request (`CopyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterParameterGroupIdentifier` | string | yes |  | The identifier or Amazon Resource Name (ARN) for the source DB cluster parameter group. For information about creating an ARN, see [Constructing an ARN for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing) in the Amazon Aurora User Guide.<br>Constraints:<br>- Must specify a valid DB cluster parameter group. |
| `TargetDBClusterParameterGroupIdentifier` | string | yes |  | The identifier for the copied DB cluster parameter group.<br>Constraints:<br>- Can't be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-cluster-param-group1` |
| `TargetDBClusterParameterGroupDescription` | string | yes |  | A description for the copied DB cluster parameter group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CopyDBClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroup` | [DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CopyDBClusterParameterGroup`, lines 3650-3666 of the model file, verbatim): To copy a DB cluster parameter group

```json
          {
            "title": "To copy a DB cluster parameter group",
            "documentation": "This example copies a DB cluster parameter group.",
            "input": {
              "SourceDBClusterParameterGroupIdentifier": "mydbclusterparametergroup",
              "TargetDBClusterParameterGroupIdentifier": "mydbclusterparametergroup-copy",
              "TargetDBClusterParameterGroupDescription": "My DB cluster parameter group copy"
            },
            "output": {
              "DBClusterParameterGroup": {
                "DBClusterParameterGroupName": "mydbclusterparametergroup-copy",
                "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:mydbclusterparametergroup-copy",
                "DBParameterGroupFamily": "aurora-mysql5.7",
                "Description": "My DB cluster parameter group copy"
              }
            }
          }
```

### `CopyDBClusterSnapshot`

- Copies a snapshot of a DB cluster.<br>To copy a DB cluster snapshot from a shared manual DB cluster snapshot, `SourceDBClusterSnapshotIdentifier` must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.<br>You can copy an encrypted DB cluster snapshot from another Amazon Web Services Region. In that case, the Amazon Web Services Region where you call the `CopyDBClusterSnapshot` operation is the destination Amazon Web Services Region for the encrypted DB cluster snapshot to be copied to. To copy an encrypted DB cluster snapshot from another Amazon Web Services Region, you must provide the following values:<br>- `KmsKeyId` - The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key to use to encrypt the copy of the DB cluster snapshot in the destination Amazon Web Services Region.<br>- `TargetDBClusterSnapshotIdentifier` - The identifier for the new copy of the DB cluster snapshot in the destination Amazon Web Services Region.<br>- `SourceDBClusterSnapshotIdentifier` - The DB cluster snapshot identifier for the encrypted DB cluster snapshot to be copied. This identifier must be in the ARN format for the source Amazon Web Services Region and is the same value as the `SourceDBClusterSnapshotIdentifier` in the presigned URL.<br>To cancel the copy operation once it is in progress, delete the target DB cluster snapshot identified by `TargetDBClusterSnapshotIdentifier` while that DB cluster snapshot is in "copying" status.<br>For more information on copying encrypted Amazon Aurora DB cluster snapshots from one Amazon Web Services Region to another, see [Copying a Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_CopySnapshot.html) in the Amazon Aurora User Guide.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=CopyDBClusterSnapshot`
- CLI: `aws rds copy-db-cluster-snapshot`
- boto3: `copy_db_cluster_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot`

Request (`CopyDBClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the DB cluster snapshot to copy. This parameter isn't case-sensitive.<br>Constraints:<br>- Must specify a valid source snapshot in the "available" state.<br>- If the source snapshot is in the same Amazon Web Services Region as the copy, specify a valid DB snapshot identifier.<br>- If the source snapshot is in a different Amazon Web Services Region than the copy, specify a valid DB cluster snapshot ARN. You can also specify an ARN of a snapshot that is in a different account and a different Amazon Web Services Region. For more information, go to [Copying Snapshots Across Amazon Web Services Regions](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_CopySnapshot.html#USER_CopySnapshot.AcrossRegions) in the Amazon Aurora User Guide.<br>Example: `my-cluster-snapshot1` |
| `TargetDBClusterSnapshotIdentifier` | string | yes |  | The identifier of the new DB cluster snapshot to create from the source DB cluster snapshot. This parameter isn't case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster-snapshot2` |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB cluster snapshot. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the Amazon Web Services KMS key.<br>If you copy an encrypted DB cluster snapshot from your Amazon Web Services account, you can specify a value for `KmsKeyId` to encrypt the copy with a new KMS key. If you don't specify a value for `KmsKeyId`, then the copy of the DB cluster snapshot is encrypted with the same KMS key as the source DB cluster snapshot.<br>If you copy an encrypted DB cluster snapshot that is shared from another Amazon Web Services account, then you must specify a value for `KmsKeyId`.<br>To copy an encrypted DB cluster snapshot to another Amazon Web Services Region, you must set `KmsKeyId` to the Amazon Web Services KMS key identifier you want to use to encrypt the copy of the DB cluster snapshot in the destination Amazon Web Services Region. KMS keys are specific to the Amazon Web Services Region that they are created in, and you can't use KMS keys from one Amazon Web Services Region in another Amazon Web Services Region.<br>If you copy an unencrypted DB cluster snapshot and specify a value for the `KmsKeyId` parameter, an error is returned. |
| `PreSignedUrl` | string | no | sensitive | When you are copying a DB cluster snapshot from one Amazon Web Services GovCloud (US) Region to another, the URL that contains a Signature Version 4 signed request for the `CopyDBClusterSnapshot` API operation in the Amazon Web Services Region that contains the source DB cluster snapshot to copy. Use the `PreSignedUrl` parameter when copying an encrypted DB cluster snapshot from another Amazon Web Services Region. Don't specify `PreSignedUrl` when copying an encrypted DB cluster snapshot in the same Amazon Web Services Region.<br>This setting applies only to Amazon Web Services GovCloud (US) Regions. It's ignored in other Amazon Web Services Regions.<br>The presigned URL must be a valid request for the `CopyDBClusterSnapshot` API operation that can run in the source Amazon Web Services Region that contains the encrypted DB cluster snapshot to copy. The presigned URL request must contain the following parameter values:<br>- `KmsKeyId` - The KMS key identifier for the KMS key to use to encrypt the copy of the DB cluster snapshot in the destination Amazon Web Services Region. This is the same identifier for both the `CopyDBClusterSnapshot` operation that is called in the destination Amazon Web Services Region, and the operation contained in the presigned URL.<br>- `DestinationRegion` - The name of the Amazon Web Services Region that the DB cluster snapshot is to be created in.<br>- `SourceDBClusterSnapshotIdentifier` - The DB cluster snapshot identifier for the encrypted DB cluster snapshot to be copied. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are copying an encrypted DB cluster snapshot from the us-west-2 Amazon Web Services Region, then your `SourceDBClusterSnapshotIdentifier` looks like the following example: `arn:aws:rds:us-west-2:123456789012:cluster-snapshot:aurora-cluster1-snapshot-20161115`.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region. |
| `CopyTags` | boolean | no |  | Specifies whether to copy all tags from the source DB cluster snapshot to the target DB cluster snapshot. By default, tags are not copied. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CopyDBClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshot` | [DBClusterSnapshot](shapes-3.md#dbclustersnapshot) |  |  |

Errors: [`DBClusterSnapshotAlreadyExistsFault`](shapes-1.md#dbclustersnapshotalreadyexistsfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `CopyDBClusterSnapshot`, lines 3747-3782 of the model file, verbatim): To copy a DB cluster snapshot

```json
          {
            "title": "To copy a DB cluster snapshot",
            "documentation": "The following example creates a copy of a DB cluster snapshot, including its tags.",
            "input": {
              "SourceDBClusterSnapshotIdentifier": "arn:aws:rds:us-east-1:123456789012:cluster-snapshot:rds:myaurora-2019-06-04-09-16",
              "TargetDBClusterSnapshotIdentifier": "myclustersnapshotcopy",
              "CopyTags": true
            },
            "output": {
              "DBClusterSnapshot": {
                "AvailabilityZones": [
                  "us-east-1a",
                  "us-east-1b",
                  "us-east-1e"
                ],
                "DBClusterSnapshotIdentifier": "myclustersnapshotcopy",
                "DBClusterIdentifier": "myaurora",
                "SnapshotCreateTime": "2019-06-04T09:16:42.649Z",
                "Engine": "aurora-mysql",
                "AllocatedStorage": 0,
                "Status": "available",
                "Port": 0,
                "VpcId": "vpc-123example",
                "ClusterCreateTime": "2019-04-15T14:18:42.785Z",
                "MasterUsername": "myadmin",
                "EngineVersion": "5.7.mysql_aurora.2.04.2",
                "LicenseModel": "aurora-mysql",
                "SnapshotType": "manual",
                "PercentProgress": 100,
                "StorageEncrypted": true,
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "DBClusterSnapshotArn": "arn:aws:rds:us-east-1:123456789012:cluster-snapshot:myclustersnapshotcopy",
                "IAMDatabaseAuthenticationEnabled": false
              }
            }
          }
```

### `CopyDBParameterGroup`

- Copies the specified DB parameter group.<br>Note:<br>You can't copy a default DB parameter group. Instead, create a new custom DB parameter group, which copies the default parameters and values for the specified DB parameter group family.
- HTTP: `POST /` with `Action=CopyDBParameterGroup`
- CLI: `aws rds copy-db-parameter-group`
- boto3: `copy_db_parameter_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyDBParameterGroup`

Request (`CopyDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBParameterGroupIdentifier` | string | yes |  | The identifier or ARN for the source DB parameter group. For information about creating an ARN, see [Constructing an ARN for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing) in the Amazon RDS User Guide.<br>Constraints:<br>- Must specify a valid DB parameter group. |
| `TargetDBParameterGroupIdentifier` | string | yes |  | The identifier for the copied DB parameter group.<br>Constraints:<br>- Can't be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-db-parameter-group` |
| `TargetDBParameterGroupDescription` | string | yes |  | A description for the copied DB parameter group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CopyDBParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroup` | [DBParameterGroup](shapes-1.md#dbparametergroup) |  |  |

Errors: [`DBParameterGroupAlreadyExistsFault`](shapes-1.md#dbparametergroupalreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBParameterGroupQuotaExceededFault`](shapes-1.md#dbparametergroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CopyDBParameterGroup`, lines 3865-3881 of the model file, verbatim): To copy a DB parameter group

```json
          {
            "title": "To copy a DB parameter group",
            "documentation": "The following example makes a copy of a DB parameter group.",
            "input": {
              "SourceDBParameterGroupIdentifier": "mydbpg",
              "TargetDBParameterGroupIdentifier": "mydbpgcopy",
              "TargetDBParameterGroupDescription": "Copy of mydbpg parameter group"
            },
            "output": {
              "DBParameterGroup": {
                "DBParameterGroupName": "mydbpgcopy",
                "DBParameterGroupArn": "arn:aws:rds:us-east-1:814387698303:pg:mydbpgcopy",
                "DBParameterGroupFamily": "mysql5.7",
                "Description": "Copy of mydbpg parameter group"
              }
            }
          }
```

### `CopyDBSnapshot`

- Copies the specified DB snapshot. The source DB snapshot must be in the `available` state.<br>You can copy a snapshot from one Amazon Web Services Region to another. In that case, the Amazon Web Services Region where you call the `CopyDBSnapshot` operation is the destination Amazon Web Services Region for the DB snapshot copy.<br>This command doesn't apply to RDS Custom.<br>For more information about copying snapshots, see [Copying a DB Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html#USER_CopyDBSnapshot) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=CopyDBSnapshot`
- CLI: `aws rds copy-db-snapshot`
- boto3: `copy_db_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyCustomDBEngineVersion`, `rds:CopyDBSnapshot`

Request (`CopyDBSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBSnapshotIdentifier` | string | yes |  | The identifier for the source DB snapshot.<br>If the source snapshot is in the same Amazon Web Services Region as the copy, specify a valid DB snapshot identifier. For example, you might specify `rds:mysql-instance1-snapshot-20130805`.<br>If you are copying from a shared manual DB snapshot, this parameter must be the Amazon Resource Name (ARN) of the shared DB snapshot.<br>If the source snapshot is in a different Amazon Web Services Region than the copy, specify a valid DB snapshot ARN. You can also specify an ARN of a snapshot that is in a different account and a different Amazon Web Services Region. For example, you might specify `arn:aws:rds:us-west-2:123456789012:snapshot:mysql-instance1-snapshot-20130805`.<br>Constraints:<br>- Must specify a valid source snapshot in the "available" state.<br>Example: `rds:mydb-2012-04-02-00-01`<br>Example: `arn:aws:rds:us-west-2:123456789012:snapshot:mysql-instance1-snapshot-20130805` |
| `TargetDBSnapshotIdentifier` | string | yes |  | The identifier for the copy of the snapshot.<br>Constraints:<br>- Can't be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-db-snapshot` |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB snapshot. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you copy an encrypted DB snapshot from your Amazon Web Services account, you can specify a value for this parameter to encrypt the copy with a new KMS key. If you don't specify a value for this parameter, then the copy of the DB snapshot is encrypted with the same Amazon Web Services KMS key as the source DB snapshot.<br>If you copy an encrypted DB snapshot that is shared from another Amazon Web Services account, then you must specify a value for this parameter.<br>If you specify this parameter when you copy an unencrypted snapshot, the copy is encrypted.<br>If you copy an encrypted snapshot to a different Amazon Web Services Region, then you must specify an Amazon Web Services KMS key identifier for the destination Amazon Web Services Region. KMS keys are specific to the Amazon Web Services Region that they are created in, and you can't use KMS keys from one Amazon Web Services Region in another Amazon Web Services Region. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `CopyTags` | boolean | no |  | Specifies whether to copy all tags from the source DB snapshot to the target DB snapshot. By default, tags aren't copied. |
| `PreSignedUrl` | string | no | sensitive | When you are copying a snapshot from one Amazon Web Services GovCloud (US) Region to another, the URL that contains a Signature Version 4 signed request for the `CopyDBSnapshot` API operation in the source Amazon Web Services Region that contains the source DB snapshot to copy.<br>This setting applies only to Amazon Web Services GovCloud (US) Regions. It's ignored in other Amazon Web Services Regions.<br>You must specify this parameter when you copy an encrypted DB snapshot from another Amazon Web Services Region by using the Amazon RDS API. Don't specify `PreSignedUrl` when you are copying an encrypted DB snapshot in the same Amazon Web Services Region.<br>The presigned URL must be a valid request for the `CopyDBSnapshot` API operation that can run in the source Amazon Web Services Region that contains the encrypted DB snapshot to copy. The presigned URL request must contain the following parameter values:<br>- `DestinationRegion` - The Amazon Web Services Region that the encrypted DB snapshot is copied to. This Amazon Web Services Region is the same one where the `CopyDBSnapshot` operation is called that contains this presigned URL.<br>For example, if you copy an encrypted DB snapshot from the us-west-2 Amazon Web Services Region to the us-east-1 Amazon Web Services Region, then you call the `CopyDBSnapshot` operation in the us-east-1 Amazon Web Services Region and provide a presigned URL that contains a call to the `CopyDBSnapshot` operation in the us-west-2 Amazon Web Services Region. For this example, the `DestinationRegion` in the presigned URL must be set to the us-east-1 Amazon Web Services Region.<br>- `KmsKeyId` - The KMS key identifier for the KMS key to use to encrypt the copy of the DB snapshot in the destination Amazon Web Services Region. This is the same identifier for both the `CopyDBSnapshot` operation that is called in the destination Amazon Web Services Region, and the operation contained in the presigned URL.<br>- `SourceDBSnapshotIdentifier` - The DB snapshot identifier for the encrypted snapshot to be copied. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are copying an encrypted DB snapshot from the us-west-2 Amazon Web Services Region, then your `SourceDBSnapshotIdentifier` looks like the following example: `arn:aws:rds:us-west-2:123456789012:snapshot:mysql-instance1-snapshot-20161115`.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region. |
| `OptionGroupName` | string | no |  | The name of an option group to associate with the copy of the snapshot.<br>Specify this option if you are copying a snapshot from one Amazon Web Services Region to another, and your DB instance uses a nondefault option group. If your source DB instance uses Transparent Data Encryption for Oracle or Microsoft SQL Server, you must specify this option when copying across Amazon Web Services Regions. For more information, see [Option group considerations](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html#USER_CopySnapshot.Options) in the Amazon RDS User Guide. |
| `TargetCustomAvailabilityZone` | string | no |  | The external custom Availability Zone (CAZ) identifier for the target CAZ.<br>Example: `rds-caz-aiqhTgQv`. |
| `SnapshotTarget` | string | no |  | Configures the location where RDS will store copied snapshots.<br>Valid Values:<br>- `local` (Dedicated Local Zone)<br>- `outposts` (Amazon Web Services Outposts)<br>- `region` (Amazon Web Services Region) |
| `CopyOptionGroup` | boolean | no |  | Specifies whether to copy the DB option group associated with the source DB snapshot to the target Amazon Web Services account or Amazon Web Services Region and associate it with the target DB snapshot. |
| `SnapshotAvailabilityZone` | string | no |  | Specifies the name of the Availability Zone where RDS stores the DB snapshot. This value is valid only for snapshots that RDS stores on a Dedicated Local Zone. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to the copied option group. By default, the copied option group isn't tagged.<br>Valid Values:<br>- `og` - The copied option group.<br>Constraints:<br>- Can only be specified when `CopyOptionGroup` is `true` |

Response (`CopyDBSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshot` | [DBSnapshot](shapes-3.md#dbsnapshot) |  |  |

Errors: [`CustomAvailabilityZoneNotFoundFault`](shapes-1.md#customavailabilityzonenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `CopyDBSnapshot`, lines 3963-3999 of the model file, verbatim): To copy a DB snapshot

```json
          {
            "title": "To copy a DB snapshot",
            "documentation": "The following example creates a copy of a DB snapshot.",
            "input": {
              "SourceDBSnapshotIdentifier": "rds:database-mysql-2019-06-06-08-38",
              "TargetDBSnapshotIdentifier": "mydbsnapshotcopy"
            },
            "output": {
              "DBSnapshot": {
                "VpcId": "vpc-6594f31c",
                "Status": "creating",
                "Encrypted": true,
                "SourceDBSnapshotIdentifier": "arn:aws:rds:us-east-1:123456789012:snapshot:rds:database-mysql-2019-06-06-08-38",
                "MasterUsername": "admin",
                "Iops": 1000,
                "Port": 3306,
                "LicenseModel": "general-public-license",
                "DBSnapshotArn": "arn:aws:rds:us-east-1:123456789012:snapshot:mydbsnapshotcopy",
                "EngineVersion": "5.6.40",
                "OptionGroupName": "default:mysql-5-6",
                "ProcessorFeatures": [],
                "Engine": "mysql",
                "StorageType": "io1",
                "DbiResourceId": "db-ZI7UJ5BLKMBYFGX7FDENCKADC4",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "SnapshotType": "manual",
                "IAMDatabaseAuthenticationEnabled": false,
                "SourceRegion": "us-east-1",
                "DBInstanceIdentifier": "database-mysql",
                "InstanceCreateTime": "2019-04-30T15:45:53.663Z",
                "AvailabilityZone": "us-east-1f",
                "PercentProgress": 0,
                "AllocatedStorage": 100,
                "DBSnapshotIdentifier": "mydbsnapshotcopy"
              }
            }
          }
```

### `CopyOptionGroup`

- Copies the specified option group.
- HTTP: `POST /` with `Action=CopyOptionGroup`
- CLI: `aws rds copy-option-group`
- boto3: `copy_option_group` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CopyOptionGroup`

Request (`CopyOptionGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceOptionGroupIdentifier` | string | yes |  | The identifier for the source option group.<br>Constraints:<br>- Must specify a valid option group. |
| `TargetOptionGroupIdentifier` | string | yes |  | The identifier for the copied option group.<br>Constraints:<br>- Can't be null, empty, or blank<br>- Must contain from 1 to 255 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-option-group` |
| `TargetOptionGroupDescription` | string | yes |  | The description for the copied option group. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`CopyOptionGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptionGroup` | [OptionGroup](shapes-3.md#optiongroup) |  |  |

Errors: [`OptionGroupAlreadyExistsFault`](shapes-2.md#optiongroupalreadyexistsfault), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`OptionGroupQuotaExceededFault`](shapes-2.md#optiongroupquotaexceededfault)

Example from the model (`smithy.api#examples` of `CopyOptionGroup`, lines 4118-4137 of the model file, verbatim): To copy an option group

```json
          {
            "title": "To copy an option group",
            "documentation": "The following example makes a copy of an option group.",
            "input": {
              "SourceOptionGroupIdentifier": "myoptiongroup",
              "TargetOptionGroupIdentifier": "new-option-group",
              "TargetOptionGroupDescription": "My option group copy"
            },
            "output": {
              "OptionGroup": {
                "Options": [],
                "OptionGroupName": "new-option-group",
                "MajorEngineVersion": "11.2",
                "OptionGroupDescription": "My option group copy",
                "AllowsVpcAndNonVpcInstanceMemberships": true,
                "EngineName": "oracle-ee",
                "OptionGroupArn": "arn:aws:rds:us-east-1:123456789012:og:new-option-group"
              }
            }
          }
```

### `CreateBlueGreenDeployment`

- Creates a blue/green deployment.<br>A blue/green deployment creates a staging environment that copies the production environment. In a blue/green deployment, the blue environment is the current production environment. The green environment is the staging environment, and it stays in sync with the current production environment.<br>You can make changes to the databases in the green environment without affecting production workloads. For example, you can upgrade the major or minor DB engine version, change database parameters, or make schema changes in the staging environment. You can thoroughly test changes in the green environment. When ready, you can switch over the environments to promote the green environment to be the new production environment. The switchover typically takes under a minute.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=CreateBlueGreenDeployment`
- CLI: `aws rds create-blue-green-deployment`
- boto3: `create_blue_green_deployment` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateBlueGreenDeployment`, `rds:CreateDBCluster`, `rds:CreateDBClusterEndpoint`, `rds:CreateDBInstance`, `rds:CreateDBInstanceReadReplica`, `rds:CreateGlobalCluster`, `iam:PassRole`

Request (`CreateBlueGreenDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenDeploymentName` | string | yes | length 1..60; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the blue/green deployment.<br>Constraints:<br>- Can't be the same as an existing blue/green deployment name in the same account and Amazon Web Services Region. |
| `Source` | string | yes | length 1..2048; pattern `^arn:[A-Za-z][0-9A-Za-z-:._]*$` | The Amazon Resource Name (ARN) of the source production database.<br>Specify the database that you want to clone. The blue/green deployment creates this database in the green environment. You can make updates to the database in the green environment, such as an engine version upgrade. When you are ready, you can switch the database in the green environment to be the production database. |
| `TargetEngineVersion` | string | no | length 1..64; pattern `^[0-9A-Za-z-_.]+$` | The engine version of the database in the green environment.<br>Specify the engine version to upgrade to in the green environment. |
| `TargetDBParameterGroupName` | string | no | length 1..255; pattern `^[A-Za-z](?!.*--)[0-9A-Za-z-]*[^-]\|^default(?!.*--)(?!.*\.\.)[0-9A-Za-z-.]*[^-]$` | The DB parameter group associated with the DB instance in the green environment.<br>To test parameter changes, specify a DB parameter group that is different from the one associated with the source DB instance. |
| `TargetDBClusterParameterGroupName` | string | no | length 1..255; pattern `^[A-Za-z](?!.*--)[0-9A-Za-z-]*[^-]\|^default(?!.*--)(?!.*\.\.)[0-9A-Za-z-.]*[^-]$` | The DB cluster parameter group associated with the Aurora DB cluster in the green environment.<br>To test parameter changes, specify a DB cluster parameter group that is different from the one associated with the source DB cluster. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the blue/green deployment. |
| `TargetDBInstanceClass` | string | no | length 5..20; pattern `^db\.[0-9a-z]{2,6}\.[0-9a-z]{4,9}$` | Specify the DB instance class for the databases in the green environment.<br>This parameter only applies to RDS DB instances, because DB instances within an Aurora DB cluster can have multiple different instance classes. If you're creating a blue/green deployment from an Aurora DB cluster, don't specify this parameter. After the green environment is created, you can individually modify the instance classes of the DB instances within the green DB cluster. |
| `UpgradeTargetStorageConfig` | boolean | no |  | Whether to upgrade the storage file system configuration on the green database. This option migrates the green DB instance from the older 32-bit file system to the preferred configuration. For more information, see [Upgrading the storage file system for a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.UpgradeFileSystem). |
| `TargetIops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to allocate for the green DB instance. For information about valid IOPS values, see [Amazon RDS DB instance storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora blue/green deployments. |
| `TargetStorageType` | string | no |  | The storage type to associate with the green DB instance.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2`<br>This setting doesn't apply to Amazon Aurora blue/green deployments. |
| `TargetAllocatedStorage` | integer | no |  | The amount of storage in gibibytes (GiB) to allocate for the green DB instance. You can choose to increase or decrease the allocated storage on the green DB instance.<br>This setting doesn't apply to Amazon Aurora blue/green deployments. |
| `TargetStorageThroughput` | integer | no |  | The storage throughput value for the green DB instance.<br>This setting applies only to the `gp3` storage type.<br>This setting doesn't apply to Amazon Aurora blue/green deployments. |
| `TargetResourceConfigurations` | list<[TargetResourceConfiguration](shapes-3.md#targetresourceconfiguration)> | no | length ..20 | Specifies resource-level configuration overrides for the green environment.<br>Each entry identifies a resource in the blue environment by its Amazon Resource Name (ARN). It defines the desired configuration for the corresponding resource in the green environment. Any resource that you don't include in this parameter retains the same configuration as its counterpart in the blue environment.<br>Use this parameter when one or more resources in the green environment require a different configuration than what they have in the blue environment.<br>Constraints:<br>- You can't specify the same `SourceArn` in more than one entry. |

Response (`CreateBlueGreenDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueGreenDeployment` | [BlueGreenDeployment](shapes-3.md#bluegreendeployment) |  |  |

Errors: [`BlueGreenDeploymentAlreadyExistsFault`](shapes-1.md#bluegreendeploymentalreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`SourceClusterNotSupportedFault`](shapes-2.md#sourceclusternotsupportedfault), [`SourceDatabaseNotSupportedFault`](shapes-2.md#sourcedatabasenotsupportedfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault)

Example from the model (`smithy.api#examples` of `CreateBlueGreenDeployment`, lines 4237-4287 of the model file): To create a blue/green deployment for an RDS for MySQL DB instance

Adapted (not in the official docs): the trailing comma after the closing brace of the `CreateBlueGreenDeployment` example "To create a blue/green deployment for an RDS for MySQL DB instance" (in the model file it separates this example from the next one in the `smithy.api#examples` array) is removed so that the excerpt is valid JSON.

```json
          {
            "title": "To create a blue/green deployment for an RDS for MySQL DB instance",
            "documentation": "The following example creates a blue/green deployment for a MySQL DB instance.",
            "input": {
              "BlueGreenDeploymentName": "bgd-test-instance",
              "Source": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
              "TargetEngineVersion": "8.0",
              "TargetDBParameterGroupName": "mysql-80-group"
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake",
                "BlueGreenDeploymentName": "bgd-cli-test-instance",
                "Source": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "CONFIGURE_BACKUPS",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "CREATING_TOPOLOGY_OF_SOURCE",
                    "Status": "PENDING"
                  }
                ],
                "Status": "PROVISIONING",
                "CreateTime": "2022-02-25T21:18:51.183Z"
              }
            }
          }
```

Example from the model (`smithy.api#examples` of `CreateBlueGreenDeployment`, lines 4288-4351 of the model file, verbatim): To create a blue/green deployment for an Aurora MySQL DB cluster

```json
          {
            "title": "To create a blue/green deployment for an Aurora MySQL DB cluster",
            "documentation": "The following example creates a blue/green deployment for an Aurora MySQL DB cluster.",
            "input": {
              "BlueGreenDeploymentName": "my-blue-green-deployment",
              "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
              "TargetEngineVersion": "8.0",
              "TargetDBParameterGroupName": "ams-80-binlog-enabled",
              "TargetDBClusterParameterGroupName": "mysql-80-cluster-group"
            },
            "output": {
              "BlueGreenDeployment": {
                "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
                "BlueGreenDeploymentName": "my-blue-green-deployment",
                "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                "SwitchoverDetails": [
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                    "Status": "PROVISIONING"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1",
                    "Status": "PROVISIONING"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2",
                    "Status": "PROVISIONING"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3",
                    "Status": "PROVISIONING"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                    "Status": "PROVISIONING"
                  },
                  {
                    "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint",
                    "Status": "PROVISIONING"
                  }
                ],
                "Tasks": [
                  {
                    "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "DB_ENGINE_VERSION_UPGRADE",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "CREATE_DB_INSTANCES_FOR_CLUSTER",
                    "Status": "PENDING"
                  },
                  {
                    "Name": "CREATE_CUSTOM_ENDPOINTS",
                    "Status": "PENDING"
                  }
                ],
                "Status": "PROVISIONING",
                "CreateTime": "2022-02-25T21:12:00.288Z"
              }
            }
          }
```

### `CreateCustomDBEngineVersion`

- Creates a custom DB engine version (CEV).
- HTTP: `POST /` with `Action=CreateCustomDBEngineVersion`
- CLI: `aws rds create-custom-db-engine-version`
- boto3: `create_custom_db_engine_version` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateCustomDBEngineVersion`

Request (`CreateCustomDBEngineVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes | length 1..35; pattern `^[A-Za-z0-9-]{1,35}$` | The database engine.<br>RDS Custom for Oracle supports the following values:<br>- `custom-oracle-ee`<br>- `custom-oracle-ee-cdb`<br>- `custom-oracle-se2`<br>- `custom-oracle-se2-cdb`<br>RDS Custom for SQL Server supports the following values:<br>- `custom-sqlserver-ee`<br>- `custom-sqlserver-se`<br>- `custom-sqlserver-web`<br>- `custom-sqlserver-dev`<br>RDS for SQL Server supports the following values:<br>- `sqlserver-ee` (Bring Your Own Media)<br>- `sqlserver-se` (Bring Your Own Media)<br>- `sqlserver-dev-ee` |
| `EngineVersion` | string | yes | length 1..60; pattern `^[a-z0-9_.-]{1,60}$` | The name of your custom engine version (CEV).<br>For RDS Custom for Oracle, the name format is `19.*customized_string*`. For example, a valid CEV name is `19.my_cev1`.<br>For RDS Custom for SQL Server and RDS for SQL Server `sqlserver-dev-ee`, the name format is `*major_engine_version*.*minor_engine_version*.*customized_string*`. For example, a valid CEV name is `16.00.4215.2.my_cev1`.<br>For RDS for SQL Server Bring Your Own Media (`sqlserver-ee`, `sqlserver-se`), specify the RDS engine version that you want to use. For example, `16.00.4175.1.v1`.<br>The CEV name is unique per customer per Amazon Web Services Regions. |
| `DatabaseInstallationFilesS3BucketName` | string | no | length 3..63; pattern `.*` | The name of an Amazon S3 bucket that contains database installation files for your CEV. For example, a valid bucket name is `my-custom-installation-files`. |
| `DatabaseInstallationFilesS3Prefix` | string | no | length 1..255; pattern `.*` | The Amazon S3 directory that contains the database installation files for your CEV. For example, a valid bucket name is `123456789012/cev1`. If this setting isn't specified, no prefix is assumed. |
| `DatabaseInstallationFiles` | list<string> | no |  | The database installation files (ISO and EXE) uploaded to Amazon S3 for your database engine version to import to Amazon RDS.<br>For RDS for SQL Server Bring Your Own Media (`sqlserver-ee`, `sqlserver-se`), provide the SQL Server RTM ISO file once per major version and edition combination. Minor versions reuse the same file. |
| `ImageId` | string | no | length 1..255; pattern `.*` | The ID of the Amazon Machine Image (AMI). For RDS Custom for SQL Server, an AMI ID is required to create a CEV. For RDS Custom for Oracle, the default is the most recent AMI available, but you can specify an AMI ID that was used in a different Oracle CEV. Find the AMIs used by your CEVs by calling the [DescribeDBEngineVersions](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBEngineVersions.html) operation. |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for an encrypted CEV. A symmetric encryption KMS key is required for RDS Custom, but optional for Amazon RDS.<br>If you have an existing symmetric encryption KMS key in your account, you can use it with RDS Custom. No further action is necessary. If you don't already have a symmetric encryption KMS key in your account, follow the instructions in [Creating a symmetric encryption KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html#create-symmetric-cmk) in the Amazon Web Services Key Management Service Developer Guide.<br>You can choose the same symmetric encryption key when you create a CEV and a DB instance, or choose different keys. |
| `SourceCustomDbEngineVersionIdentifier` | string | no | length 1..255; pattern `.*` | The ARN of a CEV to use as a source for creating a new CEV. You can specify a different Amazon Machine Imagine (AMI) by using either `Source` or `UseAwsProvidedLatestImage`. You can't specify a different JSON manifest when you specify `SourceCustomDbEngineVersionIdentifier`. |
| `UseAwsProvidedLatestImage` | boolean | no |  | Specifies whether to use the latest service-provided Amazon Machine Image (AMI) for the CEV. If you specify `UseAwsProvidedLatestImage`, you can't also specify `ImageId`. |
| `Description` | string | no | length 1..1000; pattern `.*` | An optional description of your CEV. |
| `Manifest` | string | no | length 1..51000; pattern `^[\s\S]*$` | The CEV manifest, which is a JSON document that describes the installation .zip files stored in Amazon S3. Specify the name/value pairs in a file or a quoted string. RDS Custom applies the patches in the order in which they are listed.<br>The following JSON fields are valid:<br>MediaImportTemplateVersion<br>Version of the CEV manifest. The date is in the format `YYYY-MM-DD`.<br>databaseInstallationFileNames<br>Ordered list of installation files for the CEV.<br>opatchFileNames<br>Ordered list of OPatch installers used for the Oracle DB engine.<br>psuRuPatchFileNames<br>The PSU and RU patches for this CEV.<br>OtherPatchFileNames<br>The patches that are not in the list of PSU and RU patches. Amazon RDS applies these patches after applying the PSU and RU patches.<br>For more information, see [Creating the CEV manifest](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.html#custom-cev.preparing.manifest) in the Amazon RDS User Guide. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`DBEngineVersion`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Engine` | string |  | The name of the database engine. |
| `MajorEngineVersion` | string |  | The major engine version of the CEV. |
| `EngineVersion` | string |  | The version number of the database engine. |
| `DatabaseInstallationFilesS3BucketName` | string |  | The name of the Amazon S3 bucket that contains your database installation files. |
| `DatabaseInstallationFilesS3Prefix` | string |  | The Amazon S3 directory that contains the database installation files. If not specified, then no prefix is assumed. |
| `DatabaseInstallationFiles` | list<string> |  | The database installation files (ISO and EXE) that were uploaded to Amazon S3 and used to import the database engine version to Amazon RDS. Returned for RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`) created from customer-supplied installation media. |
| `CustomDBEngineVersionManifest` | string | length 1..51000; pattern `^[\s\S]*$` | JSON string that lists the installation files and parameters that RDS Custom uses to create a custom engine version (CEV). RDS Custom applies the patches in the order in which they're listed in the manifest. You can set the Oracle home, Oracle base, and UNIX/Linux user and group using the installation parameters. For more information, see [JSON fields in the CEV manifest](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.preparing.html#custom-cev.preparing.manifest.fields) in the Amazon RDS User Guide. |
| `DBParameterGroupFamily` | string |  | The name of the DB parameter group family for the database engine. |
| `DBEngineDescription` | string |  | The description of the database engine. |
| `DBEngineVersionArn` | string |  | The ARN of the custom engine version. |
| `DBEngineVersionDescription` | string |  | The description of the database engine version. |
| `DefaultCharacterSet` | [CharacterSet](shapes-1.md#characterset) |  | The default character set for new instances of this engine version, if the `CharacterSetName` parameter of the CreateDBInstance API isn't specified. |
| `FailureReason` | string |  | The reason that the custom engine version creation failed with an `incompatible-installation-media` status. Applicable to RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`). |
| `Image` | [CustomDBEngineVersionAMI](shapes-1.md#customdbengineversionami) |  | The EC2 image |
| `DBEngineMediaType` | string |  | The source of the installation media for this engine version. A value of `Customer Provided` indicates that the engine version was created from customer-supplied installation media using `CreateCustomDBEngineVersion`. Applicable to RDS Custom for SQL Server and to RDS for SQL Server engine versions (`sqlserver-ee` and `sqlserver-se` with the `bring-your-own-media` license model, and `sqlserver-dev-ee`). |
| `KMSKeyId` | string |  | The Amazon Web Services KMS key identifier for an encrypted CEV. This parameter is required for RDS Custom, but optional for Amazon RDS. |
| `CreateTime` | timestamp |  | The creation time of the DB engine version. |
| `SupportedCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by this engine for the `CharacterSetName` parameter of the `CreateDBInstance` operation. |
| `SupportedNcharCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by the Oracle DB engine for the `NcharCharacterSetName` parameter of the `CreateDBInstance` operation. |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-3.md#upgradetarget)> |  | A list of engine versions that this database engine version can be upgraded to. |
| `SupportedTimezones` | list<[Timezone](shapes-3.md#timezone)> |  | A list of the time zones supported by this engine for the `Timezone` parameter of the `CreateDBInstance` action. |
| `ExportableLogTypes` | list<string> |  | The types of logs that the database engine has available for export to CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean |  | Indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs. |
| `SupportsReadReplica` | boolean |  | Indicates whether the database engine version supports read replicas. |
| `SupportedEngineModes` | list<string> |  | A list of the supported DB engine modes. |
| `SupportedFeatureNames` | list<string> |  | A list of features supported by the DB engine.<br>The supported features vary by DB engine and DB engine version.<br>To determine the supported features for a specific DB engine and DB engine version using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine <engine_name> --engine-version <engine_version>`<br>For example, to determine the supported features for RDS for PostgreSQL version 13.3 using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --engine-version 13.3`<br>The supported features are listed under `SupportedFeatureNames` in the output. |
| `Status` | string |  | The status of the DB engine version, either `available` or `deprecated`. |
| `SupportsParallelQuery` | boolean |  | Indicates whether you can use Aurora parallel query with a specific DB engine version. |
| `SupportsGlobalDatabases` | boolean |  | Indicates whether you can use Aurora global databases with a specific DB engine version. |
| `TagList` | list<[Tag](shapes-3.md#tag)> |  |  |
| `SupportsBabelfish` | boolean |  | Indicates whether the engine version supports Babelfish for Aurora PostgreSQL. |
| `SupportsLimitlessDatabase` | boolean |  | Indicates whether the DB engine version supports Aurora Limitless Database. |
| `SupportsCertificateRotationWithoutRestart` | boolean |  | Indicates whether the engine version supports rotating the server certificate without rebooting the DB instance. |
| `SupportedCACertificateIdentifiers` | list<string> |  | A list of the supported CA certificate identifiers.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `SupportsLocalWriteForwarding` | boolean |  | Indicates whether the DB engine version supports forwarding write operations from reader DB instances to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `SupportsIntegrations` | boolean |  | Indicates whether the DB engine version supports zero-ETL integrations with Amazon Redshift. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-2.md#serverlessv2featuressupport) |  | Specifies any Aurora Serverless v2 properties or limits that differ between Aurora engine versions. You can test the values of this attribute when deciding which Aurora version to use in a new or upgraded DB cluster. You can also retrieve the version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features. |

Errors: [`CreateCustomDBEngineVersionFault`](shapes-1.md#createcustomdbengineversionfault), [`CustomDBEngineVersionAlreadyExistsFault`](shapes-1.md#customdbengineversionalreadyexistsfault), [`CustomDBEngineVersionNotFoundFault`](shapes-1.md#customdbengineversionnotfoundfault), [`CustomDBEngineVersionQuotaExceededFault`](shapes-1.md#customdbengineversionquotaexceededfault), [`Ec2ImagePropertiesNotSupportedFault`](shapes-1.md#ec2imagepropertiesnotsupportedfault), [`InvalidCustomDBEngineVersionStateFault`](shapes-2.md#invalidcustomdbengineversionstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

### `CreateDBCapacityReservation`

- Creates a DB capacity reservation. A DB capacity reservation reserves compute and memory capacity for DB instances of one DB instance class and one database engine. Amazon RDS reserves that capacity in each Availability Zone that you specify.<br>Amazon RDS reserves the same amount of capacity in every Availability Zone in the request. You set that amount with `CapacityPerAvailabilityZone`, and you set the Availability Zones with `AvailabilityZones`. The total reserved capacity is `CapacityPerAvailabilityZone` multiplied by the number of Availability Zones.<br>Specify `StartDate` and `CommitmentDuration` together to create a future-dated reservation. A future-dated reservation reserves capacity for a period that starts later. Amazon RDS holds that capacity for the length of the commitment.<br>A future-dated reservation has the following additional constraints:<br>- `DBInstanceClass` must be a `db.c`, `db.m`, `db.r`, `db.t`, or `db.x` DB instance class. The letter after `db.` gives the DB instance class family. For example, `db.x2g.xlarge` qualifies, and `db.z1d.xlarge` doesn't.<br>- If `DBInstanceClass` is a `db.m` or `db.r` DB instance class, it must be from generation 7 or later. The digit after the family letter gives the generation. For example, `db.m7g.xlarge` qualifies, and `db.m5.xlarge` doesn't. A `db.c`, `db.t`, or `db.x` DB instance class has no generation requirement.<br>- The reserved capacity must total at least 32 vCPUs in each Availability Zone. Multiply `CapacityPerAvailabilityZone` by the number of vCPUs of the DB instance class. The product must be 32 or more.<br>- `CommitmentDuration` must be at least 14 days. For a `db.x` DB instance class, it must be at least 84 days.<br>- `StartDate` must be from 5 to 120 days in the future.<br>Therefore, a DB instance class with 2 vCPUs needs a `CapacityPerAvailabilityZone` of 16 or more, a class with 4 vCPUs needs 8 or more, a class with 8 vCPUs needs 4 or more, and a class with 16 vCPUs needs 2 or more. For the number of vCPUs of each DB instance class, see [DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Note:<br>You can't modify a future-dated reservation before it starts. You can't cancel a future-dated reservation in the `scheduled` state. You can't cancel a reservation in the `active` state during its capacity commitment. Therefore, you can't cancel a future-dated reservation from the time that Amazon RDS schedules it until the commitment ends.
- HTTP: `POST /` with `Action=CreateDBCapacityReservation`
- CLI: `aws rds create-db-capacity-reservation`
- boto3: `create_db_capacity_reservation` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBCapacityReservation`

Request (`CreateDBCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBCapacityReservationName` | string | yes | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The name of the DB capacity reservation. This name must be unique for your Amazon Web Services account in the Amazon Web Services Region.<br>Constraints:<br>- Must contain from 1 to 63 lowercase letters, digits, or hyphens.<br>- First character must be a lowercase letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>- Can't contain more than 16 groups of characters separated by hyphens.<br>- Can't begin with `dbcr-`. |
| `DBInstanceClass` | string | yes | length 5..30; pattern `^db\.[0-9a-z]{2,6}\.[0-9a-z\.]{4,20}$` | The compute and memory capacity to reserve, for example `db.m5.large`. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Must be a DB instance class that the specified `Engine` supports.<br>- For RDS for Oracle with `LicenseModel` set to `license-included`, some DB instance classes aren't supported. Either choose a supported DB instance class, or set `LicenseModel` to `bring-your-own-license`. |
| `Engine` | string | yes |  | The database engine to reserve capacity for.<br>Valid Values: `aurora-mysql` \| `aurora-postgresql` \| `mysql` \| `postgres` \| `mariadb` \| `oracle-ee` \| `oracle-ee-cdb` \| `oracle-se2` \| `oracle-se2-cdb` \| `sqlserver-ee` \| `sqlserver-se` \| `sqlserver-web` \| `sqlserver-ex` \| `sqlserver-dev-ee` \| `sqlserver-dev-se` \| `db2-ae` \| `db2-ce` \| `db2-se`<br>Note:<br>The Developer Edition engines `sqlserver-dev-ee` and `sqlserver-dev-se` support no Multi-AZ DB instance and no read replica. Therefore, a reservation for either engine serves Single-AZ DB instances only. |
| `CapacityPerAvailabilityZone` | integer | yes |  | The number of DB instances to reserve in each Availability Zone that you list in `AvailabilityZones`. Amazon RDS reserves this number of DB instances in every listed Availability Zone.<br>A Single-AZ DB instance uses one unit of reserved capacity, in one Availability Zone. A Multi-AZ DB instance is one DB instance, and it uses one unit of reserved capacity in each of two Availability Zones. Therefore, a Multi-AZ DB instance uses two units in total. A read replica uses one unit of reserved capacity, in the same way as any other DB instance.<br>Amazon RDS reserves capacity in each Availability Zone separately. Reserved capacity in one Availability Zone can't serve a DB instance in another Availability Zone. A request for a DB instance fails when the Availability Zone of the DB instance has no available capacity.<br>Therefore, set this value to the number of DB instances that you want to run at the same time in one Availability Zone. Don't set it to the number that you want in total.<br>This value multiplied by the number of Availability Zones counts against the DB instances quota for your Amazon Web Services account in the Amazon Web Services Region. Your existing DB instances, and the unused capacity of your other reservations, count against the same quota.<br>To find the value of the DB instances quota, see [Quotas and constraints for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Limits.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Minimum 1. |
| `AvailabilityZones` | list<string> | yes |  | A list of Availability Zones for the reservation.<br>You can't change the Availability Zones of a reservation after you create it. Reserved capacity in an Availability Zone that no DB instance uses stays unused.<br>Constraints:<br>- Must specify one or more Availability Zones.<br>- Each Availability Zone can appear only once.<br>- Each Availability Zone must be in the Amazon Web Services Region of the request.<br>- Each Availability Zone must have capacity for the requested DB instance class.<br>- Must include two or more Availability Zones to use the reservation for a Multi-AZ DB instance.<br>- A DB instance can use reserved capacity only in an Availability Zone that its DB subnet group covers.<br>Example: `us-east-1a` |
| `EndDate` | timestamp | no |  | The date and time when the reservation expires, in Universal Coordinated Time (UTC). If you don't specify a value, the reservation doesn't expire.<br>To change the expiration of an existing reservation, use `ModifyDBCapacityReservation`. That operation takes `EndDateType` along with `EndDate`.<br>Constraints:<br>- Must be a date and time in the future.<br>- For a future-dated reservation, must be at or after `StartDate` plus `CommitmentDuration`. For example, a reservation that starts on 2026-12-01 with a 30-day commitment can't expire before 2026-12-31. To reserve capacity for one calendar month, set `CommitmentDuration` to 30 days or fewer, not to the length of the month.<br>Example: `2026-12-31T23:59:59Z` |
| `StartDate` | timestamp | no |  | The date and time when the reservation starts, in Universal Coordinated Time (UTC). Specify this parameter to create a future-dated reservation. If you don't specify a value, the reservation starts immediately.<br>A reservation that starts later always carries a capacity commitment. Therefore, a request that specifies `StartDate` must also meet every constraint of a future-dated reservation, including the minimum reserved capacity in each Availability Zone.<br>Constraints:<br>- Must be from 5 to 120 days in the future.<br>- You must also specify `CommitmentDuration`.<br>Example: `2026-12-01T00:00:00Z` |
| `CommitmentDuration` | long | no |  | The length of the capacity commitment that you request for a future-dated reservation, in seconds. Amazon RDS measures this length from `StartDate`.<br>Note:<br>Amazon RDS can grant a shorter capacity commitment than you request. Therefore, read `CommitmentEndDate` in `CommitmentInfo` for the commitment that Amazon RDS granted.<br>The commitment doesn't end the reservation. Specify `EndDate` to set an expiration date. You can't cancel a reservation in the `active` state during the commitment.<br>Constraints:<br>- Minimum 1209600, which is 14 days. For a `db.x` DB instance class, such as `db.x2g.xlarge`, the minimum is 7257600, which is 84 days.<br>- Must be less than 315576000, which is 10 years.<br>- You must also specify `StartDate`.<br>Example: `2592000` |
| `LicenseModel` | string | no |  | The license model to reserve capacity for. Specify this parameter only for RDS for Microsoft SQL Server Enterprise Edition, Standard Edition, and Developer Edition, for RDS for Oracle, or for RDS for Db2 Standard Edition and Advanced Edition. Amazon RDS rejects the request for any other engine. This includes Amazon Aurora, the Web and Express editions of RDS for Microsoft SQL Server, and RDS for Db2 Community Edition.<br>Valid Values:<br>- RDS for Microsoft SQL Server Enterprise Edition and Standard Edition - `license-included \| bring-your-own-media`<br>- RDS for Microsoft SQL Server Developer Edition - `bring-your-own-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for Db2 Standard Edition and Advanced Edition - `bring-your-own-license \| marketplace-license`<br>A DB instance launches into the reservation only when the license model of the DB instance matches the license model of the reservation. For a reservation that holds no license model, Amazon RDS applies no license model check at launch.<br>For RDS for Microsoft SQL Server Enterprise Edition and Standard Edition, if you don't specify a value, Amazon RDS uses `license-included`.<br>For RDS for Microsoft SQL Server Developer Edition, if you don't specify a value, Amazon RDS uses `bring-your-own-license`. That is the only license model that these engines accept, and Amazon RDS rejects any other value.<br>For RDS for Oracle, if you don't specify a value, Amazon RDS uses the only orderable license model for the DB instance class. If more than one license model is orderable, you must specify one.<br>For RDS for Db2 Standard Edition and Advanced Edition, if you don't specify a value, Amazon RDS uses `bring-your-own-license`. To reserve capacity for Db2 DB instances that you license through Amazon Web Services Marketplace, specify `marketplace-license`.<br>Note:<br>For RDS for Oracle, the license models that you can reserve depend on the engine and the DB instance class. RDS for Oracle Enterprise Edition doesn't support `license-included`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB capacity reservation. |

Response (`CreateDBCapacityReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCapacityReservation` | [DBCapacityReservation](shapes-3.md#dbcapacityreservation) |  | Contains the details of the newly created DB capacity reservation. |

Errors: [`DBCapacityReservationAlreadyExistsFault`](shapes-1.md#dbcapacityreservationalreadyexistsfault), [`DBCapacityReservationUnsupportedFault`](shapes-1.md#dbcapacityreservationunsupportedfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault)

Example from the model (`smithy.api#examples` of `CreateDBCapacityReservation`, lines 4614-4650 of the model file, verbatim): To create a DB capacity reservation in two Availability Zones

```json
          {
            "title": "To create a DB capacity reservation in two Availability Zones",
            "documentation": "The following example reserves capacity for two db.m5.large RDS for MySQL DB instances in each of two Availability Zones. Amazon RDS reserves the same capacity in every Availability Zone in the request. The total reserved capacity is four units. Four units serve four Single-AZ DB instances, or two Multi-AZ DB instances, because a Multi-AZ DB instance uses one unit in each of two Availability Zones.",
            "input": {
              "DBCapacityReservationName": "my-mysql-reservation",
              "DBInstanceClass": "db.m5.large",
              "Engine": "mysql",
              "CapacityPerAvailabilityZone": 2,
              "AvailabilityZones": [
                "us-east-1a",
                "us-east-1b"
              ]
            },
            "output": {
              "DBCapacityReservation": {
                "DBCapacityReservationName": "my-mysql-reservation",
                "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                "DBCapacityReservationArn": "arn:aws:rds:us-east-1:123456789012:db-capacity-reservation:dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                "DBInstanceClass": "db.m5.large",
                "Engine": "mysql",
                "ReservedCapacityPerAvailabilityZone": 2,
                "AvailableCapacityPerAvailabilityZoneList": [
                  {
                    "AvailabilityZone": "us-east-1a",
                    "AvailableCapacity": 2
                  },
                  {
                    "AvailabilityZone": "us-east-1b",
                    "AvailableCapacity": 2
                  }
                ],
                "State": "active",
                "CreateDate": "2026-09-10T18:22:41.612Z",
                "TagList": []
              }
            }
          }
```

### `CreateDBCluster`

- Creates a new Amazon Aurora DB cluster or Multi-AZ DB cluster.<br>If you create an Aurora DB cluster, the request creates an empty cluster. You must explicitly create the writer instance for your DB cluster using the [CreateDBInstance](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBInstance.html) operation. If you create a Multi-AZ DB cluster, the request creates a writer and two reader DB instances for you, each in a different Availability Zone.<br>You can use the `ReplicationSourceIdentifier` parameter to create an Amazon Aurora DB cluster as a read replica of another DB cluster or Amazon RDS for MySQL or PostgreSQL DB instance. For more information about Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>You can also use the `ReplicationSourceIdentifier` parameter to create a Multi-AZ DB cluster read replica with an RDS for MySQL or PostgreSQL DB instance as the source. For more information about Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.<br>You can use the `WithExpressConfiguration` parameter to create an Aurora DB Cluster with express configuration and create cluster in seconds. Express configuration provides a cluster with a writer instance and feature specific values set to all other input parameters of this API.<br>To create an Aurora PostgreSQL DB cluster without VPC networking, see `EnableVPCNetworking`.<br>You can use the `AssociatedRoles` parameter to associate one or more Amazon Web Services Identity and Access Management (IAM) roles with an Aurora DB cluster. Each associated role lets the DB cluster access other Amazon Web Services on your behalf, such as Amazon S3 for data import and export, or Amazon Web Services Lambda for invoking functions.
- HTTP: `POST /` with `Action=CreateDBCluster`
- CLI: `aws rds create-db-cluster`
- boto3: `create_db_cluster` (client `rds`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `iam:PassRole`

Request (`CreateDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | A list of Availability Zones (AZs) where you specifically want to create DB instances in the DB cluster.<br>For the first three DB instances that you create, RDS distributes each DB instance to a different AZ that you specify. For additional DB instances that you create, RDS randomly distributes them to the AZs that you specified. For example, if you create a DB cluster with one writer instance and three reader instances, RDS might distribute the writer instance to AZ 1, the first reader instance to AZ 2, the second reader instance to AZ 3, and the third reader instance to either AZ 1, AZ 2, or AZ 3.<br>For more information, see [Availability Zones](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.RegionsAndAvailabilityZones.html#Concepts.RegionsAndAvailabilityZones.AvailabilityZones) and [High availability for Aurora DB instances](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html#Concepts.AuroraHighAvailability.Instances) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters only<br>Constraints:<br>- Can't specify more than three AZs. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Default: `1`<br>Constraints:<br>- Must be a value from 1 to 35. |
| `CharacterSetName` | string | no |  | The name of the character set (`CharacterSet`) to associate the DB cluster with.<br>Valid for Cluster Type: Aurora DB clusters only |
| `DatabaseName` | string | no |  | The name for your database of up to 64 alphanumeric characters. A database named `postgres` is always created. If this parameter is specified, an additional database with this name is created.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `DBClusterIdentifier` | string | yes |  | The identifier for this DB cluster. This parameter is stored as a lowercase string.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must contain from 1 to 63 (for Aurora DB clusters) or 1 to 52 (for Multi-AZ DB clusters) letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1` |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with this DB cluster. If you don't specify a value, then the default DB cluster parameter group for the specified DB engine and version is used.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- If supplied, must match the name of an existing DB cluster parameter group. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB cluster.<br>Valid only for DB clusters inside a VPC. Don't specify it when you set `EnableVPCNetworking` to `false`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with this DB cluster.<br>This setting is required to create a Multi-AZ DB cluster.<br>Valid only for DB clusters inside a VPC. Don't specify it when you set `EnableVPCNetworking` to `false`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `Engine` | string | yes |  | The database engine to use for this DB cluster.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `mysql`<br>- `postgres`<br>- `neptune` - For information about using Amazon Neptune, see the [Amazon Neptune User Guide](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html). |
| `EngineVersion` | string | no |  | The version number of the database engine to use.<br>To list all of the available engine versions for Aurora MySQL version 2 (5.7-compatible) and version 3 (MySQL 8.0-compatible), use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-mysql --query "DBEngineVersions[].EngineVersion"`<br>You can supply either `5.7` or `8.0` to use the default engine version for Aurora MySQL version 2 or version 3, respectively.<br>To list all of the available engine versions for Aurora PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-postgresql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for MySQL, use the following command:<br>`aws rds describe-db-engine-versions --engine mysql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --query "DBEngineVersions[].EngineVersion"`<br>For information about a specific engine, see the following topics:<br>- Aurora MySQL - see [Database engine updates for Amazon Aurora MySQL](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Updates.html) in the Amazon Aurora User Guide.<br>- Aurora PostgreSQL - see [Amazon Aurora PostgreSQL releases and engine versions](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Updates.20180305.html) in the Amazon Aurora User Guide.<br>- RDS for MySQL - see [Amazon RDS for MySQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MySQL.html#MySQL.Concepts.VersionMgmt) in the Amazon RDS User Guide.<br>- RDS for PostgreSQL - see [Amazon RDS for PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_PostgreSQL.html#PostgreSQL.Concepts) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `Port` | integer | no |  | The port number on which the instances in the DB cluster accept connections.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `1150-65535`<br>Default:<br>- RDS for MySQL and Aurora MySQL - `3306`<br>- RDS for PostgreSQL and Aurora PostgreSQL - `5432` |
| `MasterUsername` | string | no |  | The name of the master user for the DB cluster.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must be 1 to 16 letters or numbers.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no | sensitive | The password for the master database user.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must contain from 8 to 41 characters.<br>- Can contain any printable ASCII character except "/", """, or "@".<br>- Can't be specified if `ManageMasterUserPassword` is turned on. |
| `OptionGroupName` | string | no |  | The option group to associate the DB cluster with.<br>DB clusters are associated with a default option group that can't be modified. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled using the `BackupRetentionPeriod` parameter.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To view the time blocks available, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.Backups.BackupWindow) in the Amazon Aurora User Guide.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week. To see the time blocks available, see [Adjusting the Preferred DB Cluster Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_UpgradeDBInstance.Maintenance.html#AdjustingTheMaintenanceWindow.Aurora) in the Amazon Aurora User Guide.<br>Constraints:<br>- Must be in the format `ddd:hh24:mi-ddd:hh24:mi`.<br>- Days must be one of `Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must be at least 30 minutes. |
| `ReplicationSourceIdentifier` | string | no |  | The Amazon Resource Name (ARN) of the source DB instance or DB cluster if this DB cluster is created as a read replica.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | Tags to assign to the DB cluster.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster is encrypted.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>When a KMS key isn't specified in `KmsKeyId`:<br>- If `ReplicationSourceIdentifier` identifies an encrypted source, then Amazon RDS uses the KMS key used to encrypt the source. Otherwise, Amazon RDS uses your default KMS key.<br>- If the `StorageEncrypted` parameter is enabled and `ReplicationSourceIdentifier` isn't specified, then Amazon RDS uses your default KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>If you create a read replica of an encrypted DB cluster in another Amazon Web Services Region, make sure to set `KmsKeyId` to a KMS key identifier that is valid in the destination Amazon Web Services Region. This KMS key is used to encrypt the read replica in that Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `PreSignedUrl` | string | no | sensitive | When you are replicating a DB cluster from one Amazon Web Services GovCloud (US) Region to another, an URL that contains a Signature Version 4 signed request for the `CreateDBCluster` operation to be called in the source Amazon Web Services Region where the DB cluster is replicated from. Specify `PreSignedUrl` only when you are performing cross-Region replication from an encrypted DB cluster.<br>The presigned URL must be a valid request for the `CreateDBCluster` API operation that can run in the source Amazon Web Services Region that contains the encrypted DB cluster to copy.<br>The presigned URL request must contain the following parameter values:<br>- `KmsKeyId` - The KMS key identifier for the KMS key to use to encrypt the copy of the DB cluster in the destination Amazon Web Services Region. This should refer to the same KMS key for both the `CreateDBCluster` operation that is called in the destination Amazon Web Services Region, and the operation contained in the presigned URL.<br>- `DestinationRegion` - The name of the Amazon Web Services Region that Aurora read replica will be created in.<br>- `ReplicationSourceIdentifier` - The DB cluster identifier for the encrypted DB cluster to be copied. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are copying an encrypted DB cluster from the us-west-2 Amazon Web Services Region, then your `ReplicationSourceIdentifier` would look like Example: `arn:aws:rds:us-west-2:123456789012:cluster:aurora-cluster1`.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters only |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon Aurora User Guide or [IAM database authentication for MariaDB, MySQL, and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. To disable backtracking, set this value to `0`.<br>Valid for Cluster Type: Aurora MySQL DB clusters only<br>Default: `0`<br>Constraints:<br>- If specified, this value must be set to a number from 0 to 259,200 (72 hours). |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of log types that need to be enabled for exporting to CloudWatch Logs.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>The following values are valid for each DB engine:<br>- Aurora MySQL - `audit \| error \| general \| instance \| slowquery \| iam-db-auth-error`<br>- Aurora PostgreSQL - `instance \| postgresql \| iam-db-auth-error`<br>- RDS for MySQL - `error \| general \| slowquery \| iam-db-auth-error`<br>- RDS for PostgreSQL - `postgresql \| upgrade \| iam-db-auth-error`<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide. |
| `EngineMode` | string | no |  | The DB engine mode of the DB cluster, either `provisioned` or `serverless`.<br>The `serverless` engine mode only applies for Aurora Serverless v1 DB clusters. Aurora Serverless v2 DB clusters use the `provisioned` engine mode.<br>For information about limitations and requirements for Serverless DB clusters, see the following sections in the Amazon Aurora User Guide:<br>- [Limitations of Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.html#aurora-serverless.limitations)<br>- [Requirements for Aurora Serverless v2](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.requirements.html)<br>Valid for Cluster Type: Aurora DB clusters only |
| `ScalingConfiguration` | [ScalingConfiguration](shapes-2.md#scalingconfiguration) | no |  | For DB clusters in `serverless` DB engine mode, the scaling properties of the DB cluster.<br>Valid for Cluster Type: Aurora DB clusters only |
| `RdsCustomClusterConfiguration` | [RdsCustomClusterConfiguration](shapes-2.md#rdscustomclusterconfiguration) | no |  | Reserved for future use. |
| `DBClusterInstanceClass` | string | no |  | The compute and memory capacity of each DB instance in the Multi-AZ DB cluster, for example `db.m6gd.xlarge`. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines.<br>For the full list of DB instance classes and availability for your engine, see [DB instance class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>This setting is required to create a Multi-AZ DB cluster.<br>Valid for Cluster Type: Multi-AZ DB clusters only |
| `AllocatedStorage` | integer | no |  | The amount of storage in gibibytes (GiB) to allocate to each DB instance in the Multi-AZ DB cluster.<br>Valid for Cluster Type: Multi-AZ DB clusters only<br>This setting is required to create a Multi-AZ DB cluster. |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Aurora DB clusters, see [Storage configurations for Amazon Aurora DB clusters](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html#aurora-storage-type). For information on storage types for Multi-AZ DB clusters, see [Settings for creating Multi-AZ DB clusters](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/create-multi-az-db-cluster.html#create-multi-az-db-cluster-settings).<br>This setting is required to create a Multi-AZ DB cluster.<br>When specified for a Multi-AZ DB cluster, a value for the `Iops` parameter is required.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values:<br>- Aurora DB clusters - `aurora \| aurora-iopt1`<br>- Multi-AZ DB clusters - `io1 \| io2 \| gp3`<br>Default:<br>- Aurora DB clusters - `aurora`<br>- Multi-AZ DB clusters - `io1`<br>Note:<br>When you create an Aurora DB cluster with the storage type set to `aurora-iopt1`, the storage type is returned in the response. The storage type isn't returned when you set it to `aurora`. |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for each DB instance in the Multi-AZ DB cluster.<br>For information about valid IOPS values, see [Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide.<br>This setting is required to create a Multi-AZ DB cluster.<br>Valid for Cluster Type: Multi-AZ DB clusters only<br>Constraints:<br>- Must be a multiple between .5 and 50 of the storage amount for the DB cluster. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB cluster is publicly accessible.<br>Valid for Cluster Type: Multi-AZ DB clusters only<br>When the DB cluster is publicly accessible and you connect from outside of the DB cluster's virtual private cloud (VPC), its domain name system (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB cluster, the endpoint resolves to the private IP address. Access to the DB cluster is controlled by its security group settings.<br>When the DB cluster isn't publicly accessible, it is an internal DB cluster with a DNS name that resolves to a private IP address.<br>The default behavior when `PubliclyAccessible` is not specified depends on whether a `DBSubnetGroup` is specified.<br>If `DBSubnetGroup` isn't specified, `PubliclyAccessible` defaults to `true`.<br>If `DBSubnetGroup` is specified, `PubliclyAccessible` defaults to `false` unless the value of `DBSubnetGroup` is `default`, in which case `PubliclyAccessible` defaults to `true`.<br>If `PubliclyAccessible` is true and the VPC that the `DBSubnetGroup` is in doesn't have an internet gateway attached to it, Amazon RDS returns an error. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether minor engine upgrades are applied automatically to the DB cluster during the maintenance window. By default, minor engine upgrades are applied automatically.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB cluster.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The global cluster ID of an Aurora cluster that becomes the primary cluster in the new global database cluster.<br>Valid for Cluster Type: Aurora DB clusters only |
| `EnableHttpEndpoint` | boolean | no |  | Specifies whether to enable the HTTP endpoint for the DB cluster. By default, the HTTP endpoint isn't enabled.<br>When enabled, the HTTP endpoint provides a connectionless web service API (RDS Data API) for running SQL queries on the DB cluster. You can also query your database from inside the RDS console with the RDS query editor.<br>For more information, see [Using RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters only |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy them.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `Domain` | string | no |  | The Active Directory directory ID to create the DB cluster in.<br>For Amazon Aurora DB clusters, Amazon RDS can use Kerberos authentication to authenticate users that connect to the DB cluster.<br>For more information, see [Kerberos authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/kerberos-authentication.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters only |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>Valid for Cluster Type: Aurora DB clusters only |
| `EnableGlobalWriteForwarding` | boolean | no |  | Specifies whether to enable this DB cluster to forward write operations to the primary cluster of a global cluster (Aurora global database). By default, write operations are not allowed on Aurora DB clusters that are secondary clusters in an Aurora global database.<br>You can set this value only on Aurora DB clusters that are members of an Aurora global database. With this parameter enabled, a secondary cluster can forward writes to the current primary cluster, and the resulting changes are replicated back to this cluster. For the primary DB cluster of an Aurora global database, this value is used immediately if the primary is demoted by a global cluster API operation, but it does nothing until then.<br>Valid for Cluster Type: Aurora DB clusters only |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>Don't specify it when you set `EnableVPCNetworking` to `false`.<br>Valid for Cluster Type: Aurora DB clusters only<br>Valid Values: `IPV4 \| DUAL` |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-2.md#serverlessv2scalingconfiguration) | no |  |  |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB cluster. To turn off collecting Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, also set `MonitoringInterval` to a value other than `0`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. An example is `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, see [Setting up and enabling Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.OS.html#USER_Monitoring.OS.Enabling) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than `0`, supply a `MonitoringRoleArn` value.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | The mode of Database Insights to enable for the DB cluster.<br>If you set this value to `advanced`, you must also set the `EnablePerformanceInsights` parameter to `true` and the `PerformanceInsightsRetentionPeriod` parameter to 465.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to turn on Performance Insights for the DB cluster.<br>For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS issues an error. |
| `EnableLimitlessDatabase` | boolean | no |  | Specifies whether to enable Aurora Limitless Database. You must enable Aurora Limitless Database to create a DB shard group.<br>Valid for: Aurora DB clusters only<br>Note:<br>This setting is no longer used. Instead use the `ClusterScalabilityType` setting. |
| `ClusterScalabilityType` | [ClusterScalabilityType](shapes-1.md#clusterscalabilitytype) | no |  | Specifies the scalability mode of the Aurora DB cluster. When set to `limitless`, the cluster operates as an Aurora Limitless Database. When set to `standard` (the default), the cluster uses normal DB instance creation.<br>Valid for: Aurora DB clusters only<br>Note:<br>You can't modify this setting after you create the DB cluster. |
| `DBSystemId` | string | no |  | Reserved for future use. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `EnableLocalWriteForwarding` | boolean | no |  | Specifies whether read replicas can forward write operations to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB cluster's server certificate.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Multi-AZ DB clusters |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB cluster.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB cluster into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, creating the DB cluster will fail if the DB major version is past its end of standard support date.<br>You can use this setting to enroll your DB cluster into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB cluster past the end of standard support for that engine version. For more information, see the following sections:<br>- Amazon Aurora - [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide<br>- Amazon RDS - [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster.<br>Valid Values:<br>- `cluster-auto-backup` - The DB cluster's automated backup. |
| `MasterUserAuthenticationType` | [MasterUserAuthenticationType](shapes-2.md#masteruserauthenticationtype) | no |  | Specifies the authentication type for the master user. With IAM master user authentication, you can configure the master DB user with IAM database authentication when you create a DB cluster.<br>You can specify one of the following values:<br>- `password` - Use standard database authentication with a password.<br>- `iam-db-auth` - Use IAM database authentication for the master user.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>This option is only valid for RDS for PostgreSQL and Aurora PostgreSQL engines. |
| `EnableVPCNetworking` | boolean | no |  | Specifies whether VPC networking is enabled for the DB cluster. Set to `false` to create a DB cluster without VPC networking.<br>A DB cluster without VPC networking needs an internet access gateway and IAM database authentication. Set `EnableInternetAccessGateway` and `EnableIAMDatabaseAuthentication` to `true`, and set `MasterUserAuthenticationType` to `iam-db-auth`.<br>Default: `true`. With `WithExpressConfiguration`, the default is `false`.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |
| `WithExpressConfiguration` | boolean | no |  | Specifies to create an Aurora DB Cluster with express configuration in seconds. Express configuration provides a cluster with a writer instance and feature specific values set to all other input parameters of this API.<br>By default, a DB cluster with express configuration doesn't use VPC networking. You connect to it over the internet through an internet access gateway.<br>To create the DB cluster in a VPC instead, set `EnableVPCNetworking` to `true` and `EnableInternetAccessGateway` to `false`. You can also specify `DBSubnetGroupName`, `VpcSecurityGroupIds`, and `NetworkType`. If you don't specify `DBSubnetGroupName`, the DB cluster uses the default DB subnet group for your Amazon Web Services account, in your default VPC.<br>A DB cluster with express configuration in a VPC takes longer to become available than one without VPC networking.<br>Valid for Cluster Type: Aurora DB clusters |
| `EnableInternetAccessGateway` | boolean | no |  | Specifies whether the DB cluster uses an internet access gateway. With an internet access gateway, you connect to the DB cluster over the internet without a VPC.<br>Set to `true` only when you set `EnableVPCNetworking` to `false`. A DB cluster can't use VPC networking and an internet access gateway at the same time.<br>Default: `false`. With `WithExpressConfiguration`, the default is `true`. To create a DB cluster with express configuration in a VPC, set this parameter to `false`.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |
| `AssociatedRoles` | list<[DBClusterAssociatedRole](shapes-1.md#dbclusterassociatedrole)> | no | length 0..15 | A list of Amazon Web Services Identity and Access Management (IAM) roles to associate with the DB cluster. Each role grants the DB cluster permission to access other Amazon Web Services on your behalf. For each role, specify a role ARN and, optionally, the feature name (such as `s3Import`, `s3Export`, or `Lambda`).<br>Valid for Cluster Type: Aurora DB clusters only |

Response (`CreateDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-2.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBSubnetGroupFault`](shapes-2.md#invaliddbsubnetgroupfault), [`InvalidDBSubnetGroupStateFault`](shapes-2.md#invaliddbsubnetgroupstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `CreateDBCluster`, lines 4949-5012 of the model file): To create a Aurora DB cluster with express configuration

Adapted (not in the official docs): the trailing comma after the closing brace of the `CreateDBCluster` example "To create a Aurora DB cluster with express configuration" (in the model file it separates this example from the next one in the `smithy.api#examples` array) is removed so that the excerpt is valid JSON.

```json
          {
            "title": "To create a Aurora DB cluster with express configuration",
            "documentation": "The following example creates a Aurora DB cluster with express configuration.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "Engine": "aurora-postgresql",
              "WithExpressConfiguration": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1a",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "06:15-06:45",
                "PreferredMaintenanceWindow": "sat:03:44-sat:04:14",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-cluster-instance-1",
                    "IsClusterWriter": false,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-OWV7DRHS2W7R4LXZRYNXCHZST4",
                "DBClusterArn": "arn:aws:rds:us-east-1:654654253058:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-01-10T22:14:02Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "ServerlessV2ScalingConfiguration": {
                  "MinCapacity": 0.0,
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "ServerlessV2PlatformVersion": "3",
                "DatabaseInsightsMode": "standard",
                "PerformanceInsightsEnabled": false,
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support"
              }
            }
          }
```

Example from the model (`smithy.api#examples` of `CreateDBCluster`, lines 5013-5069 of the model file): To create an Aurora PostgreSQL cluster without VPC networking

Adapted (not in the official docs): the trailing comma after the closing brace of the `CreateDBCluster` example "To create an Aurora PostgreSQL cluster without VPC networking" (in the model file it separates this example from the next one in the `smithy.api#examples` array) is removed so that the excerpt is valid JSON.

```json
          {
            "title": "To create an Aurora PostgreSQL cluster without VPC networking",
            "documentation": "The following example creates an Aurora PostgreSQL DB cluster without VPC networking. The cluster uses internet-based connectivity through an internet access gateway. IAM database authentication is required for this configuration.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "Engine": "aurora-postgresql",
              "EngineVersion": "17.7",
              "EnableVPCNetworking": false,
              "EnableInternetAccessGateway": true,
              "EnableIAMDatabaseAuthentication": true,
              "MasterUserAuthenticationType": "iam-db-auth",
              "MasterUsername": "postgres"
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1d",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 1,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "10:20-10:50",
                "PreferredMaintenanceWindow": "fri:03:49-fri:04:19",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE123456789",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-06-29T16:11:56.556Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "DatabaseInsightsMode": "standard",
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "VPCNetworkingEnabled": false,
                "InternetAccessGatewayEnabled": true
              }
            }
          }
```

Example from the model (`smithy.api#examples` of `CreateDBCluster`, lines 5070-5135 of the model file): To create an Aurora DB cluster with express configuration without VPC networking

Adapted (not in the official docs): the trailing comma after the closing brace of the `CreateDBCluster` example "To create an Aurora DB cluster with express configuration without VPC networking" (in the model file it separates this example from the next one in the `smithy.api#examples` array) is removed so that the excerpt is valid JSON.

```json
          {
            "title": "To create an Aurora DB cluster with express configuration without VPC networking",
            "documentation": "The following example creates an Aurora PostgreSQL DB cluster with express configuration and without VPC networking. Express configuration automatically sets default values and creates a writer instance. Express configuration creates the cluster without VPC networking by default, so you don't need to specify EnableVPCNetworking or EnableInternetAccessGateway. The cluster uses internet-based connectivity through an internet access gateway.",
            "input": {
              "DBClusterIdentifier": "sample-express-cluster",
              "Engine": "aurora-postgresql",
              "WithExpressConfiguration": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1a",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-express-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "06:15-06:45",
                "PreferredMaintenanceWindow": "sat:03:44-sat:04:14",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-express-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE987654321",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-express-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-06-29T16:15:02Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "ServerlessV2ScalingConfiguration": {
                  "MinCapacity": 0.0,
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "ServerlessV2PlatformVersion": "4",
                "DatabaseInsightsMode": "standard",
                "PerformanceInsightsEnabled": false,
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "VPCNetworkingEnabled": false,
                "InternetAccessGatewayEnabled": true
              }
            }
          }
```

Example from the model (`smithy.api#examples` of `CreateDBCluster`, lines 5136-5212 of the model file): To create an Aurora DB cluster with express configuration with VPC networking

Adapted (not in the official docs): the trailing comma after the closing brace of the `CreateDBCluster` example "To create an Aurora DB cluster with express configuration with VPC networking" (in the model file it separates this example from the next one in the `smithy.api#examples` array) is removed so that the excerpt is valid JSON.

```json
          {
            "title": "To create an Aurora DB cluster with express configuration with VPC networking",
            "documentation": "The following example creates an Aurora PostgreSQL DB cluster with express configuration in the VPC of the DB subnet group named mysubnetgroup. Express configuration uses an internet access gateway by default, so the example turns on VPC networking and turns off the internet access gateway. Aurora creates the DB cluster with an internet access gateway and then moves it into the VPC, so the response shows the VPC networking change under PendingModifiedValues. Call DescribeDBClusters to check when VPCNetworkingEnabled is true.",
            "input": {
              "DBClusterIdentifier": "sample-express-cluster",
              "Engine": "aurora-postgresql",
              "WithExpressConfiguration": true,
              "EnableVPCNetworking": true,
              "EnableInternetAccessGateway": false,
              "DBSubnetGroupName": "mysubnetgroup",
              "VpcSecurityGroupIds": [
                "sg-0b91305example"
              ],
              "NetworkType": "IPV4"
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1a",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-express-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "06:15-06:45",
                "PreferredMaintenanceWindow": "sat:03:44-sat:04:14",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-express-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE887654321",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-express-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-06-29T16:25:40Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "PendingModifiedValues": {
                  "VPCNetworkingEnabled": true,
                  "InternetAccessGatewayEnabled": false
                },
                "ServerlessV2ScalingConfiguration": {
                  "MinCapacity": 0.0,
                  "MaxCapacity": 16.0,
                  "SecondsUntilAutoPause": 300
                },
                "ServerlessV2PlatformVersion": "4",
                "DatabaseInsightsMode": "standard",
                "PerformanceInsightsEnabled": false,
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "VPCNetworkingEnabled": false,
                "InternetAccessGatewayEnabled": true
              }
            }
          }
```

### `CreateDBClusterEndpoint`

- Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.<br>Note:<br>This action applies only to Aurora DB clusters.
- HTTP: `POST /` with `Action=CreateDBClusterEndpoint`
- CLI: `aws rds create-db-cluster-endpoint`
- boto3: `create_db_cluster_endpoint` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBClusterEndpoint`

Request (`CreateDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier to use for the new endpoint. This parameter is stored as a lowercase string. |
| `EndpointType` | string | yes |  | The type of the endpoint, one of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. This parameter is relevant only if the list of static members is empty. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | The tags to be assigned to the Amazon RDS resource. |

Response (`DBClusterEndpoint`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterEndpointIdentifier` | string |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string |  | The DNS address of the endpoint. |
| `Status` | string |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that can't be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string |  | The Amazon Resource Name (ARN) for the endpoint. |

Errors: [`DBClusterEndpointAlreadyExistsFault`](shapes-1.md#dbclusterendpointalreadyexistsfault), [`DBClusterEndpointQuotaExceededFault`](shapes-1.md#dbclusterendpointquotaexceededfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `CreateDBClusterEndpoint`, lines 5307-5334 of the model file, verbatim): To create a custom DB cluster endpoint

```json
          {
            "title": "To create a custom DB cluster endpoint",
            "documentation": "The following example creates a custom DB cluster endpoint and associate it with the specified Aurora DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster",
              "DBClusterEndpointIdentifier": "mycustomendpoint",
              "EndpointType": "reader",
              "StaticMembers": [
                "dbinstance1",
                "dbinstance2"
              ]
            },
            "output": {
              "DBClusterEndpointIdentifier": "mycustomendpoint",
              "DBClusterIdentifier": "mydbcluster",
              "DBClusterEndpointResourceIdentifier": "cluster-endpoint-ANPAJ4AE5446DAEXAMPLE",
              "Endpoint": "mycustomendpoint.cluster-custom-cnpexample.us-east-1.rds.amazonaws.com",
              "Status": "creating",
              "EndpointType": "CUSTOM",
              "CustomEndpointType": "READER",
              "StaticMembers": [
                "dbinstance1",
                "dbinstance2"
              ],
              "ExcludedMembers": [],
              "DBClusterEndpointArn": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:mycustomendpoint"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: output members of the operation `CreateCustomDBEngineVersion`: the model description of `Status` says "The status of the DB engine version, either available or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Adapted from the official docs: in `CreateBlueGreenDeployment`, the trailing comma after the closing brace of the example "To create a blue/green deployment for an RDS for MySQL DB instance" (the separator before the next example in the model's `smithy.api#examples` array) is removed so that the example is valid JSON (see the `Adapted` line before that example).
- Adapted from the official docs: in `CreateDBCluster`, the trailing comma after the closing brace of the example "To create a Aurora DB cluster with express configuration" (the separator before the next example in the model's `smithy.api#examples` array) is removed so that the example is valid JSON (see the `Adapted` line before that example).
- Adapted from the official docs: in `CreateDBCluster`, the trailing comma after the closing brace of the example "To create an Aurora PostgreSQL cluster without VPC networking" (the separator before the next example in the model's `smithy.api#examples` array) is removed so that the example is valid JSON (see the `Adapted` line before that example).
- Adapted from the official docs: in `CreateDBCluster`, the trailing comma after the closing brace of the example "To create an Aurora DB cluster with express configuration without VPC networking" (the separator before the next example in the model's `smithy.api#examples` array) is removed so that the example is valid JSON (see the `Adapted` line before that example).
- Adapted from the official docs: in `CreateDBCluster`, the trailing comma after the closing brace of the example "To create an Aurora DB cluster with express configuration with VPC networking" (the separator before the next example in the model's `smithy.api#examples` array) is removed so that the example is valid JSON (see the `Adapted` line before that example).
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CopyDBSnapshotMessage.PreSignedUrl` says "The presigned URL must be a valid request for the CopyDBClusterSnapshot API operation that can run in the source Amazon Web Services Region that contains the encrypted DB cluster snapshot to copy."; this member belongs to the request of `CopyDBSnapshot` (`CopyDBSnapshotMessage`), and the opening sentence of the same description and its `DestinationRegion` / `KmsKeyId` / `SourceDBSnapshotIdentifier` items all concern the `CopyDBSnapshot` operation and an encrypted DB snapshot (the `CopyDBClusterSnapshot` wording is that of `CopyDBClusterSnapshotMessage.PreSignedUrl`). The API Reference page repeats the model text in that sentence. The Amazon RDS API Reference (CopyDBSnapshot, request parameter `PreSignedUrl`) (https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CopyDBSnapshot.html, retrieved 2026-12-13) states "When you are copying a snapshot from one AWS GovCloud (US) Region to another, the URL that contains a Signature Version 4 signed request for the `CopyDBSnapshot` API operation in the source AWS Region that contains the source DB snapshot to copy.". The table shows the corrected text "When you are copying a snapshot from one Amazon Web Services GovCloud (US) Region to another, the URL that contains a Signature Version 4 signed request for the `CopyDBSnapshot` API operation in the source Amazon Web Services Region that contains the source DB snapshot to copy.<br>This setting applies only to Amazon Web Services GovCloud (US) Regions. It's ignored in other Amazon Web Services Regions.<br>You must specify this parameter when you copy an encrypted DB snapshot from another Amazon Web Services Region by using the Amazon RDS API. Don't specify `PreSignedUrl` when you are copying an encrypted DB snapshot in the same Amazon Web Services Region.<br>The presigned URL must be a valid request for the `CopyDBSnapshot` API operation that can run in the source Amazon Web Services Region that contains the encrypted DB snapshot to copy. The presigned URL request must contain the following parameter values:<br>- `DestinationRegion` - The Amazon Web Services Region that the encrypted DB snapshot is copied to. This Amazon Web Services Region is the same one where the `CopyDBSnapshot` operation is called that contains this presigned URL.<br>For example, if you copy an encrypted DB snapshot from the us-west-2 Amazon Web Services Region to the us-east-1 Amazon Web Services Region, then you call the `CopyDBSnapshot` operation in the us-east-1 Amazon Web Services Region and provide a presigned URL that contains a call to the `CopyDBSnapshot` operation in the us-west-2 Amazon Web Services Region. For this example, the `DestinationRegion` in the presigned URL must be set to the us-east-1 Amazon Web Services Region.<br>- `KmsKeyId` - The KMS key identifier for the KMS key to use to encrypt the copy of the DB snapshot in the destination Amazon Web Services Region. This is the same identifier for both the `CopyDBSnapshot` operation that is called in the destination Amazon Web Services Region, and the operation contained in the presigned URL.<br>- `SourceDBSnapshotIdentifier` - The DB snapshot identifier for the encrypted snapshot to be copied. This identifier must be in the Amazon Resource Name (ARN) format for the source Amazon Web Services Region. For example, if you are copying an encrypted DB snapshot from the us-west-2 Amazon Web Services Region, then your `SourceDBSnapshotIdentifier` looks like the following example: `arn:aws:rds:us-west-2:123456789012:snapshot:mysql-instance1-snapshot-20161115`.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region." instead of the model text.
- Corrected from the official docs: the model documentation of `CreateDBClusterMessage.DatabaseInsightsMode` says "you must also set the PerformanceInsightsEnabled parameter to true"; the request of `CreateDBCluster` (`CreateDBClusterMessage`) has no `PerformanceInsightsEnabled` member, and the request parameter that turns on Performance Insights is `EnablePerformanceInsights` (`PerformanceInsightsEnabled` is a member of the `DBCluster` response structure). The API Reference page repeats the model text under `DatabaseInsightsMode`. The Amazon RDS API Reference (CreateDBCluster, request parameter `EnablePerformanceInsights`) (https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBCluster.html, retrieved 2026-12-13) states "Specifies whether to turn on Performance Insights for the DB cluster.". The table shows the corrected text "The mode of Database Insights to enable for the DB cluster.<br>If you set this value to `advanced`, you must also set the `EnablePerformanceInsights` parameter to `true` and the `PerformanceInsightsRetentionPeriod` parameter to 465.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters" instead of the model text.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `AddTagsToResource`, `ApplyPendingMaintenanceAction` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
