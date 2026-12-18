---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune/service/2014-10-31/neptune-2014-10-31.json
---

# Amazon Neptune operations (neptune) (part 2/2)

## Signature / Usage

Operations of `neptune` (sdkId `Neptune`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ModifyDBInstance`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=ModifyDBInstance&Version=2014-10-31
```

## Options / Props

### `ModifyDBInstance`

- Modifies settings for a DB instance. You can change one or more database configuration parameters by specifying these parameters and the new values in the request. To learn what modifications you can make to your DB instance, call DescribeValidDBInstanceModifications before you call ModifyDBInstance.
- HTTP: `POST /` with `Action=ModifyDBInstance`
- CLI: `aws neptune modify-db-instance`
- boto3: `modify_db_instance` (client `neptune`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This value is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `AllocatedStorage` | integer | no |  | Not supported by Neptune. |
| `DBInstanceClass` | string | no |  | The new compute and memory capacity of the DB instance, for example, `db.m4.large`. Not all DB instance classes are available in all Amazon Regions.<br>If you modify the DB instance class, an outage occurs during the change. The change is applied during the next maintenance window, unless `ApplyImmediately` is specified as `true` for this request.<br>Default: Uses existing setting |
| `DBSubnetGroupName` | string | no |  | The new DB subnet group for the DB instance. You can use this parameter to move your DB instance to a different VPC.<br>Changing the subnet group causes an outage during the change. The change is applied during the next maintenance window, unless you specify `true` for the `ApplyImmediately` parameter.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mySubnetGroup` |
| `DBSecurityGroups` | list<string> | no |  | A list of DB security groups to authorize on this DB instance. Changing this setting doesn't result in an outage and the change is asynchronously applied as soon as possible.<br>Constraints:<br>- If supplied, must match existing DBSecurityGroups. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to authorize on this DB instance. This change is asynchronously applied as soon as possible.<br>Not applicable. The associated list of EC2 VPC security groups is managed by the DB cluster. For more information, see ModifyDBCluster.<br>Constraints:<br>- If supplied, must match existing VpcSecurityGroupIds. |
| `ApplyImmediately` | boolean | no |  | Specifies whether the modifications in this request and any pending modifications are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the DB instance.<br>If this parameter is set to `false`, changes to the DB instance are applied during the next maintenance window. Some parameter changes can cause an outage and are applied on the next call to RebootDBInstance, or the next failure reboot.<br>Default: `false` |
| `MasterUserPassword` | string | no |  | Not supported by Neptune. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to apply to the DB instance. Changing this setting doesn't result in an outage. The parameter group name itself is changed immediately, but the actual parameter changes are not applied until you reboot the instance without failover. The db instance will NOT be rebooted automatically and the parameter changes will NOT be applied during the next maintenance window.<br>Default: Uses existing setting<br>Constraints: The DB parameter group must be in the same DB parameter group family as this DB instance. |
| `BackupRetentionPeriod` | integer | no |  | Not applicable. The retention period for automated backups is managed by the DB cluster. For more information, see ModifyDBCluster.<br>Default: Uses existing setting |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled.<br>Not applicable. The daily time range for creating automated backups is managed by the DB cluster. For more information, see ModifyDBCluster.<br>Constraints:<br>- Must be in the format hh24:mi-hh24:mi<br>- Must be in Universal Time Coordinated (UTC)<br>- Must not conflict with the preferred maintenance window<br>- Must be at least 30 minutes |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range (in UTC) during which system maintenance can occur, which might result in an outage. Changing this parameter doesn't result in an outage, except in the following situation, and the change is asynchronously applied as soon as possible. If there are pending actions that cause a reboot, and the maintenance window is changed to include the current time, then changing this parameter will cause a reboot of the DB instance. If moving this window to the current time, there must be at least 30 minutes between the current time and end of the window to ensure pending changes are applied.<br>Default: Uses existing setting<br>Format: ddd:hh24:mi-ddd:hh24:mi<br>Valid Days: Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun<br>Constraints: Must be at least 30 minutes |
| `MultiAZ` | boolean | no |  | Specifies if the DB instance is a Multi-AZ deployment. Changing this parameter doesn't result in an outage and the change is applied during the next maintenance window unless the `ApplyImmediately` parameter is set to `true` for this request. |
| `EngineVersion` | string | no |  | The version number of the database engine to upgrade to. Currently, setting this parameter has no effect. To upgrade your database engine to the most recent release, use the ApplyPendingMaintenanceAction API. |
| `AllowMajorVersionUpgrade` | boolean | no |  | Indicates that major version upgrades are allowed. Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates that minor version upgrades are applied automatically to the DB instance during the maintenance window. Changing this parameter doesn't result in an outage except in the following case and the change is asynchronously applied as soon as possible. An outage will result if this parameter is set to `true` during the maintenance window, and a newer minor version is available, and Neptune has enabled auto patching for that engine version. |
| `LicenseModel` | string | no |  | Not supported by Neptune. |
| `Iops` | integer | no |  | The new Provisioned IOPS (I/O operations per second) value for the instance.<br>Changing this setting doesn't result in an outage and the change is applied during the next maintenance window unless the `ApplyImmediately` parameter is set to `true` for this request.<br>Default: Uses existing setting |
| `OptionGroupName` | string | no |  | (Not supported by Neptune) |
| `NewDBInstanceIdentifier` | string | no |  | The new DB instance identifier for the DB instance when renaming a DB instance. When you change the DB instance identifier, an instance reboot will occur immediately if you set `Apply Immediately` to true, or will occur during the next maintenance window if `Apply Immediately` to false. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `StorageType` | string | no |  | Not applicable. In Neptune the storage type is managed at the DB Cluster level. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device. |
| `CACertificateIdentifier` | string | no |  | Indicates the certificate that needs to be associated with the instance. |
| `Domain` | string | no |  | Not supported. |
| `CopyTagsToSnapshot` | boolean | no |  | True to copy all tags from the DB instance to snapshots of the DB instance, and otherwise false. The default is false. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collecting Enhanced Monitoring metrics, specify 0. The default is 0.<br>If `MonitoringRoleArn` is specified, then you must also set `MonitoringInterval` to a value other than 0.<br>Valid Values: `0, 1, 5, 10, 15, 30, 60` |
| `DBPortNumber` | integer | no |  | The port number on which the database accepts connections.<br>The value of the `DBPortNumber` parameter must not match any of the port values specified for options in the option group for the DB instance.<br>Your database will restart when you change the `DBPortNumber` value regardless of the value of the `ApplyImmediately` parameter.<br>Default: `8182` |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB instance is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address. |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits Neptune to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`.<br>If `MonitoringInterval` is set to a value other than 0, then you must supply a `MonitoringRoleArn` value. |
| `DomainIAMRoleName` | string | no |  | Not supported |
| `PromotionTier` | integer | no |  | A value that specifies the order in which a Read Replica is promoted to the primary instance after a failure of the existing primary instance.<br>Default: 1<br>Valid Values: 0 - 15 |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | True to enable mapping of Amazon Identity and Access Management (IAM) accounts to database accounts, and otherwise false.<br>You can enable IAM database authentication for the following database engines<br>Not applicable. Mapping Amazon IAM accounts to database accounts is managed by the DB cluster. For more information, see ModifyDBCluster.<br>Default: `false` |
| `EnablePerformanceInsights` | boolean | no |  | (Not supported by Neptune) |
| `PerformanceInsightsKMSKeyId` | string | no |  | (Not supported by Neptune) |
| `CloudwatchLogsExportConfiguration` | [CloudwatchLogsExportConfiguration](shapes-1.md#cloudwatchlogsexportconfiguration) | no |  | The configuration setting for the log types to be enabled for export to CloudWatch Logs for a specific DB instance or DB cluster. |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is disabled. See [Deleting a DB Instance](https://docs.aws.amazon.com/neptune/latest/userguide/manage-console-instances-delete.html). |

Response (`ModifyDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBUpgradeDependencyFailureFault`](shapes-1.md#dbupgradedependencyfailurefault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InsufficientDBInstanceCapacityFault`](shapes-1.md#insufficientdbinstancecapacityfault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-1.md#invaliddbsecuritygroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`OptionGroupNotFoundFault`](shapes-1.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-1.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-1.md#storagetypenotsupportedfault)

### `ModifyDBParameterGroup`

- Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Note:<br>Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot without failover to the DB instance associated with the parameter group before the change can take effect.<br>Important:<br>After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully complete the modify action before the parameter group is used as the default for a new DB instance. This is especially important for parameters that are critical when creating the default database for a DB instance, such as the character set for the default database defined by the `character_set_database` parameter. You can use the Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB parameter group has been created or modified.
- HTTP: `POST /` with `Action=ModifyDBParameterGroup`
- CLI: `aws neptune modify-db-parameter-group`
- boto3: `modify_db_parameter_group` (client `neptune`)
- IAM actions: `rds:ModifyDBParameterGroup`

Request (`ModifyDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- If supplied, must match the name of an existing DBParameterGroup. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | yes |  | An array of parameter names, values, and the apply method for the parameter update. At least one parameter name, value, and apply method must be supplied; subsequent arguments are optional. A maximum of 20 parameters can be modified in a single request.<br>Valid Values (for the application method): `immediate \| pending-reboot`<br>Note:<br>You can use the immediate value with dynamic parameters only. You can use the pending-reboot value for both dynamic and static parameters, and changes are applied when you reboot the DB instance without failover. |

Response (`DBParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroupName` | string |  | Provides the name of the DB parameter group. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `ModifyDBSubnetGroup`

- Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the Amazon Region.
- HTTP: `POST /` with `Action=ModifyDBSubnetGroup`
- CLI: `aws neptune modify-db-subnet-group`
- boto3: `modify_db_subnet_group` (client `neptune`)
- IAM actions: `rds:ModifyDBSubnetGroup`

Request (`ModifyDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the DB subnet group. This value is stored as a lowercase string. You can't modify the default subnet group.<br>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.<br>Example: `mySubnetgroup` |
| `DBSubnetGroupDescription` | string | no |  | The description for the DB subnet group. |
| `SubnetIds` | list<string> | yes |  | The EC2 subnet IDs for the DB subnet group. |

Response (`ModifyDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`SubnetAlreadyInUse`](shapes-1.md#subnetalreadyinuse)

### `ModifyEventSubscription`

- Modifies an existing event notification subscription. Note that you can't modify the source identifiers using this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and RemoveSourceIdentifierFromSubscription calls.<br>You can see a list of the event categories for a given SourceType by using the DescribeEventCategories action.
- HTTP: `POST /` with `Action=ModifyEventSubscription`
- CLI: `aws neptune modify-event-subscription`
- boto3: `modify_event_subscription` (client `neptune`)
- IAM actions: `rds:ModifyEventSubscription`

Request (`ModifyEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the event notification subscription. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by a DB instance, you would set this parameter to db-instance. if this value is not specified, all events are returned.<br>Valid values: db-instance \| db-parameter-group \| db-security-group \| db-snapshot |
| `EventCategories` | list<string> | no |  | A list of event categories for a SourceType that you want to subscribe to. You can see a list of the categories for a given SourceType by using the DescribeEventCategories action. |
| `Enabled` | boolean | no |  | A Boolean value; set to true to activate the subscription. |

Response (`ModifyEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-1.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-1.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-1.md#snstopicarnnotfoundfault), [`SubscriptionCategoryNotFoundFault`](shapes-1.md#subscriptioncategorynotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `ModifyGlobalCluster`

- Modify a setting for an Amazon Neptune global cluster. You can change one or more database configuration parameters by specifying these parameters and their new values in the request.
- HTTP: `POST /` with `Action=ModifyGlobalCluster`
- CLI: `aws neptune modify-global-cluster`
- boto3: `modify_global_cluster` (client `neptune`)
- IAM actions: `rds:ModifyGlobalCluster`

Request (`ModifyGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The DB cluster identifier for the global cluster being modified. This parameter is not case-sensitive.<br>Constraints: Must match the identifier of an existing global database cluster. |
| `NewGlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | A new cluster identifier to assign to the global database. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Example: `my-cluster2` |
| `DeletionProtection` | boolean | no |  | Indicates whether the global database has deletion protection enabled. The global database cannot be deleted when deletion protection is enabled. |
| `EngineVersion` | string | no |  | The version number of the database engine to which you want to upgrade. Changing this parameter will result in an outage. The change is applied during the next maintenance window unless `ApplyImmediately` is enabled.<br>To list all of the available Neptune engine versions, use the following command: |
| `AllowMajorVersionUpgrade` | boolean | no |  | A value that indicates whether major version upgrades are allowed.<br>Constraints: You must allow major version upgrades if you specify a value for the `EngineVersion` parameter that is a different major version than the DB cluster's current version.<br>If you upgrade the major version of a global database, the cluster and DB instance parameter groups are set to the default parameter groups for the new version, so you will need to apply any custom parameter groups after completing the upgrade. |

Response (`ModifyGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`GlobalClusterAlreadyExistsFault`](shapes-1.md#globalclusteralreadyexistsfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `PromoteReadReplicaDBCluster`

- Not supported.
- HTTP: `POST /` with `Action=PromoteReadReplicaDBCluster`
- CLI: `aws neptune promote-read-replica-db-cluster`
- boto3: `promote_read_replica_db_cluster` (client `neptune`)
- IAM actions: `rds:PromoteReadReplicaDBCluster`

Request (`PromoteReadReplicaDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | Not supported. |

Response (`PromoteReadReplicaDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `RebootDBInstance`

- You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the instance for the changes to take effect.<br>Rebooting a DB instance restarts the database engine service. Rebooting a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.
- HTTP: `POST /` with `Action=RebootDBInstance`
- CLI: `aws neptune reboot-db-instance`
- boto3: `reboot_db_instance` (client `neptune`)
- IAM actions: `rds:RebootDBInstance`

Request (`RebootDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `ForceFailover` | boolean | no |  | When `true`, the reboot is conducted through a MultiAZ failover.<br>Constraint: You can't specify `true` if the instance is not configured for MultiAZ. |

Response (`RebootDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-1.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `RemoveFromGlobalCluster`

- Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone cluster with read-write capability instead of being read-only, and no longer receives data from the primary cluster.
- HTTP: `POST /` with `Action=RemoveFromGlobalCluster`
- CLI: `aws neptune remove-from-global-cluster`
- boto3: `remove_from_global_cluster` (client `neptune`)
- IAM actions: `rds:RemoveFromGlobalCluster`

Request (`RemoveFromGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the Neptune global database from which to detach the specified Neptune DB cluster. |
| `DbClusterIdentifier` | string | yes |  | The Amazon Resource Name (ARN) identifying the cluster to be detached from the Neptune global database cluster. |

Response (`RemoveFromGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

### `RemoveRoleFromDBCluster`

- Disassociates an Identity and Access Management (IAM) role from a DB cluster.
- HTTP: `POST /` with `Action=RemoveRoleFromDBCluster`
- CLI: `aws neptune remove-role-from-db-cluster`
- boto3: `remove_role_from_db_cluster` (client `neptune`)
- IAM actions: `rds:RemoveRoleFromDBCluster`, `iam:PassRole`

Request (`RemoveRoleFromDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to disassociate the IAM role from. |
| `RoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role to disassociate from the DB cluster, for example `arn:aws:iam::123456789012:role/NeptuneAccessRole`. |
| `FeatureName` | string | no |  | The name of the feature for the DB cluster that the IAM role is to be disassociated from. For the list of supported feature names, see DescribeDBEngineVersions. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterRoleNotFoundFault`](shapes-1.md#dbclusterrolenotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault)

### `RemoveSourceIdentifierFromSubscription`

- Removes a source identifier from an existing event notification subscription.
- HTTP: `POST /` with `Action=RemoveSourceIdentifierFromSubscription`
- CLI: `aws neptune remove-source-identifier-from-subscription`
- boto3: `remove_source_identifier_from_subscription` (client `neptune`)
- IAM actions: `rds:RemoveSourceIdentifierFromSubscription`

Request (`RemoveSourceIdentifierFromSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the event notification subscription you want to remove a source identifier from. |
| `SourceIdentifier` | string | yes |  | The source identifier to be removed from the subscription, such as the DB instance identifier for a DB instance or the name of a security group. |

Response (`RemoveSourceIdentifierFromSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`SourceNotFoundFault`](shapes-1.md#sourcenotfoundfault), [`SubscriptionNotFoundFault`](shapes-1.md#subscriptionnotfoundfault)

### `RemoveTagsFromResource`

- Removes metadata tags from an Amazon Neptune resource.
- HTTP: `POST /` with `Action=RemoveTagsFromResource`
- CLI: `aws neptune remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `neptune`)
- IAM actions: `rds:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Neptune resource that the tags are removed from. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an Amazon Resource Name (ARN)](https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing). |
| `TagKeys` | list<string> | yes |  | The tag key (name) of the tag to be removed. |

Response: none

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault)

### `ResetDBClusterParameterGroup`

- Modifies the parameters of a DB cluster parameter group to the default value. To reset specific parameters submit a list of the following: `ParameterName` and `ApplyMethod`. To reset the entire DB cluster parameter group, specify the `DBClusterParameterGroupName` and `ResetAllParameters` parameters.<br>When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to `pending-reboot` to take effect on the next DB instance restart or RebootDBInstance request. You must call RebootDBInstance for every DB instance in your DB cluster that you want the updated static parameter to apply to.
- HTTP: `POST /` with `Action=ResetDBClusterParameterGroup`
- CLI: `aws neptune reset-db-cluster-parameter-group`
- boto3: `reset_db_cluster_parameter_group` (client `neptune`)
- IAM actions: `rds:ResetDBClusterParameterGroup`

Request (`ResetDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group to reset. |
| `ResetAllParameters` | boolean | no |  | A value that is set to `true` to reset all parameters in the DB cluster parameter group to their default values, and `false` otherwise. You can't use this parameter if there is a list of parameter names specified for the `Parameters` parameter. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of parameter names in the DB cluster parameter group to reset to the default values. You can't use this parameter if the `ResetAllParameters` parameter is set to `true`. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `ResetDBParameterGroup`

- Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific parameters, provide a list of the following: `ParameterName` and `ApplyMethod`. To reset the entire DB parameter group, specify the `DBParameterGroup` name and `ResetAllParameters` parameters. When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to `pending-reboot` to take effect on the next DB instance restart or `RebootDBInstance` request.
- HTTP: `POST /` with `Action=ResetDBParameterGroup`
- CLI: `aws neptune reset-db-parameter-group`
- boto3: `reset_db_parameter_group` (client `neptune`)
- IAM actions: `rds:ResetDBParameterGroup`

Request (`ResetDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must match the name of an existing DBParameterGroup. |
| `ResetAllParameters` | boolean | no |  | Specifies whether (`true`) or not (`false`) to reset all parameters in the DB parameter group to default values.<br>Default: `true` |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | To reset the entire DB parameter group, specify the `DBParameterGroup` name and `ResetAllParameters` parameters. To reset specific parameters, provide a list of the following: `ParameterName` and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Valid Values (for Apply method): `pending-reboot` |

Response (`DBParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroupName` | string |  | Provides the name of the DB parameter group. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-1.md#invaliddbparametergroupstatefault)

### `RestoreDBClusterFromSnapshot`

- Creates a new DB cluster from a DB snapshot or DB cluster snapshot.<br>If a DB snapshot is specified, the target DB cluster is created from the source DB snapshot with a default configuration and default security group.<br>If a DB cluster snapshot is specified, the target DB cluster is created from the source DB cluster restore point with the same configuration as the original source DB cluster, except that the new DB cluster is created with the default security group.
- HTTP: `POST /` with `Action=RestoreDBClusterFromSnapshot`
- CLI: `aws neptune restore-db-cluster-from-snapshot`
- boto3: `restore_db_cluster_from_snapshot` (client `neptune`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole`

Request (`RestoreDBClusterFromSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of EC2 Availability Zones that instances in the restored DB cluster can be created in. |
| `DBClusterIdentifier` | string | yes |  | The name of the DB cluster to create from the DB snapshot or DB cluster snapshot. This parameter isn't case-sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Example: `my-snapshot-id` |
| `SnapshotIdentifier` | string | yes |  | The identifier for the DB snapshot or DB cluster snapshot to restore from.<br>You can use either the name or the Amazon Resource Name (ARN) to specify a DB cluster snapshot. However, you can use only the ARN to specify a DB snapshot.<br>Constraints:<br>- Must match the identifier of an existing Snapshot. |
| `Engine` | string | yes |  | The database engine to use for the new DB cluster.<br>Default: The same as source<br>Constraint: Must be compatible with the engine of the source |
| `EngineVersion` | string | no |  | The version of the database engine to use for the new DB cluster. |
| `Port` | integer | no |  | The port number on which the new DB cluster accepts connections.<br>Constraints: Value must be `1150-65535`<br>Default: The same port as the original DB cluster. |
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group to use for the new DB cluster.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mySubnetgroup` |
| `DatabaseName` | string | no |  | Not supported. |
| `OptionGroupName` | string | no |  | (Not supported by Neptune) |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the new DB cluster will belong to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the restored DB cluster. |
| `KmsKeyId` | string | no |  | The Amazon KMS key identifier to use when restoring an encrypted DB cluster from a DB snapshot or DB cluster snapshot.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a DB cluster with the same Amazon account that owns the KMS encryption key used to encrypt the new DB cluster, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>If you do not specify a value for the `KmsKeyId` parameter, then the following will occur:<br>- If the DB snapshot or DB cluster snapshot in `SnapshotIdentifier` is encrypted, then the restored DB cluster is encrypted using the KMS key that was used to encrypt the DB snapshot or DB cluster snapshot.<br>- If the DB snapshot or DB cluster snapshot in `SnapshotIdentifier` is not encrypted, then the restored DB cluster is not encrypted. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | True to enable mapping of Amazon Identity and Access Management (IAM) accounts to database accounts, and otherwise false.<br>Default: `false` |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB cluster is to export to Amazon CloudWatch Logs. |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with the new DB cluster.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is disabled. |
| `CopyTagsToSnapshot` | boolean | no |  | If set to `true`, tags are copied to any snapshot of the restored DB cluster that is created. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB cluster.<br>Valid values: `standard`, `iopt1`<br>Default: `standard` |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4` – ( the default ) The DB cluster uses only IPv4 addresses for communication.<br>- `DUAL` – The DB cluster uses both IPv4 and IPv6 addresses for communication. The DB subnet group associated with the cluster must support IPv6. |

Response (`RestoreDBClusterFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-1.md#insufficientdbclustercapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBSnapshotStateFault`](shapes-1.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-1.md#invalidrestorefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupportedFault`](shapes-1.md#networktypenotsupportedfault), [`OptionGroupNotFoundFault`](shapes-1.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `RestoreDBClusterToPointInTime`

- Restores a DB cluster to an arbitrary point in time. Users can restore to any point in time before `LatestRestorableTime` for up to `BackupRetentionPeriod` days. The target DB cluster is created from the source DB cluster with the same configuration as the original DB cluster, except that the new DB cluster is created with the default DB security group.<br>Note:<br>This action only restores the DB cluster, not the DB instances for that DB cluster. You must invoke the CreateDBInstance action to create DB instances for the restored DB cluster, specifying the identifier of the restored DB cluster in `DBClusterIdentifier`. You can create DB instances only after the `RestoreDBClusterToPointInTime` action has completed and the DB cluster is available.
- HTTP: `POST /` with `Action=RestoreDBClusterToPointInTime`
- CLI: `aws neptune restore-db-cluster-to-point-in-time`
- boto3: `restore_db_cluster_to_point_in_time` (client `neptune`)
- IAM actions: `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole`

Request (`RestoreDBClusterToPointInTimeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The name of the new DB cluster to be created.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |
| `RestoreType` | string | no |  | The type of restore to be performed. You can specify one of the following values:<br>- `full-copy` - The new DB cluster is restored as a full copy of the source DB cluster.<br>- `copy-on-write` - The new DB cluster is restored as a clone of the source DB cluster.<br>If you don't specify a `RestoreType` value, then the new DB cluster is restored as a full copy of the source DB cluster. |
| `SourceDBClusterIdentifier` | string | yes |  | The identifier of the source DB cluster from which to restore.<br>Constraints:<br>- Must match the identifier of an existing DBCluster. |
| `RestoreToTime` | timestamp | no |  | The date and time to restore the DB cluster to.<br>Valid Values: Value must be a time in Universal Coordinated Time (UTC) format<br>Constraints:<br>- Must be before the latest restorable time for the DB instance<br>- Must be specified if `UseLatestRestorableTime` parameter is not provided<br>- Cannot be specified if `UseLatestRestorableTime` parameter is true<br>- Cannot be specified if `RestoreType` parameter is `copy-on-write`<br>Example: `2015-03-07T23:45:00Z` |
| `UseLatestRestorableTime` | boolean | no |  | A value that is set to `true` to restore the DB cluster to the latest restorable backup time, and `false` otherwise.<br>Default: `false`<br>Constraints: Cannot be specified if `RestoreToTime` parameter is provided. |
| `Port` | integer | no |  | The port number on which the new DB cluster accepts connections.<br>Constraints: Value must be `1150-65535`<br>Default: The same port as the original DB cluster. |
| `DBSubnetGroupName` | string | no |  | The DB subnet group name to use for the new DB cluster.<br>Constraints: If supplied, must match the name of an existing DBSubnetGroup.<br>Example: `mySubnetgroup` |
| `OptionGroupName` | string | no |  | (Not supported by Neptune) |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of VPC security groups that the new DB cluster belongs to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be applied to the restored DB cluster. |
| `KmsKeyId` | string | no |  | The Amazon KMS key identifier to use when restoring an encrypted DB cluster from an encrypted DB cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a DB cluster with the same Amazon account that owns the KMS encryption key used to encrypt the new DB cluster, then you can use the KMS key alias instead of the ARN for the KMS encryption key.<br>You can restore to a new DB cluster and encrypt the new DB cluster with a KMS key that is different than the KMS key used to encrypt the source DB cluster. The new DB cluster is encrypted with the KMS key identified by the `KmsKeyId` parameter.<br>If you do not specify a value for the `KmsKeyId` parameter, then the following will occur:<br>- If the DB cluster is encrypted, then the restored DB cluster is encrypted using the KMS key that was used to encrypt the source DB cluster.<br>- If the DB cluster is not encrypted, then the restored DB cluster is not encrypted.<br>If `DBClusterIdentifier` refers to a DB cluster that is not encrypted, then the restore request is rejected. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | True to enable mapping of Amazon Identity and Access Management (IAM) accounts to database accounts, and otherwise false.<br>Default: `false` |
| `EnableCloudwatchLogsExports` | list<string> | no |  | The list of logs that the restored DB cluster is to export to CloudWatch Logs. |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to associate with the new DB cluster.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `DeletionProtection` | boolean | no |  | A value that indicates whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection is disabled. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-1.md#serverlessv2scalingconfiguration) | no |  | Contains the scaling configuration of a Neptune Serverless DB cluster.<br>For more information, see [Using Amazon Neptune Serverless](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-serverless-using.html) in the Amazon Neptune User Guide. |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the DB cluster.<br>Valid values: `standard`, `iopt1`<br>Default: `standard` |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>Valid Values:<br>- `IPV4` – ( the default ) The DB cluster uses only IPv4 addresses for communication.<br>- `DUAL` – The DB cluster uses both IPv4 and IPv6 addresses for communication. The DB subnet group associated with the cluster must support IPv6. |

Response (`RestoreDBClusterToPointInTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBClusterQuotaExceededFault`](shapes-1.md#dbclusterquotaexceededfault), [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InsufficientDBClusterCapacityFault`](shapes-1.md#insufficientdbclustercapacityfault), [`InsufficientStorageClusterCapacityFault`](shapes-1.md#insufficientstorageclustercapacityfault), [`InvalidDBClusterSnapshotStateFault`](shapes-1.md#invaliddbclustersnapshotstatefault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBSnapshotStateFault`](shapes-1.md#invaliddbsnapshotstatefault), [`InvalidRestoreFault`](shapes-1.md#invalidrestorefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupportedFault`](shapes-1.md#networktypenotsupportedfault), [`OptionGroupNotFoundFault`](shapes-1.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-1.md#storagequotaexceededfault)

### `StartDBCluster`

- Starts an Amazon Neptune DB cluster that was stopped using the Amazon console, the Amazon CLI stop-db-cluster command, or the StopDBCluster API.
- HTTP: `POST /` with `Action=StartDBCluster`
- CLI: `aws neptune start-db-cluster`
- boto3: `start_db_cluster` (client `neptune`)
- IAM actions: `rds:StartDBCluster`

Request (`StartDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the Neptune DB cluster to be started. This parameter is stored as a lowercase string. |

Response (`StartDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `StopDBCluster`

- Stops an Amazon Neptune DB cluster. When you stop a DB cluster, Neptune retains the DB cluster's metadata, including its endpoints and DB parameter groups.<br>Neptune also retains the transaction logs so you can do a point-in-time restore if necessary.
- HTTP: `POST /` with `Action=StopDBCluster`
- CLI: `aws neptune stop-db-cluster`
- boto3: `stop_db_cluster` (client `neptune`)
- IAM actions: `rds:StopDBCluster`

Request (`StopDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the Neptune DB cluster to be stopped. This parameter is stored as a lowercase string. |

Response (`StopDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-1.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-1.md#invaliddbinstancestatefault)

### `SwitchoverGlobalCluster`

- Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database cluster. Switchover operations were previously called "managed planned failovers."<br>Promotes the specified secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with the primary at the beginning of the process so the new primary continues operations for the global database without losing any data. Your database is unavailable for a short time while the primary and selected secondary clusters are assuming their new roles.<br>Note:<br>This operation is intended for controlled environments, for operations such as "regional rotation" or to fall back to the original primary after a global database failover.
- HTTP: `POST /` with `Action=SwitchoverGlobalCluster`
- CLI: `aws neptune switchover-global-cluster`
- boto3: `switchover_global_cluster` (client `neptune`)
- IAM actions: `rds:SwitchoverGlobalCluster`

Request (`SwitchoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the global database cluster to switch over. This parameter isn't case-sensitive.<br>Constraints: Must match the identifier of an existing global database cluster. |
| `TargetDbClusterIdentifier` | string | yes |  | The Amazon Resource Name (ARN) of the secondary Neptune DB cluster that you want to promote to primary for the global database. |

Response (`SwitchoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-1.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-1.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-1.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-1.md#invalidglobalclusterstatefault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune/service/2014-10-31/neptune-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/neptune/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
