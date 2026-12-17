---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service data types (rds) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rds`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json#L2444-L2454 (shape `AuthScheme`, lines 2444-2454 of the model file, verbatim):

```json
    "com.amazonaws.rds#AuthScheme": {
      "type": "enum",
      "members": {
        "SECRETS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SECRETS"
          }
        }
      }
    },
```

## Options / Props

### AccountQuota

- Kind: structure
- Describes a quota for an Amazon Web Services account.<br>The following are account quotas:<br>- `AllocatedStorage` - The total allocated storage per account, in GiB. The used value is the total allocated storage in the account, in GiB.<br>- `AuthorizationsPerDBSecurityGroup` - The number of ingress rules per DB security group. The used value is the highest number of ingress rules in a DB security group in the account. Other DB security groups in the account might have a lower number of ingress rules.<br>- `CustomEndpointsPerDBCluster` - The number of custom endpoints per DB cluster. The used value is the highest number of custom endpoints in a DB clusters in the account. Other DB clusters in the account might have a lower number of custom endpoints.<br>- `DBClusterParameterGroups` - The number of DB cluster parameter groups per account, excluding default parameter groups. The used value is the count of nondefault DB cluster parameter groups in the account.<br>- `DBClusterRoles` - The number of associated Amazon Web Services Identity and Access Management (IAM) roles per DB cluster. The used value is the highest number of associated IAM roles for a DB cluster in the account. Other DB clusters in the account might have a lower number of associated IAM roles.<br>- `DBClusters` - The number of DB clusters per account. The used value is the count of DB clusters in the account.<br>- `DBInstanceRoles` - The number of associated IAM roles per DB instance. The used value is the highest number of associated IAM roles for a DB instance in the account. Other DB instances in the account might have a lower number of associated IAM roles.<br>- `DBInstances` - The number of DB instances per account. The used value is the count of the DB instances in the account.<br>Amazon RDS DB instances, Amazon Aurora DB instances, Amazon Neptune instances, and Amazon DocumentDB instances apply to this quota.<br>- `DBParameterGroups` - The number of DB parameter groups per account, excluding default parameter groups. The used value is the count of nondefault DB parameter groups in the account.<br>- `DBSecurityGroups` - The number of DB security groups (not VPC security groups) per account, excluding the default security group. The used value is the count of nondefault DB security groups in the account.<br>- `DBSubnetGroups` - The number of DB subnet groups per account. The used value is the count of the DB subnet groups in the account.<br>- `EventSubscriptions` - The number of event subscriptions per account. The used value is the count of the event subscriptions in the account.<br>- `ManualClusterSnapshots` - The number of manual DB cluster snapshots per account. The used value is the count of the manual DB cluster snapshots in the account.<br>- `ManualSnapshots` - The number of manual DB instance snapshots per account. The used value is the count of the manual DB instance snapshots in the account.<br>- `OptionGroups` - The number of DB option groups per account, excluding default option groups. The used value is the count of nondefault DB option groups in the account.<br>- `ReadReplicasPerMaster` - The number of read replicas per DB instance. The used value is the highest number of read replicas for a DB instance in the account. Other DB instances in the account might have a lower number of read replicas.<br>- `ReservedDBInstances` - The number of reserved DB instances per account. The used value is the count of the active reserved DB instances in the account.<br>- `SubnetsPerDBSubnetGroup` - The number of subnets per DB subnet group. The used value is highest number of subnets for a DB subnet group in the account. Other DB subnet groups in the account might have a lower number of subnets.<br>For more information, see [Quotas for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Limits.html) in the Amazon RDS User Guide and [Quotas for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_Limits.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountQuotaName` | string | no |  | The name of the Amazon RDS quota for this Amazon Web Services account. |
| `Used` | long | no |  | The amount currently used toward the quota maximum. |
| `Max` | long | no |  | The maximum allowed value for the quota. |

### ActivityStreamMode

- Kind: enum

| Value | Description |
|---|---|
| `sync` |  |
| `async` |  |

### ActivityStreamPolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `locked` |  |
| `unlocked` |  |
| `locking-policy` |  |
| `unlocking-policy` |  |

### ActivityStreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `stopped` |  |
| `starting` |  |
| `started` |  |
| `stopping` |  |

### AdditionalStorageVolume

- Kind: structure
- Contains details about an additional storage volume for a DB instance. RDS support additional storage volumes for RDS for Oracle and RDS for SQL Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeName` | string | yes |  | The name of the additional storage volume.<br>Valid Values: `RDSDBDATA2 \| RDSDBDATA3 \| RDSDBDATA4` |
| `AllocatedStorage` | integer | no |  | The amount of storage allocated for the additional storage volume, in gibibytes (GiB). The minimum is 20 GiB. The maximum is 65,536 GiB (64 TiB). |
| `IOPS` | integer | no |  | The number of I/O operations per second (IOPS) provisioned for the additional storage volume. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which RDS can automatically scale the storage of the additional storage volume. |
| `StorageThroughput` | integer | no |  | The storage throughput value for the additional storage volume, in mebibytes per second (MiBps). This setting applies only to the General Purpose SSD (`gp3`) storage type. |
| `StorageType` | string | no |  | The storage type for the additional storage volume.<br>Valid Values: `GP3 \| IO2` |

### AdditionalStorageVolumeOutput

- Kind: structure
- Contains information about an additional storage volume for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeName` | string | no |  | The name of the additional storage volume. |
| `StorageVolumeStatus` | string | no |  | The status of the additional storage volume.<br>Valid Values: `ACTIVE \| CREATING \| DELETING \| MODIFYING \| NOT-IN-USE \| STORAGE-OPTIMIZATION \| VOLUME-FULL` |
| `StorageOperationStatus` | string | no |  | The status of an in-progress storage operation on the additional storage volume. This field appears only while a storage operation is in progress. It isn't present when no storage operation is active. Possible values:<br>- `Initializing` - The volume is initializing from a snapshot, such as during a snapshot restore, point-in-time restore, read replica creation, or blue/green deployment. Performance can be lower than provisioned until initialization completes.<br>- `Optimizing` - The volume is optimizing following a storage scaling or modification operation. |
| `StorageOperationPercentProgress` | integer | no |  | The percentage of the in-progress storage operation on the additional storage volume that has completed, from `0` to `100`. This field appears only while a storage operation is in progress. It isn't present when no storage operation is active. |
| `AllocatedStorage` | integer | no |  | The amount of storage allocated for the additional storage volume, in gibibytes (GiB). The minimum is 20 GiB. The maximum is 65,536 GiB (64 TiB). |
| `IOPS` | integer | no |  | The number of I/O operations per second (IOPS) provisioned for the additional storage volume. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which RDS can automatically scale the storage of the additional storage volume. |
| `StorageThroughput` | integer | no |  | The storage throughput value for the additional storage volume, in mebibytes per second (MiBps). |
| `StorageType` | string | no |  | The storage type for the additional storage volume.<br>Valid Values: `GP3 \| IO2` |

### ApplyMethod

- Kind: enum

| Value | Description |
|---|---|
| `immediate` |  |
| `pending-reboot` |  |

### AuditPolicyState

- Kind: enum

| Value | Description |
|---|---|
| `locked` |  |
| `unlocked` |  |

### AuthScheme

- Kind: enum

| Value | Description |
|---|---|
| `SECRETS` |  |

### AuthorizationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified CIDR IP range or Amazon EC2 security group is already authorized for the specified DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified CIDR IP range or Amazon EC2 security group might not be authorized for the specified DB security group.<br>Or, RDS might not be authorized to perform necessary actions using IAM on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The DB security group authorization quota has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AutomationMode

- Kind: enum

| Value | Description |
|---|---|
| `full` |  |
| `all-paused` |  |

### AvailabilityZone

- Kind: structure
- Contains Availability Zone information.<br>This data type is used as an element in the `OrderableDBInstanceOption` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Availability Zone. |

### AvailableAdditionalStorageVolumesOption

- Kind: structure
- Contains the available options for additional storage volumes for a DB instance class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportsStorageAutoscaling` | boolean | no |  | Indicates whether the additional storage volume supports storage autoscaling. |
| `SupportsStorageThroughput` | boolean | no |  | Indicates whether the additional storage volume supports configurable storage throughput. |
| `SupportsIops` | boolean | no |  | Indicates whether the additional storage volume supports provisioned IOPS. |
| `StorageType` | string | no |  | The storage type for the additional storage volume.<br>Valid Values: `GP3 \| IO2` |
| `MinStorageSize` | integer | no |  | The minimum amount of storage that you can allocate for the additional storage volume, in gibibytes (GiB). |
| `MaxStorageSize` | integer | no |  | The maximum amount of storage that you can allocate for the additional storage volume, in gibibytes (GiB). |
| `MinIops` | integer | no |  | The minimum number of I/O operations per second (IOPS) that the additional storage volume supports. |
| `MaxIops` | integer | no |  | The maximum number of I/O operations per second (IOPS) that the additional storage volume supports. |
| `MinIopsPerGib` | double | no |  | The minimum ratio of I/O operations per second (IOPS) to gibibytes (GiB) of storage for the additional storage volume. |
| `MaxIopsPerGib` | double | no |  | The maximum ratio of I/O operations per second (IOPS) to gibibytes (GiB) of storage for the additional storage volume. |
| `MinStorageThroughput` | integer | no |  | The minimum storage throughput that the additional storage volume supports, in mebibytes per second (MiBps). |
| `MaxStorageThroughput` | integer | no |  | The maximum storage throughput that the additional storage volume supports, in mebibytes per second (MiBps). |

### AvailableCapacityPerAvailabilityZone

- Kind: structure
- Contains the unused capacity of a DB capacity reservation in one Availability Zone.<br>This data type is used as a response element in the following operations:<br>- `CancelDBCapacityReservation`<br>- `CreateDBCapacityReservation`<br>- `DescribeDBCapacityReservations`<br>- `ModifyDBCapacityReservation`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The name of the Availability Zone. |
| `AvailableCapacity` | integer | no |  | The number of DB instances that remain available in this Availability Zone. Amazon RDS decreases this value when a DB instance takes a unit of reserved capacity in this Availability Zone, and it increases this value when a DB instance releases that unit.<br>A DB instance with a pending modification also holds a unit of reserved capacity. A DB instance has a pending modification when Amazon RDS accepts a change to the DB instance and applies that change later, during the maintenance window. Amazon RDS holds the unit from the time that it accepts the request. To find a DB instance with a pending modification, check `PendingModifiedValues` in the response of `DescribeDBInstances`.<br>Amazon RDS reports available capacity only for a reservation that is in the `active` state and not past its end date. Otherwise, this value is `0`. |

### AvailableProcessorFeature

- Kind: structure
- Contains the available processor feature information for the DB instance class of a DB instance.<br>For more information, see [Configuring the Processor of the DB Instance Class](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html#USER_ConfigureProcessor) in the Amazon RDS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the processor feature. Valid names are `coreCount` and `threadsPerCore`. |
| `DefaultValue` | string | no |  | The default value for the processor feature of the DB instance class. |
| `AllowedValues` | string | no |  | The allowed values for the processor feature of the DB instance class. |

### BackupPolicyNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Deprecated: Please avoid using this fault
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BlueGreenDeploymentAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A blue/green deployment with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BlueGreenDeploymentNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `BlueGreenDeploymentIdentifier` doesn't refer to an existing blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BlueGreenDeploymentTask

- Kind: structure
- Details about a task for a blue/green deployment.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the blue/green deployment task. |
| `Status` | string | no |  | The status of the blue/green deployment task.<br>Valid Values:<br>- `PENDING` - The resource is being prepared for deployment.<br>- `IN_PROGRESS` - The resource is being deployed.<br>- `COMPLETED` - The resource has been deployed.<br>- `FAILED` - Deployment of the resource failed. |

### Certificate

- Kind: structure
- A CA certificate for an Amazon Web Services account.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | The unique key that identifies a certificate. |
| `CertificateType` | string | no |  | The type of the certificate. |
| `Thumbprint` | string | no |  | The thumbprint of the certificate. |
| `ValidFrom` | timestamp | no |  | The starting date from which the certificate is valid. |
| `ValidTill` | timestamp | no |  | The final date that the certificate continues to be valid. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the certificate. |
| `CustomerOverride` | boolean | no |  | Indicates whether there is an override for the default certificate identifier. |
| `CustomerOverrideValidTill` | timestamp | no |  | If there is an override for the default certificate identifier, when the override expires. |

### CertificateDetails

- Kind: structure
- The details of the DB instance’s server certificate.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CAIdentifier` | string | no |  | The CA identifier of the CA certificate used for the DB instance's server certificate. |
| `ValidTill` | timestamp | no |  | The expiration date of the DB instance’s server certificate. |

### CertificateNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `CertificateIdentifier` doesn't refer to an existing certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CharacterSet

- Kind: structure
- This data type is used as a response element in the action `DescribeDBEngineVersions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CharacterSetName` | string | no |  | The name of the character set. |
| `CharacterSetDescription` | string | no |  | The description of the character set. |

### ClientPasswordAuthType

- Kind: enum

| Value | Description |
|---|---|
| `MYSQL_NATIVE_PASSWORD` |  |
| `MYSQL_CACHING_SHA2_PASSWORD` |  |
| `POSTGRES_SCRAM_SHA_256` |  |
| `POSTGRES_MD5` |  |
| `SQL_SERVER_AUTHENTICATION` |  |

### CloudwatchLogsExportConfiguration

- Kind: structure
- The configuration setting for the log types to be enabled for export to CloudWatch Logs for a specific DB instance or DB cluster.<br>The `EnableLogTypes` and `DisableLogTypes` arrays determine which logs will be exported (or not exported) to CloudWatch Logs. The values within these arrays depend on the DB engine being used.<br>For more information about exporting CloudWatch Logs for Amazon RDS DB instances, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon RDS User Guide.<br>For more information about exporting CloudWatch Logs for Amazon Aurora DB clusters, see [Publishing Database Logs to Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html#USER_LogAccess.Procedural.UploadtoCloudWatch) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableLogTypes` | list<string> | no |  | The list of log types to enable.<br>The following values are valid for each DB engine:<br>- Aurora MySQL - `audit \| error \| general \| slowquery`<br>- Aurora PostgreSQL - `postgresql`<br>- RDS for MySQL - `error \| general \| slowquery`<br>- RDS for PostgreSQL - `postgresql \| upgrade` |
| `DisableLogTypes` | list<string> | no |  | The list of log types to disable.<br>The following values are valid for each DB engine:<br>- Aurora MySQL - `audit \| error \| general \| slowquery`<br>- Aurora PostgreSQL - `postgresql`<br>- RDS for MySQL - `error \| general \| slowquery`<br>- RDS for PostgreSQL - `postgresql \| upgrade` |

### ClusterScalabilityType

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `limitless` |  |

### ConnectionPoolConfiguration

- Kind: structure
- Specifies the settings that control the size and behavior of the connection pool associated with a `DBProxyTargetGroup`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConnectionsPercent` | integer | no |  | The maximum size of the connection pool for each target in a target group. The value is expressed as a percentage of the `max_connections` setting for the RDS DB instance or Aurora DB cluster used by the target group.<br>If you specify `MaxIdleConnectionsPercent`, then you must also include a value for this parameter.<br>Default: `10` for RDS for Microsoft SQL Server, and `100` for all other engines<br>Constraints:<br>- Must be between 1 and 100. |
| `MaxIdleConnectionsPercent` | integer | no |  | A value that controls how actively the proxy closes idle database connections in the connection pool. The value is expressed as a percentage of the `max_connections` setting for the RDS DB instance or Aurora DB cluster used by the target group. With a high value, the proxy leaves a high percentage of idle database connections open. A low value causes the proxy to close more idle connections and return them to the database.<br>If you specify this parameter, then you must also include a value for `MaxConnectionsPercent`.<br>Default: The default value is half of the value of `MaxConnectionsPercent`. For example, if `MaxConnectionsPercent` is 80, then the default value of `MaxIdleConnectionsPercent` is 40. If the value of `MaxConnectionsPercent` isn't specified, then for SQL Server, `MaxIdleConnectionsPercent` is `5`, and for all other engines, the default is `50`.<br>Constraints:<br>- Must be between 0 and the value of `MaxConnectionsPercent`. |
| `ConnectionBorrowTimeout` | integer | no |  | The number of seconds for a proxy to wait for a connection to become available in the connection pool. This setting only applies when the proxy has opened its maximum number of connections and all connections are busy with client sessions.<br>Default: `120`<br>Constraints:<br>- Must be between 0 and 300. |
| `SessionPinningFilters` | list<string> | no |  | Each item in the list represents a class of SQL operations that normally cause all later statements in a session using a proxy to be pinned to the same underlying database connection. Including an item in the list exempts that class of SQL operations from the pinning behavior.<br>Default: no session pinning filters |
| `InitQuery` | string | no | sensitive | Add an initialization query, or modify the current one. You can specify one or more SQL statements for the proxy to run when opening each new database connection. The setting is typically used with `SET` statements to make sure that each connection has identical settings. Make sure the query added here is valid. This is an optional field, so you can choose to leave it empty. For including multiple variables in a single SET statement, use a comma separator.<br>For example: `SET variable1=value1, variable2=value2`<br>Default: no initialization query<br>Important:<br>Since you can access initialization query as part of target group configuration, it is not protected by authentication or cryptographic methods. Anyone with access to view or manage your proxy target group configuration can view the initialization query. You should not add sensitive data, such as passwords or long-lived encryption keys, to this option. |

### ConnectionPoolConfigurationInfo

- Kind: structure
- Displays the settings that control the size and behavior of the connection pool associated with a `DBProxyTarget`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConnectionsPercent` | integer | no |  | The maximum size of the connection pool for each target in a target group. The value is expressed as a percentage of the `max_connections` setting for the RDS DB instance or Aurora DB cluster used by the target group. |
| `MaxIdleConnectionsPercent` | integer | no |  | Controls how actively the proxy closes idle database connections in the connection pool. The value is expressed as a percentage of the `max_connections` setting for the RDS DB instance or Aurora DB cluster used by the target group. With a high value, the proxy leaves a high percentage of idle database connections open. A low value causes the proxy to close more idle connections and return them to the database. |
| `ConnectionBorrowTimeout` | integer | no |  | The number of seconds for a proxy to wait for a connection to become available in the connection pool. Only applies when the proxy has opened its maximum number of connections and all connections are busy with client sessions. |
| `SessionPinningFilters` | list<string> | no |  | Each item in the list represents a class of SQL operations that normally cause all later statements in a session using a proxy to be pinned to the same underlying database connection. Including an item in the list exempts that class of SQL operations from the pinning behavior. This setting is only supported for MySQL engine family databases. Currently, the only allowed value is `EXCLUDE_VARIABLE_SETS`. |
| `InitQuery` | string | no | sensitive | One or more SQL statements for the proxy to run when opening each new database connection. The setting is typically used with `SET` statements to make sure that each connection has identical settings. The query added here must be valid. For including multiple variables in a single SET statement, use a comma separator. This is an optional field.<br>For example: `SET variable1=value1, variable2=value2`<br>Important:<br>Since you can access initialization query as part of target group configuration, it is not protected by authentication or cryptographic methods. Anyone with access to view or manage your proxy target group configuration can view the initialization query. You should not add sensitive data, such as passwords or long-lived encryption keys, to this option. |

### ContextAttribute

- Kind: structure
- The additional attributes of `RecommendedAction` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of `ContextAttribute`. |
| `Value` | string | no |  | The value of `ContextAttribute`. |

### CreateCustomDBEngineVersionFault

- Kind: structure (error, client, HTTP 400)
- An error occurred while trying to create the CEV.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomAvailabilityZoneNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `CustomAvailabilityZoneId` doesn't refer to an existing custom Availability Zone identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomDBEngineVersionAMI

- Kind: structure
- A value that indicates the AMI information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | A value that indicates the ID of the AMI. |
| `Status` | string | no |  | A value that indicates the status of a custom engine version (CEV). |

### CustomDBEngineVersionAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A CEV with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomDBEngineVersionNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified CEV was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomDBEngineVersionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded your CEV quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomEngineVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `inactive` |  |
| `inactive-except-restore` |  |

### DBCapacityReservationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a DB capacity reservation with the given name. Choose a different name for the new reservation, or use the existing reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBCapacityReservationCommitmentInfo

- Kind: structure
- Contains the capacity commitment details of a DB capacity reservation, including the number of committed DB instances in each Availability Zone and the end date of the commitment period. Amazon RDS holds the committed capacity until the commitment ends. Amazon RDS rejects a request to cancel a reservation in the `active` state, and a request to reduce the reserved capacity below the commitment.<br>This data type is used as a response element in the following operations:<br>- `CancelDBCapacityReservation`<br>- `CreateDBCapacityReservation`<br>- `DescribeDBCapacityReservations`<br>- `ModifyDBCapacityReservation`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommittedCapacityPerAvailabilityZone` | integer | no |  | The number of DB instances that Amazon RDS holds in each Availability Zone of the reservation for the length of the commitment. |
| `CommitmentEndDate` | timestamp | no |  | The date and time when the commitment ends, in Universal Coordinated Time (UTC). This date reports the capacity commitment that Amazon RDS granted.<br>Amazon RDS can grant a shorter capacity commitment than you request in `CommitmentDuration`. Therefore, this date can fall earlier than `StartDate` plus `CommitmentDuration`. |

### DBCapacityReservationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBCapacityReservationIdentifier` doesn't refer to an existing DB capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBCapacityReservationState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `expired` |  |
| `cancelled` |  |
| `pending` |  |
| `failed` |  |
| `assessing` |  |
| `scheduled` |  |
| `delayed` |  |
| `unsupported` |  |

### DBCapacityReservationUnsupportedFault

- Kind: structure (error, client, HTTP 400)
- The specified configuration isn't supported for DB capacity reservations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The user already has a DB cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterAssociatedRole

- Kind: structure
- Contains information about an Amazon Web Services Identity and Access Management (IAM) role to associate with a DB cluster. You can specify this structure in the `AssociatedRoles` parameter of CreateDBCluster, RestoreDBClusterFromS3, RestoreDBClusterFromSnapshot, and RestoreDBClusterToPointInTime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]*:role/.*$` | The Amazon Resource Name (ARN) of the IAM role to associate with the DB cluster. |
| `FeatureName` | string | no |  | The name of the feature associated with the IAM role. For information about supported feature names, see DBEngineVersion. |

### DBClusterAutomatedBackupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- No automated backup for this DB cluster was found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterAutomatedBackupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for retained automated backups was exceeded. This prevents you from retaining any additional automated backups. The retained automated backups quota is the same as your DB cluster quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterBacktrack

- Kind: structure
- This data type is used as a response element in the `DescribeDBClusterBacktracks` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | Contains a user-supplied DB cluster identifier. This identifier is the unique key that identifies a DB cluster. |
| `BacktrackIdentifier` | string | no |  | Contains the backtrack identifier. |
| `BacktrackTo` | timestamp | no |  | The timestamp of the time to which the DB cluster was backtracked. |
| `BacktrackedFrom` | timestamp | no |  | The timestamp of the time from which the DB cluster was backtracked. |
| `BacktrackRequestCreationTime` | timestamp | no |  | The timestamp of the time at which the backtrack was requested. |
| `Status` | string | no |  | The status of the backtrack. This property returns one of the following values:<br>- `applying` - The backtrack is currently being applied to or rolled back from the DB cluster.<br>- `completed` - The backtrack has successfully been applied to or rolled back from the DB cluster.<br>- `failed` - An error occurred while the backtrack was applied to or rolled back from the DB cluster.<br>- `pending` - The backtrack is currently pending application to or rollback from the DB cluster. |

### DBClusterBacktrackNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `BacktrackIdentifier` doesn't refer to an existing backtrack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterEndpoint

- Kind: structure
- This data type represents the information you need to connect to an Amazon Aurora DB cluster. This data type is used as a response element in the following actions:<br>- `CreateDBClusterEndpoint`<br>- `DescribeDBClusterEndpoints`<br>- `ModifyDBClusterEndpoint`<br>- `DeleteDBClusterEndpoint`<br>For the data structure that represents Amazon RDS DB instance endpoints, see `Endpoint`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterEndpointIdentifier` | string | no |  | The identifier associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterIdentifier` | string | no |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointResourceIdentifier` | string | no |  | A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint. |
| `Endpoint` | string | no |  | The DNS address of the endpoint. |
| `Status` | string | no |  | The current status of the endpoint. One of: `creating`, `available`, `deleting`, `inactive`, `modifying`. The `inactive` state applies to an endpoint that can't be used for a certain kind of cluster, such as a `writer` endpoint for a read-only secondary cluster in a global database. |
| `EndpointType` | string | no |  | The type of the endpoint. One of: `READER`, `WRITER`, `CUSTOM`. |
| `CustomEndpointType` | string | no |  | The type associated with a custom endpoint. One of: `READER`, `WRITER`, `ANY`. |
| `StaticMembers` | list<string> | no |  | List of DB instance identifiers that are part of the custom endpoint group. |
| `ExcludedMembers` | list<string> | no |  | List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are reachable through the custom endpoint. Only relevant if the list of static members is empty. |
| `DBClusterEndpointArn` | string | no |  | The Amazon Resource Name (ARN) for the endpoint. |

### DBClusterEndpointAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified custom endpoint can't be created because it already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterEndpointNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified custom endpoint doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterEndpointQuotaExceededFault

- Kind: structure (error, client, HTTP 403)
- The cluster already has the maximum number of custom endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterMember

- Kind: structure
- Contains information about an instance that is part of a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | Specifies the instance identifier for this member of the DB cluster. |
| `IsClusterWriter` | boolean | no |  | Indicates whether the cluster member is the primary DB instance for the DB cluster. |
| `DBClusterParameterGroupStatus` | string | no |  | Specifies the status of the DB cluster parameter group for this member of the DB cluster. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Aurora Replica is promoted to the primary instance after a failure of the existing primary instance. For more information, see [Fault Tolerance for an Aurora DB Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html#Aurora.Managing.FaultTolerance) in the Amazon Aurora User Guide. |

### DBClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterIdentifier` doesn't refer to an existing DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterOptionGroupStatus

- Kind: structure
- Contains status information for a DB cluster option group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterOptionGroupName` | string | no |  | Specifies the name of the DB cluster option group. |
| `Status` | string | no |  | Specifies the status of the DB cluster option group. |

### DBClusterParameterGroup

- Kind: structure
- Contains the details of an Amazon RDS DB cluster parameter group.<br>This data type is used as a response element in the `DescribeDBClusterParameterGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | The name of the DB cluster parameter group. |
| `DBParameterGroupFamily` | string | no |  | The name of the DB parameter group family that this DB cluster parameter group is compatible with. |
| `Description` | string | no |  | Provides the customer-specified description for this DB cluster parameter group. |
| `DBClusterParameterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster parameter group. |

### DBClusterParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterParameterGroupName` doesn't refer to an existing DB cluster parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 403)
- The user attempted to create a new DB cluster and the user has already reached the maximum allowed DB cluster quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterRole

- Kind: structure
- Describes an Amazon Web Services Identity and Access Management (IAM) role that is associated with a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that is associated with the DB cluster. |
| `Status` | string | no |  | Describes the state of association between the IAM role and the DB cluster. The Status property returns one of the following values:<br>- `ACTIVE` - the IAM role ARN is associated with the DB cluster and can be used to access other Amazon Web Services on your behalf.<br>- `PENDING` - the IAM role ARN is being associated with the DB cluster.<br>- `INVALID` - the IAM role ARN is associated with the DB cluster, but the DB cluster is unable to assume the IAM role in order to access other Amazon Web Services on your behalf. |
| `FeatureName` | string | no |  | The name of the feature associated with the Amazon Web Services Identity and Access Management (IAM) role. For information about supported feature names, see DBEngineVersion. |

### DBClusterRoleAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified IAM role Amazon Resource Name (ARN) is already associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterRoleNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified IAM role Amazon Resource Name (ARN) isn't associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterRoleQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of IAM roles that can be associated with the specified DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The user already has a DB cluster snapshot with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterSnapshotAttribute

- Kind: structure
- Contains the name and values of a manual DB cluster snapshot attribute.<br>Manual DB cluster snapshot attributes are used to authorize other Amazon Web Services accounts to restore a manual DB cluster snapshot. For more information, see the `ModifyDBClusterSnapshotAttribute` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the manual DB cluster snapshot attribute.<br>The attribute named `restore` refers to the list of Amazon Web Services accounts that have permission to copy or restore the manual DB cluster snapshot. For more information, see the `ModifyDBClusterSnapshotAttribute` API action. |
| `AttributeValues` | list<string> | no |  | The value(s) for the manual DB cluster snapshot attribute.<br>If the `AttributeName` field is set to `restore`, then this element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual DB cluster snapshot. If a value of `all` is in the list, then the manual DB cluster snapshot is public and available for any Amazon Web Services account to copy or restore. |

### DBClusterSnapshotAttributesResult

- Kind: structure
- Contains the results of a successful call to the `DescribeDBClusterSnapshotAttributes` API action.<br>Manual DB cluster snapshot attributes are used to authorize other Amazon Web Services accounts to copy or restore a manual DB cluster snapshot. For more information, see the `ModifyDBClusterSnapshotAttribute` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier of the manual DB cluster snapshot that the attributes apply to. |
| `DBClusterSnapshotAttributes` | list<[DBClusterSnapshotAttribute](shapes-1.md#dbclustersnapshotattribute)> | no |  | The list of attributes and values for the manual DB cluster snapshot. |

### DBClusterSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterSnapshotIdentifier` doesn't refer to an existing DB cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterStatusInfo

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | string | no |  | Reserved for future use. |
| `Normal` | boolean | no |  | Reserved for future use. |
| `Status` | string | no |  | Reserved for future use. |
| `Message` | string | no |  | Reserved for future use. |

### DBInstanceAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The user already has a DB instance with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceAutomatedBackupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- No automated backup for this DB instance was found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceAutomatedBackupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for retained automated backups was exceeded. This prevents you from retaining any additional automated backups. The retained automated backups quota is the same as your DB instance quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceAutomatedBackupsReplication

- Kind: structure
- Automated backups of a DB instance replicated to another Amazon Web Services Region. They consist of system backups, transaction logs, and database instance properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) of the replicated automated backups. |

### DBInstanceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBInstanceIdentifier` doesn't refer to an existing DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceNotReadyFault

- Kind: structure (error, client, HTTP 400)
- An attempt to download or examine log files didn't succeed because an Aurora Serverless v2 instance was paused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceRole

- Kind: structure
- Information about an Amazon Web Services Identity and Access Management (IAM) role that is associated with a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that is associated with the DB instance. |
| `FeatureName` | string | no |  | The name of the feature associated with the Amazon Web Services Identity and Access Management (IAM) role. For information about supported feature names, see `DBEngineVersion`. |
| `Status` | string | no |  | Information about the state of association between the IAM role and the DB instance. The Status property returns one of the following values:<br>- `ACTIVE` - the IAM role ARN is associated with the DB instance and can be used to access other Amazon Web Services services on your behalf.<br>- `PENDING` - the IAM role ARN is being associated with the DB instance.<br>- `INVALID` - the IAM role ARN is associated with the DB instance, but the DB instance is unable to assume the IAM role in order to access other Amazon Web Services services on your behalf. |

### DBInstanceRoleAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified `RoleArn` or `FeatureName` value is already associated with the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceRoleNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified `RoleArn` value doesn't match the specified feature for the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceRoleQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You can't associate any more Amazon Web Services Identity and Access Management (IAM) roles with the DB instance because the quota has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceStatusInfo

- Kind: structure
- Provides a list of status information for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | string | no |  | This value is currently "read replication." |
| `Normal` | boolean | no |  | Indicates whether the instance is operating normally (TRUE) or is in an error state (FALSE). |
| `Status` | string | no |  | The status of the DB instance. For a StatusType of read replica, the values can be replicating, replication stop point set, replication stop point reached, error, stopped, or terminated. |
| `Message` | string | no |  | Details of the error if there is an error for the instance. If the instance isn't in an error state, this value is blank. |

### DBLogFileNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `LogFileName` doesn't refer to an existing DB log file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroup

- Kind: structure
- Contains the details of an Amazon RDS DB parameter group.<br>This data type is used as a response element in the `DescribeDBParameterGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group. |
| `DBParameterGroupFamily` | string | no |  | The name of the DB parameter group family that this DB parameter group is compatible with. |
| `Description` | string | no |  | Provides the customer-specified description for this DB parameter group. |
| `DBParameterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB parameter group. |

### DBParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A DB parameter group with the same name exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBParameterGroupName` doesn't refer to an existing DB parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of DB parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroupStatus

- Kind: structure
- The status of the DB parameter group.<br>This data type is used as a response element in the following actions:<br>- `CreateDBInstance`<br>- `CreateDBInstanceReadReplica`<br>- `DeleteDBInstance`<br>- `ModifyDBInstance`<br>- `RebootDBInstance`<br>- `RestoreDBInstanceFromDBSnapshot`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | no |  | The name of the DB parameter group. |
| `ParameterApplyStatus` | string | no |  | The status of parameter updates. Valid values are:<br>- `applying`: The parameter group change is being applied to the database.<br>- `failed-to-apply`: The parameter group is in an invalid state.<br>- `in-sync`: The parameter group change is synchronized with the database.<br>- `pending-database-upgrade`: The parameter group change will be applied after the DB instance is upgraded.<br>- `pending-reboot`: The parameter group change will be applied after the DB instance reboots. |

### DBProxyAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified proxy name must be unique for all proxies owned by your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyEndpoint

- Kind: structure
- The data structure representing an endpoint associated with a DB proxy. RDS automatically creates one endpoint for each DB proxy. For Aurora DB clusters, you can associate additional endpoints with the same DB proxy. These endpoints can be read/write or read-only. They can also reside in different VPCs than the associated DB proxy.<br>This data type is used as a response element in the `DescribeDBProxyEndpoints` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyEndpointName` | string | no |  | The name for the DB proxy endpoint. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens. |
| `DBProxyEndpointArn` | string | no |  | The Amazon Resource Name (ARN) for the DB proxy endpoint. |
| `DBProxyName` | string | no |  | The identifier for the DB proxy that is associated with this DB proxy endpoint. |
| `Status` | [DBProxyEndpointStatus](shapes-1.md#dbproxyendpointstatus) | no |  | The current status of this DB proxy endpoint. A status of `available` means the endpoint is ready to handle requests. Other values indicate that you must wait for the endpoint to be ready, or take some action to resolve an issue. |
| `VpcId` | string | no |  | Provides the VPC ID of the DB proxy endpoint. |
| `VpcSecurityGroupIds` | list<string> | no |  | Provides a list of VPC security groups that the DB proxy endpoint belongs to. |
| `VpcSubnetIds` | list<string> | no |  | The EC2 subnet IDs for the DB proxy endpoint. |
| `Endpoint` | string | no |  | The endpoint that you can use to connect to the DB proxy. You include the endpoint value in the connection string for a database client application. |
| `CreatedDate` | timestamp | no |  | The date and time when the DB proxy endpoint was first created. |
| `TargetRole` | [DBProxyEndpointTargetRole](shapes-1.md#dbproxyendpointtargetrole) | no |  | A value that indicates whether the DB proxy endpoint can be used for read/write or read-only operations. |
| `IsDefault` | boolean | no |  | Indicates whether this endpoint is the default endpoint for the associated DB proxy. Default DB proxy endpoints always have read/write capability. Other endpoints that you associate with the DB proxy can be either read/write or read-only. |
| `EndpointNetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the DB proxy endpoint. The network type determines the IP version that the proxy endpoint supports.<br>Valid values:<br>- `IPV4` - The proxy endpoint supports IPv4 only.<br>- `IPV6` - The proxy endpoint supports IPv6 only.<br>- `DUAL` - The proxy endpoint supports both IPv4 and IPv6. |

### DBProxyEndpointAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified DB proxy endpoint name must be unique for all DB proxy endpoints owned by your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyEndpointNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The DB proxy endpoint doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyEndpointQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The DB proxy already has the maximum number of endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `modifying` |  |
| `incompatible-network` |  |
| `insufficient-resource-limits` |  |
| `creating` |  |
| `deleting` |  |

### DBProxyEndpointTargetRole

- Kind: enum

| Value | Description |
|---|---|
| `READ_WRITE` |  |
| `READ_ONLY` |  |

### DBProxyNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified proxy name doesn't correspond to a proxy owned by your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Your Amazon Web Services account already has the maximum number of proxies in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `modifying` |  |
| `incompatible-network` |  |
| `insufficient-resource-limits` |  |
| `creating` |  |
| `deleting` |  |
| `suspended` |  |
| `suspending` |  |
| `reactivating` |  |

### DBProxyTargetAlreadyRegisteredFault

- Kind: structure (error, client, HTTP 400)
- The proxy is already associated with the specified RDS DB instance or Aurora DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyTargetGroup

- Kind: structure
- Represents a set of RDS DB instances, Aurora DB clusters, or both that a proxy can connect to. Currently, each target group is associated with exactly one RDS DB instance or Aurora DB cluster.<br>This data type is used as a response element in the `DescribeDBProxyTargetGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | no |  | The identifier for the RDS proxy associated with this target group. |
| `TargetGroupName` | string | no |  | The identifier for the target group. This name must be unique for all target groups owned by your Amazon Web Services account in the specified Amazon Web Services Region. |
| `TargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) representing the target group. |
| `IsDefault` | boolean | no |  | Indicates whether this target group is the first one used for connection requests by the associated proxy. Because each proxy is currently associated with a single target group, currently this setting is always `true`. |
| `Status` | string | no |  | The current status of this target group. A status of `available` means the target group is correctly associated with a database. Other values indicate that you must wait for the target group to be ready, or take some action to resolve an issue. |
| `ConnectionPoolConfig` | [ConnectionPoolConfigurationInfo](shapes-1.md#connectionpoolconfigurationinfo) | no |  | The settings that determine the size and behavior of the connection pool for the target group. |
| `CreatedDate` | timestamp | no |  | The date and time when the target group was first created. |
| `UpdatedDate` | timestamp | no |  | The date and time when the target group was last updated. |

### DBProxyTargetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified target group isn't available for a proxy owned by your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBProxyTargetNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified RDS DB instance or Aurora DB cluster isn't available for a proxy owned by your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSecurityGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A DB security group with the name specified in `DBSecurityGroupName` already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSecurityGroupMembership

- Kind: structure
- This data type is used as a response element in the following actions:<br>- `ModifyDBInstance`<br>- `RebootDBInstance`<br>- `RestoreDBInstanceFromDBSnapshot`<br>- `RestoreDBInstanceToPointInTime`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | no |  | The name of the DB security group. |
| `Status` | string | no |  | The status of the DB security group. |

### DBSecurityGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSecurityGroupName` doesn't refer to an existing DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSecurityGroupNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- A DB security group isn't allowed for this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSecurityGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of DB security groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBShardGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified DB shard group name must be unique in your Amazon Web Services account in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBShardGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified DB shard group name wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- `DBSnapshotIdentifier` is already used by an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSnapshotAttribute

- Kind: structure
- Contains the name and values of a manual DB snapshot attribute<br>Manual DB snapshot attributes are used to authorize other Amazon Web Services accounts to restore a manual DB snapshot. For more information, see the `ModifyDBSnapshotAttribute` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the manual DB snapshot attribute.<br>The attribute named `restore` refers to the list of Amazon Web Services accounts that have permission to copy or restore the manual DB cluster snapshot. For more information, see the `ModifyDBSnapshotAttribute` API action. |
| `AttributeValues` | list<string> | no |  | The value or values for the manual DB snapshot attribute.<br>If the `AttributeName` field is set to `restore`, then this element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual DB snapshot. If a value of `all` is in the list, then the manual DB snapshot is public and available for any Amazon Web Services account to copy or restore. |

### DBSnapshotAttributesResult

- Kind: structure
- Contains the results of a successful call to the `DescribeDBSnapshotAttributes` API action.<br>Manual DB snapshot attributes are used to authorize other Amazon Web Services accounts to copy or restore a manual DB snapshot. For more information, see the `ModifyDBSnapshotAttribute` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | no |  | The identifier of the manual DB snapshot that the attributes apply to. |
| `DBSnapshotAttributes` | list<[DBSnapshotAttribute](shapes-1.md#dbsnapshotattribute)> | no |  | The list of attributes and values for the manual DB snapshot. |

### DBSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSnapshotIdentifier` doesn't refer to an existing DB snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSnapshotTenantDatabaseNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified snapshot tenant database wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- `DBSubnetGroupName` is already used by an existing DB subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupDoesNotCoverEnoughAZs

- Kind: structure (error, client, HTTP 400)
- Subnets in the DB subnet group should cover at least two Availability Zones unless there is only one Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupNotAllowedFault

- Kind: structure (error, client, HTTP 400)
- The DBSubnetGroup shouldn't be specified while creating read replicas that lie in the same region as the source instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSubnetGroupName` doesn't refer to an existing DB subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of DB subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of subnets in a DB subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBUpgradeDependencyFailureFault

- Kind: structure (error, client, HTTP 400)
- The DB upgrade failed because a resource the DB depends on can't be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DatabaseInsightsMode

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `advanced` |  |

### DefaultAuthScheme

- Kind: enum

| Value | Description |
|---|---|
| `IAM_AUTH` |  |
| `NONE` |  |

### DescribeDBLogFilesDetails

- Kind: structure
- This data type is used as a response element to `DescribeDBLogFiles`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogFileName` | string | no |  | The name of the log file for the specified DB instance. |
| `LastWritten` | long | no |  | A POSIX timestamp when the last log entry was written. |
| `Size` | long | no |  | The size, in bytes, of the log file for the specified DB instance. |

### DocLink

- Kind: structure
- A link to documentation that provides additional information for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no |  | The text with the link to documentation for the recommendation. |
| `Url` | string | no |  | The URL for the documentation for the recommendation. |

### DomainMembership

- Kind: structure
- An Active Directory Domain membership record associated with the DB instance or cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | The identifier of the Active Directory Domain. |
| `Status` | string | no |  | The status of the Active Directory Domain membership for the DB instance or cluster. Values include `joined`, `pending-join`, `failed`, and so on. |
| `FQDN` | string | no |  | The fully qualified domain name (FQDN) of the Active Directory Domain. |
| `IAMRoleName` | string | no |  | The name of the IAM role used when making API calls to the Directory Service. |
| `OU` | string | no |  | The Active Directory organizational unit for the DB instance or cluster. |
| `AuthSecretArn` | string | no |  | The ARN for the Secrets Manager secret with the credentials for the user that's a member of the domain. |
| `DnsIps` | list<string> | no |  | The IPv4 DNS IP addresses of the primary and secondary Active Directory domain controllers. |

### DomainNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `Domain` doesn't refer to an existing Active Directory domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DoubleRange

- Kind: structure
- A range of double values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | double | no |  | The minimum value in the range. |
| `To` | double | no |  | The maximum value in the range. |

### EC2SecurityGroup

- Kind: structure
- This data type is used as a response element in the following actions:<br>- `AuthorizeDBSecurityGroupIngress`<br>- `DescribeDBSecurityGroups`<br>- `RevokeDBSecurityGroupIngress`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | Provides the status of the EC2 security group. Status can be "authorizing", "authorized", "revoking", and "revoked". |
| `EC2SecurityGroupName` | string | no |  | Specifies the name of the EC2 security group. |
| `EC2SecurityGroupId` | string | no |  | Specifies the id of the EC2 security group. |
| `EC2SecurityGroupOwnerId` | string | no |  | Specifies the Amazon Web Services ID of the owner of the EC2 security group specified in the `EC2SecurityGroupName` field. |

### Ec2ImagePropertiesNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- The AMI configuration prerequisite has not been met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndDateType

- Kind: enum

| Value | Description |
|---|---|
| `unlimited` |  |
| `limited` |  |

### Endpoint

- Kind: structure
- This data type represents the information you need to connect to an Amazon RDS DB instance. This data type is used as a response element in the following actions:<br>- `CreateDBInstance`<br>- `DescribeDBInstances`<br>- `DeleteDBInstance`<br>For the data structure that represents Amazon Aurora DB cluster endpoints, see `DBClusterEndpoint`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | Specifies the DNS address of the DB instance. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |

### EndpointNetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |
| `DUAL` |  |

### EngineFamily

- Kind: enum

| Value | Description |
|---|---|
| `MYSQL` |  |
| `POSTGRESQL` |  |
| `SQLSERVER` |  |

### EventCategoriesMap

- Kind: structure
- Contains the results of a successful invocation of the [DescribeEventCategories](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeEventCategories.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The source type that the returned categories belong to |
| `EventCategories` | list<string> | no |  | The event categories for the specified source type |

### EventSubscription

- Kind: structure
- Contains the results of a successful invocation of the `DescribeEventSubscriptions` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerAwsId` | string | no |  | The Amazon Web Services customer account associated with the RDS event notification subscription. |
| `CustSubscriptionId` | string | no |  | The RDS event notification subscription Id. |
| `SnsTopicArn` | string | no |  | The topic ARN of the RDS event notification subscription. |
| `Status` | string | no |  | The status of the RDS event notification subscription.<br>Constraints:<br>Can be one of the following: creating \| modifying \| deleting \| active \| no-permission \| topic-not-exist<br>The status "no-permission" indicates that RDS no longer has permission to post to the SNS topic. The status "topic-not-exist" indicates that the topic was deleted after the subscription was created. |
| `SubscriptionCreationTime` | string | no |  | The time the RDS event notification subscription was created. |
| `SourceType` | string | no |  | The source type for the RDS event notification subscription. |
| `SourceIdsList` | list<string> | no |  | A list of source IDs for the RDS event notification subscription. |
| `EventCategoriesList` | list<string> | no |  | A list of event categories for the RDS event notification subscription. |
| `Enabled` | boolean | no |  | Specifies whether the subscription is enabled. True indicates the subscription is enabled. |
| `EventSubscriptionArn` | string | no |  | The Amazon Resource Name (ARN) for the event subscription. |

### EventSubscriptionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of event subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExportSourceType

- Kind: enum

| Value | Description |
|---|---|
| `SNAPSHOT` |  |
| `CLUSTER` |  |

### ExportTask

- Kind: structure
- Contains the details of a snapshot or cluster export to Amazon S3.<br>This data type is used as a response element in the `DescribeExportTasks` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportTaskIdentifier` | string | no |  | A unique identifier for the snapshot or cluster export task. This ID isn't an identifier for the Amazon S3 bucket where the data is exported. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) of the snapshot or cluster exported to Amazon S3. |
| `ExportOnly` | list<string> | no |  | The data exported from the snapshot or cluster.<br>Valid Values:<br>- `database` - Export all the data from a specified database.<br>- `database.table` table-name - Export a table of the snapshot or cluster. This format is valid only for RDS for MySQL, RDS for MariaDB, and Aurora MySQL.<br>- `database.schema` schema-name - Export a database schema of the snapshot or cluster. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL.<br>- `database.schema.table` table-name - Export a table of the database schema. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL. |
| `SnapshotTime` | timestamp | no |  | The time when the snapshot was created. |
| `TaskStartTime` | timestamp | no |  | The time when the snapshot or cluster export task started. |
| `TaskEndTime` | timestamp | no |  | The time when the snapshot or cluster export task ended. |
| `S3Bucket` | string | no |  | The Amazon S3 bucket where the snapshot or cluster is exported to. |
| `S3Prefix` | string | no |  | The Amazon S3 bucket prefix that is the file name and path of the exported data. |
| `IamRoleArn` | string | no |  | The name of the IAM role that is used to write to Amazon S3 when exporting a snapshot or cluster. |
| `KmsKeyId` | string | no |  | The key identifier of the Amazon Web Services KMS key that is used to encrypt the data when it's exported to Amazon S3. The KMS key identifier is its key ARN, key ID, alias ARN, or alias name. The IAM role used for the export must have encryption and decryption permissions to use this KMS key. |
| `Status` | string | no |  | The progress status of the export task. The status can be one of the following:<br>- `CANCELED`<br>- `CANCELING`<br>- `COMPLETE`<br>- `FAILED`<br>- `IN_PROGRESS`<br>- `STARTING` |
| `PercentProgress` | integer | no |  | The progress of the snapshot or cluster export task as a percentage. |
| `TotalExtractedDataInGB` | integer | no |  | The total amount of data exported, in gigabytes. |
| `FailureCause` | string | no |  | The reason the export failed, if it failed. |
| `WarningMessage` | string | no |  | A warning about the snapshot or cluster export task. |
| `SourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) | no |  | The type of source for the export. |

### ExportTaskAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You can't start an export task that's already running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExportTaskNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The export task doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FailoverStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `failing-over` |  |
| `cancelling` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the data type `BackupPolicyNotFoundFault` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Please avoid using this fault").

## Related

- [README](README.md)
