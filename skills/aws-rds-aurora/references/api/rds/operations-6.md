---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 6/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ModifyDBCluster`

- Modifies the settings of an Amazon Aurora DB cluster or a Multi-AZ DB cluster. You can change one or more settings by specifying these parameters and the new values in the request.<br>To change the VPC networking configuration of an Aurora PostgreSQL DB cluster, see `EnableVPCNetworking`. To move an Aurora MySQL or Aurora PostgreSQL DB cluster to a different DB subnet group, in the same VPC or a different VPC, see `DBSubnetGroupName`.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=ModifyDBCluster`
- CLI: `aws rds modify-db-cluster`
- boto3: `modify_db_cluster` (client `rds`)
- IAM actions: `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier for the cluster being modified. This parameter isn't case-sensitive.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must match the identifier of an existing DB cluster. |
| `NewDBClusterIdentifier` | string | no |  | The new DB cluster identifier for the DB cluster when renaming a DB cluster. This value is stored as a lowercase string.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster2` |
| `ApplyImmediately` | boolean | no |  | Specifies whether the modifications in this request are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the DB cluster. If this parameter is disabled, changes to the DB cluster are applied during the next maintenance window.<br>Most modifications can be applied immediately or during the next scheduled maintenance window. Some modifications, such as turning on deletion protection and changing the master password, are applied immediately—regardless of when you choose to apply them.<br>By default, this parameter is disabled.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Specify a minimum value of `1`.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Default: `1`<br>Constraints:<br>- Must be a value from 1 to 35. |
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group to use for the DB cluster.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of EC2 VPC security groups to associate with this DB cluster.<br>Valid only for DB clusters inside a VPC. For a DB cluster that uses an internet access gateway, specify this parameter only when you re-enable VPC networking. Set `EnableVPCNetworking` to `true` and `EnableInternetAccessGateway` to `false`.<br>When you move the DB cluster to a different DB subnet group with `DBSubnetGroupName`, or re-enable VPC networking, the security groups must belong to the VPC of the DB subnet group. If you leave out this parameter in those requests, the DB cluster uses the default security group of that VPC, even for a move within the same VPC. To keep the current security groups, specify their IDs. If the VPC is a shared VPC, you must specify this parameter.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `Port` | integer | no |  | The port number on which the DB cluster accepts connections.<br>Valid for Cluster Type: Aurora DB clusters only<br>Valid Values: `1150-65535`<br>Default: The same port as the original DB cluster. |
| `MasterUserPassword` | string | no | sensitive | The new password for the master database user.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must contain from 8 to 41 characters.<br>- Can contain any printable ASCII character except "/", """, or "@".<br>- Can't be specified if `ManageMasterUserPassword` is turned on. |
| `OptionGroupName` | string | no |  | The option group to associate the DB cluster with.<br>DB clusters are associated with a default option group that can't be modified. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To view the time blocks available, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.Backups.BackupWindow) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week. To see the time blocks available, see [Adjusting the Preferred DB Cluster Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_UpgradeDBInstance.Maintenance.html#AdjustingTheMaintenanceWindow.Aurora) in the Amazon Aurora User Guide.<br>Constraints:<br>- Must be in the format `ddd:hh24:mi-ddd:hh24:mi`.<br>- Days must be one of `Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must be at least 30 minutes. |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>For more information, see [IAM Database Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon Aurora User Guide or [IAM database authentication for MariaDB, MySQL, and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. To disable backtracking, set this value to `0`.<br>Valid for Cluster Type: Aurora MySQL DB clusters only<br>Default: `0`<br>Constraints:<br>- If specified, this value must be set to a number from 0 to 259,200 (72 hours). |
| `CloudwatchLogsExportConfiguration` | [CloudwatchLogsExportConfiguration](shapes-1.md#cloudwatchlogsexportconfiguration) | no |  | The configuration setting for the log types to be enabled for export to CloudWatch Logs for a specific DB cluster.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>The following values are valid for each DB engine:<br>- Aurora MySQL - `audit \| error \| general \| instance \| slowquery \| iam-db-auth-error`<br>- Aurora PostgreSQL - `instance \| postgresql \| iam-db-auth-error`<br>- RDS for MySQL - `error \| general \| slowquery \| iam-db-auth-error`<br>- RDS for PostgreSQL - `postgresql \| upgrade \| iam-db-auth-error`<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide. |
| `EngineVersion` | string | no |  | The version number of the database engine to which you want to upgrade. Changing this parameter results in an outage. The change is applied during the next maintenance window unless `ApplyImmediately` is enabled.<br>If the cluster that you're modifying has one or more read replicas, all replicas must be running an engine version that's the same or later than the version you specify.<br>To list all of the available engine versions for Aurora MySQL, use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-mysql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for Aurora PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine aurora-postgresql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for MySQL, use the following command:<br>`aws rds describe-db-engine-versions --engine mysql --query "DBEngineVersions[].EngineVersion"`<br>To list all of the available engine versions for RDS for PostgreSQL, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --query "DBEngineVersions[].EngineVersion"`<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `AllowMajorVersionUpgrade` | boolean | no |  | Specifies whether major version upgrades are allowed.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- You must allow major version upgrades when specifying a value for the `EngineVersion` parameter that is a different major version than the DB cluster's current version. |
| `DBInstanceParameterGroupName` | string | no |  | The name of the DB parameter group to apply to all instances of the DB cluster.<br>Note:<br>When you apply a parameter group using the `DBInstanceParameterGroupName` parameter, the DB cluster isn't rebooted automatically. Also, parameter changes are applied immediately rather than during the next maintenance window.<br>Valid for Cluster Type: Aurora DB clusters only<br>Default: The existing name setting<br>Constraints:<br>- The DB parameter group must be in the same DB parameter group family as this DB cluster.<br>- The `DBInstanceParameterGroupName` parameter is valid in combination with the `AllowMajorVersionUpgrade` parameter for a major version upgrade only. |
| `Domain` | string | no |  | The Active Directory directory ID to move the DB cluster to. Specify `none` to remove the cluster from its current domain. The domain must be created prior to this operation.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/kerberos-authentication.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters only |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>Valid for Cluster Type: Aurora DB clusters only |
| `ScalingConfiguration` | [ScalingConfiguration](shapes-2.md#scalingconfiguration) | no |  | The scaling properties of the DB cluster. You can only modify scaling properties for DB clusters in `serverless` DB engine mode.<br>Valid for Cluster Type: Aurora DB clusters only |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `EnableHttpEndpoint` | boolean | no |  | Specifies whether to enable the HTTP endpoint for an Aurora Serverless v1 DB cluster. By default, the HTTP endpoint isn't enabled.<br>When enabled, the HTTP endpoint provides a connectionless web service API (RDS Data API) for running SQL queries on the Aurora Serverless v1 DB cluster. You can also query your database from inside the RDS console with the RDS query editor.<br>For more information, see [Using RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide.<br>Note:<br>This parameter applies only to Aurora Serverless v1 DB clusters. To enable or disable the HTTP endpoint for an Aurora Serverless v2 or provisioned DB cluster, use the `EnableHttpEndpoint` and `DisableHttpEndpoint` operations.<br>Valid for Cluster Type: Aurora DB clusters only |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy them.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `EnableGlobalWriteForwarding` | boolean | no |  | Specifies whether to enable this DB cluster to forward write operations to the primary cluster of a global cluster (Aurora global database). By default, write operations are not allowed on Aurora DB clusters that are secondary clusters in an Aurora global database.<br>You can set this value only on Aurora DB clusters that are members of an Aurora global database. With this parameter enabled, a secondary cluster can forward writes to the current primary cluster, and the resulting changes are replicated back to this cluster. For the primary DB cluster of an Aurora global database, this value is used immediately if the primary is demoted by a global cluster API operation, but it does nothing until then.<br>Valid for Cluster Type: Aurora DB clusters only |
| `DBClusterInstanceClass` | string | no |  | The compute and memory capacity of each DB instance in the Multi-AZ DB cluster, for example `db.m6gd.xlarge`. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines.<br>For the full list of DB instance classes and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Multi-AZ DB clusters only |
| `AllocatedStorage` | integer | no |  | The amount of storage in gibibytes (GiB) to allocate to each DB instance in the Multi-AZ DB cluster.<br>Valid for Cluster Type: Multi-AZ DB clusters only |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster.<br>For information on storage types for Aurora DB clusters, see [Storage configurations for Amazon Aurora DB clusters](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html#aurora-storage-type). For information on storage types for Multi-AZ DB clusters, see [Settings for creating Multi-AZ DB clusters](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/create-multi-az-db-cluster.html#create-multi-az-db-cluster-settings).<br>When specified for a Multi-AZ DB cluster, a value for the `Iops` parameter is required.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values:<br>- Aurora DB clusters - `aurora \| aurora-iopt1`<br>- Multi-AZ DB clusters - `io1 \| io2 \| gp3`<br>Default:<br>- Aurora DB clusters - `aurora`<br>- Multi-AZ DB clusters - `io1` |
| `Iops` | integer | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for each DB instance in the Multi-AZ DB cluster.<br>For information about valid IOPS values, see [Amazon RDS Provisioned IOPS storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html#USER_PIOPS) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Multi-AZ DB clusters only<br>Constraints:<br>- Must be a multiple between .5 and 50 of the storage amount for the DB cluster. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether minor engine upgrades are applied automatically to the DB cluster during the maintenance window. By default, minor engine upgrades are applied automatically.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `NetworkType` | string | no |  | The network type of the DB cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>If the subnets in the DB subnet group support only the IPv4 protocol, you can't set this parameter to `DUAL`.<br>If you don't specify this parameter when you move the DB cluster to a different DB subnet group with `DBSubnetGroupName`, the DB cluster uses `IPV4`, even if it currently uses `DUAL`. To keep dual-stack mode, specify `DUAL`. The new DB subnet group must support the network type.<br>Don't specify it when you set `EnableVPCNetworking` to `false`.<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters only<br>Valid Values: `IPV4 \| DUAL` |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfiguration](shapes-2.md#serverlessv2scalingconfiguration) | no |  |  |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB cluster. To turn off collecting Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, also set `MonitoringInterval` to a value other than `0`.<br>Valid for Cluster Type: Multi-AZ DB clusters only<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `MonitoringRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. An example is `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, see [To create an IAM role for Amazon RDS Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.html#USER_Monitoring.OS.IAMRole) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than `0`, supply a `MonitoringRoleArn` value.<br>Valid for Cluster Type: Multi-AZ DB clusters only |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | Specifies the mode of Database Insights to enable for the DB cluster.<br>If you change the value from `standard` to `advanced`, you must set the `EnablePerformanceInsights` parameter to `true` and the `PerformanceInsightsRetentionPeriod` parameter to 465.<br>If you change the value from `advanced` to `standard`, you can set the `EnablePerformanceInsights` parameter to `true` to collect detailed database counter and per-query metrics.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to turn on Performance Insights for the DB cluster.<br>For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS issues an error. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>If the DB cluster doesn't manage the master user password with Amazon Web Services Secrets Manager, you can turn on this management. In this case, you can't specify `MasterUserPassword`.<br>If the DB cluster already manages the master user password with Amazon Web Services Secrets Manager, and you specify that the master user password is not managed with Amazon Web Services Secrets Manager, then you must specify `MasterUserPassword`. In this case, RDS deletes the secret and uses the new password for the master user specified by `MasterUserPassword`.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `RotateMasterUserPassword` | boolean | no |  | Specifies whether to rotate the secret managed by Amazon Web Services Secrets Manager for the master user password.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB cluster. The secret value contains the updated password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Constraints:<br>- You must apply the change immediately when rotating the master user password. |
| `EnableLocalWriteForwarding` | boolean | no |  | Specifies whether read replicas can forward write operations to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if both of the following conditions are met:<br>- The DB cluster doesn't manage the master user password in Amazon Web Services Secrets Manager.<br>If the DB cluster already manages the master user password in Amazon Web Services Secrets Manager, you can't change the KMS key that is used to encrypt the secret.<br>- You are turning on `ManageMasterUserPassword` to manage the master user password in Amazon Web Services Secrets Manager.<br>If you are turning on `ManageMasterUserPassword` and don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `EngineMode` | string | no |  | The DB engine mode of the DB cluster, either `provisioned` or `serverless`.<br>Note:<br>The DB engine mode can be modified only from `serverless` to `provisioned`.<br>For more information, see [CreateDBCluster](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBCluster.html).<br>Valid for Cluster Type: Aurora DB clusters only |
| `AllowEngineModeChange` | boolean | no |  | Specifies whether engine mode changes from `serverless` to `provisioned` are allowed.<br>Valid for Cluster Type: Aurora Serverless v1 DB clusters only<br>Constraints:<br>- You must allow engine mode changes when specifying a different value for the `EngineMode` parameter from the DB cluster's current engine mode. |
| `AwsBackupRecoveryPointArn` | string | no | length 43..350; pattern `^arn:aws[a-z-]*:backup:[-a-z0-9]+:[0-9]{12}:[-a-z]+:([a-z0-9\-]+:)?[a-z][a-z0-9\-]{0,255}$` | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup. |
| `EnableLimitlessDatabase` | boolean | no |  | Specifies whether to enable Aurora Limitless Database. You must enable Aurora Limitless Database to create a DB shard group.<br>Valid for: Aurora DB clusters only<br>Note:<br>This setting is no longer used. Instead use the `ClusterScalabilityType` setting when you create your Aurora Limitless Database DB cluster. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB cluster's server certificate.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide.<br>Valid for Cluster Type: Multi-AZ DB clusters |
| `MasterUserAuthenticationType` | [MasterUserAuthenticationType](shapes-2.md#masteruserauthenticationtype) | no |  | Specifies the authentication type for the master user. With IAM master user authentication, you can change the master DB user to use IAM database authentication.<br>You can specify one of the following values:<br>- `password` - Use standard database authentication with a password.<br>- `iam-db-auth` - Use IAM database authentication for the master user.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>This option is only valid for RDS for PostgreSQL and Aurora PostgreSQL engines. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB cluster.<br>You can use this setting to enroll your DB cluster into Amazon RDS Extended Support or to opt out. With RDS Extended Support, you can run the selected major engine version on your DB cluster past the end of standard support for that engine version. For more information, see the following sections:<br>- Amazon Aurora - [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide<br>- Amazon RDS - [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled` |
| `EnableInternetAccessGateway` | boolean | no |  | Specifies whether the DB cluster uses an internet access gateway. With an internet access gateway, you connect to the DB cluster over the internet without a VPC.<br>Set to `true` together with `EnableVPCNetworking` set to `false` to move the DB cluster out of its VPC. Set to `false` together with `EnableVPCNetworking` set to `true` to move the DB cluster into a VPC. A DB cluster can't use VPC networking and an internet access gateway at the same time.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |
| `EnableVPCNetworking` | boolean | no |  | Specifies whether VPC networking is enabled for the DB cluster. Set to `false` to disable VPC networking for the DB cluster.<br>A DB cluster without VPC networking needs an internet access gateway and IAM database authentication. Set `EnableInternetAccessGateway` and `EnableIAMDatabaseAuthentication` to `true`, and set `MasterUserAuthenticationType` to `iam-db-auth`.<br>Set to `true` to re-enable VPC networking for a DB cluster that uses an internet access gateway. You can also specify `DBSubnetGroupName`, `VpcSecurityGroupIds`, and `NetworkType`.<br>The change is applied during the next maintenance window unless `ApplyImmediately` is enabled.<br>To move a DB cluster that already uses VPC networking to a different DB subnet group, you don't need to set this parameter. Specify `DBSubnetGroupName` instead.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |
| `DBSubnetGroupName` | string | no |  | The DB subnet group for the DB cluster.<br>Specify this parameter for one of these purposes:<br>- To move an Aurora MySQL or Aurora PostgreSQL DB cluster that uses VPC networking to a different DB subnet group. The new DB subnet group can be in the same VPC or in a different VPC.<br>- To enable VPC networking for an Aurora PostgreSQL DB cluster that uses an internet access gateway. Set `EnableVPCNetworking` to `true` and `EnableInternetAccessGateway` to `false`.<br>When you move a DB cluster to a different DB subnet group, you don't need to set `EnableVPCNetworking`. If you set it to `false`, Aurora rejects the request. Security groups in `VpcSecurityGroupIds` must belong to the VPC of the new DB subnet group. If you don't specify `VpcSecurityGroupIds`, the DB cluster uses the default security group of that VPC. If you don't specify `NetworkType`, the DB cluster uses `IPV4`. Both defaults apply even if the DB cluster stays in the same VPC.<br>An outage occurs during the move. The DB cluster uses VPC networking before, during, and after the move, and the move doesn't turn on an internet access gateway. If you specify the DB subnet group that the DB cluster already uses, the DB cluster isn't moved. The change is applied during the next maintenance window unless `ApplyImmediately` is enabled.<br>Aurora rejects the move if the DB cluster:<br>- Is a member of an Aurora global database.<br>- Uses Aurora Limitless Database.<br>- Is a cross-Region or in-Region read replica, or is the source of one. Aurora Replicas in the DB cluster don't block the move.<br>- Has enhanced binlog (Aurora MySQL), enhanced logical replication (Aurora PostgreSQL), or Babelfish turned on.<br>- Is a target of an RDS Proxy.<br>- Is part of a blue/green deployment.<br>- Is the source of a zero-ETL integration.<br>- Has a database activity stream that isn't stopped.<br>The move also fails if the DB cluster is switching to a different DB cluster parameter group, or if a change to enhanced binlog, enhanced logical replication, or Babelfish is pending in its DB cluster parameter group. Apply the change, and reboot if required, before you move the DB cluster.<br>If the move fails, Aurora returns the DB cluster to its original DB subnet group and cancels the change. To try again, call `ModifyDBCluster` again.<br>Aurora can't always return the DB cluster. If the move fails after Aurora starts to update the DB cluster endpoints, or if the rollback fails, the change doesn't complete. If Aurora can't restore the original network configuration, the DB instances in the DB cluster enter the `incompatible-network` state. In these cases, contact Amazon Web Services Support.<br>Valid for Cluster Type: Aurora DB clusters only<br>Default: If you don't specify this parameter when you enable VPC networking, the DB cluster uses the default DB subnet group for your Amazon Web Services account.<br>Constraints: The DB subnet group must contain a subnet in each Availability Zone that the DB instances in the DB cluster are located in.<br>Example: `mydbsubnetgroup` |
| `DBClusterGroupUpgradeWave` | integer | no | range 1..10 | The upgrade wave of the DB cluster in its DB cluster group. When the DB cluster group is upgraded, Amazon RDS upgrades its member DB clusters in waves, in ascending order of wave number.<br>You can set this only for a DB cluster that belongs to a DB cluster group.<br>Constraints: Must be a value from 1 to 10. |

Response (`ModifyDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterAlreadyExistsFault`](shapes-1.md#dbclusteralreadyexistsfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBClusterParameterGroupNotFoundFault`](shapes-1.md#dbclusterparametergroupnotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-2.md#invaliddbsecuritygroupstatefault), [`InvalidDBSubnetGroupStateFault`](shapes-2.md#invaliddbsubnetgroupstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotAvailableFault`](shapes-3.md#storagetypenotavailablefault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `ModifyDBCluster`, lines 29008-29086 of the model file, verbatim): To modify a DB cluster to disable VPC networking

```json
          {
            "title": "To modify a DB cluster to disable VPC networking",
            "documentation": "The following example modifies an Aurora PostgreSQL DB cluster to disable VPC networking and connect through an internet access gateway instead. The example also turns on IAM database authentication, which a cluster without VPC networking requires. Because Aurora applies the change asynchronously, the response still shows the current networking settings, and PendingModifiedValues shows the new ones. Call DescribeDBClusters to check when VPCNetworkingEnabled is false.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "EnableVPCNetworking": false,
              "EnableInternetAccessGateway": true,
              "EnableIAMDatabaseAuthentication": true,
              "MasterUserAuthenticationType": "iam-db-auth",
              "ApplyImmediately": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1d",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "DBSubnetGroup": "default",
                "Status": "available",
                "EarliestRestorableTime": "2026-06-24T18:57:17.573Z",
                "Endpoint": "sample-cluster.cluster-############.us-east-1.rds.amazonaws.com",
                "ReaderEndpoint": "sample-cluster.cluster-ro-############.us-east-1.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "LatestRestorableTime": "2026-06-29T22:22:17.460Z",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "03:05-03:35",
                "PreferredMaintenanceWindow": "wed:03:36-wed:04:06",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-0b91305example",
                    "Status": "active"
                  }
                ],
                "HostedZoneId": "Z1RLNU0EXAMPLE",
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE123456789",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": false,
                "ClusterCreateTime": "2026-06-24T18:56:02.248Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "PendingModifiedValues": {
                  "IAMDatabaseAuthenticationEnabled": true,
                  "VPCNetworkingEnabled": false,
                  "InternetAccessGatewayEnabled": true
                },
                "DatabaseInsightsMode": "standard",
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "NetworkType": "IPV4",
                "VPCNetworkingEnabled": true,
                "InternetAccessGatewayEnabled": false
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyDBCluster`, lines 29087-29160 of the model file, verbatim): To modify a DB cluster to re-enable VPC networking

```json
          {
            "title": "To modify a DB cluster to re-enable VPC networking",
            "documentation": "The following example modifies an Aurora PostgreSQL DB cluster that uses an internet access gateway so that it uses VPC networking instead. Aurora moves the DB cluster into the DB subnet group named default, with one security group and the IPV4 network type. Because Aurora applies the change asynchronously, the response still shows the current networking settings, and PendingModifiedValues shows the new ones. Call DescribeDBClusters to check when VPCNetworkingEnabled is true.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "EnableVPCNetworking": true,
              "EnableInternetAccessGateway": false,
              "DBSubnetGroupName": "default",
              "VpcSecurityGroupIds": [
                "sg-0b91305example"
              ],
              "NetworkType": "IPV4",
              "ApplyImmediately": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1d",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "Status": "available",
                "EarliestRestorableTime": "2026-06-24T18:57:17.573Z",
                "Endpoint": "sample-cluster.cluster-############.us-east-1.rds.amazonaws.com",
                "ReaderEndpoint": "sample-cluster.cluster-ro-############.us-east-1.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "LatestRestorableTime": "2026-06-29T22:22:17.460Z",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "03:05-03:35",
                "PreferredMaintenanceWindow": "wed:03:36-wed:04:06",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [],
                "HostedZoneId": "Z1RLNU0EXAMPLE",
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE123456789",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": true,
                "ClusterCreateTime": "2026-06-24T18:56:02.248Z",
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
                "DatabaseInsightsMode": "standard",
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "VPCNetworkingEnabled": false,
                "InternetAccessGatewayEnabled": true
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyDBCluster`, lines 29161-29237 of the model file, verbatim): To move a DB cluster to a different VPC

```json
          {
            "title": "To move a DB cluster to a different VPC",
            "documentation": "The following example moves an Aurora PostgreSQL DB cluster that uses VPC networking to a different VPC. The DB subnet group and the security group belong to the new VPC. EnableVPCNetworking isn't set because the DB cluster already uses VPC networking. Because Aurora applies the move asynchronously, the response still shows the current DB subnet group and security group, and PendingModifiedValues shows the pending networking change. Call DescribeDBClusters to check whether the move has completed.",
            "input": {
              "DBClusterIdentifier": "sample-cluster",
              "DBSubnetGroupName": "mysubnetgroup-vpc2",
              "VpcSecurityGroupIds": [
                "sg-0d7e4a2example"
              ],
              "ApplyImmediately": true
            },
            "output": {
              "DBCluster": {
                "AllocatedStorage": 1,
                "AvailabilityZones": [
                  "us-east-1c",
                  "us-east-1d",
                  "us-east-1b"
                ],
                "BackupRetentionPeriod": 7,
                "DBClusterIdentifier": "sample-cluster",
                "DBClusterParameterGroup": "default.aurora-postgresql17",
                "DBSubnetGroup": "mysubnetgroup",
                "Status": "available",
                "EarliestRestorableTime": "2026-06-24T18:57:17.573Z",
                "Endpoint": "sample-cluster.cluster-############.us-east-1.rds.amazonaws.com",
                "ReaderEndpoint": "sample-cluster.cluster-ro-############.us-east-1.rds.amazonaws.com",
                "MultiAZ": false,
                "Engine": "aurora-postgresql",
                "EngineVersion": "17.7",
                "LatestRestorableTime": "2026-06-29T22:22:17.460Z",
                "Port": 5432,
                "MasterUsername": "postgres",
                "PreferredBackupWindow": "03:05-03:35",
                "PreferredMaintenanceWindow": "wed:03:36-wed:04:06",
                "ReadReplicaIdentifiers": [],
                "DBClusterMembers": [
                  {
                    "DBInstanceIdentifier": "sample-cluster-instance-1",
                    "IsClusterWriter": true,
                    "DBClusterParameterGroupStatus": "in-sync",
                    "PromotionTier": 1
                  }
                ],
                "VpcSecurityGroups": [
                  {
                    "VpcSecurityGroupId": "sg-0b91305example",
                    "Status": "active"
                  }
                ],
                "HostedZoneId": "Z1RLNU0EXAMPLE",
                "StorageEncrypted": false,
                "DbClusterResourceId": "cluster-EXAMPLE123456789",
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:sample-cluster",
                "AssociatedRoles": [],
                "IAMDatabaseAuthenticationEnabled": false,
                "ClusterCreateTime": "2026-06-24T18:56:02.248Z",
                "EngineMode": "provisioned",
                "AutoMinorVersionUpgrade": true,
                "DeletionProtection": false,
                "HttpEndpointEnabled": false,
                "CopyTagsToSnapshot": false,
                "CrossAccountClone": false,
                "DomainMemberships": [],
                "TagList": [],
                "PendingModifiedValues": {
                  "VPCNetworkingEnabled": true
                },
                "DatabaseInsightsMode": "standard",
                "LocalWriteForwardingStatus": "disabled",
                "EngineLifecycleSupport": "open-source-rds-extended-support",
                "NetworkType": "IPV4",
                "VPCNetworkingEnabled": true,
                "InternetAccessGatewayEnabled": false
              }
            }
          }
```

### `ModifyDBClusterEndpoint`

- Modifies the properties of an endpoint in an Amazon Aurora DB cluster.<br>Note:<br>This operation only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=ModifyDBClusterEndpoint`
- CLI: `aws rds modify-db-cluster-endpoint`
- boto3: `modify_db_cluster_endpoint` (client `rds`)
- IAM actions: `rds:ModifyDBClusterEndpoint`

Request (`ModifyDBClusterEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | yes |  | The identifier of the endpoint to modify. This parameter is stored as a lowercase string. |
| `EndpointType` | string | no |  | The type of the endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |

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

Errors: [`DBClusterEndpointNotFoundFault`](shapes-1.md#dbclusterendpointnotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBClusterEndpointStateFault`](shapes-2.md#invaliddbclusterendpointstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `ModifyDBClusterEndpoint`, lines 29269-29296 of the model file, verbatim): To modify a custom DB cluster endpoint

```json
          {
            "title": "To modify a custom DB cluster endpoint",
            "documentation": "The following example modifies the specified custom DB cluster endpoint.",
            "input": {
              "DBClusterEndpointIdentifier": "mycustomendpoint",
              "StaticMembers": [
                "dbinstance1",
                "dbinstance2",
                "dbinstance3"
              ]
            },
            "output": {
              "DBClusterEndpointIdentifier": "mycustomendpoint",
              "DBClusterIdentifier": "mydbcluster",
              "DBClusterEndpointResourceIdentifier": "cluster-endpoint-ANPAJ4AE5446DAEXAMPLE",
              "Endpoint": "mycustomendpoint.cluster-custom-cnpexample.us-east-1.rds.amazonaws.com",
              "Status": "modifying",
              "EndpointType": "CUSTOM",
              "CustomEndpointType": "READER",
              "StaticMembers": [
                "dbinstance1",
                "dbinstance2",
                "dbinstance3"
              ],
              "ExcludedMembers": [],
              "DBClusterEndpointArn": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:mycustomendpoint"
            }
          }
```

### `ModifyDBClusterParameterGroup`

- Modifies the parameters of a DB cluster parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Important:<br>There are two types of parameters - dynamic parameters and static parameters. Changes to dynamic parameters are applied to the DB cluster immediately without a reboot. Changes to static parameters are applied only after the DB cluster is rebooted. For an Aurora DB cluster, reboot the writer DB instance and then the reader DB instances with the `RebootDBInstance` operation; the `RebootDBCluster` operation is only for a non-Aurora Multi-AZ DB cluster. You can use the Parameter Groups option of the [Amazon RDS console](https://console.aws.amazon.com/rds/) or the `DescribeDBClusterParameters` operation to verify that your DB cluster parameter group has been created or modified.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=ModifyDBClusterParameterGroup`
- CLI: `aws rds modify-db-cluster-parameter-group`
- boto3: `modify_db_cluster_parameter_group` (client `rds`)
- IAM actions: `rds:ModifyDBClusterParameterGroup`

Request (`ModifyDBClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of the DB cluster parameter group to modify. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | yes |  | A list of parameters in the DB cluster parameter group to modify.<br>Valid Values (for the application method): `immediate \| pending-reboot`<br>Note:<br>You can use the `immediate` value with dynamic parameters only. You can use the `pending-reboot` value for both dynamic and static parameters.<br>When the application method is `immediate`, changes to dynamic parameters are applied immediately to the DB clusters associated with the parameter group. When the application method is `pending-reboot`, changes to dynamic and static parameters are applied after a reboot without failover to the DB clusters associated with the parameter group. |

Response (`DBClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterParameterGroupName` | string |  | The name of the DB cluster parameter group.<br>Constraints:<br>- Must be 1 to 255 letters or numbers.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>Note:<br>This value is stored as a lowercase string. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `ModifyDBClusterParameterGroup`, lines 29833-29854 of the model file, verbatim): To modify parameters in a DB cluster parameter group

```json
          {
            "title": "To modify parameters in a DB cluster parameter group",
            "documentation": "The following example modifies the values of parameters in a DB cluster parameter group.",
            "input": {
              "DBClusterParameterGroupName": "mydbclusterpg",
              "Parameters": [
                {
                  "ParameterName": "server_audit_logging",
                  "ParameterValue": "1",
                  "ApplyMethod": "immediate"
                },
                {
                  "ParameterName": "server_audit_logs_upload",
                  "ParameterValue": "1",
                  "ApplyMethod": "immediate"
                }
              ]
            },
            "output": {
              "DBClusterParameterGroupName": "mydbclusterpg"
            }
          }
```

### `ModifyDBClusterSnapshotAttribute`

- Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot.<br>To share a manual DB cluster snapshot with other Amazon Web Services accounts, specify `restore` as the `AttributeName` and use the `ValuesToAdd` parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to restore the manual DB cluster snapshot. Use the value `all` to make the manual DB cluster snapshot public, which means that it can be copied or restored by all Amazon Web Services accounts.<br>Note:<br>Don't add the `all` value for any manual DB cluster snapshots that contain private information that you don't want available to all Amazon Web Services accounts.<br>If a manual DB cluster snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon Web Services account IDs for the `ValuesToAdd` parameter. You can't use `all` as a value for that parameter in this case.<br>To view which Amazon Web Services accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot is public or private, use the DescribeDBClusterSnapshotAttributes API operation. The accounts are returned as values for the `restore` attribute.
- HTTP: `POST /` with `Action=ModifyDBClusterSnapshotAttribute`
- CLI: `aws rds modify-db-cluster-snapshot-attribute`
- boto3: `modify_db_cluster_snapshot_attribute` (client `rds`)
- IAM actions: `rds:ModifyDBClusterSnapshotAttribute`

Request (`ModifyDBClusterSnapshotAttributeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the DB cluster snapshot to modify the attributes for. |
| `AttributeName` | string | yes |  | The name of the DB cluster snapshot attribute to modify.<br>To manage authorization for other Amazon Web Services accounts to copy or restore a manual DB cluster snapshot, set this value to `restore`.<br>Note:<br>To view the list of attributes available to modify, use the DescribeDBClusterSnapshotAttributes API operation. |
| `ValuesToAdd` | list<string> | no |  | A list of DB cluster snapshot attributes to add to the attribute specified by `AttributeName`.<br>To authorize other Amazon Web Services accounts to copy or restore a manual DB cluster snapshot, set this list to include one or more Amazon Web Services account IDs, or `all` to make the manual DB cluster snapshot restorable by any Amazon Web Services account. Do not add the `all` value for any manual DB cluster snapshots that contain private information that you don't want available to all Amazon Web Services accounts. |
| `ValuesToRemove` | list<string> | no |  | A list of DB cluster snapshot attributes to remove from the attribute specified by `AttributeName`.<br>To remove authorization for other Amazon Web Services accounts to copy or restore a manual DB cluster snapshot, set this list to include one or more Amazon Web Services account identifiers, or `all` to remove authorization for any Amazon Web Services account to copy or restore the DB cluster snapshot. If you specify `all`, an Amazon Web Services account whose account ID is explicitly added to the `restore` attribute can still copy or restore a manual DB cluster snapshot. |

Response (`ModifyDBClusterSnapshotAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault), [`InvalidDBClusterSnapshotStateFault`](shapes-2.md#invaliddbclustersnapshotstatefault), [`SharedSnapshotQuotaExceededFault`](shapes-2.md#sharedsnapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `ModifyDBClusterSnapshotAttribute`, lines 29916-29939 of the model file, verbatim): To modify a DB cluster snapshot attribute

```json
          {
            "title": "To modify a DB cluster snapshot attribute",
            "documentation": "The following example makes changes to the specified DB cluster snapshot attribute.",
            "input": {
              "DBClusterSnapshotIdentifier": "myclustersnapshot",
              "AttributeName": "restore",
              "ValuesToAdd": [
                "123456789012"
              ]
            },
            "output": {
              "DBClusterSnapshotAttributesResult": {
                "DBClusterSnapshotIdentifier": "myclustersnapshot",
                "DBClusterSnapshotAttributes": [
                  {
                    "AttributeName": "restore",
                    "AttributeValues": [
                      "123456789012"
                    ]
                  }
                ]
              }
            }
          }
```

### `ModifyDBInstance`

- Modifies settings for a DB instance. You can change one or more database configuration parameters by specifying these parameters and the new values in the request. To learn what modifications you can make to your DB instance, call `DescribeValidDBInstanceModifications` before you call `ModifyDBInstance`.
- HTTP: `POST /` with `Action=ModifyDBInstance`
- CLI: `aws rds modify-db-instance`
- boto3: `modify_db_instance` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole`

Request (`ModifyDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The identifier of DB instance to modify. This value is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing DB instance. |
| `AllocatedStorage` | integer | no |  | The new amount of storage in gibibytes (GiB) to allocate for the DB instance.<br>For RDS for Db2, MariaDB, RDS for MySQL, RDS for Oracle, and RDS for PostgreSQL, the value supplied must be at least 10% greater than the current value. Values that are not at least 10% greater than the existing value are rounded up so that they are 10% greater than the current value.<br>For the valid values for allocated storage for each engine, see `CreateDBInstance`.<br>Constraints:<br>- When you increase the allocated storage for a DB instance that uses Provisioned IOPS (`gp3`, `io1`, or `io2` storage type), you must also specify the `Iops` parameter. You can use the current value for `Iops`. |
| `DBInstanceClass` | string | no |  | The new compute and memory capacity of the DB instance, for example `db.m4.large`. Not all DB instance classes are available in all Amazon Web Services Regions, or for all database engines. For the full list of DB instance classes, and availability for your engine, see [DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide or [Aurora DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.DBInstanceClass.html) in the Amazon Aurora User Guide. For RDS Custom, see [DB instance class support for RDS Custom for Oracle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-reqs-limits.html#custom-reqs-limits.instances) and [DB instance class support for RDS Custom for SQL Server](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-reqs-limits-MS.html#custom-reqs-limits.instancesMS).<br>If you modify the DB instance class, an outage occurs during the change. The change is applied during the next maintenance window, unless you specify `ApplyImmediately` in your request.<br>Default: Uses existing setting<br>Constraints:<br>- If you are modifying the DB instance class and upgrading the engine version at the same time, the currently running engine version must be supported on the specified DB instance class. Otherwise, the operation returns an error. In this case, first run the operation to upgrade the engine version, and then run it again to modify the DB instance class. |
| `DBSubnetGroupName` | string | no |  | The new DB subnet group for the DB instance. You can use this parameter to move your DB instance to a different VPC. If your DB instance isn't in a VPC, you can also use this parameter to move your DB instance into a VPC. For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html#USER_VPC.Non-VPC2VPC) in the Amazon RDS User Guide.<br>Changing the subnet group causes an outage during the change. The change is applied during the next maintenance window, unless you enable `ApplyImmediately`.<br>This setting doesn't apply to RDS Custom DB instances.<br>Constraints:<br>- If supplied, must match existing DB subnet group.<br>Example: `mydbsubnetgroup` |
| `DBSecurityGroups` | list<string> | no |  | A list of DB security groups to authorize on this DB instance. Changing this setting doesn't result in an outage and the change is asynchronously applied as soon as possible.<br>This setting doesn't apply to RDS Custom DB instances.<br>Constraints:<br>- If supplied, must match existing DB security groups. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of Amazon EC2 VPC security groups to associate with this DB instance. This change is asynchronously applied as soon as possible.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora (The associated list of EC2 VPC security groups is managed by the DB cluster. For more information, see `ModifyDBCluster`.)<br>- RDS Custom<br>Constraints:<br>- If supplied, must match existing VPC security group IDs. |
| `ApplyImmediately` | boolean | no |  | Specifies whether the modifications in this request and any pending modifications are asynchronously applied as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the DB instance. By default, this parameter is disabled.<br>If this parameter is disabled, changes to the DB instance are applied during the next maintenance window. Some parameter changes can cause an outage and are applied on the next call to RebootDBInstance, or the next failure reboot. Review the table of parameters in [Modifying a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.DBInstance.Modifying.html) in the Amazon RDS User Guide to see the impact of enabling or disabling `ApplyImmediately` for each modified parameter and to determine when the changes are applied. |
| `MasterUserPassword` | string | no | sensitive | The new password for the master user.<br>Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible. Between the time of the request and the completion of the request, the `MasterUserPassword` element exists in the `PendingModifiedValues` element of the operation response.<br>Note:<br>Amazon RDS API operations never return the password, so this operation provides a way to regain access to a primary instance user if the password is lost. This includes restoring privileges that might have been accidentally revoked.<br>This setting doesn't apply to the following DB instances:<br>- Amazon Aurora<br>The password for the master user is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>- RDS Custom<br>- RDS for Oracle CDBs in the multi-tenant configuration<br>Specify the master password in `ModifyTenantDatabase` instead.<br>Default: Uses existing setting<br>Constraints:<br>- Can't be specified if `ManageMasterUserPassword` is turned on.<br>- Can include any printable ASCII character except "/", """, or "@". For RDS for Oracle, can't include the "&" (ampersand) or the "'" (single quotes) character.<br>Length Constraints:<br>- RDS for Db2 - Must contain from 8 to 255 characters.<br>- RDS for MariaDB - Must contain from 8 to 41 characters.<br>- RDS for Microsoft SQL Server - Must contain from 8 to 128 characters.<br>- RDS for MySQL - Must contain from 8 to 41 characters.<br>- RDS for Oracle - Must contain from 8 to 30 characters.<br>- RDS for PostgreSQL - Must contain from 8 to 128 characters. |
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group to apply to the DB instance.<br>Changing this setting doesn't result in an outage. The parameter group name itself is changed immediately, but the actual parameter changes are not applied until you reboot the instance without failover. In this case, the DB instance isn't rebooted automatically, and the parameter changes aren't applied during the next maintenance window. However, if you modify dynamic parameters in the newly associated DB parameter group, these changes are applied immediately without a reboot.<br>This setting doesn't apply to RDS Custom DB instances.<br>Default: Uses existing setting<br>Constraints:<br>- Must be in the same DB parameter group family as the DB instance. |
| `BackupRetentionPeriod` | integer | no |  | The number of days to retain automated backups. Setting this parameter to a positive number enables backups. Setting this parameter to 0 disables automated backups.<br>Note:<br>Enabling and disabling backups can result in a brief I/O suspension that lasts from a few seconds to a few minutes, depending on the size and class of your DB instance.<br>These changes are applied during the next maintenance window unless the `ApplyImmediately` parameter is enabled for this request. If you change the parameter from one non-zero value to another non-zero value, the change is asynchronously applied as soon as possible.<br>This setting doesn't apply to Amazon Aurora DB instances. The retention period for automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Default: Uses existing setting<br>Constraints:<br>- Must be a value from 0 to 35.<br>- Can't be set to 0 if the DB instance is a source to read replicas.<br>- Can't be set to 0 for an RDS Custom for Oracle DB instance. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod` parameter. Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible. The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. For more information, see [Backup window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) in the Amazon RDS User Guide.<br>This setting doesn't apply to Amazon Aurora DB instances. The daily time range for creating automated backups is managed by the DB cluster. For more information, see `ModifyDBCluster`.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, which might result in an outage. Changing this parameter doesn't result in an outage, except in the following situation, and the change is asynchronously applied as soon as possible. If there are pending actions that cause a reboot, and the maintenance window is changed to include the current time, then changing this parameter causes a reboot of the DB instance. If you change this window to the current time, there must be at least 30 minutes between the current time and end of the window to ensure pending changes are applied.<br>For more information, see [Amazon RDS Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html#Concepts.DBMaintenance) in the Amazon RDS User Guide.<br>Default: Uses existing setting<br>Constraints:<br>- Must be in the format `ddd:hh24:mi-ddd:hh24:mi`.<br>- The day values must be `mon \| tue \| wed \| thu \| fri \| sat \| sun`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred backup window.<br>- Must be at least 30 minutes. |
| `MultiAZ` | boolean | no |  | Specifies whether the DB instance is a Multi-AZ deployment. Changing this parameter doesn't result in an outage. The change is applied during the next maintenance window unless the `ApplyImmediately` parameter is enabled for this request.<br>This setting doesn't apply to RDS Custom DB instances. |
| `EngineVersion` | string | no |  | The version number of the database engine to upgrade to. Changing this parameter results in an outage and the change is applied during the next maintenance window unless the `ApplyImmediately` parameter is enabled for this request.<br>For major version upgrades, if a nondefault DB parameter group is currently in use, a new DB parameter group in the DB parameter group family for the new engine version must be specified. The new DB parameter group can be the default for that DB parameter group family.<br>If you specify only a major version, Amazon RDS updates the DB instance to the default minor version if the current minor version is lower. For information about valid engine versions, see `CreateDBInstance`, or call `DescribeDBEngineVersions`.<br>If the instance that you're modifying is acting as a read replica, the engine version that you specify must be the same or higher than the version that the source DB instance or cluster is running.<br>In RDS Custom for Oracle, this parameter is supported for read replicas only if they are in the `PATCH_DB_FAILURE` lifecycle.<br>Constraints:<br>- If you are upgrading the engine version and modifying the DB instance class at the same time, the currently running engine version must be supported on the specified DB instance class. Otherwise, the operation returns an error. In this case, first run the operation to upgrade the engine version, and then run it again to modify the DB instance class. |
| `AllowMajorVersionUpgrade` | boolean | no |  | Specifies whether major version upgrades are allowed. Changing this parameter doesn't result in an outage and the change is asynchronously applied as soon as possible.<br>This setting doesn't apply to RDS Custom DB instances.<br>Constraints:<br>- Major version upgrades must be allowed when specifying a value for the `EngineVersion` parameter that's a different major version than the DB instance's current version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Specifies whether minor version upgrades are applied automatically to the DB instance during the maintenance window. An outage occurs when all the following conditions are met:<br>- The automatic upgrade is enabled for the maintenance window.<br>- A newer minor version is available.<br>- RDS has enabled automatic patching for the engine version.<br>If any of the preceding conditions isn't met, Amazon RDS applies the change as soon as possible and doesn't cause an outage.<br>For an RDS Custom DB instance, don't enable this setting. Otherwise, the operation returns an error.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `LicenseModel` | string | no |  | The license model for the DB instance.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances.<br>Valid Values:<br>- RDS for Db2 - `bring-your-own-license`<br>- RDS for MariaDB - `general-public-license`<br>- RDS for Microsoft SQL Server - `license-included \| bring-your-own-media`<br>- RDS for MySQL - `general-public-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for PostgreSQL - `postgresql-license` |
| `Iops` | integer | no |  | The new Provisioned IOPS (I/O operations per second) value for the RDS instance.<br>Changing this setting doesn't result in an outage and the change is applied during the next maintenance window unless the `ApplyImmediately` parameter is enabled for this request. If you are migrating from Provisioned IOPS to standard storage, set this value to 0. The DB instance will require a reboot for the change in storage type to take effect.<br>If you choose to migrate your DB instance from using standard storage to Provisioned IOPS (io1), or from Provisioned IOPS to standard storage, the process can take time. The duration of the migration depends on several factors such as database load, storage size, storage type (standard or Provisioned IOPS), amount of IOPS provisioned (if any), and the number of prior scale storage operations. Typical migration times are under 24 hours, but the process can take up to several days in some cases. During the migration, the DB instance is available for use, but might experience performance degradation. While the migration takes place, nightly backups for the instance are suspended. No other Amazon RDS operations can take place for the instance, including modifying the instance, rebooting the instance, deleting the instance, creating a read replica for the instance, and creating a DB snapshot of the instance.<br>Constraints:<br>- For RDS for MariaDB, RDS for MySQL, RDS for Oracle, and RDS for PostgreSQL - The value supplied must be at least 10% greater than the current value. Values that are not at least 10% greater than the existing value are rounded up so that they are 10% greater than the current value.<br>- When you increase the Provisioned IOPS, you must also specify the `AllocatedStorage` parameter. You can use the current value for `AllocatedStorage`.<br>Default: Uses existing setting |
| `StorageThroughput` | integer | no |  | The storage throughput value for the DB instance.<br>This setting applies only to the `gp3` storage type.<br>This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `OptionGroupName` | string | no |  | The option group to associate the DB instance with.<br>Changing this parameter doesn't result in an outage, with one exception. If the parameter change results in an option group that enables OEM, it can cause a brief period, lasting less than a second, during which new connections are rejected but existing connections aren't interrupted.<br>The change is applied during the next maintenance window unless the `ApplyImmediately` parameter is enabled for this request.<br>Permanent options, such as the TDE option for Oracle Advanced Security TDE, can't be removed from an option group, and that option group can't be removed from a DB instance after it is associated with a DB instance.<br>This setting doesn't apply to RDS Custom DB instances. |
| `NewDBInstanceIdentifier` | string | no |  | The new identifier for the DB instance when renaming a DB instance. When you change the DB instance identifier, an instance reboot occurs immediately if you enable `ApplyImmediately`, or will occur during the next maintenance window if you disable `ApplyImmediately`. This value is stored as a lowercase string.<br>This setting doesn't apply to RDS Custom DB instances.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `mydbinstance` |
| `StorageType` | string | no |  | The storage type to associate with the DB instance.<br>If you specify `io1`, `io2`, or `gp3` you must also include a value for the `Iops` parameter.<br>If you choose to migrate your DB instance from using standard storage to gp2 (General Purpose SSD), gp3, or Provisioned IOPS (io1), or from these storage types to standard storage, the process can take time. The duration of the migration depends on several factors such as database load, storage size, storage type (standard or Provisioned IOPS), amount of IOPS provisioned (if any), and the number of prior scale storage operations. Typical migration times are under 24 hours, but the process can take up to several days in some cases. During the migration, the DB instance is available for use, but might experience performance degradation. While the migration takes place, nightly backups for the instance are suspended. No other Amazon RDS operations can take place for the instance, including modifying the instance, rebooting the instance, deleting the instance, creating a read replica for the instance, and creating a DB snapshot of the instance.<br>Valid Values: `gp2 \| gp3 \| io1 \| io2 \| standard`<br>Default: `io1`, if the `Iops` parameter is specified. Otherwise, `gp2`. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption.<br>This setting doesn't apply to RDS Custom DB instances. |
| `TdeCredentialPassword` | string | no | sensitive | The password for the given ARN from the key store in order to access the device.<br>This setting doesn't apply to RDS Custom DB instances. |
| `CACertificateIdentifier` | string | no |  | The CA certificate identifier to use for the DB instance's server certificate.<br>This setting doesn't apply to RDS Custom DB instances.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `Domain` | string | no |  | The Active Directory directory ID to move the DB instance to. Specify `none` to remove the instance from its current domain. You must create the domain before this operation. Currently, you can create only Db2, MySQL, Microsoft SQL Server, Oracle, and PostgreSQL DB instances in an Active Directory Domain.<br>For more information, see [Kerberos Authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/kerberos-authentication.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainFqdn` | string | no |  | The fully qualified domain name (FQDN) of an Active Directory domain.<br>Constraints:<br>- Can't be longer than 64 characters.<br>Example: `mymanagedADtest.mymanagedAD.mydomain` |
| `DomainOu` | string | no |  | The Active Directory organizational unit for your DB instance to join.<br>Constraints:<br>- Must be in the distinguished name format.<br>Example: `OU=mymanagedADtestOU,DC=mymanagedADtest,DC=mymanagedAD,DC=mydomain` |
| `DomainAuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user joining the domain.<br>Example: `arn:aws:secretsmanager:region:account-number:secret:myselfmanagedADtestsecret-123456` |
| `DomainDnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of your primary and secondary Active Directory domain controllers.<br>Constraints:<br>- Two IP addresses must be provided. If there isn't a secondary domain controller, use the IP address of the primary domain controller for both entries in the list.<br>Example: `123.124.125.126,234.235.236.237` |
| `DisableDomain` | boolean | no |  | Specifies whether to remove the DB instance from the Active Directory domain. |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB instance to snapshots of the DB instance. By default, tags aren't copied.<br>This setting doesn't apply to Amazon Aurora DB instances. Copying tags to snapshots is managed by the DB cluster. Setting this value for an Aurora DB instance has no effect on the DB cluster setting. For more information, see `ModifyDBCluster`. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collection of Enhanced Monitoring metrics, specify `0`.<br>If `MonitoringRoleArn` is specified, set `MonitoringInterval` to a value other than `0`.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values: `0 \| 1 \| 5 \| 10 \| 15 \| 30 \| 60`<br>Default: `0` |
| `DBPortNumber` | integer | no |  | The port number on which the database accepts connections.<br>The value of the `DBPortNumber` parameter must not match any of the port values specified for options in the option group for the DB instance.<br>If you change the `DBPortNumber` value, your database restarts regardless of the value of the `ApplyImmediately` parameter.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values: `1150-65535`<br>Default:<br>- Amazon Aurora - `3306`<br>- RDS for Db2 - `50000`<br>- RDS for MariaDB - `3306`<br>- RDS for Microsoft SQL Server - `1433`<br>- RDS for MySQL - `3306`<br>- RDS for Oracle - `1521`<br>- RDS for PostgreSQL - `5432`<br>Constraints:<br>- For RDS for Microsoft SQL Server, the value can't be `1234`, `1434`, `3260`, `3343`, `3389`, `47001`, or `49152-49156`. |
| `PubliclyAccessible` | boolean | no |  | Specifies whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB instance is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB instance doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>`PubliclyAccessible` only applies to DB instances in a VPC. The DB instance must be part of a public subnet and `PubliclyAccessible` must be enabled for it to be publicly accessible.<br>Changes to the `PubliclyAccessible` parameter are applied immediately regardless of the value of the `ApplyImmediately` parameter. |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send enhanced monitoring metrics to Amazon CloudWatch Logs. For example, `arn:aws:iam:123456789012:role/emaccess`. For information on creating a monitoring role, see [To create an IAM role for Amazon RDS Enhanced Monitoring](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.html#USER_Monitoring.OS.IAMRole) in the Amazon RDS User Guide.<br>If `MonitoringInterval` is set to a value other than `0`, supply a `MonitoringRoleArn` value.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DomainIAMRoleName` | string | no |  | The name of the IAM role to use when making API calls to the Directory Service.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PromotionTier` | integer | no |  | The order of priority in which an Aurora Replica is promoted to the primary instance after a failure of the existing primary instance. For more information, see [Fault Tolerance for an Aurora DB Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html#Aurora.Managing.FaultTolerance) in the Amazon Aurora User Guide.<br>This setting doesn't apply to RDS Custom DB instances.<br>Default: `1`<br>Valid Values: `0 - 15` |
| `EnableIAMDatabaseAuthentication` | boolean | no |  | Specifies whether to enable mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts. By default, mapping isn't enabled.<br>This setting doesn't apply to Amazon Aurora. Mapping Amazon Web Services IAM accounts to database accounts is managed by the DB cluster.<br>For more information about IAM database authentication, see [IAM Database Authentication for MySQL and PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | Specifies the mode of Database Insights to enable for the DB instance.<br>Note:<br>Aurora DB instances inherit this value from the DB cluster, so you can't change this value. |
| `EnablePerformanceInsights` | boolean | no |  | Specifies whether to enable Performance Insights for the DB instance.<br>For more information, see [Using Amazon Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a value for `PerformanceInsightsKMSKeyId`, then Amazon RDS uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region.<br>This setting doesn't apply to RDS Custom DB instances. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>This setting doesn't apply to RDS Custom DB instances.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days<br>If you specify a retention period that isn't valid, such as `94`, Amazon RDS returns an error. |
| `CloudwatchLogsExportConfiguration` | [CloudwatchLogsExportConfiguration](shapes-1.md#cloudwatchlogsexportconfiguration) | no |  | The log types to be enabled for export to CloudWatch Logs for a specific DB instance.<br>A change to the `CloudwatchLogsExportConfiguration` parameter is always applied to the DB instance immediately. Therefore, the `ApplyImmediately` parameter has no effect.<br>This setting doesn't apply to RDS Custom DB instances.<br>The following values are valid for each DB engine:<br>- Aurora MySQL - `audit \| error \| general \| slowquery \| iam-db-auth-error`<br>- Aurora PostgreSQL - `postgresql \| iam-db-auth-error`<br>- RDS for MySQL - `error \| general \| slowquery \| iam-db-auth-error`<br>- RDS for PostgreSQL - `postgresql \| upgrade \| iam-db-auth-error`<br>For more information about exporting CloudWatch Logs for Amazon RDS, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance.<br>This setting doesn't apply to RDS Custom DB instances. |
| `UseDefaultProcessorFeatures` | boolean | no |  | Specifies whether the DB instance class of the DB instance uses its default processor features.<br>This setting doesn't apply to RDS Custom DB instances. |
| `DeletionProtection` | boolean | no |  | Specifies whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. By default, deletion protection isn't enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html).<br>This setting doesn't apply to Amazon Aurora DB instances. You can enable or disable deletion protection for the DB cluster. For more information, see `ModifyDBCluster`. DB instances in a DB cluster can be deleted even when deletion protection is enabled for the DB cluster. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance.<br>For more information about this setting, including limitations that apply to it, see [Managing capacity automatically with Amazon RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.Autoscaling) in the Amazon RDS User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `CertificateRotationRestart` | boolean | no |  | Specifies whether the DB instance is restarted when you rotate your SSL/TLS certificate.<br>By default, the DB instance is restarted when you rotate your SSL/TLS certificate. The certificate is not updated until the DB instance is restarted.<br>Important:<br>Set this parameter only if you are not using SSL/TLS to connect to the DB instance.<br>If you are using SSL/TLS to connect to the DB instance, follow the appropriate instructions for your DB engine to rotate your SSL/TLS certificate:<br>- For more information about rotating your SSL/TLS certificate for RDS DB engines, see [Rotating Your SSL/TLS Certificate.](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL-certificate-rotation.html) in the Amazon RDS User Guide.<br>- For more information about rotating your SSL/TLS certificate for Aurora DB engines, see [Rotating Your SSL/TLS Certificate](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL-certificate-rotation.html) in the Amazon Aurora User Guide.<br>This setting doesn't apply to RDS Custom DB instances. |
| `ReplicaMode` | [ReplicaMode](shapes-2.md#replicamode) | no |  | The open mode of a replica database.<br>This parameter is only supported for Db2 DB instances and Oracle DB instances.<br>Db2<br>Standby DB replicas are included in Db2 Advanced Edition (AE), Db2 Community Edition (CE), and Db2 Standard Edition (SE). The main use case for standby replicas is cross-Region disaster recovery. Because it doesn't accept user connections, a standby replica can't serve a read-only workload.<br>You can create a combination of standby and read-only DB replicas for the same primary DB instance. For more information, see [Working with replicas for Amazon RDS for Db2](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-replication.html) in the Amazon RDS User Guide.<br>To create standby DB replicas for RDS for Db2, set this parameter to `mounted`.<br>Oracle<br>Mounted DB replicas are included in Oracle Database Enterprise Edition. The main use case for mounted replicas is cross-Region disaster recovery. The primary database doesn't use Active Data Guard to transmit information to the mounted replica. Because it doesn't accept user connections, a mounted replica can't serve a read-only workload.<br>You can create a combination of mounted and read-only DB replicas for the same primary DB instance. For more information, see [Working with read replicas for Amazon RDS for Oracle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-read-replicas.html) in the Amazon RDS User Guide.<br>For RDS Custom, you must specify this parameter and set it to `mounted`. The value won't be set by default. After replica creation, you can manage the open mode manually. |
| `AutomationMode` | [AutomationMode](shapes-1.md#automationmode) | no |  | The automation mode of the RDS Custom DB instance. If `full`, the DB instance automates monitoring and instance recovery. If `all paused`, the instance pauses automation for the duration set by `ResumeFullAutomationModeMinutes`. |
| `ResumeFullAutomationModeMinutes` | integer | no |  | The number of minutes to pause the automation. When the time period ends, RDS Custom resumes full automation.<br>Default: `60`<br>Constraints:<br>- Must be at least 60.<br>- Must be no more than 1,440. |
| `EnableCustomerOwnedIp` | boolean | no |  | Specifies whether to enable a customer-owned IP address (CoIP) for an RDS on Outposts DB instance.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the DB instance from outside of its virtual private cloud (VPC) on your local network.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide.<br>Valid Values: `IPV4 \| DUAL` |
| `AwsBackupRecoveryPointArn` | string | no | length 43..350; pattern `^arn:aws[a-z-]*:backup:[-a-z0-9]+:[0-9]{12}:[-a-z]+:([a-z0-9\-]+:)?[a-z][a-z0-9\-]{0,255}$` | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup.<br>This setting doesn't apply to RDS Custom DB instances. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>If the DB instance doesn't manage the master user password with Amazon Web Services Secrets Manager, you can turn on this management. In this case, you can't specify `MasterUserPassword`.<br>If the DB instance already manages the master user password with Amazon Web Services Secrets Manager, and you specify that the master user password is not managed with Amazon Web Services Secrets Manager, then you must specify `MasterUserPassword`. In this case, Amazon RDS deletes the secret and uses the new password for the master user specified by `MasterUserPassword`.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified.<br>- Can't specify for RDS for Oracle CDB instances in the multi-tenant configuration. Use `ModifyTenantDatabase` instead.<br>- Can't specify the parameters `ManageMasterUserPassword` and `MultiTenant` in the same operation. |
| `RotateMasterUserPassword` | boolean | no |  | Specifies whether to rotate the secret managed by Amazon Web Services Secrets Manager for the master user password.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance. The secret value contains the updated password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- You must apply the change immediately when rotating the master user password. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if both of the following conditions are met:<br>- The DB instance doesn't manage the master user password in Amazon Web Services Secrets Manager.<br>If the DB instance already manages the master user password in Amazon Web Services Secrets Manager, you can't change the KMS key used to encrypt the secret.<br>- You are turning on `ManageMasterUserPassword` to manage the master user password in Amazon Web Services Secrets Manager.<br>If you are turning on `ManageMasterUserPassword` and don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a customer managed KMS key.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>There is a default KMS key for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |
| `MultiTenant` | boolean | no |  | Specifies whether the to convert your DB instance from the single-tenant conﬁguration to the multi-tenant conﬁguration. This parameter is supported only for RDS for Oracle CDB instances.<br>During the conversion, RDS creates an initial tenant database and associates the DB name, master user name, character set, and national character set metadata with this database. The tags associated with the instance also propagate to the initial tenant database. You can add more tenant databases to your DB instance by using the `CreateTenantDatabase` operation.<br>Important:<br>The conversion to the multi-tenant configuration is permanent and irreversible, so you can't later convert back to the single-tenant configuration. When you specify this parameter, you must also specify `ApplyImmediately`. |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `Engine` | string | no |  | The target Oracle DB engine when you convert a non-CDB to a CDB. This intermediate step is necessary to upgrade an Oracle Database 19c non-CDB to an Oracle Database 21c CDB.<br>Note the following requirements:<br>- Make sure that you specify `oracle-ee-cdb` or `oracle-se2-cdb`.<br>- Make sure that your DB engine runs Oracle Database 19c with an April 2021 or later RU.<br>Note the following limitations:<br>- You can't convert a CDB to a non-CDB.<br>- You can't convert a replica database.<br>- You can't convert a non-CDB to a CDB and upgrade the engine version in the same command.<br>- You can't convert the existing custom parameter or option group when it has options or parameters that are permanent or persistent. In this situation, the DB instance reverts to the default option and parameter group. To avoid reverting to the default, specify a new parameter group with `--db-parameter-group-name` and a new option group with `--option-group-name`. |
| `AdditionalStorageVolumes` | list<[ModifyAdditionalStorageVolume](shapes-2.md#modifyadditionalstoragevolume)> | no |  | A list of additional storage volumes to modify or delete for the DB instance. You can create up to 3 additional storage volumes. Additional storage volumes are supported for RDS for Oracle and RDS for SQL Server DB instances only. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation for the DB instance to use. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. After the modification completes, the DB instance uses reserved capacity from this reservation.<br>You can't change the DB capacity reservation of a DB instance on its own. A request that changes the reservation must also change the DB instance class, the Multi-AZ setting, the license model, or the engine. Therefore, this request always changes the configuration of the DB instance.<br>If the DB instance already uses the reservation that you specify, this requirement doesn't apply. You can then change another setting, such as the Multi-AZ setting, and keep the reservation.<br>For a DB instance that uses no reservation, change `DBInstanceClass` to the DB instance class that the reservation reserves. A reservation reserves capacity for one DB instance class, so that change moves the DB instance onto the reserved capacity. That change also resizes the DB instance, which interrupts it.<br>If the DB instance already runs the DB instance class that the reservation reserves, change `MultiAZ` or `LicenseModel` instead. Only RDS for Oracle and RDS for Microsoft SQL Server accept a change of license model, so `MultiAZ` is the remaining choice for every other engine.<br>Important:<br>If you don't specify this parameter, Amazon RDS moves the DB instance to unreserved capacity, and it releases the reserved capacity that the DB instance holds. A request that changes the DB instance class, the Multi-AZ setting, the license model, or the engine moves the DB instance to different hardware, and Amazon RDS places the DB instance on unreserved capacity. Therefore, to keep the DB instance on reserved capacity, specify this parameter in every request that changes any of those settings.<br>The DB instance keeps its current reservation until Amazon RDS applies the modification. Until then, the `DBCapacityReservationIdentifier` field of the DB instance still reports that reservation, and `PendingModifiedValues` reports no reservation. Amazon RDS releases the reserved capacity when it moves the DB instance.<br>Constraints:<br>- If the request changes which DB capacity reservation the DB instance uses, it must also set a new value for `DBInstanceClass`, `MultiAZ`, `LicenseModel`, or `Engine`. The new value must differ from the current value. The only engine change that `ModifyDBInstance` supports is a conversion to the CDB architecture. Repeating the current value doesn't satisfy this requirement. This requirement applies both when the DB instance uses no reservation, and when it moves to a different reservation.<br>- The reservation must reserve capacity for the DB instance class that the DB instance uses after the modification, and for the database engine of the DB instance. Therefore, when the request changes `DBInstanceClass`, the reservation reserves capacity for a DB instance class that the DB instance doesn't use today.<br>- The reservation must be in the `active` state, and it must not be past its end date.<br>- The reservation must have available capacity in each Availability Zone that the DB instance uses after the modification.<br>- The reservation must cover the Availability Zone of the DB instance, except when the request changes the DB instance from Multi-AZ to Single-AZ.<br>- For a Multi-AZ DB instance, the reservation must cover two or more Availability Zones. A Multi-AZ DB instance uses one unit of reserved capacity in each of two Availability Zones.<br>- If the DB instance is already Multi-AZ, the reservation must cover both of its Availability Zones. If the request converts the DB instance to Multi-AZ, the reservation must cover the current Availability Zone of the DB instance, and Amazon RDS chooses the second Availability Zone from the reservation.<br>- If the reservation reserves capacity for a specific license model, the license model of the DB instance must match it. Amazon RDS checks the license model only when the request specifies `LicenseModel`.<br>- You can't specify this parameter together with a change to `DBSubnetGroupName`.<br>- You can't specify this parameter together with a change to both `DBInstanceClass` and `LicenseModel`. Submit those changes as two separate requests.<br>- Can't be specified together with a change to `DBInstanceClass` when the request also changes the DB instance from Multi-AZ to Single-AZ.<br>- When the request changes the DB instance from Multi-AZ to Single-AZ, the reservation must cover either the primary or the secondary Availability Zone of the DB instance. Amazon RDS keeps the DB instance in its primary Availability Zone, and it removes the standby replica. Therefore, the primary Availability Zone keeps its unit of reserved capacity, and the secondary Availability Zone releases its unit.<br>- Can't be specified together with `LicenseModel` while a modification of the DB instance class or the Multi-AZ setting is pending.<br>- Can't be specified together with `DBInstanceClass` or `MultiAZ` while a modification of the license model is pending.<br>- When a modification is already pending, the reservation must reserve capacity for the DB instance as it will be after both the pending modification and the requested modification complete.<br>- The DB subnet group must be in a VPC with default tenancy.<br>- The DB subnet group must cover each Availability Zone that the DB instance uses.<br>- Isn't supported for an RDS on Outposts DB instance.<br>- If the reservation expires within one week, you must also enable `ApplyImmediately`. Otherwise, choose a reservation with a later end date.<br>- Amazon RDS holds a unit of reserved capacity for the DB instance when it accepts the request, even when the modification waits for the maintenance window. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |
| `MasterUserAuthenticationType` | [MasterUserAuthenticationType](shapes-2.md#masteruserauthenticationtype) | no |  | Specifies the authentication type for the master user. With IAM master user authentication, you can change the master DB user to use IAM database authentication.<br>You can specify one of the following values:<br>- `password` - Use standard database authentication with a password.<br>- `iam-db-auth` - Use IAM database authentication for the master user.<br>This option is only valid for RDS for PostgreSQL and Aurora PostgreSQL engines. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for this DB instance.<br>This setting applies only to RDS for MySQL and RDS for PostgreSQL. For Amazon Aurora DB instances, the engine lifecycle support is managed by the DB cluster.<br>You can use this setting to enroll your DB instance into Amazon RDS Extended Support or to opt out. With RDS Extended Support, you can run the selected major engine version on your DB instance past the end of standard support for that engine version. For more information, see [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide.<br>Valid Values: `open-source-rds-extended-support \| open-source-rds-extended-support-disabled`<br>This setting doesn't apply to RDS Custom DB instances. |

Response (`ModifyDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`BackupPolicyNotFoundFault`](shapes-1.md#backuppolicynotfoundfault), [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBInstanceAlreadyExistsFault`](shapes-1.md#dbinstancealreadyexistsfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`DBUpgradeDependencyFailureFault`](shapes-1.md#dbupgradedependencyfailurefault), [`DomainNotFoundFault`](shapes-1.md#domainnotfoundfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidDBSecurityGroupStateFault`](shapes-2.md#invaliddbsecuritygroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-2.md#invalidvpcnetworkstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`NetworkTypeNotSupported`](shapes-2.md#networktypenotsupported), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault), [`ProvisionedIopsNotAvailableInAZFault`](shapes-2.md#provisionediopsnotavailableinazfault), [`StorageQuotaExceededFault`](shapes-3.md#storagequotaexceededfault), [`StorageTypeNotSupportedFault`](shapes-3.md#storagetypenotsupportedfault), [`TenantDatabaseQuotaExceededFault`](shapes-3.md#tenantdatabasequotaexceededfault), [`VpcEncryptionControlViolationException`](shapes-3.md#vpcencryptioncontrolviolationexception)

Example from the model (`smithy.api#examples` of `ModifyDBInstance`, lines 30076-30118 of the model file, verbatim): To modify a DB instance

```json
          {
            "title": "To modify a DB instance",
            "documentation": "The following example associates an option group and a parameter group with a compatible Microsoft SQL Server DB instance. The ApplyImmediately parameter causes the option and parameter groups to be associated immediately, instead of waiting until the next maintenance window.",
            "input": {
              "DBInstanceIdentifier": "database-2",
              "ApplyImmediately": true,
              "DBParameterGroupName": "test-sqlserver-se-2017",
              "OptionGroupName": "test-se-2017"
            },
            "output": {
              "DBInstance": {
                "DBInstanceIdentifier": "database-2",
                "DBInstanceClass": "db.r4.large",
                "Engine": "sqlserver-se",
                "DBInstanceStatus": "available",
                "DBParameterGroups": [
                  {
                    "DBParameterGroupName": "test-sqlserver-se-2017",
                    "ParameterApplyStatus": "applying"
                  }
                ],
                "AvailabilityZone": "us-west-2d",
                "MultiAZ": true,
                "EngineVersion": "14.00.3281.6.v1",
                "AutoMinorVersionUpgrade": false,
                "ReadReplicaDBInstanceIdentifiers": [],
                "LicenseModel": "license-included",
                "OptionGroupMemberships": [
                  {
                    "OptionGroupName": "test-se-2017",
                    "Status": "pending-apply"
                  }
                ],
                "CharacterSetName": "SQL_Latin1_General_CP1_CI_AS",
                "SecondaryAvailabilityZone": "us-west-2c",
                "PubliclyAccessible": true,
                "StorageType": "gp2",
                "DeletionProtection": false,
                "AssociatedRoles": [],
                "MaxAllocatedStorage": 1000
              }
            }
          }
```

### `ModifyDBParameterGroup`

- Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Important:<br>After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB instance that uses that DB parameter group as the default parameter group. This allows Amazon RDS to fully complete the modify operation before the parameter group is used as the default for a new DB instance. This is especially important for parameters that are critical when creating the default database for a DB instance, such as the character set for the default database defined by the `character_set_database` parameter. You can use the Parameter Groups option of the [Amazon RDS console](https://console.aws.amazon.com/rds/) or the DescribeDBParameters command to verify that your DB parameter group has been created or modified.
- HTTP: `POST /` with `Action=ModifyDBParameterGroup`
- CLI: `aws rds modify-db-parameter-group`
- boto3: `modify_db_parameter_group` (client `rds`)
- IAM actions: `rds:ModifyDBParameterGroup`

Request (`ModifyDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- If supplied, must match the name of an existing `DBParameterGroup`. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | yes |  | An array of parameter names, values, and the application methods for the parameter update. At least one parameter name, value, and application method must be supplied; later arguments are optional. A maximum of 20 parameters can be modified in a single request.<br>Valid Values (for the application method): `immediate \| pending-reboot`<br>You can use the `immediate` value with dynamic parameters only. You can use the `pending-reboot` value for both dynamic and static parameters.<br>When the application method is `immediate`, changes to dynamic parameters are applied immediately to the DB instances associated with the parameter group.<br>When the application method is `pending-reboot`, changes to dynamic and static parameters are applied after a reboot without failover to the DB instances associated with the parameter group.<br>Note:<br>You can't use `pending-reboot` with dynamic parameters on RDS for SQL Server DB instances. Use `immediate`.<br>For more information on modifying DB parameters, see [Working with DB parameter groups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithParamGroups.html) in the Amazon RDS User Guide. |

Response (`DBParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBParameterGroupName` | string |  | The name of the DB parameter group. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `ModifyDBParameterGroup`, lines 30559-30575 of the model file, verbatim): To modify a DB parameter group

```json
          {
            "title": "To modify a DB parameter group",
            "documentation": "The following example changes the value of the clr enabled parameter in a DB parameter group. The value of the ApplyMethod parameter causes the DB parameter group to be modified immediately, instead of waiting until the next maintenance window.",
            "input": {
              "DBParameterGroupName": "test-sqlserver-se-2017",
              "Parameters": [
                {
                  "ParameterName": "clr enabled",
                  "ParameterValue": "1",
                  "ApplyMethod": "immediate"
                }
              ]
            },
            "output": {
              "DBParameterGroupName": "test-sqlserver-se-2017"
            }
          }
```

### `ModifyDBProxy`

- Changes the settings for an existing DB proxy.
- HTTP: `POST /` with `Action=ModifyDBProxy`
- CLI: `aws rds modify-db-proxy`
- boto3: `modify_db_proxy` (client `rds`)
- IAM actions: `rds:ModifyDBProxy`, `iam:PassRole`

Request (`ModifyDBProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier for the `DBProxy` to modify. |
| `NewDBProxyName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The new identifier for the `DBProxy`. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens. |
| `DefaultAuthScheme` | [DefaultAuthScheme](shapes-1.md#defaultauthscheme) | no |  | The default authentication scheme that the proxy uses for client connections to the proxy and connections from the proxy to the underlying database. Valid values are `NONE` and `IAM_AUTH`. When set to `IAM_AUTH`, the proxy uses end-to-end IAM authentication to connect to the database. |
| `Auth` | list<[UserAuthConfig](shapes-3.md#userauthconfig)> | no | length 0..200 | The new authentication settings for the `DBProxy`. |
| `RequireTLS` | boolean | no |  | Whether Transport Layer Security (TLS) encryption is required for connections to the proxy. By enabling this setting, you can enforce encrypted TLS connections to the proxy, even if the associated database doesn't use TLS. |
| `IdleClientTimeout` | integer | no |  | The number of seconds that a connection to the proxy can be inactive before the proxy disconnects it. You can set this value higher or lower than the connection timeout limit for the associated database. |
| `DebugLogging` | boolean | no |  | Specifies whether the proxy logs detailed connection and query information. When you enable `DebugLogging`, the proxy captures connection details and connection pool behavior from your queries. Debug logging increases CloudWatch costs and can impact proxy performance. Enable this option only when you need to troubleshoot connection or performance issues. |
| `RoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role that the proxy uses to access secrets in Amazon Web Services Secrets Manager. |
| `SecurityGroups` | list<string> | no |  | The new list of security groups for the `DBProxy`. |

Response (`ModifyDBProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxy` | [DBProxy](shapes-3.md#dbproxy) |  | The `DBProxy` object representing the new settings for the proxy. |

Errors: [`DBProxyAlreadyExistsFault`](shapes-1.md#dbproxyalreadyexistsfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `ModifyDBProxyEndpoint`

- Changes the settings for an existing DB proxy endpoint.
- HTTP: `POST /` with `Action=ModifyDBProxyEndpoint`
- CLI: `aws rds modify-db-proxy-endpoint`
- boto3: `modify_db_proxy_endpoint` (client `rds`)
- IAM actions: `rds:ModifyDBProxyEndpoint`

Request (`ModifyDBProxyEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyEndpointName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy sociated with the DB proxy endpoint that you want to modify. |
| `NewDBProxyEndpointName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The new identifier for the `DBProxyEndpoint`. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens. |
| `VpcSecurityGroupIds` | list<string> | no |  | The VPC security group IDs for the DB proxy endpoint. When the DB proxy endpoint uses a different VPC than the original proxy, you also specify a different set of security group IDs than for the original proxy. |

Response (`ModifyDBProxyEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyEndpoint` | [DBProxyEndpoint](shapes-1.md#dbproxyendpoint) |  | The `DBProxyEndpoint` object representing the new settings for the DB proxy endpoint. |

Errors: [`DBProxyEndpointAlreadyExistsFault`](shapes-1.md#dbproxyendpointalreadyexistsfault), [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`InvalidDBProxyEndpointStateFault`](shapes-2.md#invaliddbproxyendpointstatefault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `ModifyDBProxyTargetGroup`

- Modifies the properties of a `DBProxyTargetGroup`.
- HTTP: `POST /` with `Action=ModifyDBProxyTargetGroup`
- CLI: `aws rds modify-db-proxy-target-group`
- boto3: `modify_db_proxy_target_group` (client `rds`)
- IAM actions: `rds:ModifyDBProxyTargetGroup`

Request (`ModifyDBProxyTargetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the target group to modify. |
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the proxy. |
| `ConnectionPoolConfig` | [ConnectionPoolConfiguration](shapes-1.md#connectionpoolconfiguration) | no |  | The settings that determine the size and behavior of the connection pool for the target group. |
| `NewName` | string | no |  | The new name for the modified `DBProxyTarget`. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens.<br>You can't rename the `default` target group. |

Response (`ModifyDBProxyTargetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyTargetGroup` | [DBProxyTargetGroup](shapes-1.md#dbproxytargetgroup) |  | The settings of the modified `DBProxyTarget`. |

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `ModifyDBRecommendation`

- Updates the recommendation status and recommended action status for the specified recommendation.
- HTTP: `POST /` with `Action=ModifyDBRecommendation`
- CLI: `aws rds modify-db-recommendation`
- boto3: `modify_db_recommendation` (client `rds`)
- IAM actions: `rds:ModifyDBRecommendation`

Request (`ModifyDBRecommendationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | yes |  | The identifier of the recommendation to update. |
| `Locale` | string | no |  | The language of the modified recommendation. |
| `Status` | string | no |  | The recommendation status to update.<br>Valid values:<br>- active<br>- dismissed |
| `RecommendedActionUpdates` | list<[RecommendedActionUpdate](shapes-2.md#recommendedactionupdate)> | no |  | The list of recommended action status to update. You can update multiple recommended actions at one time. |

Response (`DBRecommendationMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBRecommendation` | [DBRecommendation](shapes-2.md#dbrecommendation) |  |  |

### `ModifyDBShardGroup`

- Modifies the settings of an Aurora Limitless Database DB shard group. You can change one or more settings by specifying these parameters and the new values in the request.
- HTTP: `POST /` with `Action=ModifyDBShardGroup`
- CLI: `aws rds modify-db-shard-group`
- boto3: `modify_db_shard_group` (client `rds`)
- IAM actions: `rds:ModifyDBShardGroup`

Request (`ModifyDBShardGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group to modify. |
| `MaxACU` | double | no |  | The maximum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `MinACU` | double | no |  | The minimum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `ComputeRedundancy` | integer | no |  | Specifies whether to create standby DB shard groups for the DB shard group. Valid values are the following:<br>- 0 - Creates a DB shard group without a standby DB shard group. This is the default value.<br>- 1 - Creates a DB shard group with a standby DB shard group in a different Availability Zone (AZ).<br>- 2 - Creates a DB shard group with two standby DB shard groups in two different AZs. |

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

Errors: [`DBShardGroupAlreadyExistsFault`](shapes-1.md#dbshardgroupalreadyexistsfault), [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

### `ModifyDBSnapshot`

- Updates a manual DB snapshot with a new engine version. The snapshot can be encrypted or unencrypted, but not shared or public.<br>Amazon RDS supports upgrading DB snapshots for MariaDB, MySQL, PostgreSQL, and Oracle. This operation doesn't apply to RDS Custom or RDS for Db2.
- HTTP: `POST /` with `Action=ModifyDBSnapshot`
- CLI: `aws rds modify-db-snapshot`
- boto3: `modify_db_snapshot` (client `rds`)
- IAM actions: `rds:ModifyDBSnapshot`

Request (`ModifyDBSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | yes |  | The identifier of the DB snapshot to modify. |
| `EngineVersion` | string | no |  | The engine version to upgrade the DB snapshot to.<br>The following are the database engines and engine versions that are available when you upgrade a DB snapshot.<br>MariaDB<br>For the list of engine versions that are available for upgrading a DB snapshot, see [Upgrading a MariaDB DB snapshot engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/mariadb-upgrade-snapshot.html) in the Amazon RDS User Guide.<br>MySQL<br>For the list of engine versions that are available for upgrading a DB snapshot, see [Upgrading a MySQL DB snapshot engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/mysql-upgrade-snapshot.html) in the Amazon RDS User Guide.<br>Oracle<br>- `21.0.0.0.ru-2025-04.rur-2025-04.r1` (supported for 21.0.0.0.ru-2022-01.rur-2022-01.r1, 21.0.0.0.ru-2022-04.rur-2022-04.r1, 21.0.0.0.ru-2022-07.rur-2022-07.r1, 21.0.0.0.ru-2022-10.rur-2022-10.r1, 21.0.0.0.ru-2023-01.rur-2023-01.r1 and 21.0.0.0.ru-2023-01.rur-2023-01.r2 DB snapshots)<br>- `19.0.0.0.ru-2025-04.rur-2025-04.r1` (supported for 19.0.0.0.ru-2019-07.rur-2019-07.r1, 19.0.0.0.ru-2019-10.rur-2019-10.r1 and 0.0.0.ru-2020-01.rur-2020-01.r1 DB snapshots)<br>- `19.0.0.0.ru-2022-01.rur-2022-01.r1` (supported for 12.2.0.1 DB snapshots)<br>- `19.0.0.0.ru-2022-07.rur-2022-07.r1` (supported for 12.1.0.2 DB snapshots)<br>- `12.1.0.2.v8` (supported for 12.1.0.1 DB snapshots)<br>- `11.2.0.4.v12` (supported for 11.2.0.2 DB snapshots)<br>- `11.2.0.4.v11` (supported for 11.2.0.3 DB snapshots)<br>PostgreSQL<br>For the list of engine versions that are available for upgrading a DB snapshot, see [Upgrading a PostgreSQL DB snapshot engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBSnapshot.PostgreSQL.html) in the Amazon RDS User Guide. |
| `OptionGroupName` | string | no |  | The option group to identify with the upgraded DB snapshot.<br>You can specify this parameter when you upgrade an Oracle DB snapshot. The same option group considerations apply when upgrading a DB snapshot as when upgrading a DB instance. For more information, see [Option group considerations](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Oracle.html#USER_UpgradeDBInstance.Oracle.OGPG.OG) in the Amazon RDS User Guide. |

Response (`ModifyDBSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshot` | [DBSnapshot](shapes-3.md#dbsnapshot) |  |  |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `ModifyDBSnapshot`, lines 30971-31004 of the model file, verbatim): To modify a DB snapshot

```json
          {
            "title": "To modify a DB snapshot",
            "documentation": "The following example upgrades a PostgeSQL 10.6 snapshot named db5-snapshot-upg-test to PostgreSQL 11.7. The new DB engine version is shown after the snapshot has finished upgrading and its status is available.",
            "input": {
              "DBSnapshotIdentifier": "db5-snapshot-upg-test",
              "EngineVersion": "11.7"
            },
            "output": {
              "DBSnapshot": {
                "DBSnapshotIdentifier": "db5-snapshot-upg-test",
                "DBInstanceIdentifier": "database-5",
                "SnapshotCreateTime": "2020-03-27T20:49:17.092Z",
                "Engine": "postgres",
                "AllocatedStorage": 20,
                "Status": "upgrading",
                "Port": 5432,
                "AvailabilityZone": "us-west-2a",
                "VpcId": "vpc-2ff27557",
                "InstanceCreateTime": "2020-03-27T19:59:04.735Z",
                "MasterUsername": "postgres",
                "EngineVersion": "10.6",
                "LicenseModel": "postgresql-license",
                "SnapshotType": "manual",
                "OptionGroupName": "default:postgres-11",
                "PercentProgress": 100,
                "StorageType": "gp2",
                "Encrypted": false,
                "DBSnapshotArn": "arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-upg-test",
                "IAMDatabaseAuthenticationEnabled": false,
                "ProcessorFeatures": [],
                "DbiResourceId": "db-GJMF75LM42IL6BTFRE4UZJ5YM4"
              }
            }
          }
```

### `ModifyDBSnapshotAttribute`

- Adds an attribute and values to, or removes an attribute and values from, a manual DB snapshot.<br>To share a manual DB snapshot with other Amazon Web Services accounts, specify `restore` as the `AttributeName` and use the `ValuesToAdd` parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to restore the manual DB snapshot. Uses the value `all` to make the manual DB snapshot public, which means it can be copied or restored by all Amazon Web Services accounts.<br>Note:<br>Don't add the `all` value for any manual DB snapshots that contain private information that you don't want available to all Amazon Web Services accounts.<br>If the manual DB snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon Web Services account IDs for the `ValuesToAdd` parameter. You can't use `all` as a value for that parameter in this case.<br>To view which Amazon Web Services accounts have access to copy or restore a manual DB snapshot, or whether a manual DB snapshot public or private, use the DescribeDBSnapshotAttributes API operation. The accounts are returned as values for the `restore` attribute.
- HTTP: `POST /` with `Action=ModifyDBSnapshotAttribute`
- CLI: `aws rds modify-db-snapshot-attribute`
- boto3: `modify_db_snapshot_attribute` (client `rds`)
- IAM actions: `rds:ModifyDBSnapshotAttribute`

Request (`ModifyDBSnapshotAttributeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | yes |  | The identifier for the DB snapshot to modify the attributes for. |
| `AttributeName` | string | yes |  | The name of the DB snapshot attribute to modify.<br>To manage authorization for other Amazon Web Services accounts to copy or restore a manual DB snapshot, set this value to `restore`.<br>Note:<br>To view the list of attributes available to modify, use the DescribeDBSnapshotAttributes API operation. |
| `ValuesToAdd` | list<string> | no |  | A list of DB snapshot attributes to add to the attribute specified by `AttributeName`.<br>To authorize other Amazon Web Services accounts to copy or restore a manual snapshot, set this list to include one or more Amazon Web Services account IDs, or `all` to make the manual DB snapshot restorable by any Amazon Web Services account. Do not add the `all` value for any manual DB snapshots that contain private information that you don't want available to all Amazon Web Services accounts. |
| `ValuesToRemove` | list<string> | no |  | A list of DB snapshot attributes to remove from the attribute specified by `AttributeName`.<br>To remove authorization for other Amazon Web Services accounts to copy or restore a manual snapshot, set this list to include one or more Amazon Web Services account identifiers, or `all` to remove authorization for any Amazon Web Services account to copy or restore the DB snapshot. If you specify `all`, an Amazon Web Services account whose account ID is explicitly added to the `restore` attribute can still copy or restore the manual DB snapshot. |

Response (`ModifyDBSnapshotAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshotAttributesResult` | [DBSnapshotAttributesResult](shapes-1.md#dbsnapshotattributesresult) |  |  |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault), [`SharedSnapshotQuotaExceededFault`](shapes-2.md#sharedsnapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `ModifyDBSnapshotAttribute`, lines 31030-31055 of the model file, verbatim): To allow two AWS accounts to restore a DB snapshot

```json
          {
            "title": "To allow two AWS accounts to restore a DB snapshot",
            "documentation": "The following example grants permission to two AWS accounts, with the identifiers 111122223333 and 444455556666, to restore the DB snapshot named mydbsnapshot.",
            "input": {
              "DBSnapshotIdentifier": "mydbsnapshot",
              "AttributeName": "restore",
              "ValuesToAdd": [
                "111122223333",
                "444455556666"
              ]
            },
            "output": {
              "DBSnapshotAttributesResult": {
                "DBSnapshotIdentifier": "mydbsnapshot",
                "DBSnapshotAttributes": [
                  {
                    "AttributeName": "restore",
                    "AttributeValues": [
                      "111122223333",
                      "444455556666"
                    ]
                  }
                ]
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyDBSnapshotAttribute`, lines 31056-31079 of the model file, verbatim): To prevent an AWS account from restoring a DB snapshot

```json
          {
            "title": "To prevent an AWS account from restoring a DB snapshot",
            "documentation": "The following example removes permission from the AWS account with the identifier 444455556666 to restore the DB snapshot named mydbsnapshot.",
            "input": {
              "DBSnapshotIdentifier": "mydbsnapshot",
              "AttributeName": "restore",
              "ValuesToRemove": [
                "444455556666"
              ]
            },
            "output": {
              "DBSnapshotAttributesResult": {
                "DBSnapshotIdentifier": "mydbsnapshot",
                "DBSnapshotAttributes": [
                  {
                    "AttributeName": "restore",
                    "AttributeValues": [
                      "111122223333"
                    ]
                  }
                ]
              }
            }
          }
```

### `ModifyDBSubnetGroup`

- Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the Amazon Web Services Region.
- HTTP: `POST /` with `Action=ModifyDBSubnetGroup`
- CLI: `aws rds modify-db-subnet-group`
- boto3: `modify_db_subnet_group` (client `rds`)
- IAM actions: `rds:ModifyDBSubnetGroup`

Request (`ModifyDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name for the DB subnet group. This value is stored as a lowercase string. You can't modify the default subnet group.<br>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.<br>Example: `mydbsubnetgroup` |
| `DBSubnetGroupDescription` | string | no |  | The description for the DB subnet group. |
| `SubnetIds` | list<string> | yes |  | The EC2 subnet IDs for the DB subnet group. |

Response (`ModifyDBSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSubnetGroup` | [DBSubnetGroup](shapes-3.md#dbsubnetgroup) |  |  |

Errors: [`DBSubnetGroupDoesNotCoverEnoughAZs`](shapes-1.md#dbsubnetgroupdoesnotcoverenoughazs), [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`DBSubnetQuotaExceededFault`](shapes-1.md#dbsubnetquotaexceededfault), [`InvalidDBSubnetGroupStateFault`](shapes-2.md#invaliddbsubnetgroupstatefault), [`InvalidSubnet`](shapes-2.md#invalidsubnet), [`SubnetAlreadyInUse`](shapes-3.md#subnetalreadyinuse)

Example from the model (`smithy.api#examples` of `ModifyDBSubnetGroup`, lines 31201-31253 of the model file, verbatim): To modify a DB subnet group

```json
          {
            "title": "To modify a DB subnet group",
            "documentation": "The following example adds a subnet with the ID subnet-08e41f9e230222222 to the DB subnet group named mysubnetgroup. To keep the existing subnets in the subnet group, include their IDs as values in the --subnet-ids option. Make sure to have subnets with at least two different Availability Zones in the DB subnet group.",
            "input": {
              "DBSubnetGroupName": "mysubnetgroup",
              "DBSubnetGroupDescription": "",
              "SubnetIds": [
                "subnet-0a1dc4e1a6f123456",
                "subnet-070dd7ecb3aaaaaaa",
                "subnet-00f5b198bc0abcdef",
                "subnet-08e41f9e230222222"
              ]
            },
            "output": {
              "DBSubnetGroup": {
                "DBSubnetGroupName": "mysubnetgroup",
                "DBSubnetGroupDescription": "test DB subnet group",
                "VpcId": "vpc-0f08e7610a1b2c3d4",
                "SubnetGroupStatus": "Complete",
                "Subnets": [
                  {
                    "SubnetIdentifier": "subnet-08e41f9e230222222",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2a"
                    },
                    "SubnetStatus": "Active"
                  },
                  {
                    "SubnetIdentifier": "subnet-070dd7ecb3aaaaaaa",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2b"
                    },
                    "SubnetStatus": "Active"
                  },
                  {
                    "SubnetIdentifier": "subnet-00f5b198bc0abcdef",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2d"
                    },
                    "SubnetStatus": "Active"
                  },
                  {
                    "SubnetIdentifier": "subnet-0a1dc4e1a6f123456",
                    "SubnetAvailabilityZone": {
                      "Name": "us-west-2b"
                    },
                    "SubnetStatus": "Active"
                  }
                ],
                "DBSubnetGroupArn": "arn:aws:rds:us-west-2:123456789012:subgrp:mysubnetgroup"
              }
            }
          }
```

### `ModifyEventSubscription`

- Modifies an existing RDS event notification subscription. You can't modify the source identifiers using this call. To change source identifiers for a subscription, use the `AddSourceIdentifierToSubscription` and `RemoveSourceIdentifierFromSubscription` calls.<br>You can see a list of the event categories for a given source type (`SourceType`) in [Events](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html) in the Amazon RDS User Guide or by using the `DescribeEventCategories` operation.
- HTTP: `POST /` with `Action=ModifyEventSubscription`
- CLI: `aws rds modify-event-subscription`
- boto3: `modify_event_subscription` (client `rds`)
- IAM actions: `rds:ModifyEventSubscription`

Request (`ModifyEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the RDS event notification subscription. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of source that is generating the events. For example, if you want to be notified of events generated by a DB instance, you would set this parameter to db-instance. For RDS Proxy events, specify `db-proxy`. If this value isn't specified, all events are returned.<br>Valid Values:`db-instance \| db-cluster \| db-parameter-group \| db-security-group \| db-snapshot \| db-cluster-snapshot \| db-proxy \| zero-etl \| custom-engine-version \| blue-green-deployment` |
| `EventCategories` | list<string> | no |  | A list of event categories for a source type (`SourceType`) that you want to subscribe to. You can see a list of the categories for a given source type in [Events](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html) in the Amazon RDS User Guide or by using the `DescribeEventCategories` operation. |
| `Enabled` | boolean | no |  | Specifies whether to activate the subscription. |

Response (`ModifyEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-2.md#snstopicarnnotfoundfault), [`SubscriptionCategoryNotFoundFault`](shapes-3.md#subscriptioncategorynotfoundfault), [`SubscriptionNotFoundFault`](shapes-3.md#subscriptionnotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyEventSubscription`, lines 31436-31459 of the model file, verbatim): To modify an event subscription

```json
          {
            "title": "To modify an event subscription",
            "documentation": "The following example turns off the specified event subscription, so that it no longer publishes notifications to the specified Amazon Simple Notification Service topic.",
            "input": {
              "SubscriptionName": "my-instance-events",
              "Enabled": false
            },
            "output": {
              "EventSubscription": {
                "EventCategoriesList": [
                  "backup",
                  "recovery"
                ],
                "CustomerAwsId": "123456789012",
                "SourceType": "db-instance",
                "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
                "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
                "CustSubscriptionId": "my-instance-events",
                "Status": "modifying",
                "Enabled": false
              }
            }
          }
```

### `ModifyGlobalCluster`

- Modifies a setting for an Amazon Aurora global database cluster. You can change one or more database configuration parameters by specifying these parameters and the new values in the request. For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation only applies to Aurora global database clusters.
- HTTP: `POST /` with `Action=ModifyGlobalCluster`
- CLI: `aws rds modify-global-cluster`
- boto3: `modify_global_cluster` (client `rds`)
- IAM actions: `rds:ModifyGlobalCluster`

Request (`ModifyGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier for the global cluster to modify. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing global database cluster. |
| `NewGlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The new cluster identifier for the global database cluster. This value is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster2` |
| `DeletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the global database cluster. The global database cluster can't be deleted when deletion protection is enabled. |
| `EngineVersion` | string | no |  | The version number of the database engine to which you want to upgrade.<br>To list all of the available engine versions for `aurora-mysql` (for MySQL-based Aurora global databases), use the following command:<br>`` aws rds describe-db-engine-versions --engine aurora-mysql --query '*[]\|[?SupportsGlobalDatabases == `true`].[EngineVersion]' ``<br>To list all of the available engine versions for `aurora-postgresql` (for PostgreSQL-based Aurora global databases), use the following command:<br>`` aws rds describe-db-engine-versions --engine aurora-postgresql --query '*[]\|[?SupportsGlobalDatabases == `true`].[EngineVersion]' `` |
| `AllowMajorVersionUpgrade` | boolean | no |  | Specifies whether to allow major version upgrades.<br>Constraints: Must be enabled if you specify a value for the `EngineVersion` parameter that's a different major version than the global cluster's current version.<br>If you upgrade the major version of a global database, the cluster and DB instance parameter groups are set to the default parameter groups for the new version. Apply any custom parameter groups after completing the upgrade. |

Response (`ModifyGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`GlobalClusterAlreadyExistsFault`](shapes-2.md#globalclusteralreadyexistsfault), [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault)

Example from the model (`smithy.api#examples` of `ModifyGlobalCluster`, lines 31543-31563 of the model file, verbatim): To modify a global database cluster

```json
          {
            "title": "To modify a global database cluster",
            "documentation": "The following example enables deletion protection for an Aurora MySQL-based global database cluster.",
            "input": {
              "GlobalClusterIdentifier": "myglobalcluster",
              "DeletionProtection": true
            },
            "output": {
              "GlobalCluster": {
                "GlobalClusterIdentifier": "myglobalcluster",
                "GlobalClusterResourceId": "cluster-f0e523bfe07aabb",
                "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:myglobalcluster",
                "Status": "available",
                "Engine": "aurora-mysql",
                "EngineVersion": "5.7.mysql_aurora.2.07.2",
                "StorageEncrypted": false,
                "DeletionProtection": true,
                "GlobalClusterMembers": []
              }
            }
          }
```

### `ModifyIntegration`

- Modifies a zero-ETL integration with Amazon Redshift.
- HTTP: `POST /` with `Action=ModifyIntegration`
- CLI: `aws rds modify-integration`
- boto3: `modify_integration` (client `rds`)
- IAM actions: `rds:ModifyIntegration`

Request (`ModifyIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_:\-\/]+$` | The unique identifier of the integration to modify. |
| `IntegrationName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | A new name for the integration. |
| `DataFilter` | string | no | length 1..25600; pattern `^[a-zA-Z0-9_ "\\\-$,*.:?+\/]*$` | A new data filter for the integration. For more information, see [Data filtering for Aurora zero-ETL integrations with Amazon Redshift](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Zero_ETL_Filtering.html) or [Data filtering for Amazon RDS zero-ETL integrations with Amazon Redshift](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/zero-etl.filtering.html). |
| `Description` | string | no | length 0..1000; pattern `.*` | A new description for the integration. |
| `DataRules` | string | no | length 1..2097152 | New data rules for the integration, provided as a JSON string. Data rules define how data is processed for the integration. |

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

Example from the model (`smithy.api#examples` of `ModifyIntegration`, lines 31640-31658 of the model file, verbatim): To modify a zero-ETL integration

```json
          {
            "title": "To modify a zero-ETL integration",
            "documentation": "The following example modifies the name of an existing zero-ETL integration.",
            "input": {
              "IntegrationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "IntegrationName": "my-renamed-integration"
            },
            "output": {
              "SourceArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-cluster",
              "IntegrationName": "my-renamed-integration",
              "IntegrationArn": "arn:aws:rds:us-east-1:123456789012:integration:5b9f3d79-7392-4a3e-896c-58eaa1b53231",
              "TargetArn": "arn:aws:redshift-serverless:us-east-1:123456789012:namespace/62c70612-0302-4db7-8414-b5e3e049f0d8",
              "Tags": [],
              "DataFilter": "include: *.*",
              "CreateTime": "2023-12-28T17:20:20.629Z",
              "KMSKeyId": "arn:aws:kms:us-east-1:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
              "Status": "active"
            }
          }
```

### `ModifyOptionGroup`

- Modifies an existing option group.
- HTTP: `POST /` with `Action=ModifyOptionGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `modify_option_group` (client `rds`)
- IAM actions: `rds:ModifyOptionGroup`, `iam:PassRole`

Request (`ModifyOptionGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | yes |  | The name of the option group to be modified.<br>Permanent options, such as the TDE option for Oracle Advanced Security TDE, can't be removed from an option group, and that option group can't be removed from a DB instance once it is associated with a DB instance |
| `OptionsToInclude` | list<[OptionConfiguration](shapes-2.md#optionconfiguration)> | no |  | Options in this list are added to the option group or, if already present, the specified configuration is used to update the existing configuration. |
| `OptionsToRemove` | list<string> | no |  | Options in this list are removed from the option group. |
| `ApplyImmediately` | boolean | no |  | Specifies whether to apply the change immediately or during the next maintenance window for each instance associated with the option group. |

Response (`ModifyOptionGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptionGroup` | [OptionGroup](shapes-3.md#optiongroup) |  |  |

Errors: [`InvalidOptionGroupStateFault`](shapes-2.md#invalidoptiongroupstatefault), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyOptionGroup`, lines 31721-31739 of the model file, verbatim): To modify an option group

```json
          {
            "title": "To modify an option group",
            "documentation": "The following example adds an option to an option group.",
            "input": {
              "OptionGroupName": "myawsuser-og02",
              "OptionsToInclude": [
                {
                  "OptionName": "MEMCACHED",
                  "DBSecurityGroupMemberships": [
                    "default"
                  ]
                }
              ],
              "ApplyImmediately": true
            },
            "output": {
              "OptionGroup": {}
            }
          }
```

### `ModifyTenantDatabase`

- Modifies an existing tenant database in a DB instance. You can change the tenant database name or the master user password. This operation is supported only for RDS for Oracle CDB instances using the multi-tenant configuration.
- HTTP: `POST /` with `Action=ModifyTenantDatabase`
- CLI: `aws rds modify-tenant-database`
- boto3: `modify_tenant_database` (client `rds`)
- IAM actions: `rds:ModifyTenantDatabase`

Request (`ModifyTenantDatabaseMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The identifier of the DB instance that contains the tenant database that you are modifying. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DB instance. |
| `TenantDBName` | string | yes |  | The user-supplied name of the tenant database that you want to modify. This parameter isn’t case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing tenant database. |
| `MasterUserPassword` | string | no | sensitive | The new password for the master user of the specified tenant database in your DB instance.<br>Note:<br>Amazon RDS operations never return the password, so this action provides a way to regain access to a tenant database user if the password is lost. This includes restoring privileges that might have been accidentally revoked.<br>Constraints:<br>- Can include any printable ASCII character except `/`, `"` (double quote), `@`, `&` (ampersand), and `'` (single quote).<br>Length constraints:<br>- Must contain between 8 and 30 characters. |
| `NewTenantDBName` | string | no |  | The new name of the tenant database when renaming a tenant database. This parameter isn’t case-sensitive.<br>Constraints:<br>- Can't be the string null or any other reserved word.<br>- Can't be longer than 8 characters. |
| `ManageMasterUserPassword` | boolean | no |  | Specifies whether to manage the master user password with Amazon Web Services Secrets Manager.<br>If the tenant database doesn't manage the master user password with Amazon Web Services Secrets Manager, you can turn on this management. In this case, you can't specify `MasterUserPassword`.<br>If the tenant database already manages the master user password with Amazon Web Services Secrets Manager, and you specify that the master user password is not managed with Amazon Web Services Secrets Manager, then you must specify `MasterUserPassword`. In this case, Amazon RDS deletes the secret and uses the new password for the master user specified by `MasterUserPassword`.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Can't manage the master user password with Amazon Web Services Secrets Manager if `MasterUserPassword` is specified. |
| `RotateMasterUserPassword` | boolean | no |  | Specifies whether to rotate the secret managed by Amazon Web Services Secrets Manager for the master user password.<br>This setting is valid only if the master user password is managed by RDS in Amazon Web Services Secrets Manager for the DB instance. The secret value contains the updated password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide.<br>Constraints:<br>- You must apply the change immediately when rotating the master user password. |
| `MasterUserSecretKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in Amazon Web Services Secrets Manager.<br>This setting is valid only if both of the following conditions are met:<br>- The tenant database doesn't manage the master user password in Amazon Web Services Secrets Manager.<br>If the tenant database already manages the master user password in Amazon Web Services Secrets Manager, you can't change the KMS key used to encrypt the secret.<br>- You're turning on `ManageMasterUserPassword` to manage the master user password in Amazon Web Services Secrets Manager.<br>If you're turning on `ManageMasterUserPassword` and don't specify `MasterUserSecretKmsKeyId`, then the `aws/secretsmanager` KMS key is used to encrypt the secret. If the secret is in a different Amazon Web Services account, then you can't use the `aws/secretsmanager` KMS key to encrypt the secret, and you must use a self-managed KMS key.<br>The Amazon Web Services KMS key identifier is any of the following:<br>- Key ARN<br>- Key ID<br>- Alias ARN<br>- Alias name for the KMS key<br>To use a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN.<br>A default KMS key exists for your Amazon Web Services account. Your Amazon Web Services account has a different default KMS key for each Amazon Web Services Region. |

Response (`ModifyTenantDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TenantDatabase` | [TenantDatabase](shapes-3.md#tenantdatabase) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault), [`TenantDatabaseAlreadyExistsFault`](shapes-3.md#tenantdatabasealreadyexistsfault), [`TenantDatabaseNotFoundFault`](shapes-3.md#tenantdatabasenotfoundfault)

### `PromoteReadReplica`

- Promotes a read replica DB instance to a standalone DB instance.<br>Note:<br>- Backup duration is a function of the amount of changes to the database since the previous backup. If you plan to promote a read replica to a standalone instance, we recommend that you enable backups and complete at least one backup prior to promotion. In addition, a read replica cannot be promoted to a standalone instance when it is in the `backing-up` status. If you have enabled backups on your read replica, configure the automated backup window so that daily backups do not interfere with read replica promotion.<br>- This command doesn't apply to Aurora MySQL, Aurora PostgreSQL, or RDS Custom.
- HTTP: `POST /` with `Action=PromoteReadReplica`
- CLI: `aws rds promote-read-replica`
- boto3: `promote_read_replica` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:PromoteReadReplica`

Request (`PromoteReadReplicaMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This value is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing read replica DB instance.<br>Example: `mydbinstance` |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. Setting this parameter to a positive number enables backups. Setting this parameter to 0 disables automated backups.<br>Default: 1<br>Constraints:<br>- Must be a value from 0 to 35.<br>- Can't be set to 0 if the DB instance is a source to read replicas. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, using the `BackupRetentionPeriod` parameter.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region. To see the time blocks available, see [Adjusting the Preferred Maintenance Window](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/AdjustingTheMaintenanceWindow.html) in the Amazon RDS User Guide.<br>Constraints:<br>- Must be in the format `hh24:mi-hh24:mi`.<br>- Must be in Universal Coordinated Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `TagSpecifications` | list<[TagSpecification](shapes-3.md#tagspecification)> | no |  | Tags to assign to resources associated with the DB instance.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup. |

Response (`PromoteReadReplicaResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `PromoteReadReplica`, lines 33497-33511 of the model file, verbatim): To promote a read replica

```json
          {
            "title": "To promote a read replica",
            "documentation": "The following example promotes the specified read replica to become a standalone DB instance.",
            "input": {
              "DBInstanceIdentifier": "test-instance-repl"
            },
            "output": {
              "DBInstance": {
                "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:test-instance-repl",
                "StorageType": "standard",
                "ReadReplicaSourceDBInstanceIdentifier": "test-instance",
                "DBInstanceStatus": "modifying"
              }
            }
          }
```

### `PromoteReadReplicaDBCluster`

- Promotes a read replica DB cluster to a standalone DB cluster.
- HTTP: `POST /` with `Action=PromoteReadReplicaDBCluster`
- CLI: `aws rds promote-read-replica-db-cluster`
- boto3: `promote_read_replica_db_cluster` (client `rds`)
- IAM actions: `rds:PromoteReadReplicaDBCluster`

Request (`PromoteReadReplicaDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster read replica to promote. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DB cluster read replica.<br>Example: `my-cluster-replica1` |

Response (`PromoteReadReplicaDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

### `PurchaseReservedDBInstancesOffering`

- Purchases a reserved DB instance offering.
- HTTP: `POST /` with `Action=PurchaseReservedDBInstancesOffering`
- CLI: `aws rds purchase-reserved-db-instances-offering`
- boto3: `purchase_reserved_db_instances_offering` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:PurchaseReservedDBInstancesOffering`

Request (`PurchaseReservedDBInstancesOfferingMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedDBInstancesOfferingId` | string | yes |  | The ID of the Reserved DB instance offering to purchase.<br>Example: 438012d3-4052-4cc7-b2e3-8d3372e0e706 |
| `ReservedDBInstanceId` | string | no |  | Customer-specified identifier to track this reservation.<br>Example: myreservationID |
| `DBInstanceCount` | integer | no |  | The number of instances to reserve.<br>Default: `1` |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

Response (`PurchaseReservedDBInstancesOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedDBInstance` | [ReservedDBInstance](shapes-2.md#reserveddbinstance) |  |  |

Errors: [`ReservedDBInstanceAlreadyExistsFault`](shapes-2.md#reserveddbinstancealreadyexistsfault), [`ReservedDBInstanceQuotaExceededFault`](shapes-2.md#reserveddbinstancequotaexceededfault), [`ReservedDBInstancesOfferingNotFoundFault`](shapes-2.md#reserveddbinstancesofferingnotfoundfault)

### `RebootDBCluster`

- You might need to reboot your DB cluster, usually for maintenance reasons. For example, if you make certain modifications, or if you change the DB cluster parameter group associated with the DB cluster, reboot the DB cluster for the changes to take effect.<br>Rebooting a DB cluster restarts the database engine service. Rebooting a DB cluster results in a momentary outage, during which the DB cluster status is set to rebooting.<br>Use this operation only for a non-Aurora Multi-AZ DB cluster.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=RebootDBCluster`
- CLI: `aws rds reboot-db-cluster`
- boto3: `reboot_db_cluster` (client `rds`)
- IAM actions: `rds:RebootDBCluster`, `rds:RebootDBInstance`

Request (`RebootDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing DBCluster. |

Response (`RebootDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

### `RebootDBInstance`

- You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the instance for the changes to take effect.<br>Rebooting a DB instance restarts the database engine service. Rebooting a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.<br>For more information about rebooting, see [Rebooting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RebootInstance.html) in the Amazon RDS User Guide.<br>This command doesn't apply to RDS Custom.<br>If your DB instance is part of a Multi-AZ DB cluster, you can reboot the DB cluster with the `RebootDBCluster` operation.
- HTTP: `POST /` with `Action=RebootDBInstance`
- CLI: `aws rds reboot-db-instance`
- boto3: `reboot_db_instance` (client `rds`)
- IAM actions: `rds:RebootDBInstance`

Request (`RebootDBInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The DB instance identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `ForceFailover` | boolean | no |  | Specifies whether the reboot is conducted through a Multi-AZ failover.<br>Constraint: You can't enable force failover if the instance isn't configured for Multi-AZ. |

Response (`RebootDBInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstance` | [DBInstance](shapes-3.md#dbinstance) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`KMSKeyNotAccessibleFault`](shapes-2.md#kmskeynotaccessiblefault)

Example from the model (`smithy.api#examples` of `RebootDBInstance`, lines 33892-33912 of the model file, verbatim): To reboot a DB instance

```json
          {
            "title": "To reboot a DB instance",
            "documentation": "The following example starts a reboot of the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "test-mysql-instance"
            },
            "output": {
              "DBInstance": {
                "DBInstanceIdentifier": "test-mysql-instance",
                "DBInstanceClass": "db.t3.micro",
                "Engine": "mysql",
                "DBInstanceStatus": "rebooting",
                "MasterUsername": "admin",
                "Endpoint": {
                  "Address": "test-mysql-instance.############.us-west-2.rds.amazonaws.com",
                  "Port": 3306,
                  "HostedZoneId": "Z1PVIF0EXAMPLE"
                }
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/rds/2014-10-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Omitted: the official example of `PurchaseReservedDBInstancesOffering` ("To purchase a reserved DB instance") is not shown: its input sets `ReservedDBInstancesOfferingId`, a required member of `PurchaseReservedDBInstancesOfferingMessage` (`smithy.api#required` in the same model), to an empty string, so the example cannot be run as written.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ModifyDBClusterParameterGroup` says "Changes to static parameters are applied only after the DB cluster is rebooted, which can be done using `RebootDBCluster` operation."; `RebootDBCluster` is for a non-Aurora Multi-AZ DB cluster only (its model documentation in the same model has the sentence quoted below), and for Aurora the Amazon Aurora User Guide (Modifying parameters in a DB cluster parameter group, https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_WorkingWithParamGroups.ModifyingCluster.html, retrieved 2026-12-13) states "Reboot the primary (writer) DB instance in the cluster to apply the changes to it." and "Then reboot the reader DB instances to apply the changes to them.", and its page Rebooting a DB instance within an Aurora cluster (https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-reboot-db-instance.html, retrieved 2026-12-13) says to call the `RebootDBInstance` operation to reboot a DB instance by using the Amazon RDS API. The API Reference page of `ModifyDBClusterParameterGroup` (https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_ModifyDBClusterParameterGroup.html, retrieved 2026-12-13) repeats the model text. The Amazon RDS API Reference (RebootDBCluster) (https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_RebootDBCluster.html, retrieved 2026-12-13) states "Use this operation only for a non-Aurora Multi-AZ DB cluster.". The page shows the corrected text "Modifies the parameters of a DB cluster parameter group. To modify more than one parameter, submit a list of the following: `ParameterName`, `ParameterValue`, and `ApplyMethod`. A maximum of 20 parameters can be modified in a single request.<br>Important:<br>There are two types of parameters - dynamic parameters and static parameters. Changes to dynamic parameters are applied to the DB cluster immediately without a reboot. Changes to static parameters are applied only after the DB cluster is rebooted. For an Aurora DB cluster, reboot the writer DB instance and then the reader DB instances with the `RebootDBInstance` operation; the `RebootDBCluster` operation is only for a non-Aurora Multi-AZ DB cluster. You can use the Parameter Groups option of the [Amazon RDS console](https://console.aws.amazon.com/rds/) or the `DescribeDBClusterParameters` operation to verify that your DB cluster parameter group has been created or modified.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide." instead of the model text.
- Corrected from the official docs: the model documentation of `ModifyDBClusterMessage.DatabaseInsightsMode` says "you must set the PerformanceInsightsEnabled parameter to true"; the request of `ModifyDBCluster` (`ModifyDBClusterMessage`) has no `PerformanceInsightsEnabled` member, and the request parameter that turns on Performance Insights is `EnablePerformanceInsights` (`PerformanceInsightsEnabled` is a member of the `DBCluster` response structure); the same applies to the second sentence about changing from `advanced` to `standard`. The API Reference page repeats the model text under `DatabaseInsightsMode`. The Amazon RDS API Reference (ModifyDBCluster, request parameter `EnablePerformanceInsights`) (https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_ModifyDBCluster.html, retrieved 2026-12-13) states "Specifies whether to turn on Performance Insights for the DB cluster.". The table shows the corrected text "Specifies the mode of Database Insights to enable for the DB cluster.<br>If you change the value from `standard` to `advanced`, you must set the `EnablePerformanceInsights` parameter to `true` and the `PerformanceInsightsRetentionPeriod` parameter to 465.<br>If you change the value from `advanced` to `standard`, you can set the `EnablePerformanceInsights` parameter to `true` to collect detailed database counter and per-query metrics.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters" instead of the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
