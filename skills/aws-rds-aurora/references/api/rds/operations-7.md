---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 7/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `RebootDBShardGroup`

- You might need to reboot your DB shard group, usually for maintenance reasons. For example, if you make certain modifications, reboot the DB shard group for the changes to take effect.<br>This operation applies only to Aurora Limitless Database DBb shard groups.
- HTTP: `POST /` with `Action=RebootDBShardGroup`
- CLI: `aws rds reboot-db-shard-group`
- boto3: `reboot_db_shard_group` (client `rds`)
- IAM actions: `rds:RebootDBShardGroup`

Request (`RebootDBShardGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group to reboot. |

Response (`DBShardGroup`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBShardGroupResourceId` | string |  | The Amazon Web Services Region-unique, immutable identifier for the DB shard group. |
| `DBShardGroupIdentifier` | string | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group. |
| `DBClusterIdentifier` | string |  | The name of the primary DB cluster for the DB shard group. |
| `MaxACU` | double |  | The maximum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `MinACU` | double |  | The minimum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `ComputeRedundancy` | integer |  | Specifies whether to create standby DB shard groups for the DB shard group. Valid values are the following:<br>- 0 - Creates a DB shard group without a standby DB shard group. This is the default value.<br>- 1 - Creates a DB shard group with a standby DB shard group in a different Availability Zone (AZ).<br>- 2 - Creates a DB shard group with two standby DB shard groups in two different AZs. |
| `Status` | string |  | The status of the DB shard group. |
| `PubliclyAccessible` | boolean |  | Indicates whether the DB shard group is publicly accessible.<br>When the DB shard group is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB shard group's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB shard group's VPC. Access to the DB shard group is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB shard group doesn't permit it.<br>When the DB shard group isn't publicly accessible, it is an internal DB shard group with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBShardGroup.<br>This setting is only for Aurora Limitless Database. |
| `Endpoint` | string |  | The connection endpoint for the DB shard group. |
| `DBShardGroupArn` | string |  | The Amazon Resource Name (ARN) for the DB shard group. |
| `TagList` | list<[Tag](shapes-3.md#tag)> |  |  |

Errors: [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`InvalidDBShardGroupStateFault`](shapes-2.md#invaliddbshardgroupstatefault)

### `RegisterDBProxyTargets`

- Associate one or more `DBProxyTarget` data structures with a `DBProxyTargetGroup`.
- HTTP: `POST /` with `Action=RegisterDBProxyTargets`
- CLI: `aws rds register-db-proxy-targets`
- boto3: `register_db_proxy_targets` (client `rds`)
- IAM actions: `rds:RegisterDBProxyTargets`

Request (`RegisterDBProxyTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxy` that is associated with the `DBProxyTargetGroup`. |
| `TargetGroupName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxyTargetGroup`. |
| `DBInstanceIdentifiers` | list<string> | no |  | One or more DB instance identifiers. |
| `DBClusterIdentifiers` | list<string> | no |  | One or more DB cluster identifiers. |

Response (`RegisterDBProxyTargetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyTargets` | list<[DBProxyTarget](shapes-3.md#dbproxytarget)> |  | One or more `DBProxyTarget` objects that are created when you register targets with a target group. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetAlreadyRegisteredFault`](shapes-1.md#dbproxytargetalreadyregisteredfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`InsufficientAvailableIPsInSubnetFault`](shapes-2.md#insufficientavailableipsinsubnetfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `RemoveFromGlobalCluster`

- Detaches an Aurora secondary cluster from an Aurora global database cluster. The cluster becomes a standalone cluster with read-write capability instead of being read-only and receiving data from a primary cluster in a different Region.<br>Note:<br>This operation only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=RemoveFromGlobalCluster`
- CLI: `aws rds remove-from-global-cluster`
- boto3: `remove_from_global_cluster` (client `rds`)
- IAM actions: `rds:RemoveFromGlobalCluster`

Request (`RemoveFromGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier to detach from the Aurora global database cluster. |
| `DbClusterIdentifier` | string | yes |  | The Amazon Resource Name (ARN) identifying the cluster that was detached from the Aurora global database cluster. |

Response (`RemoveFromGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault)

Example from the model (`smithy.api#examples` of `RemoveFromGlobalCluster`, lines 34325-34359 of the model file, verbatim): To detach an Aurora secondary cluster from an Aurora global database cluster

```json
          {
            "title": "To detach an Aurora secondary cluster from an Aurora global database cluster",
            "documentation": "The following example detaches an Aurora secondary cluster from an Aurora global database cluster. The cluster changes from being read-only to a standalone cluster with read-write capability.",
            "input": {
              "GlobalClusterIdentifier": "myglobalcluster",
              "DbClusterIdentifier": "arn:aws:rds:us-west-2:123456789012:cluster:DB-1"
            },
            "output": {
              "GlobalCluster": {
                "GlobalClusterIdentifier": "myglobalcluster",
                "GlobalClusterResourceId": "cluster-abc123def456gh",
                "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:myglobalcluster",
                "Status": "available",
                "Engine": "aurora-postgresql",
                "EngineVersion": "10.11",
                "StorageEncrypted": true,
                "DeletionProtection": false,
                "GlobalClusterMembers": [
                  {
                    "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:js-global-cluster",
                    "Readers": [
                      "arn:aws:rds:us-west-2:123456789012:cluster:DB-1"
                    ],
                    "IsWriter": true
                  },
                  {
                    "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:DB-1",
                    "Readers": [],
                    "IsWriter": false,
                    "GlobalWriteForwardingStatus": "disabled"
                  }
                ]
              }
            }
          }
```

### `RemoveRoleFromDBCluster`

- Removes the asssociation of an Amazon Web Services Identity and Access Management (IAM) role from a DB cluster.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=RemoveRoleFromDBCluster`
- CLI: `aws rds remove-role-from-db-cluster`
- boto3: `remove_role_from_db_cluster` (client `rds`)
- IAM actions: `rds:RemoveRoleFromDBCluster`, `iam:PassRole`

Request (`RemoveRoleFromDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to disassociate the IAM role from. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]*:role/.*$` | The Amazon Resource Name (ARN) of the IAM role to disassociate from the Aurora DB cluster, for example `arn:aws:iam::123456789012:role/AuroraAccessRole`. |
| `FeatureName` | string | no |  | The name of the feature for the DB cluster that the IAM role is to be disassociated from. For information about supported feature names, see DBEngineVersion. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterRoleNotFoundFault`](shapes-1.md#dbclusterrolenotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `RemoveRoleFromDBCluster`, lines 34420-34427 of the model file, verbatim): To disassociate an Identity and Access Management (IAM) role from a DB cluster

```json
          {
            "title": "To disassociate an Identity and Access Management (IAM) role from a DB cluster",
            "documentation": "The following example removes a role from a DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster",
              "RoleArn": "arn:aws:iam::123456789012:role/RDSLoadFromS3"
            }
          }
```

### `RemoveRoleFromDBInstance`

- Disassociates an Amazon Web Services Identity and Access Management (IAM) role from a DB instance.
- HTTP: `POST /` with `Action=RemoveRoleFromDBInstance`
- CLI: `aws rds remove-role-from-db-instance`
- boto3: `remove_role_from_db_instance` (client `rds`)
- IAM actions: `rds:RemoveRoleFromDBInstance`, `iam:PassRole`

Request (`RemoveRoleFromDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The name of the DB instance to disassociate the IAM role from. |
| `RoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role to disassociate from the DB instance, for example, `arn:aws:iam::123456789012:role/AccessRole`. |
| `FeatureName` | string | yes |  | The name of the feature for the DB instance that the IAM role is to be disassociated from. For information about supported feature names, see `DBEngineVersion`. |

Response: none

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBInstanceRoleNotFoundFault`](shapes-1.md#dbinstancerolenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

### `RemoveSourceIdentifierFromSubscription`

- Removes a source identifier from an existing RDS event notification subscription.
- HTTP: `POST /` with `Action=RemoveSourceIdentifierFromSubscription`
- CLI: `aws rds remove-source-identifier-from-subscription`
- boto3: `remove_source_identifier_from_subscription` (client `rds`)
- IAM actions: `rds:RemoveSourceIdentifierFromSubscription`

Request (`RemoveSourceIdentifierFromSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the RDS event notification subscription you want to remove a source identifier from. |
| `SourceIdentifier` | string | yes |  | The source identifier to be removed from the subscription, such as the DB instance identifier for a DB instance or the name of a security group. |

Response (`RemoveSourceIdentifierFromSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-2.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-3.md#subscriptionnotfoundfault)

Example from the model (`smithy.api#examples` of `RemoveSourceIdentifierFromSubscription`, lines 34535-34561 of the model file, verbatim): To remove a source identifier from a subscription

```json
          {
            "title": "To remove a source identifier from a subscription",
            "documentation": "The following example removes the specified source identifier from an existing subscription.",
            "input": {
              "SubscriptionName": "my-instance-events",
              "SourceIdentifier": "test-instance-repl"
            },
            "output": {
              "EventSubscription": {
                "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
                "EventCategoriesList": [
                  "backup",
                  "recovery"
                ],
                "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
                "Status": "modifying",
                "CustSubscriptionId": "my-instance-events",
                "CustomerAwsId": "123456789012",
                "SourceIdsList": [
                  "test-instance"
                ],
                "SourceType": "db-instance",
                "Enabled": false
              }
            }
          }
```

### `RemoveTagsFromResource`

- Removes metadata tags from an Amazon RDS resource.<br>For an overview on tagging an Amazon RDS resource, see [Tagging Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the Amazon RDS User Guide or [Tagging Amazon Aurora and Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=RemoveTagsFromResource`
- CLI: `aws rds remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `rds`)
- IAM actions: `rds:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon RDS resource that the tags are removed from. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an ARN for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing) in the Amazon RDS User Guide. |
| `TagKeys` | list<string> | yes |  | The tag key (name) of the tag to be removed. |

Response: none

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault), [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSnapshotTenantDatabaseNotFoundFault`](shapes-1.md#dbsnapshottenantdatabasenotfoundfault), [`IntegrationNotFoundFault`](shapes-2.md#integrationnotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-2.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`TenantDatabaseNotFoundFault`](shapes-3.md#tenantdatabasenotfoundfault)

Example from the model (`smithy.api#examples` of `RemoveTagsFromResource`, lines 34674-34684 of the model file, verbatim): To remove tags from a resource

```json
          {
            "title": "To remove tags from a resource",
            "documentation": "The following example removes tags from a resource.",
            "input": {
              "ResourceName": "arn:aws:rds:us-east-1:123456789012:db:mydbinstance",
              "TagKeys": [
                "Name",
                "Environment"
              ]
            }
          }
```

### `ResetDBClusterParameterGroup`

- Modifies the parameters of a DB cluster parameter group to the default value. To reset specific parameters submit a list of the following: `ParameterName` and `ApplyMethod`. To reset the entire DB cluster parameter group, specify the `DBClusterParameterGroupName` and `ResetAllParameters` parameters.<br>When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to `pending-reboot` to take effect on the next DB instance restart or `RebootDBInstance` request. You must call `RebootDBInstance` for every DB instance in your DB cluster that you want the updated static parameter to apply to.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=ResetDBClusterParameterGroup`
- CLI: `aws rds reset-db-cluster-parameter-group`
- boto3: `reset_db_cluster_parameter_group` (client `rds`)
- IAM actions: `rds:ResetDBClusterParameterGroup`

Request (`ResetDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group to reset. |
| `ResetAllParameters` | boolean | no |  | Specifies whether to reset all parameters in the DB cluster parameter group to their default values. You can't use this parameter if there is a list of parameter names specified for the `Parameters` parameter. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | A list of parameter names in the DB cluster parameter group to reset to the default values. You can't use this parameter if the `ResetAllParameters` parameter is enabled. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `ResetDBClusterParameterGroup`, lines 35049-35059 of the model file, verbatim): To reset all parameters to their default values

```json
          {
            "title": "To reset all parameters to their default values",
            "documentation": "The following example resets all parameter values in a customer-created DB cluster parameter group to their default values.",
            "input": {
              "DBClusterParameterGroupName": "mydbclpg",
              "ResetAllParameters": true
            },
            "output": {
              "DBClusterParameterGroupName": "mydbclpg"
            }
          }
```

### `ResetDBParameterGroup`

- Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific parameters, provide a list of the following: `ParameterName` and `ApplyMethod`. To reset the entire DB parameter group, specify the `DBParameterGroup` name and `ResetAllParameters` parameters. When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to `pending-reboot` to take effect on the next DB instance restart or `RebootDBInstance` request.
- HTTP: `POST /` with `Action=ResetDBParameterGroup`
- CLI: `aws rds reset-db-parameter-group`
- boto3: `reset_db_parameter_group` (client `rds`)
- IAM actions: `rds:ResetDBParameterGroup`

Request (`ResetDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must match the name of an existing `DBParameterGroup`. |
| `ResetAllParameters` | boolean | no |  | Specifies whether to reset all parameters in the DB parameter group to default values. By default, all parameters in the DB parameter group are reset to default values. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | To reset the entire DB parameter group, specify the `DBParameterGroup` name and `ResetAllParameters` parameters. To reset specific parameters, provide a list of the following: `ParameterName` and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>MySQL<br>Valid Values (for Apply method): `immediate` \| `pending-reboot`<br>You can use the immediate value with dynamic parameters only. You can use the `pending-reboot` value for both dynamic and static parameters, and changes are applied when DB instance reboots.<br>MariaDB<br>Valid Values (for Apply method): `immediate` \| `pending-reboot`<br>You can use the immediate value with dynamic parameters only. You can use the `pending-reboot` value for both dynamic and static parameters, and changes are applied when DB instance reboots.<br>Oracle<br>Valid Values (for Apply method): `pending-reboot` |

Response (`DBParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroupName` | string |  | The name of the DB parameter group. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `ResetDBParameterGroup`, lines 35111-35121 of the model file, verbatim): To reset all parameters to their default values

```json
          {
            "title": "To reset all parameters to their default values",
            "documentation": "The following example resets all parameter values in a customer-created DB parameter group to their default values.",
            "input": {
              "DBParameterGroupName": "mypg",
              "ResetAllParameters": true
            },
            "output": {
              "DBParameterGroupName": "mypg"
            }
          }
```

### `RestoreDBClusterFromS3`

- Creates an Amazon Aurora DB cluster from MySQL data stored in an Amazon S3 bucket. Amazon RDS must be authorized to access the Amazon S3 bucket and the data must be created using the Percona XtraBackup utility as described in [Migrating Data from MySQL by Using an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.ExtMySQL.html#AuroraMySQL.Migrating.ExtMySQL.S3) in the Amazon Aurora User Guide.<br>Note:<br>This operation only restores the DB cluster, not the DB instances for that DB cluster. You must invoke the `CreateDBInstance` operation to create DB instances for the restored DB cluster, specifying the identifier of the restored DB cluster in `DBClusterIdentifier`. You can create DB instances only after the `RestoreDBClusterFromS3` operation has completed and the DB cluster is available.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation only applies to Aurora DB clusters. The source DB engine must be MySQL.<br>You can use the `AssociatedRoles` parameter to associate one or more Amazon Web Services Identity and Access Management (IAM) roles with the Aurora DB cluster when you restore it from Amazon S3.
- HTTP: `POST /` with `Action=RestoreDBClusterFromS3`
- CLI: `aws rds restore-db-cluster-from-s3`
- boto3: `restore_db_cluster_from_s3` (client `rds`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:RestoreDBClusterFromS3`, `iam:PassRole`

Request (`RestoreDBClusterFromS3Message`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | A list of Availability Zones (AZs) where instances in the restored DB cluster can be created. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups of the restored DB cluster are retained. You must specify a minimum value of 1.<br>Default: 1<br>Constraints:<br>- Must be a value from 1 to 35 |
| `CharacterSetName` | string | no |  | A value that indicates that the restored DB cluster should be associated with the specified CharacterSet. |
| `DatabaseName` | string | no |  | The database name for the restored DB cluster. |
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to create from the source data in the Amazon S3 bucket. This parameter isn't case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1` |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with the restored DB cluster. If this argument is omitted, the default parameter group for the engine version is used.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with the restored DB cluster. |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with the restored DB cluster.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mydbsubnetgroup` |
| `Engine` | string | yes |  | The name of the database engine to be used for this DB cluster.<br>Valid Values: `aurora-mysql` (for Aurora MySQL) |
| `EngineVersion` | string | no |  | The version number of the database engine to use.<br>To list all of the available engine versions for `aurora-mysql` (Aurora MySQL), use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-mysql --query "DBEngineVersions[].EngineVersion"`<br>Aurora MySQL<br>Examples: `5.7.mysql_aurora.2.12.0`, `8.0.mysql_aurora.3.04.0` |
| `Port` | integer | no |  | The port number on which the instances in the restored DB cluster accept connections.<br>Default: `3306` |
| `MasterUsername` | string | yes |  | The name of the master user for the restored DB cluster.<br>Constraints:<br>- Must be 1 to 16 letters or numbers.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no | sensitive | The password for the master database user. This password can contain any printable ASCII character except "/", """, or "@".<br>Constraints:<br>- Must contain from 8 to 41 characters.<br>- Can't be specified if `ManageMasterUserPassword` is turned on. |
| `OptionGroupName` | string | no |  | A value that indicates that the restored DB cluster should be associated with the specified option group.<br>Permanent options can't be removed from an option group. An option group can't be removed from a DB cluster once it is associated with a DB cluster. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To view the time blocks available, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.Backups.BackupWindow) in the Amazon Aurora User Guide.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week. To see the time blocks available, see [Adjusting the Preferred Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_UpgradeDBInstance.Maintenance.html#AdjustingTheMaintenanceWindow.Aurora) in the Amazon Aurora User Guide.<br>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>Constraints: Minimum 30-minute window. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `StorageEncrypted` | boolean | no |  | Specifies whether the restored DB cluster is encrypted. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If the StorageEncrypted parameter is enabled, and you do not specify a value for the `KmsKeyId` parameter, then Amazon RDS will use your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon Aurora User Guide. |
| `SourceEngine` | string | yes |  | The identifier for the database engine that was backed up to create the files stored in the Amazon S3 bucket.<br>Valid Values: `mysql` |
| `SourceEngineVersion` | string | yes |  | The version of the database that the backup files were created from.<br>MySQL versions 5.7 and 8.0 are supported.<br>Example: `5.7.40`, `8.0.28` |
| `S3BucketName` | string | yes |  | The name of the Amazon S3 bucket that contains the data used to create the Amazon Aurora DB cluster. |
| `S3Prefix` | string | no |  | The prefix for all of the file names that contain the data used to create the Amazon Aurora DB cluster. If you do not specify a SourceS3Prefix value, then the Amazon Aurora DB cluster is created by using all of the files in the Amazon S3 bucket. |
| `S3IngestionRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that authorizes Amazon RDS to access the Amazon S3 bucket on your behalf. |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. To disable backtracking, set this value to 0.<br>Note:<br>Currently, Backtrack is only supported for Aurora MySQL DB clusters.<br>Default: 0<br>Constraints:<br>- If specified, this value must be set to a number from 0 to 259,200 (72 hours). |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB cluster is to export to CloudWatch Logs. The values in the list depend on the DB engine being used.<br>Aurora MySQL<br>Possible values are `audit`, `error`, `general`, `instance`, `slowquery`, and `iam-db-auth-error`.<br>Aurora PostgreSQL<br>Possible value are `instance`, `postgresql`, and `iam-db-auth-error`.<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide. |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB cluster. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The default is not to copy them. |
| `Domain` | string | no |  | Specify the Active Directory directory ID to restore the DB cluster in. The domain must be created prior to this operation.<br>For Amazon Aurora DB clusters, Amazon RDS can use Kerberos Authentication to authenticate users that connect to the DB cluster. For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/kerberos-authentication.html) in the Amazon Aurora User Guide. |
| `DomainIAMRoleName` | string | no |  | Specify the name of the IAM role to be used when making API calls to the Directory Service. |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB cluster.<br>Valid Values: `aurora`, `aurora-iopt1`<br>Default: `aurora`<br>Valid for: Aurora DB clusters only |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-2.md#serverlessv2scalingconfiguration) | no |  |  |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB cluster.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB cluster into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB cluster to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB cluster into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB cluster past the end of standard support for that engine version. For more information, see the following sections:<br>- Amazon Aurora - [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide<br>- Amazon RDS - [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster.<br>Valid Values:<br>- `cluster-auto-backup` - The DB cluster's automated backup. |
| `AssociatedRoles` | list<[DBClusterAssociatedRole](shapes-1.md#dbclusterassociatedrole)> | no | length 0..15 | A list of Amazon Web Services Identity and Access Management (IAM) roles to associate with the DB cluster when it's restored from Amazon S3. Each role grants the DB cluster permission to access other Amazon Web Services on your behalf. For each role, specify a role ARN and, optionally, the feature name (such as `s3Import`, `s3Export`, or `Lambda`). |

Response (`RestoreDBClusterFromS3Result`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InsufficientStorageClusterCapacityFault`](shapes-2.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBSubnetGroupStateFault`](shapes-2.md#invaliddbsubnetgroupstatefault), [`InvalidS3BucketFault`](shapes-2.md#invalids3bucketfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault)

### `RestoreDBClusterFromSnapshot`

- Creates a new DB cluster from a DB snapshot or DB cluster snapshot.<br>The target DB cluster is created from the source snapshot with a default configuration. If you don't specify a security group, the new DB cluster is associated with the default security group.<br>You can use the `EnableVPCNetworking` and `EnableInternetAccessGateway` parameters together to restore an Aurora PostgreSQL cluster without VPC networking and with internet-based connectivity. These two parameters must always be specified together. Set `EnableVPCNetworking` to `false` to disable the VPC network interface (ENI) for the cluster. `EnableInternetAccessGateway` enables internet-based connectivity through an internet access gateway. IAM database authentication is required and must be enabled using `EnableIAMDatabaseAuthentication`. Once the cluster is restored, you need to modify the DB cluster to update `MasterUserAuthenticationType` to `iam-db-auth`.<br>You can use the `AssociatedRoles` parameter to associate one or more Amazon Web Services Identity and Access Management (IAM) roles with an Aurora DB cluster when you restore it from a snapshot.<br>Note:<br>This operation only restores the DB cluster, not the DB instances for that DB cluster. You must invoke the `CreateDBInstance` operation to create DB instances for the restored DB cluster, specifying the identifier of the restored DB cluster in `DBClusterIdentifier`. You can create DB instances only after the `RestoreDBClusterFromSnapshot` operation has completed and the DB cluster is available.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=RestoreDBClusterFromSnapshot`
- CLI: `aws rds restore-db-cluster-from-snapshot`
- boto3: `restore_db_cluster_from_snapshot` (client `rds`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole`

Request (`RestoreDBClusterFromSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of Availability Zones (AZs) where instances in the restored DB cluster can be created.<br>Valid for: Aurora DB clusters only |
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to create from the DB snapshot or DB cluster snapshot. This parameter isn't case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-snapshot-id`<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `SnapshotIdentifier` | string | yes |  | The identifier for the DB snapshot or DB cluster snapshot to restore from.<br>You can use either the name or the Amazon Resource Name (ARN) to specify a DB cluster snapshot. However, you can use only the ARN to specify a DB snapshot.<br>Constraints:<br>- Must match the identifier of an existing Snapshot.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Engine` | string | yes |  | The database engine to use for the new DB cluster.<br>Default: The same as source<br>Constraint: Must be compatible with the engine of the source<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `EngineVersion` | string | no |  | The version of the database engine to use for the new DB cluster. If you don't specify an engine version, the default version for the database engine in the Amazon Web Services Region is used.<br>To list all of the available engine versions for Aurora MySQL, use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-mysql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for Aurora PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-postgresql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for MySQL, use the following command:<br>`aws rds describe-db-engine-versions --engine mysql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --query "DBEngineVersions[].EngineVersion"`<br>Aurora MySQL<br>See [Database engine updates for Amazon Aurora MySQL](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Updates.html) in the Amazon Aurora User Guide.<br>Aurora PostgreSQL<br>See [Amazon Aurora PostgreSQL releases and engine versions](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Updates.20180305.html) in the Amazon Aurora User Guide.<br>MySQL<br>See [Amazon RDS for MySQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MySQL.html#MySQL.Concepts.VersionMgmt) in the Amazon RDS User Guide.<br>PostgreSQL<br>See [Amazon RDS for PostgreSQL versions and extensions](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_PostgreSQL.html#PostgreSQL.Concepts) in the Amazon RDS User Guide.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Port` | integer | no |  | The port number on which the new DB cluster accepts connections.<br>Constraints: This value must be `1150-65535`<br>Default: The same port as the original DB cluster.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group to use for the new DB cluster.<br>Constraints: If supplied, must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup`<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DatabaseName` | string | no |  | The database name for the restored DB cluster.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `OptionGroupName` | string | no |  | The name of the option group to use for the restored DB cluster.<br>DB clusters are associated with a default option group that can't be modified. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the new DB cluster will belong to.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | The tags to be assigned to the restored DB cluster.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to use when restoring an encrypted DB cluster from a DB snapshot or DB cluster snapshot.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>When you don't specify a value for the `KmsKeyId` parameter, then the following occurs:<br>- If the DB snapshot or DB cluster snapshot in `SnapshotIdentifier` is encrypted, then the restored DB cluster is encrypted using the KMS key that was used to encrypt the DB snapshot or DB cluster snapshot.<br>- If the DB snapshot or DB cluster snapshot in `SnapshotIdentifier` isn't encrypted, then the restored DB cluster isn't encrypted.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon Aurora User Guide or [IAM database authentication for MariaDB, MySQL, and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. To disable backtracking, set this value to 0.<br>Note:<br>Currently, Backtrack is only supported for Aurora MySQL DB clusters.<br>Default: 0<br>Constraints:<br>- If specified, this value must be set to a number from 0 to 259,200 (72 hours).<br>Valid for: Aurora DB clusters only |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB cluster is to export to Amazon CloudWatch Logs. The values in the list depend on the DB engine being used.<br>RDS for MySQL<br>Possible values are `error`, `general`, `slowquery`, and `iam-db-auth-error`.<br>RDS for PostgreSQL<br>Possible values are `postgresql`, `upgrade`, and `iam-db-auth-error`.<br>Aurora MySQL<br>Possible values are `audit`, `error`, `general`, `instance`, `slowquery`, and `iam-db-auth-error`.<br>Aurora PostgreSQL<br>Possible value are `instance`, `postgresql`, and `iam-db-auth-error`.<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `EngineMode` | string | no |  | The DB engine mode of the DB cluster, either `provisioned` or `serverless`.<br>For more information, see [CreateDBCluster](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBCluster.html).<br>Valid for: Aurora DB clusters only |
| `ScalingConfiguration` | [ScalingConfiguration](shapes-2.md#scalingconfiguration) | no |  | For DB clusters in `serverless` DB engine mode, the scaling properties of the DB cluster.<br>Valid for: Aurora DB clusters only |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with this DB cluster. If this argument is omitted, the default DB cluster parameter group for the specified engine is used.<br>Constraints:<br>- If supplied, must match the name of an existing default DB cluster parameter group.<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB cluster. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The default is not to copy them.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Domain` | string | no |  | The Active Directory directory ID to restore the DB cluster in. The domain must be created prior to this operation. Currently, only MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances can be created in an Active Directory Domain.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide.<br>Valid for: Aurora DB clusters only |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to be used when making API calls to the Directory Service.<br>Valid for: Aurora DB clusters only |
| `DBClusterInstanceClass` | string | no |  | The compute and memory capacity of the each DB instance in the Multi-AZ DB cluster, for example db.m6gd.xlarge. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines.<br>For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Valid for: Multi-AZ DB clusters only |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB cluster.<br>When specified for a Multi-AZ DB cluster, a value for the `Iops` parameter is required.<br>Valid Values: `aurora`, `aurora-iopt1` (Aurora DB clusters); `io1` (Multi-AZ DB clusters)<br>Default: `aurora` (Aurora DB clusters); `io1` (Multi-AZ DB clusters)<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for each DB instance in the Multi-AZ DB cluster.<br>For information about valid IOPS values, see [Amazon RDS Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide.<br>Constraints: Must be a multiple between .5 and 50 of the storage amount for the DB instance.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB cluster is publicly accessible.<br>When the DB cluster is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB cluster's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB cluster's VPC. Access to the DB cluster is ultimately controlled by the security group it uses. That public access is not permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB cluster isn't publicly accessible, it is an internal DB cluster with a DNS name that resolves to a private IP address.<br>Default: The default behavior varies depending on whether `DBSubnetGroupName` is specified.<br>If `DBSubnetGroupName` isn't specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the default VPC in the target Region doesn’t have an internet gateway attached to it, the DB cluster is private.<br>- If the default VPC in the target Region has an internet gateway attached to it, the DB cluster is public.<br>If `DBSubnetGroupName` is specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the subnets are part of a VPC that doesn’t have an internet gateway attached to it, the DB cluster is private.<br>- If the subnets are part of a VPC that has an internet gateway attached to it, the DB cluster is public.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>Valid for: Aurora DB clusters only |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-2.md#serverlessv2scalingconfiguration) | no |  |  |
| `RdsCustomClusterConfiguration` | [RdsCustomClusterConfiguration](shapes-2.md#rdscustomclusterconfiguration) | no |  | Reserved for future use. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB cluster. To turn off collecting Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, also set `MonitoringInterval` to a value other than `0`.<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. An example is `arn:aws:iam:123456789012:role/emaccess`.<br>If `MonitoringInterval` is set to a value other than `0`, supply a `MonitoringRoleArn` value. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to turn on Performance Insights for the DB cluster. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS issues an error. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Specify a minimum value of `1`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Default: Uses existing setting<br>Constraints:<br>- Must be a value from 1 to 35. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To view the time blocks available, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.Backups.BackupWindow) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB cluster.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB cluster into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB cluster to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB cluster into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB cluster past the end of standard support for that engine version. For more information, see the following sections:<br>- Amazon Aurora - [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide<br>- Amazon RDS - [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster.<br>Valid Values:<br>- `cluster-auto-backup` - The DB cluster's automated backup. |
| `EnableVPCNetworking` | boolean | no |  | Specifies whether to enable VPC networking for the restored DB cluster. Set this parameter to `false` to create a cluster without the VPC network interface (ENI).<br>This parameter must be used together with `EnableInternetAccessGateway`. When both parameters are specified, IAM database authentication is required. You must also specify `EnableIAMDatabaseAuthentication`.<br>Valid for Cluster Type: Aurora PostgreSQL clusters |
| `EnableInternetAccessGateway` | boolean | no |  | Specifies that the restored DB cluster should use internet-based connectivity through an internet access gateway. This allows clients to connect to the cluster over the internet without requiring a VPC.<br>This parameter must be used together with `EnableVPCNetworking` set to `false`. When both parameters are specified, IAM database authentication is required. You must also specify `EnableIAMDatabaseAuthentication`.<br>Valid for Cluster Type: Aurora PostgreSQL clusters |
| `AssociatedRoles` | list<[DBClusterAssociatedRole](shapes-1.md#dbclusterassociatedrole)> | no | length 0..15 | A list of Amazon Web Services Identity and Access Management (IAM) roles to associate with the DB cluster when it's restored from a snapshot. Each role grants the DB cluster permission to access other Amazon Web Services on your behalf. For each role, specify a role ARN and, optionally, the feature name (such as `s3Import`, `s3Export`, or `Lambda`).<br>Valid for Cluster Type: Aurora DB clusters only |
| `DataGroupRestoreConfigurations` | list<[DataGroupRestoreConfiguration](shapes-3.md#datagrouprestoreconfiguration)> | no | length ..100 | A list of the data groups to restore, with optional encryption settings for each one.<br>If you don't specify this parameter, Amazon RDS restores all of the data groups. If you specify it, Amazon RDS restores only the data groups in the list. Restored data groups get new identifiers. |

Response (`RestoreDBClusterFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-2.md#insufficientdbclustercapacityfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-2.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-2.md#invalidrestorefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `RestoreDBClusterFromSnapshot`, lines 35664-35720 of the model file, verbatim): To restore a DB cluster from a snapshot

```json
          {
            "title": "To restore a DB cluster from a snapshot",
            "documentation": "The following example restores an Aurora PostgreSQL DB cluster compatible with PostgreSQL version 10.7 from a DB cluster snapshot named test-instance-snapshot.",
            "input": {
              "DBClusterIdentifier": "newdbcluster",
              "SnapshotIdentifier": "test-instance-snapshot",
              "Engine": "aurora-postgresql",
              "EngineVersion": "10.7"
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-west-2c",
                  "us-west-2a",
                  "us-west-2b"
                ],
                "BackupRetentionPeriod": 7,
                "DatabaseName": "",
                "DBClusterIdentifier": "newdbcluster",
                "DBClusterParameterGroup": "default.aurora-postgresql10",
                "DBSubnetGroup": "default",
                "Status": "creating",
                "Endpoint": "newdbcluster.cluster-############.us-west-2.rds.amazonaws.com",
                "ReaderEndpoint": "newdbcluster.cluster-ro-############.us-west-2.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "10.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "09:33-10:03",
                "PreferredMaintenanceWindow": "sun:12:22-sun:12:52",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [],
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-########",
                    "Status": "active"
                  }
                ],
                "HostedZoneId": "Z1PVIF0EXAMPLE",
                "StorageEncrypted": true,
                "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/287364e4-33e3-4755-a3b0-a1b2c3d4e5f6",
                "DbClusterResourceId": "cluster-5DSB5IFQDDUVAWOUWM1EXAMPLE",
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:newdbcluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": false,
                "ClusterCreateTime": "2020-06-05T15:06:58.634Z",
                "EngineMode": "provisioned",
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": []
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `RestoreDBClusterFromSnapshot`, lines 35721-35769 of the model file, verbatim): To restore a DB cluster from a snapshot without VPC networking

```json
          {
            "title": "To restore a DB cluster from a snapshot without VPC networking",
            "documentation": "The following example restores an Aurora DB cluster from a DB cluster snapshot named sample-cluster-snapshot without VPC networking and with internet-based connectivity enabled through an internet access gateway. The EnableVPCNetworking and EnableInternetAccessGateway parameters must always be specified together. IAM database authentication is required when both parameters are specified.",
            "input": {
              "DBClusterIdentifier": "restored-cluster",
              "SnapshotIdentifier": "sample-cluster-snapshot",
              "Engine": "aurora-postgresql",
              "EnableVPCNetworking": false,
              "EnableInternetAccessGateway": true,
              "EnableIAMDatabaseAuthentication": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-west-2c",
                  "us-west-2a",
                  "us-west-2b"
                ],
                "BackupRetentionPeriod": 7,
                "DatabaseName": "",
                "DBClusterIdentifier": "restored-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "09:33-10:03",
                "PreferredMaintenanceWindow": "sun:12:22-sun:12:52",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-5DSB5IFQDDUVAWOUWM1EXAMPLE",
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:restored-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2020-06-05T15:06:58.634Z",
                "EngineMode": "provisioned",
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": []
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `RestoreDBClusterFromSnapshot`, lines 35770-35820 of the model file, verbatim): To restore a DB cluster from a snapshot with an associated IAM role

```json
          {
            "title": "To restore a DB cluster from a snapshot with an associated IAM role",
            "documentation": "The following example restores an Aurora PostgreSQL DB cluster from a snapshot and associates an IAM role for Amazon S3 import in a single call.",
            "input": {
              "DBClusterIdentifier": "restored-cluster",
              "SnapshotIdentifier": "test-instance-snapshot",
              "Engine": "aurora-postgresql",
              "AssociatedRoles": [
                {
                  "RoleArn": "arn:aws:iam::123456789012:role/RDSLoadFromS3",
                  "FeatureName": "s3Import"
                }
              ]
            },
            "output": {
              "DBCluster": {
                "DatabaseName": "",
                "DBClusterIdentifier": "restored-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "creating",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "09:33-10:03",
                "PreferredMaintenanceWindow": "sun:12:22-sun:12:52",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-5DSB5IFQDDUVAWOUWM1EXAMPLE",
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:restored-cluster",
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2024-06-05T15:06:58.634Z",
                "EngineMode": "provisioned",
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "AssociatedRoles": [
                  {
                    "RoleArn": "arn:aws:iam::123456789012:role/RDSLoadFromS3",
                    "FeatureName": "s3Import",
                    "Status": "ACTIVE"
                  }
                ]
              }
            }
          }
```

### `RestoreDBClusterToPointInTime`

- Restores a DB cluster to an arbitrary point in time. Users can restore to any point in time before `LatestRestorableTime` for up to `BackupRetentionPeriod` days. The target DB cluster is created from the source DB cluster with the same configuration as the original DB cluster, except that the new DB cluster is created with the default DB security group. Unless the `RestoreType` is set to `copy-on-write`, the restore may occur in a different Availability Zone (AZ) from the original DB cluster. The AZ where RDS restores the DB cluster depends on the AZs in the specified subnet group.<br>You can use the `EnableVPCNetworking` and `EnableInternetAccessGateway` parameters together to restore an Aurora PostgreSQL cluster without VPC networking and with internet-based connectivity. These two parameters must always be specified together. Set `EnableVPCNetworking` to `false` to disable the VPC network interface (ENI) for the cluster. `EnableInternetAccessGateway` enables internet-based connectivity through an internet access gateway. IAM database authentication is required and must be enabled using `EnableIAMDatabaseAuthentication`. Once the cluster is restored, you need to modify the DB cluster to update `MasterUserAuthenticationType` to `iam-db-auth`.<br>You can use the `AssociatedRoles` parameter to associate one or more Amazon Web Services Identity and Access Management (IAM) roles with an Aurora DB cluster when you restore it to a point in time.<br>Note:<br>For Aurora, this operation only restores the DB cluster, not the DB instances for that DB cluster. You must invoke the `CreateDBInstance` operation to create DB instances for the restored DB cluster, specifying the identifier of the restored DB cluster in `DBClusterIdentifier`. You can create DB instances only after the `RestoreDBClusterToPointInTime` operation has completed and the DB cluster is available.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=RestoreDBClusterToPointInTime`
- CLI: `aws rds restore-db-cluster-to-point-in-time`
- boto3: `restore_db_cluster_to_point_in_time` (client `rds`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole`

Request (`RestoreDBClusterToPointInTimeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the new DB cluster to be created.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `RestoreType` | string | no |  | The type of restore to be performed. You can specify one of the following values:<br>- `full-copy` - The new DB cluster is restored as a full copy of the source DB cluster.<br>- `copy-on-write` - The new DB cluster is restored as a clone of the source DB cluster.<br>If you don't specify a `RestoreType` value, then the new DB cluster is restored as a full copy of the source DB cluster.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `SourceDBClusterIdentifier` | string | no |  | The identifier of the source DB cluster from which to restore.<br>Constraints:<br>- Must match the identifier of an existing DBCluster.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `RestoreToTime` | timestamp | no |  | The date and time to restore the DB cluster to.<br>Valid Values: Value must be a time in Universal Coordinated Time (UTC) format<br>Constraints:<br>- Must be before the latest restorable time for the DB instance<br>- Must be specified if `UseLatestRestorableTime` parameter isn't provided<br>- Can't be specified if the `UseLatestRestorableTime` parameter is enabled<br>- Can't be specified if the `RestoreType` parameter is `copy-on-write`<br>Example: `2015-03-07T23:45:00Z`<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `UseLatestRestorableTime` | boolean | no |  | Specifies whether to restore the DB cluster to the latest restorable backup time. By default, the DB cluster isn't restored to the latest restorable backup time.<br>Constraints: Can't be specified if `RestoreToTime` parameter is provided.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Port` | integer | no |  | The port number on which the new DB cluster accepts connections.<br>Constraints: A value from `1150-65535`.<br>Default: The default port for the engine.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DBSubnetGroupName` | string | no |  | The DB subnet group name to use for the new DB cluster.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mydbsubnetgroup`<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `OptionGroupName` | string | no |  | The name of the option group for the new DB cluster.<br>DB clusters are associated with a default option group that can't be modified. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the new DB cluster belongs to.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to use when restoring an encrypted DB cluster from an encrypted DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>You can restore to a new DB cluster and encrypt the new DB cluster with a KMS key that is different from the KMS key used to encrypt the source DB cluster. The new DB cluster is encrypted with the KMS key identified by the `KmsKeyId` parameter.<br>If you don't specify a value for the `KmsKeyId` parameter, then the following occurs:<br>- If the DB cluster is encrypted, then the restored DB cluster is encrypted using the KMS key that was used to encrypt the source DB cluster.<br>- If the DB cluster isn't encrypted, then the restored DB cluster isn't encrypted.<br>If `DBClusterIdentifier` refers to a DB cluster that isn't encrypted, then the restore request is rejected.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon Aurora User Guide or [IAM database authentication for MariaDB, MySQL, and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. To disable backtracking, set this value to 0.<br>Default: 0<br>Constraints:<br>- If specified, this value must be set to a number from 0 to 259,200 (72 hours).<br>Valid for: Aurora MySQL DB clusters only |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB cluster is to export to CloudWatch Logs. The values in the list depend on the DB engine being used.<br>RDS for MySQL<br>Possible values are `error`, `general`, `slowquery`, and `iam-db-auth-error`.<br>RDS for PostgreSQL<br>Possible values are `postgresql`, `upgrade`, and `iam-db-auth-error`.<br>Aurora MySQL<br>Possible values are `audit`, `error`, `general`, `instance`, `slowquery`, and `iam-db-auth-error`.<br>Aurora PostgreSQL<br>Possible value are `instance`, `postgresql`, and `iam-db-auth-error`.<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DBClusterParameterGroupName` | string | no |  | The name of the custom DB cluster parameter group to associate with this DB cluster.<br>If the `DBClusterParameterGroupName` parameter is omitted, the default DB cluster parameter group for the specified engine is used.<br>Constraints:<br>- If supplied, must match the name of an existing DB cluster parameter group.<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB cluster. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The default is not to copy them.<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `Domain` | string | no |  | The Active Directory directory ID to restore the DB cluster in. The domain must be created prior to this operation.<br>For Amazon Aurora DB clusters, Amazon RDS can use Kerberos Authentication to authenticate users that connect to the DB cluster. For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/kerberos-authentication.html) in the Amazon Aurora User Guide.<br>Valid for: Aurora DB clusters only |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to be used when making API calls to the Directory Service.<br>Valid for: Aurora DB clusters only |
| `DBClusterInstanceClass` | string | no |  | The compute and memory capacity of the each DB instance in the Multi-AZ DB cluster, for example db.m6gd.xlarge. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines.<br>For the full list of DB instance classes, and availability for your engine, see [DB instance class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Valid for: Multi-AZ DB clusters only |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB cluster.<br>When specified for a Multi-AZ DB cluster, a value for the `Iops` parameter is required.<br>Valid Values: `aurora`, `aurora-iopt1` (Aurora DB clusters); `io1` (Multi-AZ DB clusters)<br>Default: `aurora` (Aurora DB clusters); `io1` (Multi-AZ DB clusters)<br>Valid for: Aurora DB clusters and Multi-AZ DB clusters |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB cluster is publicly accessible.<br>When the DB cluster is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB cluster's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB cluster's VPC. Access to the DB cluster is ultimately controlled by the security group it uses. That public access is not permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB cluster isn't publicly accessible, it is an internal DB cluster with a DNS name that resolves to a private IP address.<br>Default: The default behavior varies depending on whether `DBSubnetGroupName` is specified.<br>If `DBSubnetGroupName` isn't specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the default VPC in the target Region doesn’t have an internet gateway attached to it, the DB cluster is private.<br>- If the default VPC in the target Region has an internet gateway attached to it, the DB cluster is public.<br>If `DBSubnetGroupName` is specified, and `PubliclyAccessible` isn't specified, the following applies:<br>- If the subnets are part of a VPC that doesn’t have an internet gateway attached to it, the DB cluster is private.<br>- If the subnets are part of a VPC that has an internet gateway attached to it, the DB cluster is public.<br>Valid for: Multi-AZ DB clusters only |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for each DB instance in the Multi-AZ DB cluster.<br>For information about valid IOPS values, see [Amazon RDS Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide.<br>Constraints: Must be a multiple between .5 and 50 of the storage amount for the DB instance.<br>Valid for: Multi-AZ DB clusters only |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>Valid for: Aurora DB clusters only |
| `SourceDbClusterResourceId` | string | no |  | The resource ID of the source DB cluster from which to restore. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-2.md#serverlessv2scalingconfiguration) | no |  |  |
| `ScalingConfiguration` | [ScalingConfiguration](shapes-2.md#scalingconfiguration) | no |  | For DB clusters in `serverless` DB engine mode, the scaling properties of the DB cluster.<br>Valid for: Aurora DB clusters only |
| `EngineMode` | string | no |  | The engine mode of the new cluster. Specify `provisioned` or `serverless`, depending on the type of the cluster you are creating. You can create an Aurora Serverless v1 clone from a provisioned cluster, or a provisioned clone from an Aurora Serverless v1 cluster. To create a clone that is an Aurora Serverless v1 cluster, the original cluster must be an Aurora Serverless v1 cluster or an encrypted provisioned cluster. To create a full copy that is an Aurora Serverless v1 cluster, specify the engine mode `serverless`.<br>Valid for: Aurora DB clusters only |
| `RdsCustomClusterConfiguration` | [RdsCustomClusterConfiguration](shapes-2.md#rdscustomclusterconfiguration) | no |  | Reserved for future use. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB cluster. To turn off collecting Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, also set `MonitoringInterval` to a value other than `0`.<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. An example is `arn:aws:iam:123456789012:role/emaccess`.<br>If `MonitoringInterval` is set to a value other than `0`, supply a `MonitoringRoleArn` value. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to turn on Performance Insights for the DB cluster. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS issues an error. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Specify a minimum value of `1`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Default: Uses existing setting<br>Constraints:<br>- Must be a value from 1 to 35. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To view the time blocks available, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.Backups.BackupWindow) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB cluster.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB cluster into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB cluster to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB cluster into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB cluster past the end of standard support for that engine version. For more information, see the following sections:<br>- Amazon Aurora - [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide<br>- Amazon RDS - [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB cluster.<br>Valid Values:<br>- `cluster-auto-backup` - The DB cluster's automated backup. |
| `EnableVPCNetworking` | boolean | no |  | Specifies whether to enable VPC networking for the restored DB cluster. Set this parameter to `false` to create a cluster without the VPC network interface (ENI).<br>This parameter must be used together with `EnableInternetAccessGateway`. When both parameters are specified, IAM database authentication is required. You must also specify `EnableIAMDatabaseAuthentication`.<br>Valid for Cluster Type: Aurora PostgreSQL clusters |
| `EnableInternetAccessGateway` | boolean | no |  | Specifies that the restored DB cluster should use internet-based connectivity through an internet access gateway. This allows clients to connect to the cluster over the internet without requiring a VPC.<br>This parameter must be used together with `EnableVPCNetworking` set to `false`. When both parameters are specified, IAM database authentication is required. You must also specify `EnableIAMDatabaseAuthentication`.<br>Valid for Cluster Type: Aurora PostgreSQL clusters |
| `AssociatedRoles` | list<[DBClusterAssociatedRole](shapes-1.md#dbclusterassociatedrole)> | no | length 0..15 | A list of Amazon Web Services Identity and Access Management (IAM) roles to associate with the DB cluster when it's restored to a point in time. Each role grants the DB cluster permission to access other Amazon Web Services on your behalf. For each role, specify a role ARN and, optionally, the feature name (such as `s3Import`, `s3Export`, or `Lambda`).<br>Valid for Cluster Type: Aurora DB clusters only |
| `DataGroupRestoreConfigurations` | list<[DataGroupRestoreConfiguration](shapes-3.md#datagrouprestoreconfiguration)> | no | length ..100 | A list of the data groups to restore, with optional encryption settings for each one.<br>If you don't specify this parameter, Amazon RDS restores all of the data groups. If you specify it, Amazon RDS restores only the data groups in the list. Restored data groups get new identifiers. |

Response (`RestoreDBClusterToPointInTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterAutomatedBackupNotFoundFault`](shapes-1.md#dbclusterautomatedbackupnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterRoleQuotaExceededFault`](shapes-1.md#dbclusterrolequotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-2.md#insufficientdbclustercapacityfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-2.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-2.md#invalidrestorefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `RestoreDBClusterToPointInTime`, lines 36575-36631 of the model file, verbatim): To restore a DB cluster to a specified time

```json
          {
            "title": "To restore a DB cluster to a specified time",
            "documentation": "The following example restores the DB cluster named database-4 to the latest possible time. Using copy-on-write as the restore type restores the new DB cluster as a clone of the source DB cluster.",
            "input": {
              "DBClusterIdentifier": "sample-cluster-clone",
              "RestoreType": "copy-on-write",
              "SourceDBClusterIdentifier": "database-4",
              "UseLatestRestorableTime": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-west-2c",
                  "us-west-2a",
                  "us-west-2b"
                ],
                "BackupRetentionPeriod": 7,
                "DatabaseName": "",
                "DBClusterIdentifier": "sample-cluster-clone",
                "DBClusterParameterGroup": "default.aurora-postgresql10",
                "DBSubnetGroup": "default",
                "Status": "creating",
                "Endpoint": "sample-cluster-clone.cluster-############.us-west-2.rds.amazonaws.com",
                "ReaderEndpoint": "sample-cluster-clone.cluster-ro-############.us-west-2.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "10.7",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "09:33-10:03",
                "PreferredMaintenanceWindow": "sun:12:22-sun:12:52",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [],
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-########",
                    "Status": "active"
                  }
                ],
                "HostedZoneId": "Z1PVIF0EXAMPLE",
                "StorageEncrypted": true,
                "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/287364e4-33e3-4755-a3b0-a1b2c3d4e5f6",
                "DbClusterResourceId": "cluster-BIZ77GDSA2XBSTNPFW1EXAMPLE",
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:sample-cluster-clone",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": false,
                "CloneGroupId": "8d19331a-099a-45a4-b4aa-11aa22bb33cc44dd",
                "ClusterCreateTime": "2020-03-10T19:57:38.967Z",
                "EngineMode": "provisioned",
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `RestoreDBClusterToPointInTime`, lines 36632-36680 of the model file, verbatim): To restore an Aurora DB cluster to a point in time without VPC networking

```json
          {
            "title": "To restore an Aurora DB cluster to a point in time without VPC networking",
            "documentation": "The following example restores an Aurora DB cluster to the latest possible time without VPC networking and with internet-based connectivity enabled through an internet access gateway. The EnableVPCNetworking and EnableInternetAccessGateway parameters must always be specified together. IAM database authentication is required when both parameters are specified.",
            "input": {
              "DBClusterIdentifier": "sample-cluster-restored",
              "RestoreType": "copy-on-write",
              "SourceDBClusterIdentifier": "sample-cluster",
              "UseLatestRestorableTime": true,
              "EnableVPCNetworking": false,
              "EnableInternetAccessGateway": true,
              "EnableIAMDatabaseAuthentication": true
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
                "DatabaseName": "",
                "DBClusterIdentifier": "sample-cluster-restored",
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
                "DBClusterMembers": [],
                "VpcSecurityGroups": [],
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-ABCDEFGHIJKLMNOPQRSTUVWXYZ1234",
                "DBClusterArn": "arn:aws:rds:us-east-1:654654253058:cluster:sample-cluster-restored",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-01-15T22:14:02.000Z",
                "EngineMode": "provisioned",
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false
              }
            }
          }
```

### `RestoreDBInstanceFromDBSnapshot`

- Creates a new DB instance from a DB snapshot. The target database is created from the source database restore point with most of the source's original configuration, including the default security group and DB parameter group. By default, the new DB instance is created as a Single-AZ deployment, except when the instance is a SQL Server instance that has an option group associated with mirroring. In this case, the instance becomes a Multi-AZ deployment, not a Single-AZ deployment.<br>If you want to replace your original DB instance with the new, restored DB instance, then rename your original DB instance before you call the `RestoreDBInstanceFromDBSnapshot` operation. RDS doesn't allow two DB instances with the same name. After you have renamed your original DB instance with a different identifier, then you can pass the original name of the DB instance as the `DBInstanceIdentifier` in the call to the `RestoreDBInstanceFromDBSnapshot` operation. The result is that you replace the original DB instance with the DB instance created from the snapshot.<br>If you are restoring from a shared manual DB snapshot, the `DBSnapshotIdentifier` must be the ARN of the shared DB snapshot.<br>To restore from a DB snapshot with an unsupported engine version, you must first upgrade the engine version of the snapshot. For more information about upgrading a RDS for MySQL DB snapshot engine version, see [Upgrading a MySQL DB snapshot engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/mysql-upgrade-snapshot.html). For more information about upgrading a RDS for PostgreSQL DB snapshot engine version, [Upgrading a PostgreSQL DB snapshot engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBSnapshot.PostgreSQL.html).<br>Note:<br>This command doesn't apply to Aurora MySQL and Aurora PostgreSQL. For Aurora, use `RestoreDBClusterFromSnapshot`.
- HTTP: `POST /` with `Action=RestoreDBInstanceFromDBSnapshot`
- CLI: `aws rds restore-db-instance-from-db-snapshot`
- boto3: `restore_db_instance_from_db_snapshot` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceFromDBSnapshot`, `iam:PassRole`

Request (`RestoreDBInstanceFromDBSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The name of the DB instance to create from the DB snapshot. This parameter isn't case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 numbers, letters, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-snapshot-id` |
| `DBSnapshotIdentifier` | string | no |  | The identifier for the DB snapshot to restore from.<br>Constraints:<br>- Must match the identifier of an existing DB snapshot.<br>- Can't be specified when `DBClusterSnapshotIdentifier` is specified.<br>- Must be specified when `DBClusterSnapshotIdentifier` isn't specified.<br>- If you are restoring from a shared manual DB snapshot, the `DBSnapshotIdentifier` must be the ARN of the shared DB snapshot. |
| `DBInstanceClass` | string | no |  | The compute and memory capacity of the Amazon RDS DB instance, for example db.m4.large. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Default: The same DBInstanceClass as the original DB instance. |
| `Port` | integer | no |  | The port number on which the database accepts connections.<br>Default: The same port as the original DB instance<br>Constraints: Value must be `1150-65535` |
| `AvailabilityZone` | string | no |  | The Availability Zone (AZ) where the DB instance will be created.<br>Default: A random, system-chosen Availability Zone.<br>Constraint: You can't specify the `AvailabilityZone` parameter if the DB instance is a Multi-AZ deployment.<br>Example: `us-east-1a` |
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group to use for the new instance.<br>Constraints:<br>- If supplied, must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `MultiAZ` | boolean | no |  | Specifies whether the DB instance is a Multi-AZ deployment.<br>This setting doesn't apply to RDS Custom.<br>Constraint: You can't specify the `AvailabilityZone` parameter if the DB instance is a Multi-AZ deployment. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB instance's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB instance's VPC. Access to the DB instance is ultimately controlled by the security group it uses. That public access is not permitted if the security group assigned to the DB instance doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBInstance. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether to automatically apply minor version upgrades to the DB instance during the maintenance window.<br>If you restore an RDS Custom DB instance, you must disable this parameter.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `LicenseModel` | string | no |  | License model information for the restored DB instance.<br>Note:<br>License models for RDS for Db2 require additional configuration. The bring your own license (BYOL) model requires a custom parameter group and an Amazon Web Services License Manager self-managed license. The Db2 license through Amazon Web Services Marketplace model requires an Amazon Web Services Marketplace subscription. For more information, see [Amazon RDS for Db2 licensing options](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-licensing.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances.<br>Valid Values:<br>- RDS for Db2 - `bring-your-own-license \| marketplace-license`<br>- RDS for MariaDB - `general-public-license`<br>- RDS for Microsoft SQL Server - `license-included \| bring-your-own-media`<br>- RDS for MySQL - `general-public-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for PostgreSQL - `postgresql-license`<br>Default: Same as the source. |
| `DBName` | string | no |  | The name of the database for the restored DB instance.<br>This parameter only applies to RDS for Oracle and RDS for SQL Server DB instances. It doesn't apply to the other engines or to RDS Custom DB instances. |
| `Engine` | string | no |  | The database engine to use for the new instance.<br>This setting doesn't apply to RDS Custom.<br>Default: The same as source<br>Constraint: Must be compatible with the engine of the source. For example, you can restore a MariaDB 10.1 DB instance from a MySQL 5.6 snapshot.<br>Valid Values:<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `Iops` | integer | no |  | Specifies the amount of provisioned IOPS for the DB instance, expressed in I/O operations per second. If this parameter isn't specified, the IOPS value is taken from the backup. If this parameter is set to 0, the new instance is converted to a non-PIOPS instance. The conversion takes additional time, though your DB instance is available for connections before the conversion starts.<br>The provisioned IOPS value must follow the requirements for your database engine. For more information, see [Amazon RDS Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide.<br>Constraints: Must be an integer greater than 1000. |
| `StorageThroughput` | integer | no |  | Specifies the storage throughput value for the DB instance.<br>This setting doesn't apply to RDS Custom or Amazon Aurora. |
| `OptionGroupName` | string | no |  | The name of the option group to be used for the restored DB instance.<br>Permanent options, such as the TDE option for Oracle Advanced Security TDE, can't be removed from an option group, and that option group can't be removed from a DB instance after it is associated with a DB instance.<br>This setting doesn't apply to RDS Custom. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB instance.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>If you specify `io1`, `io2`, or `gp3`, you must also include a value for the `Iops` parameter.<br>Default: `io1` if the `Iops` parameter is specified, otherwise `gp3` |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption.<br>This setting doesn't apply to RDS Custom. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device.<br>This setting doesn't apply to RDS Custom. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB instance.<br>Default: The default EC2 VPC security group for the DB subnet group's VPC. |
| `Domain` | string | no |  | The Active Directory directory ID to restore the DB instance in. The domain/ must be created prior to this operation. Currently, you can create only Db2, MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances in an Active Directory Domain.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom. |
| `DomainFqdn` | string | no |  | The fully qualified domain name (FQDN) of an Active Directory domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `mymanagedADtest.mymanagedAD.mydomain` |
| `DomainOu` | string | no |  | The Active Directory organizational unit for your DB instance to join.<br>Constraints:<br>- Must be in the distinguished name format.<br>- Can't be longer than 64 characters.<br>Example: `OU=mymanagedADtestOU,DC=mymanagedADtest,DC=mymanagedAD,DC=mydomain` |
| `DomainAuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user joining the domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `arn:aws:secretsmanager:region:account-number:secret:myselfmanagedADtestsecret-123456` |
| `DomainDnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of your primary and secondary Active Directory domain controllers.<br>Constraints:<br>- Two IP addresses must be provided. If there isn't a secondary domain controller, use the IP address of the primary domain controller for both entries in the list.<br>Example: `123.124.125.126,234.235.236.237` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB instance to snapshots of the DB instance.<br>In most cases, tags aren't copied by default. However, when you restore a DB instance from a DB snapshot, RDS checks whether you specify new tags. If yes, the new tags are added to the restored DB instance. If there are no new tags, RDS looks for the tags from the source DB instance for the DB snapshot, and then adds those tags to the restored DB instance.<br>For more information, see [Copying tags to DB instance snapshots](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html#USER_Tagging.CopyTags) in the Amazon RDS User Guide. |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>This setting doesn't apply to RDS Custom DB instances. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping is disabled.<br>For more information about IAM database authentication, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs for the restored DB instance to export to CloudWatch Logs. The values in the list depend on the DB engine. For more information, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance.<br>This setting doesn't apply to RDS Custom. |
| `UseDefaultProcessorFeatures` | boolean | no |  | Specifies whether the DB instance class of the DB instance uses its default processor features.<br>This setting doesn't apply to RDS Custom. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this DB instance.<br>If you don't specify a value for `DBParameterGroupName`, then RDS uses the default `DBParameterGroup` for the specified DB engine.<br>This setting doesn't apply to RDS Custom.<br>Constraints:<br>- If supplied, must match the name of an existing DB parameter group.<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB instance. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html). |
| `EnableCustomerOwnedIp` | boolean | no |  | Specifies whether to enable a customer-owned IP address (CoIP) for an RDS on Outposts DB instance.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the DB instance from outside of its virtual private cloud (VPC) on your local network.<br>This setting doesn't apply to RDS Custom.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide. |
| `BackupTarget` | string | no |  | Specifies where automated backups and manual snapshots are stored for the restored DB instance.<br>Possible values are `local` (Dedicated Local Zone), `outposts` (Amazon Web Services Outposts), and `region` (Amazon Web Services Region). The default is `region`.<br>For more information, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide. |
| `CustomIamInstanceProfile` | string | no |  | The instance profile associated with the underlying Amazon EC2 instance of an RDS Custom DB instance. The instance profile must meet the following requirements:<br>- The profile must exist in your account.<br>- The profile must have an IAM role that Amazon EC2 has permissions to assume.<br>- The instance profile name and the associated IAM role name must start with the prefix `AWSRDSCustom`.<br>For the list of permissions required for the IAM role, see [Configure IAM and your VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-setup-orcl.html#custom-setup-orcl.iam-vpc) in the Amazon RDS User Guide.<br>This setting is required for RDS Custom. |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gibibytes) to allocate initially for the DB instance. Follow the allocation rules specified in CreateDBInstance.<br>This setting isn't valid for RDS for SQL Server.<br>Note:<br>Be sure to allocate enough storage for your new DB instance so that the restore operation can succeed. You can also allocate additional storage for future growth. |
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier for the Multi-AZ DB cluster snapshot to restore from.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Must match the identifier of an existing Multi-AZ DB cluster snapshot.<br>- Can't be specified when `DBSnapshotIdentifier` is specified.<br>- Must be specified when `DBSnapshotIdentifier` isn't specified.<br>- If you are restoring from a shared manual Multi-AZ DB cluster snapshot, the `DBClusterSnapshotIdentifier` must be the ARN of the shared snapshot.<br>- Can't be the identifier of an Aurora DB cluster snapshot. |
| `BackupRetentionPeriod` | integer | no |  | The number of days to retain automated backups. Setting this parameter to a positive number enables backups. Setting this parameter to 0 disables automated backups.<br>Note:<br>Enabling and disabling backups can result in a brief I/O suspension that lasts from a few seconds to a few minutes, depending on the size and class of your DB instance.<br>This setting doesn't apply to Amazon Aurora DB instances. The retention period for automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Default: Uses existing setting<br>Constraints:<br>- Must be a value from 0 to 35.<br>- Can't be set to 0 if the DB instance is a source to read replicas.<br>- Can't be set to 0 for an RDS Custom for Oracle DB instance. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod` parameter. Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible. The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. For more information, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora DB instances. The daily time range for creating automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to associate with this DB instance. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. When you specify this parameter, the DB instance uses reserved capacity from the specified reservation.<br>If you specify `AvailabilityZone`, Amazon RDS places the DB instance in that Availability Zone, and the reservation must cover it.<br>Constraints:<br>- The reservation must reserve capacity for the DB instance class and the database engine of the DB instance.<br>- If the reservation reserves capacity for a specific license model, the license model of the DB instance must match it.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- If you specify `AvailabilityZone`, it must be one of the Availability Zones of the reservation.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones. If the reservation covers more than two Availability Zones, Amazon RDS chooses the two that the DB instance uses.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses. |
| `DedicatedLogVolume` | boolean | no |  | Specifies whether to enable a dedicated log volume (DLV) for the DB instance. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB instance.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB instance into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB instance to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB instance into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB instance past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide.<br>This setting applies only to RDS for MySQL and RDS for PostgreSQL. For Amazon Aurora DB instances, the engine lifecycle support is managed by the DB cluster.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | A list of additional storage volumes to create for the DB instance. You can create up to three additional storage volumes using the names `rdsdbdata2`, `rdsdbdata3`, and `rdsdbdata4`. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to use to encrypt the restored DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you specify a value for the `KmsKeyId` parameter, Amazon RDS encrypts the restored DB instance with the specified KMS key. You can use this parameter to do the following:<br>- Encrypt a DB instance that you restore from an unencrypted DB snapshot.<br>- Re-encrypt the restored DB instance with a different KMS key from the one that encrypts the DB snapshot.<br>If you don't specify a value for the `KmsKeyId` parameter, the following occurs:<br>- If the DB snapshot in `DBSnapshotIdentifier` is encrypted, then Amazon RDS encrypts the restored DB instance with the KMS key that was used to encrypt the DB snapshot.<br>- If the DB snapshot in `DBSnapshotIdentifier` isn't encrypted, then the restored DB instance isn't encrypted.<br>Note:<br>If you restore from an encrypted DB snapshot that's shared from another Amazon Web Services account, then you must specify a value for this parameter. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager in the restored DB instance.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Applies to RDS for Oracle only. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |

Response (`RestoreDBInstanceFromDBSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`BackupPolicyNotFoundFault`](shapes-1.md#backuppolicynotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-2.md#invalidrestorefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `RestoreDBInstanceFromDBSnapshot`, lines 37046-37074 of the model file, verbatim): To restore a DB instance from a DB snapshot

```json
          {
            "title": "To restore a DB instance from a DB snapshot",
            "documentation": "The following example creates a new DB instance named db7-new-instance with the db.t3.small DB instance class from the specified DB snapshot. The source DB instance from which the snapshot was taken uses a deprecated DB instance class, so you can't upgrade it.",
            "input": {
              "DBInstanceIdentifier": "db7-new-instance",
              "DBSnapshotIdentifier": "db7-test-snapshot",
              "DBInstanceClass": "db.t3.small"
            },
            "output": {
              "DBInstance": {
                "DBInstanceIdentifier": "db7-new-instance",
                "DBInstanceClass": "db.t3.small",
                "Engine": "mysql",
                "DBInstanceStatus": "creating",
                "PreferredMaintenanceWindow": "mon:07:37-mon:08:07",
                "PendingModifiedValues": {},
                "MultiAZ": false,
                "EngineVersion": "5.7.22",
                "AutoMinorVersionUpgrade": true,
                "ReadReplicaDBInstanceIdentifiers": [],
                "LicenseModel": "general-public-license",
                "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:db7-new-instance",
                "IAMDatabaseAuthenticationEnabled": false,
                "PerformanceInsightsEnabled": false,
                "DeletionProtection": false,
                "AssociatedRoles": []
              }
            }
          }
```

### `RestoreDBInstanceFromS3`

- Amazon Relational Database Service (Amazon RDS) supports importing MySQL databases by using backup files. You can create a backup of your on-premises database, store it on Amazon Simple Storage Service (Amazon S3), and then restore the backup file onto a new Amazon RDS DB instance running MySQL. For more information, see [Restoring a backup into an Amazon RDS for MySQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Procedural.Importing.html) in the Amazon RDS User Guide.<br>This operation doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=RestoreDBInstanceFromS3`
- CLI: `aws rds restore-db-instance-from-s3`
- boto3: `restore_db_instance_from_s3` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:RestoreDBInstanceFromS3`, `iam:PassRole`

Request (`RestoreDBInstanceFromS3Message`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBName` | string | no |  | The name of the database to create when the DB instance is created. Follow the naming rules specified in `CreateDBInstance`. |
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gibibytes) to allocate initially for the DB instance. Follow the allocation rules specified in `CreateDBInstance`.<br>This setting isn't valid for RDS for SQL Server.<br>Note:<br>Be sure to allocate enough storage for your new DB instance so that the restore operation can succeed. You can also allocate additional storage for future growth. |
| `DBInstanceClass` | string | yes |  | The compute and memory capacity of the DB instance, for example db.m4.large. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Importing from Amazon S3 isn't supported on the db.t2.micro DB instance class. |
| `Engine` | string | yes |  | The name of the database engine to be used for this instance.<br>Valid Values: `mysql` |
| `MasterUsername` | string | no |  | The name for the master user.<br>Constraints:<br>- Must be 1 to 16 letters or numbers.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine. |
| `MasterUserPassword` | string | no | sensitive | The password for the master user.<br>Constraints:<br>- Can't be specified if `ManageMasterUserPassword` is turned on.<br>- Can include any printable ASCII character except "/", """, or "@". For RDS for Oracle, can't include the "&" (ampersand) or the "'" (single quotes) character.<br>Length Constraints:<br>- RDS for Db2 - Must contain from 8 to 128 characters.<br>- RDS for MariaDB - Must contain from 8 to 41 characters.<br>- RDS for Microsoft SQL Server - Must contain from 8 to 128 characters.<br>- RDS for MySQL - Must contain from 8 to 41 characters.<br>- RDS for Oracle - Must contain from 8 to 30 characters.<br>- RDS for PostgreSQL - Must contain from 8 to 128 characters. |
| `DBSecurityGroups` | list<string> | no |  | A list of DB security groups to associate with this DB instance.<br>Default: The default DB security group for the database engine. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups to associate with this DB instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone that the DB instance is created in. For information about Amazon Web Services Regions and Availability Zones, see [Regions and Availability Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html) in the Amazon RDS User Guide.<br>Default: A random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region.<br>Example: `us-east-1d`<br>Constraint: The `AvailabilityZone` parameter can't be specified if the DB instance is a Multi-AZ deployment. The specified Availability Zone must be in the same Amazon Web Services Region as the current endpoint. |
| `DBSubnetGroupName` | string | no |  | A DB subnet group to associate with this DB instance.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mydbsubnetgroup` |
| `PreferredMaintenanceWindow` | string | no |  | The time range each week during which system maintenance can occur, in Universal Coordinated Time (UTC). For more information, see [Amazon RDS Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html#Concepts.DBMaintenance) in the Amazon RDS User Guide.<br>Constraints:<br>- Must be in the format `ddd:hh24:mi-ddd:hh24:mi`.<br>- Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred backup window.<br>- Must be at least 30 minutes. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this DB instance.<br>If you do not specify a value for `DBParameterGroupName`, then the default `DBParameterGroup` for the specified DB engine is used. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Setting this parameter to a positive number enables backups. For more information, see `CreateDBInstance`. |
| `PreferredBackupWindow` | string | no |  | The time range each day during which automated backups are created if automated backups are enabled. For more information, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) in the Amazon RDS User Guide.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `Port` | integer | no |  | The port number on which the database accepts connections.<br>Type: Integer<br>Valid Values: `1150`-`65535`<br>Default: `3306` |
| `MultiAZ` | boolean | no |  | Specifies whether the DB instance is a Multi-AZ deployment. If the DB instance is a Multi-AZ deployment, you can't set the `AvailabilityZone` parameter. |
| `EngineVersion` | string | no |  | The version number of the database engine to use. Choose the latest minor version of your database engine. For information about engine versions, see `CreateDBInstance`, or call `DescribeDBEngineVersions`. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether to automatically apply minor engine upgrades to the DB instance during the maintenance window. By default, minor engine upgrades are not applied automatically.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `LicenseModel` | string | no |  | The license model for this DB instance. Use `general-public-license`. |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to allocate initially for the DB instance. For information about valid IOPS values, see [Amazon RDS Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide. |
| `StorageThroughput` | integer | no |  | Specifies the storage throughput value for the DB instance.<br>This setting doesn't apply to RDS Custom or Amazon Aurora. |
| `OptionGroupName` | string | no |  | The name of the option group to associate with this DB instance. If this argument is omitted, the default option group for the specified engine is used. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB instance's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB instance's VPC. Access to the DB instance is ultimately controlled by the security group it uses. That public access is not permitted if the security group assigned to the DB instance doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBInstance. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | A list of tags to associate with this DB instance. For more information, see [Tagging Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the Amazon RDS User Guide. |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB instance.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>If you specify `io1`, `io2`, or `gp3`, you must also include a value for the `Iops` parameter.<br>Default: `io1` if the `Iops` parameter is specified; otherwise `gp2` |
| `StorageEncrypted` | boolean | no |  | Specifies whether the new DB instance is encrypted or not. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If the `StorageEncrypted` parameter is enabled, and you do not specify a value for the `KmsKeyId` parameter, then Amazon RDS will use your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB instance to snapshots of the DB instance. By default, tags are not copied. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collecting Enhanced Monitoring metrics, specify 0.<br>If `MonitoringRoleArn` is specified, then you must also set `MonitoringInterval` to a value other than 0.<br>Valid Values: 0, 1, 5, 10, 15, 30, 60<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, see [Setting Up and Enabling Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.OS.html#USER_Monitoring.OS.Enabling) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than 0, then you must supply a `MonitoringRoleArn` value. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information about IAM database authentication, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide. |
| `SourceEngine` | string | yes |  | The name of the engine of your source database.<br>Valid Values: `mysql` |
| `SourceEngineVersion` | string | yes |  | The version of the database that the backup files were created from.<br>MySQL versions 5.6 and 5.7 are supported.<br>Example: `5.6.40` |
| `S3BucketName` | string | yes |  | The name of your Amazon S3 bucket that contains your database backup file. |
| `S3Prefix` | string | no |  | The prefix of your Amazon S3 bucket. |
| `S3IngestionRoleArn` | string | yes |  | An Amazon Web Services Identity and Access Management (IAM) role with a trust policy and a permissions policy that allows Amazon RDS to access your Amazon S3 bucket. For information about this role, see [Creating an IAM role manually](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Procedural.Importing.html#MySQL.Procedural.Importing.Enabling.IAM) in the Amazon RDS User Guide. |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | Specifies the mode of Database Insights to enable for the DB instance.<br>Note:<br>Aurora DB instances inherit this value from the DB cluster, so you can't change this value. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to enable Performance Insights for the DB instance.<br>For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you do not specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data. The default is 7 days. The following values are valid:<br>- 7<br>- month \* 31, where month is a number of months from 1-23<br>- 731<br>For example, the following values are valid:<br>- 93 (3 months \* 31)<br>- 341 (11 months \* 31)<br>- 589 (19 months \* 31)<br>- 731<br>If you specify a retention period such as 94, which isn't a valid value, RDS issues an error. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB instance is to export to CloudWatch Logs. The values in the list depend on the DB engine being used. For more information, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance. |
| `UseDefaultProcessorFeatures` | boolean | no |  | Specifies whether the DB instance class of the DB instance uses its default processor features. |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the DB instance. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html). |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance.<br>For more information about this setting, including limitations that apply to it, see [Managing capacity automatically with Amazon RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.Autoscaling) in the Amazon RDS User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>Valid Values:<br>- `IPV4`<br>- `DUAL`<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to associate with this DB instance. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. When you specify this parameter, the DB instance uses reserved capacity from the specified reservation.<br>If you specify `AvailabilityZone`, Amazon RDS places the DB instance in that Availability Zone, and the reservation must cover it.<br>Constraints:<br>- The reservation must reserve capacity for the DB instance class and the database engine of the DB instance.<br>- If the reservation reserves capacity for a specific license model, the license model of the DB instance must match it.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- If you specify `AvailabilityZone`, it must be one of the Availability Zones of the reservation.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones. If the reservation covers more than two Availability Zones, Amazon RDS chooses the two that the DB instance uses.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses. |
| `DedicatedLogVolume` | boolean | no |  | Specifies whether to enable a dedicated log volume (DLV) for the DB instance. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB instance.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB instance into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB instance to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB instance into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB instance past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide.<br>This setting applies only to RDS for MySQL and RDS for PostgreSQL. For Amazon Aurora DB instances, the engine lifecycle support is managed by the DB cluster.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | A list of additional storage volumes to modify or delete for the DB instance. You can modify or delete up to three additional storage volumes using the names `rdsdbdata2`, `rdsdbdata3`, and `rdsdbdata4`. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |

Response (`RestoreDBInstanceFromS3Result`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`BackupPolicyNotFoundFault`](shapes-1.md#backuppolicynotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidS3BucketFault`](shapes-2.md#invalids3bucketfault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

### `RestoreDBInstanceToPointInTime`

- Restores a DB instance to an arbitrary point in time. You can restore to any point in time before the time identified by the `LatestRestorableTime` property. You can restore to a point up to the number of days specified by the `BackupRetentionPeriod` property.<br>The target database is created with most of the original configuration, but in a system-selected Availability Zone, with the default security group, the default subnet group, and the default DB parameter group. By default, the new DB instance is created as a single-AZ deployment except when the instance is a SQL Server instance that has an option group that is associated with mirroring; in this case, the instance becomes a mirrored deployment and not a single-AZ deployment.<br>Note:<br>This operation doesn't apply to Aurora MySQL and Aurora PostgreSQL. For Aurora, use `RestoreDBClusterToPointInTime`.
- HTTP: `POST /` with `Action=RestoreDBInstanceToPointInTime`
- CLI: `aws rds restore-db-instance-to-point-in-time`
- boto3: `restore_db_instance_to_point_in_time` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceToPointInTime`, `iam:PassRole`

Request (`RestoreDBInstanceToPointInTimeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBInstanceIdentifier` | string | no |  | The identifier of the source DB instance from which to restore.<br>Constraints:<br>- Must match the identifier of an existing DB instance. |
| `TargetDBInstanceIdentifier` | string | yes |  | The name of the new DB instance to create.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `RestoreTime` | timestamp | no |  | The date and time to restore from.<br>Constraints:<br>- Must be a time in Universal Coordinated Time (UTC) format.<br>- Must be before the latest restorable time for the DB instance.<br>- Can't be specified if the `UseLatestRestorableTime` parameter is enabled.<br>Example: `2009-09-07T23:45:00Z` |
| `UseLatestRestorableTime` | boolean | no |  | Specifies whether the DB instance is restored from the latest backup time. By default, the DB instance isn't restored from the latest backup time.<br>Constraints:<br>- Can't be specified if the `RestoreTime` parameter is provided. |
| `DBInstanceClass` | string | no |  | The compute and memory capacity of the Amazon RDS DB instance, for example db.m4.large. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Default: The same DB instance class as the original DB instance. |
| `Port` | integer | no |  | The port number on which the database accepts connections.<br>Default: The same port as the original DB instance.<br>Constraints:<br>- The value must be `1150-65535`. |
| `AvailabilityZone` | string | no |  | The Availability Zone (AZ) where the DB instance will be created.<br>Default: A random, system-chosen Availability Zone.<br>Constraints:<br>- You can't specify the `AvailabilityZone` parameter if the DB instance is a Multi-AZ deployment.<br>Example: `us-east-1a` |
| `DBSubnetGroupName` | string | no |  | The DB subnet group name to use for the new instance.<br>Constraints:<br>- If supplied, must match the name of an existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `MultiAZ` | boolean | no |  | Secifies whether the DB instance is a Multi-AZ deployment.<br>This setting doesn't apply to RDS Custom.<br>Constraints:<br>- You can't specify the `AvailabilityZone` parameter if the DB instance is a Multi-AZ deployment. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB cluster is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB cluster's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB cluster's VPC. Access to the DB cluster is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBInstance. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether minor version upgrades are applied automatically to the DB instance during the maintenance window.<br>This setting doesn't apply to RDS Custom.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `LicenseModel` | string | no |  | The license model information for the restored DB instance.<br>Note:<br>License models for RDS for Db2 require additional configuration. The bring your own license (BYOL) model requires a custom parameter group and an Amazon Web Services License Manager self-managed license. The Db2 license through Amazon Web Services Marketplace model requires an Amazon Web Services Marketplace subscription. For more information, see [Amazon RDS for Db2 licensing options](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-licensing.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances.<br>Valid Values:<br>- RDS for Db2 - `bring-your-own-license \| marketplace-license`<br>- RDS for MariaDB - `general-public-license`<br>- RDS for Microsoft SQL Server - `license-included \| bring-your-own-media`<br>- RDS for MySQL - `general-public-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for PostgreSQL - `postgresql-license`<br>Default: Same as the source. |
| `DBName` | string | no |  | The database name for the restored DB instance.<br>This parameter doesn't apply to the following DB instances:<br>- RDS Custom<br>- RDS for Db2<br>- RDS for MariaDB<br>- RDS for MySQL |
| `Engine` | string | no |  | The database engine to use for the new instance.<br>This setting doesn't apply to RDS Custom.<br>Valid Values:<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web`<br>Default: The same as source<br>Constraints:<br>- Must be compatible with the engine of the source. |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to initially allocate for the DB instance.<br>This setting doesn't apply to SQL Server.<br>Constraints:<br>- Must be an integer greater than 1000. |
| `StorageThroughput` | integer | no |  | The storage throughput value for the DB instance.<br>This setting doesn't apply to RDS Custom or Amazon Aurora. |
| `OptionGroupName` | string | no |  | The name of the option group to use for the restored DB instance.<br>Permanent options, such as the TDE option for Oracle Advanced Security TDE, can't be removed from an option group, and that option group can't be removed from a DB instance after it is associated with a DB instance<br>This setting doesn't apply to RDS Custom. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the restored DB instance to snapshots of the DB instance. By default, tags are not copied. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `StorageType` | string | no |  | The storage type to associate with the DB instance.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>Default: `io1`, if the `Iops` parameter is specified. Otherwise, `gp3`.<br>Constraints:<br>- If you specify `io1`, `io2`, or `gp3`, you must also include a value for the `Iops` parameter. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption.<br>This setting doesn't apply to RDS Custom. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device.<br>This setting doesn't apply to RDS Custom. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB instance.<br>Default: The default EC2 VPC security group for the DB subnet group's VPC. |
| `Domain` | string | no |  | The Active Directory directory ID to restore the DB instance in. Create the domain before running this command. Currently, you can create only the MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances in an Active Directory Domain.<br>This setting doesn't apply to RDS Custom.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide. |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainFqdn` | string | no |  | The fully qualified domain name (FQDN) of an Active Directory domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `mymanagedADtest.mymanagedAD.mydomain` |
| `DomainOu` | string | no |  | The Active Directory organizational unit for your DB instance to join.<br>Constraints:<br>- Must be in the distinguished name format.<br>- Can't be longer than 64 characters.<br>Example: `OU=mymanagedADtestOU,DC=mymanagedADtest,DC=mymanagedAD,DC=mydomain` |
| `DomainAuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user joining the domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `arn:aws:secretsmanager:region:account-number:secret:myselfmanagedADtestsecret-123456` |
| `DomainDnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of your primary and secondary Active Directory domain controllers.<br>Constraints:<br>- Two IP addresses must be provided. If there isn't a secondary domain controller, use the IP address of the primary domain controller for both entries in the list.<br>Example: `123.124.125.126,234.235.236.237` |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>This setting doesn't apply to RDS Custom.<br>For more information about IAM database authentication, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide. |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB instance is to export to CloudWatch Logs. The values in the list depend on the DB engine being used. For more information, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance.<br>This setting doesn't apply to RDS Custom. |
| `UseDefaultProcessorFeatures` | boolean | no |  | Specifies whether the DB instance class of the DB instance uses its default processor features.<br>This setting doesn't apply to RDS Custom. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to associate with this DB instance.<br>If you do not specify a value for `DBParameterGroupName`, then the default `DBParameterGroup` for the specified DB engine is used.<br>This setting doesn't apply to RDS Custom.<br>Constraints:<br>- If supplied, must match the name of an existing DB parameter group.<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html). |
| `SourceDbiResourceId` | string | no |  | The resource ID of the source DB instance from which to restore. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance.<br>For more information about this setting, including limitations that apply to it, see [Managing capacity automatically with Amazon RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.Autoscaling) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom. |
| `EnableCustomerOwnedIp` | boolean | no |  | Specifies whether to enable a customer-owned IP address (CoIP) for an RDS on Outposts DB instance.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the DB instance from outside of its virtual private cloud (VPC) on your local network.<br>This setting doesn't apply to RDS Custom.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide.<br>Valid Values:<br>- `IPV4`<br>- `DUAL` |
| `SourceDBInstanceAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) of the replicated automated backups from which to restore, for example, `arn:aws:rds:us-east-1:123456789012:auto-backup:ab-L2IJCEXJP7XQ7HOJ4SIEXAMPLE`.<br>This setting doesn't apply to RDS Custom. |
| `BackupTarget` | string | no |  | The location for storing automated backups and manual snapshots for the restored DB instance.<br>Valid Values:<br>- `local` (Dedicated Local Zone)<br>- `outposts` (Amazon Web Services Outposts)<br>- `region` (Amazon Web Services Region)<br>Default: `region`<br>For more information, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide. |
| `CustomIamInstanceProfile` | string | no |  | The instance profile associated with the underlying Amazon EC2 instance of an RDS Custom DB instance. The instance profile must meet the following requirements:<br>- The profile must exist in your account.<br>- The profile must have an IAM role that Amazon EC2 has permissions to assume.<br>- The instance profile name and the associated IAM role name must start with the prefix `AWSRDSCustom`.<br>For the list of permissions required for the IAM role, see [Configure IAM and your VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-setup-orcl.html#custom-setup-orcl.iam-vpc) in the Amazon RDS User Guide.<br>This setting is required for RDS Custom. |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gibibytes) to allocate initially for the DB instance. Follow the allocation rules specified in `CreateDBInstance`.<br>This setting isn't valid for RDS for SQL Server.<br>Note:<br>Be sure to allocate enough storage for your new DB instance so that the restore operation can succeed. You can also allocate additional storage for future growth. |
| `BackupRetentionPeriod` | integer | no |  | The number of days to retain automated backups. Setting this parameter to a positive number enables backups. Setting this parameter to 0 disables automated backups.<br>Note:<br>Enabling and disabling backups can result in a brief I/O suspension that lasts from a few seconds to a few minutes, depending on the size and class of your DB instance.<br>This setting doesn't apply to Amazon Aurora DB instances. The retention period for automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Default: Uses existing setting<br>Constraints:<br>- Must be a value from 0 to 35.<br>- Can't be set to 0 if the DB instance is a source to read replicas.<br>- Can't be set to 0 for an RDS Custom for Oracle DB instance. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod` parameter. Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible. The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. For more information, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora DB instances. The daily time range for creating automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to associate with this DB instance. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. When you specify this parameter, the DB instance uses reserved capacity from the specified reservation.<br>If you specify `AvailabilityZone`, Amazon RDS places the DB instance in that Availability Zone, and the reservation must cover it.<br>Constraints:<br>- The reservation must reserve capacity for the DB instance class and the database engine of the DB instance.<br>- If the reservation reserves capacity for a specific license model, the license model of the DB instance must match it.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- If you specify `AvailabilityZone`, it must be one of the Availability Zones of the reservation.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones. If the reservation covers more than two Availability Zones, Amazon RDS chooses the two that the DB instance uses.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses. |
| `DedicatedLogVolume` | boolean | no |  | Specifies whether to enable a dedicated log volume (DLV) for the DB instance. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB instance.<br>Note:<br>By default, this value is set to `open-source-rds-extended-support`, which enrolls your DB instance into Amazon RDS Extended Support. At the end of standard support, you can avoid charges for Extended Support by setting the value to `open-source-rds-extended-support-disabled`. In this case, RDS automatically upgrades your restored DB instance to a higher engine version, if the major engine version is past its end of standard support date.<br>You can use this setting to enroll your DB instance into Amazon RDS Extended Support. With RDS Extended Support, you can run the selected major engine version on your DB instance past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide.<br>This setting applies only to RDS for MySQL and RDS for PostgreSQL. For Amazon Aurora DB instances, the engine lifecycle support is managed by the DB cluster.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>Default: `open-source-rds-extended-support` |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | A list of additional storage volumes to restore to the DB instance. You can restore up to three additional storage volumes using the names `rdsdbdata2`, `rdsdbdata3`, and `rdsdbdata4`. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to use to encrypt the restored DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you specify a value for the `KmsKeyId` parameter, Amazon RDS encrypts the restored DB instance with the specified KMS key. You can use this parameter to do the following:<br>- Encrypt a DB instance that you restore from an unencrypted source DB instance or automated backup.<br>- Re-encrypt the restored DB instance with a different KMS key from the one that encrypts the source DB instance or automated backup.<br>If you don't specify a value for the `KmsKeyId` parameter, the following occurs:<br>- If the source DB instance in `SourceDBInstanceIdentifier` is encrypted, then Amazon RDS encrypts the restored DB instance with the KMS key that was used to encrypt the source DB instance.<br>- If the source DB instance in `SourceDBInstanceIdentifier` isn't encrypted, then the restored DB instance isn't encrypted. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager in the restored DB instance.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Applies to RDS for Oracle only. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>If you don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |

Response (`RestoreDBInstanceToPointInTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`BackupPolicyNotFoundFault`](shapes-1.md#backuppolicynotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBInstanceAutomatedBackupNotFoundFault`](shapes-1.md#dbinstanceautomatedbackupnotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidRestoreFault`](shapes-2.md#invalidrestorefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`PointInTimeRestoreNotEnabledFault`](shapes-2.md#pointintimerestorenotenabledfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `RestoreDBInstanceToPointInTime`, lines 37937-38024 of the model file, verbatim): To restore a DB instance to a point in time

```json
          {
            "title": "To restore a DB instance to a point in time",
            "documentation": "The following example restores test-instance to a new DB instance named restored-test-instance, as of the specified time.",
            "input": {
              "SourceDBInstanceIdentifier": "test-instance",
              "TargetDBInstanceIdentifier": "restored-test-instance",
              "RestoreTime": "2018-07-30T23:45:00.000Z"
            },
            "output": {
              "DBInstance": {
                "PubliclyAccessible": true,
                "MasterUsername": "mymasteruser",
                "MonitoringInterval": 0,
                "LicenseModel": "general-public-license",
                "VpcSecurityGroups": [
                  {
                    "Status": "active",
                    "VpcSecurityGroupId": "sg-e5e5b0d2"
                  }
                ],
                "CopyTagsToSnapshot": false,
                "OptionGroupMemberships": [
                  {
                    "Status": "in-sync",
                    "OptionGroupName": "default:mysql-5-6"
                  }
                ],
                "PendingModifiedValues": {},
                "Engine": "mysql",
                "MultiAZ": false,
                "DBSecurityGroups": [],
                "DBParameterGroups": [
                  {
                    "DBParameterGroupName": "default.mysql5.6",
                    "ParameterApplyStatus": "in-sync"
                  }
                ],
                "AutoMinorVersionUpgrade": true,
                "PreferredBackupWindow": "12:58-13:28",
                "DBSubnetGroup": {
                  "Subnets": [
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-77e8db03",
                      "SubnetAvailabilityZone": {
                        "Name": "us-west-2a"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-c39989a1",
                      "SubnetAvailabilityZone": {
                        "Name": "us-west-2b"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-4b267b0d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-west-2c"
                      }
                    }
                  ],
                  "DBSubnetGroupName": "default",
                  "VpcId": "vpc-c1c5b3a3",
                  "DBSubnetGroupDescription": "default",
                  "SubnetGroupStatus": "Complete"
                },
                "ReadReplicaDBInstanceIdentifiers": [],
                "AllocatedStorage": 200,
                "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:restored-test-instance",
                "BackupRetentionPeriod": 7,
                "DBName": "sample",
                "PreferredMaintenanceWindow": "tue:10:16-tue:10:46",
                "DBInstanceStatus": "available",
                "EngineVersion": "5.6.27",
                "AvailabilityZone": "us-west-2b",
                "DomainMemberships": [],
                "StorageType": "gp2",
                "DbiResourceId": "db-VNZUCCBTEDC4WR7THXNJO72HVQ",
                "CACertificateIdentifier": "rds-ca-2015",
                "StorageEncrypted": false,
                "DBInstanceClass": "db.t2.small",
                "DbInstancePort": 0,
                "DBInstanceIdentifier": "restored-test-instance"
              }
            }
          }
```

### `RevokeDBSecurityGroupIngress`

- Revokes ingress from a DBSecurityGroup for previously authorized IP ranges or EC2 or VPC security groups. Required parameters for this API are one of CIDRIP, EC2SecurityGroupId for VPC, or (EC2SecurityGroupOwnerId and either EC2SecurityGroupName or EC2SecurityGroupId).<br>Note:<br>EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 User Guide, the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/), and [Moving a DB instance not in a VPC into a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=RevokeDBSecurityGroupIngress`
- CLI: `aws rds revoke-db-security-group-ingress`
- boto3: `revoke_db_security_group_ingress` (client `rds`)
- IAM actions: `rds:RevokeDBSecurityGroupIngress`

Request (`RevokeDBSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | yes |  | The name of the DB security group to revoke ingress from. |
| `CIDRIP` | string | no |  | The IP range to revoke access from. Must be a valid CIDR range. If `CIDRIP` is specified, `EC2SecurityGroupName`, `EC2SecurityGroupId` and `EC2SecurityGroupOwnerId` can't be provided. |
| `EC2SecurityGroupName` | string | no |  | The name of the EC2 security group to revoke access from. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, EC2SecurityGroupOwnerId and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |
| `EC2SecurityGroupId` | string | no |  | The id of the EC2 security group to revoke access from. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, EC2SecurityGroupOwnerId and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |
| `EC2SecurityGroupOwnerId` | string | no |  | The Amazon Web Services account number of the owner of the EC2 security group specified in the `EC2SecurityGroupName` parameter. The Amazon Web Services access key ID isn't an acceptable value. For VPC DB security groups, `EC2SecurityGroupId` must be provided. Otherwise, EC2SecurityGroupOwnerId and either `EC2SecurityGroupName` or `EC2SecurityGroupId` must be provided. |

Response (`RevokeDBSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSecurityGroup` | [DBSecurityGroup](shapes-2.md#dbsecuritygroup) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`InvalidDBSecurityGroupStateFault`](shapes-2.md#invaliddbsecuritygroupstatefault)

Example from the model (`smithy.api#examples` of `RevokeDBSecurityGroupIngress`, lines 38486-38496 of the model file, verbatim): To revoke ingress for a DB security group

```json
          {
            "title": "To revoke ingress for a DB security group",
            "documentation": "This example revokes ingress for the specified CIDR block associated with the specified DB security group.",
            "input": {
              "DBSecurityGroupName": "mydbsecuritygroup",
              "CIDRIP": "203.0.113.5/32"
            },
            "output": {
              "DBSecurityGroup": {}
            }
          }
```

### `StartActivityStream`

- Starts a database activity stream to monitor activity on the database. For more information, see [Monitoring Amazon Aurora with Database Activity Streams](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/DBActivityStreams.html) in the Amazon Aurora User Guide or [Monitoring Amazon RDS with Database Activity Streams](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DBActivityStreams.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=StartActivityStream`
- CLI: `aws rds start-activity-stream`
- boto3: `start_activity_stream` (client `rds`)
- IAM actions: `rds:StartActivityStream`

Request (`StartActivityStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the DB cluster, for example, `arn:aws:rds:us-east-1:12345667890:cluster:das-cluster`. |
| `Mode` | [ActivityStreamMode](shapes-1.md#activitystreammode) | yes |  | Specifies the mode of the database activity stream. Database events such as a change or access generate an activity stream event. The database session can handle these events either synchronously or asynchronously. |
| `KmsKeyId` | string | yes |  | The Amazon Web Services KMS key identifier for encrypting messages in the database activity stream. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `ApplyImmediately` | boolean | no |  | Specifies whether or not the database activity stream is to start as soon as possible, regardless of the maintenance window for the database. |
| `EngineNativeAuditFieldsIncluded` | boolean | no |  | Specifies whether the database activity stream includes engine-native audit fields. This option applies to an Oracle or Microsoft SQL Server DB instance. By default, no engine-native audit fields are included. |

Response (`StartActivityStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Web Services KMS key identifier for encryption of messages in the database activity stream. |
| `KinesisStreamName` | string |  | The name of the Amazon Kinesis data stream to be used for the database activity stream. |
| `Status` | [ActivityStreamStatus](shapes-1.md#activitystreamstatus) |  | The status of the database activity stream. |
| `Mode` | [ActivityStreamMode](shapes-1.md#activitystreammode) |  | The mode of the database activity stream. |
| `EngineNativeAuditFieldsIncluded` | boolean |  | Indicates whether engine-native audit fields are included in the database activity stream. |
| `ApplyImmediately` | boolean |  | Indicates whether or not the database activity stream will start as soon as possible, regardless of the maintenance window for the database. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartActivityStream`, lines 39295-39311 of the model file, verbatim): To start a database activity stream

```json
          {
            "title": "To start a database activity stream",
            "documentation": "The following example starts an asynchronous activity stream to monitor an Aurora cluster named my-pg-cluster.",
            "input": {
              "ResourceArn": "arn:aws:rds:us-east-1:1234567890123:cluster:my-pg-cluster",
              "Mode": "async",
              "KmsKeyId": "arn:aws:kms:us-east-1:1234567890123:key/a12c345d-6ef7-890g-h123-456i789jk0l1",
              "ApplyImmediately": true
            },
            "output": {
              "KmsKeyId": "arn:aws:kms:us-east-1:1234567890123:key/a12c345d-6ef7-890g-h123-456i789jk0l1",
              "KinesisStreamName": "aws-rds-das-cluster-0ABCDEFGHI1JKLM2NOPQ3R4S",
              "Status": "starting",
              "Mode": "async",
              "ApplyImmediately": true
            }
          }
```

### `StartDBCluster`

- Starts an Amazon Aurora DB cluster that was stopped using the Amazon Web Services console, the stop-db-cluster CLI command, or the `StopDBCluster` operation.<br>For more information, see [Stopping and Starting an Aurora Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-cluster-stop-start.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=StartDBCluster`
- CLI: `aws rds start-db-cluster`
- boto3: `start_db_cluster` (client `rds`)
- IAM actions: `rds:StartDBCluster`

Request (`StartDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the Amazon Aurora DB cluster to be started. This parameter is stored as a lowercase string. |

Response (`StartDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBShardGroupStateFault`](shapes-2.md#invaliddbshardgroupstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `StartDBCluster`, lines 39434-39453 of the model file, verbatim): To start a DB cluster

```json
          {
            "title": "To start a DB cluster",
            "documentation": "The following example starts a DB cluster and its DB instances.",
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

### `StartDBInstance`

- Starts an Amazon RDS DB instance that was stopped using the Amazon Web Services console, the stop-db-instance CLI command, or the `StopDBInstance` operation.<br>For more information, see [Starting an Amazon RDS DB instance That Was Previously Stopped](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_StartInstance.html) in the Amazon RDS User Guide.<br>Note:<br>This command doesn't apply to RDS Custom, Aurora MySQL, and Aurora PostgreSQL. For Aurora DB clusters, use `StartDBCluster` instead.
- HTTP: `POST /` with `Action=StartDBInstance`
- CLI: `aws rds start-db-instance`
- boto3: `start_db_instance` (client `rds`)
- IAM actions: `rds:StartDBInstance`

Request (`StartDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The user-supplied instance identifier. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation for the DB instance to use after it starts. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name.<br>Specify this parameter when the DB instance stopped using a reservation, or when you want the DB instance to use a different reservation.<br>If you omit this parameter, and the DB instance kept a DB capacity reservation when it stopped, Amazon RDS starts the DB instance in that reservation.<br>If that reservation is deleted, ended, or cancelled, the DB instance still starts. Amazon RDS starts the DB instance outside the reservation, on unreserved capacity, and it charges on-demand prices for the DB instance.<br>If that reservation has no available capacity in the Availability Zone of the DB instance, the request fails. Amazon RDS doesn't start the DB instance, and it doesn't wait for capacity in that Availability Zone. Specify a reservation that has available capacity in that Availability Zone, or retry the request after the reservation has available capacity.<br>Constraints:<br>- The reservation must be in the `active` state.<br>- The reservation must reserve capacity for the DB instance class and the engine of the DB instance.<br>- The reservation must cover the Availability Zone of the DB instance, and it must have available capacity in that Availability Zone. |

Response (`StartDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `StartDBInstance`, lines 39539-39550 of the model file, verbatim): To start a DB instance

```json
          {
            "title": "To start a DB instance",
            "documentation": "The following example starts the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "test-instance"
            },
            "output": {
              "DBInstance": {
                "DBInstanceStatus": "starting"
              }
            }
          }
```

### `StartDBInstanceAutomatedBackupsReplication`

- Enables replication of automated backups to a different Amazon Web Services Region.<br>This command doesn't apply to RDS Custom.<br>For more information, see [Replicating Automated Backups to Another Amazon Web Services Region](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReplicateBackups.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=StartDBInstanceAutomatedBackupsReplication`
- CLI: `aws rds start-db-instance-automated-backups-replication`
- boto3: `start_db_instance_automated_backups_replication` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:StartDBInstanceAutomatedBackupsReplication`

Request (`StartDBInstanceAutomatedBackupsReplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDBInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the source DB instance for the replicated automated backups, for example, `arn:aws:rds:us-west-2:123456789012:db:mydatabase`. |
| `BackupRetentionPeriod` | integer | no |  | The retention period for the replicated automated backups. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of the replicated automated backups. The KMS key ID is the Amazon Resource Name (ARN) for the KMS encryption key in the destination Amazon Web Services Region, for example, `arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE`. |
| `PreSignedUrl` | string | no | sensitive | In an Amazon Web Services GovCloud (US) Region, an URL that contains a Signature Version 4 signed request for the `StartDBInstanceAutomatedBackupsReplication` operation to call in the Amazon Web Services Region of the source DB instance. The presigned URL must be a valid request for the `StartDBInstanceAutomatedBackupsReplication` API operation that can run in the Amazon Web Services Region that contains the source DB instance.<br>This setting applies only to Amazon Web Services GovCloud (US) Regions. It's ignored in other Amazon Web Services Regions.<br>To learn how to generate a Signature Version 4 signed request, see [Authenticating Requests: Using Query Parameters (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html) and [Signature Version 4 Signing Process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>Note:<br>If you are using an Amazon Web Services SDK tool or the CLI, you can specify `SourceRegion` (or `--source-region` for the CLI) instead of specifying `PreSignedUrl` manually. Specifying `SourceRegion` autogenerates a presigned URL that is a valid request for the operation that can run in the source Amazon Web Services Region. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  | A list of tags to associate with the replicated automated backups. |

Response (`StartDBInstanceAutomatedBackupsReplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstanceAutomatedBackup` | [DBInstanceAutomatedBackup](shapes-3.md#dbinstanceautomatedbackup) |  |  |

Errors: [`DBInstanceAutomatedBackupQuotaExceededFault`](shapes-1.md#dbinstanceautomatedbackupquotaexceededfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceAutomatedBackupStateFault`](shapes-2.md#invaliddbinstanceautomatedbackupstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault)

Example from the model (`smithy.api#examples` of `StartDBInstanceAutomatedBackupsReplication`, lines 39585-39615 of the model file, verbatim): To enable cross-Region automated backups

```json
          {
            "title": "To enable cross-Region automated backups",
            "documentation": "The following example replicates automated backups from a DB instance in the US East (N. Virginia) Region. The backup retention period is 14 days.",
            "input": {
              "SourceDBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db",
              "BackupRetentionPeriod": 14
            },
            "output": {
              "DBInstanceAutomatedBackup": {
                "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db",
                "DbiResourceId": "db-JKIB2GFQ5RV7REPLZA4EXAMPLE",
                "Region": "us-east-1",
                "DBInstanceIdentifier": "new-orcl-db",
                "RestoreWindow": {},
                "AllocatedStorage": 20,
                "Status": "pending",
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
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/rds/2014-10-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
