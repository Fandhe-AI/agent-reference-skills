---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json
---

# Timestream InfluxDB operations (timestream-influxdb)

## Signature / Usage

Operations of `timestream-influxdb` (sdkId `Timestream InfluxDB`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateDbBackup`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonTimestreamInfluxDB.CreateDbBackup
```

## Options / Props

### `CreateDbBackup`

- Creates a new on-demand backup of a Timestream for InfluxDB resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.CreateDbBackup`
- CLI: `aws timestream-influxdb create-db-backup`
- boto3: `create_db_backup` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:CreateDbBackup`, `timestream-influxdb:TagResource`
- Idempotent

Request (`CreateDbBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the backup. Must be unique within the account and region. |
| `dbResourceId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB instance or DB cluster to back up. |
| `retentionDays` | integer | no | range 1..3650 | The number of days to retain the backup. Valid values are 1 to 3650. |
| `tags` | map<string, string> | no | length 1..200 | A list of key-value pairs to associate with the backup. |

Response (`CreateDbBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the backup. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-provided name of the backup. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the backup. |
| `status` | [DbBackupStatus](shapes-1.md#dbbackupstatus) |  | The current status of the backup. |
| `createdAt` | timestamp |  | The time when the backup was created. |
| `expiresAfter` | string | pattern `^\d{4}-\d{2}-\d{2}$` | The date after which the backup will be automatically deleted. |
| `dbResourceId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB resource that the backup was created from. |
| `type` | [DbBackupType](shapes-1.md#dbbackuptype) |  | The type of backup. |
| `engineType` | [EngineType](shapes-1.md#enginetype) |  | The engine type of the resource that the backup was created from. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) |  | The deployment type of the resource that the backup was created from. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the resource at the time of backup. |
| `clusterConfiguration` | [ClusterConfiguration](shapes-1.md#clusterconfiguration) | deprecated: Use deploymentConfiguration instead. | The cluster configuration of the resource at the time of backup.<br>Deprecated. Use deploymentConfiguration to view the cluster topology instead. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) |  | The deployment configuration of the resource at the time of backup. |
| `dbParameterGroupId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB parameter group associated with the backup. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The DB instance type of the resource at the time of backup. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | The log delivery configuration of the resource at the time of backup. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) |  | The failover mode of the resource at the time of backup. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The storage type of the resource at the time of backup. |
| `allocatedStorage` | integer | range 20..15360 | The allocated storage of the resource at the time of backup, in GiB. |
| `vpcSubnetIds` | list<string> | length 1..6 | The VPC subnet IDs associated with the resource at the time of backup. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | The VPC security group IDs associated with the resource at the time of backup. |
| `publiclyAccessible` | boolean |  | Indicates whether the resource was publicly accessible at the time of backup. |
| `port` | integer |  | The port number of the resource at the time of backup. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | The network type of the resource at the time of backup. |
| `influxAuthParametersSecretArn` | string |  | The ARN of the Secrets Manager secret containing the InfluxDB auth parameters. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule of the resource at the time of backup. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDbCluster`

- Creates a new Timestream for InfluxDB cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.CreateDbCluster`
- CLI: `aws timestream-influxdb create-db-cluster`
- boto3: `create_db_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:CreateDbCluster`, `timestream-influxdb:CreateDbInstance`, `timestream-influxdb:CreateDbParameterGroup`, `timestream-influxdb:TagResource`
- Idempotent

Request (`CreateDbClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..40; pattern `^[a-zA-z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name that uniquely identifies the DB cluster when interacting with the Amazon Timestream for InfluxDB API and CLI commands. This name will also be a prefix included in the endpoint. DB cluster names must be unique per customer and per region. |
| `username` | string | no | length 1..64; sensitive | The username of the initial admin user created in InfluxDB. Must start with a letter and can't end with a hyphen or contain two consecutive hyphens. For example, my-user1. This username will allow you to access the InfluxDB UI to perform various administrative tasks and also use the InfluxDB CLI to create an operator token. These attributes will be stored in a secret created in Secrets Manager in your account. |
| `password` | string | no | length 8..64; pattern `^[a-zA-Z0-9]+$`; sensitive | The password of the initial admin user created in InfluxDB. This password will allow you to access the InfluxDB UI to perform various administrative tasks and also use the InfluxDB CLI to create an operator token. These attributes will be stored in a secret created in Secrets Manager in your account. |
| `organization` | string | no | length 1..64 | The name of the initial organization for the initial admin user in InfluxDB. An InfluxDB organization is a workspace for a group of users. |
| `bucket` | string | no | length 2..64; pattern `^[^_"][^"]*$` | The name of the initial InfluxDB bucket. All InfluxDB data is stored in a bucket. A bucket combines the concept of a database and a retention period (the duration of time that each data point persists). A bucket belongs to an organization. |
| `port` | integer | no | range 1024..65535 | The port number on which InfluxDB accepts connections.<br>Valid Values: 1024-65535<br>Default: 8086 for InfluxDB v2, 8181 for InfluxDB v3<br>Constraints: The value can't be 2375-2376, 7788-7799, 8090, or 51678-51680 |
| `dbParameterGroupIdentifier` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | The ID of the DB parameter group to assign to your DB cluster. DB parameter groups specify how the database is configured. For example, DB parameter groups can specify the limit for query concurrency. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | The Timestream for InfluxDB DB instance type to run InfluxDB on.<br>Optional when you define the cluster topology with deploymentConfiguration, because the instance type is then specified per node group. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The Timestream for InfluxDB DB storage type to read and write InfluxDB data.<br>You can choose between three different types of provisioned Influx IOPS Included storage according to your workload requirements:<br>- Influx I/O Included 3000 IOPS<br>- Influx I/O Included 12000 IOPS<br>- Influx I/O Included 16000 IOPS |
| `allocatedStorage` | integer | no | range 20..15360 | The amount of storage to allocate for your DB storage type in GiB (gibibytes). |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies whether the network type of the Timestream for InfluxDB cluster is IPv4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `publiclyAccessible` | boolean | no |  | Configures the Timestream for InfluxDB cluster with a public IP to facilitate access from outside the VPC. |
| `vpcSubnetIds` | list<string> | yes | length 1..6 | A list of VPC subnet IDs to associate with the DB cluster. Provide at least two VPC subnet IDs in different Availability Zones when deploying with a Multi-AZ standby. |
| `vpcSecurityGroupIds` | list<string> | yes | length 1..5 | A list of VPC security group IDs to associate with the Timestream for InfluxDB cluster. |
| `deploymentType` | [ClusterDeploymentType](shapes-1.md#clusterdeploymenttype) | no |  | Specifies the type of cluster to create. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | no |  | The compute topology for the cluster, defined as a set of node groups. Use deploymentConfiguration to allocate compute per function: ingest, query, compaction, and processing. A deployment configuration becomes the source of truth for the cluster's topology. Timestream for InfluxDB then ignores any node-count parameters in the associated DB parameter group. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) | no |  | Specifies the behavior of failure recovery when the primary node of the cluster fails. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) | no |  | Configuration for sending InfluxDB engine logs to a specified S3 bucket. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) | no |  | Specifies the maintenance schedule for the DB cluster, including the preferred maintenance window and timezone. |
| `dbBackupConfigurations` | list<[DbBackupConfiguration](shapes-1.md#dbbackupconfiguration)> | no | length 1..4 | A list of backup configurations to enable automated backups for the DB cluster. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key identifier to use for encryption of the DB cluster. Can be a key ID, key ARN, alias name, or alias ARN. |
| `tags` | map<string, string> | no | length 1..200 | A list of key-value pairs to associate with the DB instance. |

Response (`CreateDbClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `dbClusterStatus` | [ClusterStatus](shapes-1.md#clusterstatus) |  | The status of the DB cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDbInstance`

- Creates a new Timestream for InfluxDB DB instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.CreateDbInstance`
- CLI: `aws timestream-influxdb create-db-instance`
- boto3: `create_db_instance` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:CreateDbInstance`, `timestream-influxdb:TagResource`
- Idempotent

Request (`CreateDbInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name that uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. This name will also be a prefix included in the endpoint. DB instance names must be unique per customer and per region. |
| `username` | string | no | length 1..64; sensitive | The username of the initial admin user created in InfluxDB. Must start with a letter and can't end with a hyphen or contain two consecutive hyphens. For example, my-user1. This username will allow you to access the InfluxDB UI to perform various administrative tasks and also use the InfluxDB CLI to create an operator token. These attributes will be stored in a Secret created in Amazon Secrets Manager in your account. |
| `password` | string | yes | length 8..64; pattern `^[a-zA-Z0-9]+$`; sensitive | The password of the initial admin user created in InfluxDB v2. This password will allow you to access the InfluxDB UI to perform various administrative tasks and also use the InfluxDB CLI to create an operator token. These attributes will be stored in a Secret created in Secrets Manager in your account. |
| `organization` | string | no | length 1..64 | The name of the initial organization for the initial admin user in InfluxDB. An InfluxDB organization is a workspace for a group of users. |
| `bucket` | string | no | length 2..64; pattern `^[^_"][^"]*$` | The name of the initial InfluxDB bucket. All InfluxDB data is stored in a bucket. A bucket combines the concept of a database and a retention period (the duration of time that each data point persists). A bucket belongs to an organization. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | yes |  | The Timestream for InfluxDB DB instance type to run InfluxDB on. |
| `vpcSubnetIds` | list<string> | yes | length 1..6 | A list of VPC subnet IDs to associate with the DB instance. Provide at least two VPC subnet IDs in different availability zones when deploying with a Multi-AZ standby. |
| `vpcSecurityGroupIds` | list<string> | yes | length 1..5 | A list of VPC security group IDs to associate with the DB instance. |
| `publiclyAccessible` | boolean | no |  | Configures the DB instance with a public IP to facilitate access. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The Timestream for InfluxDB DB storage type to read and write InfluxDB data.<br>You can choose between 3 different types of provisioned Influx IOPS included storage according to your workloads requirements:<br>- Influx IO Included 3000 IOPS<br>- Influx IO Included 12000 IOPS<br>- Influx IO Included 16000 IOPS |
| `allocatedStorage` | integer | yes | range 20..15360 | The amount of storage to allocate for your DB storage type in GiB (gibibytes). |
| `dbParameterGroupIdentifier` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group to assign to your DB instance. DB parameter groups specify how the database is configured. For example, DB parameter groups can specify the limit for query concurrency. |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | Specifies whether the DB instance will be deployed as a standalone instance or with a Multi-AZ standby for high availability. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) | no |  | Configuration for sending InfluxDB engine logs to a specified S3 bucket. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) | no |  | Specifies the maintenance schedule for the DB instance, including the preferred maintenance window and timezone. |
| `tags` | map<string, string> | no | length 1..200 | A list of key-value pairs to associate with the DB instance. |
| `port` | integer | no | range 1024..65535; model default `8086` | The port number on which InfluxDB accepts connections.<br>Valid Values: 1024-65535<br>Default: 8086<br>Constraints: The value can't be 2375-2376, 7788-7799, 8090, or 51678-51680 |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbBackupConfigurations` | list<[DbBackupConfiguration](shapes-1.md#dbbackupconfiguration)> | no | length 1..4 | A list of backup configurations to enable automated backups for the DB instance. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key identifier to use for encryption of the DB instance. Can be a key ID, key ARN, alias name, or alias ARN. |

Response (`CreateDbInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) |  | The status of the DB instance. |
| `endpoint` | string |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. The default value is 8086. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) |  | Specifies whether the Timestream for InfluxDB is deployed as Single-AZ or with a MultiAZ Standby for High availability. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB instance. |
| `publiclyAccessible` | boolean |  | Indicates if the DB instance has a public IP to facilitate access. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB instance. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group assigned to your DB instance. |
| `availabilityZone` | string |  | The Availability Zone in which the DB instance resides. |
| `secondaryAvailabilityZone` | string |  | The Availability Zone in which the standby instance is located when deploying with a MultiAZ standby instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Specifies the DbCluster to which this DbInstance belongs to. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) |  | Specifies the DbInstance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | length 1..4 | Specifies the DbInstance's roles in the cluster. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB instance. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB instance. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB instance. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations for the DB instance. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the DB instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDbParameterGroup`

- Creates a new Timestream for InfluxDB DB parameter group to associate with DB instances.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.CreateDbParameterGroup`
- CLI: `aws timestream-influxdb create-db-parameter-group`
- boto3: `create_db_parameter_group` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:CreateDbParameterGroup`, `timestream-influxdb:TagResource`
- Idempotent

Request (`CreateDbParameterGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..64; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the DB parameter group. The name must be unique per customer and per region. |
| `description` | string | no | length 0..500 | A description of the DB parameter group. |
| `parameters` | [Parameters](shapes-1.md#parameters) | no |  | A list of the parameters that comprise the DB parameter group. |
| `tags` | map<string, string> | no | length 1..200 | A list of key-value pairs to associate with the DB parameter group. |

Response (`CreateDbParameterGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..64; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB parameter group when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARM) of the DB parameter group. |
| `description` | string |  | The description of the DB parameter group. |
| `parameters` | [Parameters](shapes-1.md#parameters) |  | A list of the parameters that comprise the DB parameter group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDbBackup`

- Deletes a Timestream for InfluxDB backup.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.DeleteDbBackup`
- CLI: `aws timestream-influxdb delete-db-backup`
- boto3: `delete_db_backup` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:DeleteDbBackup`
- Idempotent

Request (`DeleteDbBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the backup to delete. |

Response (`DeleteDbBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the deleted backup. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-provided name of the deleted backup. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the deleted backup. |
| `status` | [DbBackupStatus](shapes-1.md#dbbackupstatus) |  | The current status of the backup. |
| `createdAt` | timestamp |  | The time when the backup was created. |
| `expiresAfter` | string | pattern `^\d{4}-\d{2}-\d{2}$` | The date after which the backup was set to be automatically deleted. |
| `dbResourceId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB resource that the backup was created from. |
| `type` | [DbBackupType](shapes-1.md#dbbackuptype) |  | The type of backup. |
| `engineType` | [EngineType](shapes-1.md#enginetype) |  | The engine type of the resource that the backup was created from. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) |  | The deployment type of the resource that the backup was created from. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the resource at the time of backup. |
| `clusterConfiguration` | [ClusterConfiguration](shapes-1.md#clusterconfiguration) | deprecated: Use deploymentConfiguration instead. | The cluster configuration of the resource at the time of backup.<br>Deprecated. Use deploymentConfiguration to view the cluster topology instead. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) |  | The deployment configuration of the resource at the time of backup. |
| `dbParameterGroupId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB parameter group associated with the backup. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The DB instance type of the resource at the time of backup. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | The log delivery configuration of the resource at the time of backup. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) |  | The failover mode of the resource at the time of backup. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The storage type of the resource at the time of backup. |
| `allocatedStorage` | integer | range 20..15360 | The allocated storage of the resource at the time of backup, in GiB. |
| `vpcSubnetIds` | list<string> | length 1..6 | The VPC subnet IDs associated with the resource at the time of backup. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | The VPC security group IDs associated with the resource at the time of backup. |
| `publiclyAccessible` | boolean |  | Indicates whether the resource was publicly accessible at the time of backup. |
| `port` | integer |  | The port number of the resource at the time of backup. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | The network type of the resource at the time of backup. |
| `influxAuthParametersSecretArn` | string |  | The ARN of the Secrets Manager secret containing the InfluxDB auth parameters. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule of the resource at the time of backup. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDbCluster`

- Deletes a Timestream for InfluxDB cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.DeleteDbCluster`
- CLI: `aws timestream-influxdb delete-db-cluster`
- boto3: `delete_db_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:DeleteDbCluster`, `timestream-influxdb:DeleteDbInstance`
- Idempotent

Request (`DeleteDbClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbClusterId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster. |
| `retainAutomatedBackups` | boolean | no |  | Specifies whether to retain automated backups after the DB cluster is deleted. If set to true, automated backups are not deleted and can be restored later. |

Response (`DeleteDbClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbClusterStatus` | [ClusterStatus](shapes-1.md#clusterstatus) |  | The status of the DB cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDbInstance`

- Deletes a Timestream for InfluxDB DB instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.DeleteDbInstance`
- CLI: `aws timestream-influxdb delete-db-instance`
- boto3: `delete_db_instance` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:DeleteDbInstance`
- Idempotent

Request (`DeleteDbInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB instance. |
| `retainAutomatedBackups` | boolean | no |  | Specifies whether to retain automated backups after the DB instance is deleted. If set to true, automated backups are not deleted and can be restored later. |

Response (`DeleteDbInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) |  | The status of the DB instance. |
| `endpoint` | string |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) |  | Specifies whether the Timestream for InfluxDB is deployed as Single-AZ or with a MultiAZ Standby for High availability. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB instance. |
| `publiclyAccessible` | boolean |  | Indicates if the DB instance has a public IP to facilitate access. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB instance. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group assigned to your DB instance. |
| `availabilityZone` | string |  | The Availability Zone in which the DB instance resides. |
| `secondaryAvailabilityZone` | string |  | The Availability Zone in which the standby instance is located when deploying with a MultiAZ standby instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Specifies the DbCluster to which this DbInstance belongs to. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) |  | Specifies the DbInstance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | length 1..4 | Specifies the DbInstance's roles in the cluster. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB instance. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB instance. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB instance. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations that were associated with the deleted DB instance. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN that was used for encryption of the deleted DB instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDbBackup`

- Returns information about a specific Timestream for InfluxDB backup.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.GetDbBackup`
- CLI: `aws timestream-influxdb get-db-backup`
- boto3: `get_db_backup` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:GetDbBackup`
- Read-only

Request (`GetDbBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the backup to retrieve information for. |

Response (`GetDbBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the backup. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-provided name of the backup. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the backup. |
| `status` | [DbBackupStatus](shapes-1.md#dbbackupstatus) |  | The current status of the backup. |
| `createdAt` | timestamp |  | The time when the backup was created. |
| `expiresAfter` | string | pattern `^\d{4}-\d{2}-\d{2}$` | The date after which the backup will be automatically deleted. |
| `dbResourceId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB resource that the backup was created from. |
| `type` | [DbBackupType](shapes-1.md#dbbackuptype) |  | The type of backup. |
| `engineType` | [EngineType](shapes-1.md#enginetype) |  | The engine type of the resource that the backup was created from. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) |  | The deployment type of the resource that the backup was created from. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the resource at the time of backup. |
| `clusterConfiguration` | [ClusterConfiguration](shapes-1.md#clusterconfiguration) | deprecated: Use deploymentConfiguration instead. | The cluster configuration of the resource at the time of backup.<br>Deprecated. Use deploymentConfiguration to view the cluster topology instead. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) |  | The deployment configuration of the resource at the time of backup. |
| `dbParameterGroupId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB parameter group associated with the backup. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The DB instance type of the resource at the time of backup. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | The log delivery configuration of the resource at the time of backup. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) |  | The failover mode of the resource at the time of backup. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The storage type of the resource at the time of backup. |
| `allocatedStorage` | integer | range 20..15360 | The allocated storage of the resource at the time of backup, in GiB. |
| `vpcSubnetIds` | list<string> | length 1..6 | The VPC subnet IDs associated with the resource at the time of backup. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | The VPC security group IDs associated with the resource at the time of backup. |
| `publiclyAccessible` | boolean |  | Indicates whether the resource was publicly accessible at the time of backup. |
| `port` | integer |  | The port number of the resource at the time of backup. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | The network type of the resource at the time of backup. |
| `influxAuthParametersSecretArn` | string |  | The ARN of the Secrets Manager secret containing the InfluxDB auth parameters. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule of the resource at the time of backup. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDbCluster`

- Retrieves information about a Timestream for InfluxDB cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.GetDbCluster`
- CLI: `aws timestream-influxdb get-db-cluster`
- boto3: `get_db_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:GetDbCluster`
- Read-only

Request (`GetDbClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbClusterId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster to retrieve. |

Response (`GetDbClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster to retrieve. |
| `name` | string | length 3..40; pattern `^[a-zA-z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | Customer-supplied name of the Timestream for InfluxDB cluster. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) |  | The status of the DB cluster. |
| `endpoint` | string |  | The endpoint used to connect to the Timestream for InfluxDB cluster for write and read operations. |
| `readerEndpoint` | string |  | The endpoint used to connect to the Timestream for InfluxDB cluster for read-only operations. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `deploymentType` | [ClusterDeploymentType](shapes-1.md#clusterdeploymenttype) |  | Deployment type of the DB cluster. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the network type of the Timestream for InfluxDB cluster is IPv4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `engineType` | [EngineType](shapes-1.md#enginetype) |  | The engine type of your DB cluster. |
| `publiclyAccessible` | boolean |  | Indicates if the DB cluster has a public IP to facilitate access from outside the VPC. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The ID of the DB parameter group assigned to your DB cluster. |
| `effectiveDbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The ID of the DB parameter group actually applied to your DB cluster. When the service applies optimized defaults, it creates a service-managed DB parameter group and this field reflects that group, while dbParameterGroupIdentifier reflects the customer-provided DB parameter group. When no service-managed DB parameter group is applied, this value matches dbParameterGroupIdentifier. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB cluster. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB cluster. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB cluster. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB cluster. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB cluster. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) |  | The configured failover mode for the DB cluster. |
| `clusterConfiguration` | [ClusterConfiguration](shapes-1.md#clusterconfiguration) | deprecated: Use deploymentConfiguration instead. | Configuration for node modes in the DbCluster.<br>Deprecated. Use deploymentConfiguration to view the cluster topology instead. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) |  | The current compute topology of the cluster, as a set of node groups. The returned topology reflects the cluster's actual provisioned nodes. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations for the DB cluster. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the DB cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDbInstance`

- Returns a Timestream for InfluxDB DB instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.GetDbInstance`
- CLI: `aws timestream-influxdb get-db-instance`
- boto3: `get_db_instance` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:GetDbInstance`
- Read-only

Request (`GetDbInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB instance. |

Response (`GetDbInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) |  | The status of the DB instance. |
| `endpoint` | string |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) |  | Specifies whether the Timestream for InfluxDB is deployed as Single-AZ or with a MultiAZ Standby for High availability. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB instance. |
| `publiclyAccessible` | boolean |  | Indicates if the DB instance has a public IP to facilitate access. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB instance. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group assigned to your DB instance. |
| `availabilityZone` | string |  | The Availability Zone in which the DB instance resides. |
| `secondaryAvailabilityZone` | string |  | The Availability Zone in which the standby instance is located when deploying with a MultiAZ standby instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Specifies the DbCluster to which this DbInstance belongs to. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) |  | Specifies the DbInstance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | length 1..4 | Specifies the DbInstance's roles in the cluster. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB instance. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB instance. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB instance. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations for the DB instance. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the DB instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDbParameterGroup`

- Returns a Timestream for InfluxDB DB parameter group.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.GetDbParameterGroup`
- CLI: `aws timestream-influxdb get-db-parameter-group`
- boto3: `get_db_parameter_group` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:GetDbParameterGroup`
- Read-only

Request (`GetDbParameterGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group. |

Response (`GetDbParameterGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..64; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB parameter group when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB parameter group. |
| `description` | string |  | A description of the DB parameter group. |
| `parameters` | [Parameters](shapes-1.md#parameters) |  | The parameters that comprise the DB parameter group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDbBackups`

- Returns a list of Timestream for InfluxDB backups.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListDbBackups`
- CLI: `aws timestream-influxdb list-db-backups`
- boto3: `list_db_backups` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListDbBackups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDbBackupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbResourceId` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB instance or DB cluster to list backups for. If not specified, returns all backups in the account and region. |
| `nextToken` | string | no | length 1.. | The pagination token. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a nextToken is provided in the output. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |

Response (`ListDbBackupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DbBackupSummary](shapes-1.md#dbbackupsummary)> |  | A list of Timestream for InfluxDB backup summaries. |
| `nextToken` | string | length 1.. | Token from a previous call of the operation. When this value is provided, the service returns results from where the previous response left off. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDbClusters`

- Returns a list of Timestream for InfluxDB DB clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListDbClusters`
- CLI: `aws timestream-influxdb list-db-clusters`
- boto3: `list_db_clusters` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListDbClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDbClustersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. | The pagination token. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a nextToken is provided in the output. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |

Response (`ListDbClustersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DbClusterSummary](shapes-1.md#dbclustersummary)> |  | A list of Timestream for InfluxDB cluster summaries. |
| `nextToken` | string | length 1.. | Token from a previous call of the operation. When this value is provided, the service returns results from where the previous response left off. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDbInstances`

- Returns a list of Timestream for InfluxDB DB instances.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListDbInstances`
- CLI: `aws timestream-influxdb list-db-instances`
- boto3: `list_db_instances` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListDbInstances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDbInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. | The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |

Response (`ListDbInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DbInstanceSummary](shapes-1.md#dbinstancesummary)> |  | A list of Timestream for InfluxDB DB instance summaries. |
| `nextToken` | string | length 1.. | Token from a previous call of the operation. When this value is provided, the service returns results from where the previous response left off. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDbInstancesForCluster`

- Returns a list of Timestream for InfluxDB clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListDbInstancesForCluster`
- CLI: `aws timestream-influxdb list-db-instances-for-cluster`
- boto3: `list_db_instances_for_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListDbInstancesForCluster`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDbInstancesForClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbClusterId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster. |
| `nextToken` | string | no | length 1.. | The pagination token. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a nextToken is provided in the output. To resume pagination, provide the nextToken value as an argument of a subsequent API invocation. |

Response (`ListDbInstancesForClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DbInstanceForClusterSummary](shapes-1.md#dbinstanceforclustersummary)> |  | A list of Timestream for InfluxDB instance summaries belonging to the cluster. |
| `nextToken` | string | length 1.. | Token from a previous call of the operation. When this value is provided, the service returns results from where the previous response left off. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDbParameterGroups`

- Returns a list of Timestream for InfluxDB DB parameter groups.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListDbParameterGroups`
- CLI: `aws timestream-influxdb list-db-parameter-groups`
- boto3: `list_db_parameter_groups` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListDbParameterGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDbParameterGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. | The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |

Response (`ListDbParameterGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DbParameterGroupSummary](shapes-1.md#dbparametergroupsummary)> |  | A list of Timestream for InfluxDB DB parameter group summaries. |
| `nextToken` | string | length 1.. | Token from a previous call of the operation. When this value is provided, the service returns results from where the previous response left off. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- A list of tags applied to the resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.ListTagsForResource`
- CLI: `aws timestream-influxdb list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the tagged resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length ..200 | A list of tags used to categorize and track resources. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RebootDbCluster`

- Reboots a Timestream for InfluxDB cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.RebootDbCluster`
- CLI: `aws timestream-influxdb reboot-db-cluster`
- boto3: `reboot_db_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:RebootDbCluster`, `timestream-influxdb:RebootDbInstance`
- Idempotent

Request (`RebootDbClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbClusterId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster to reboot. |
| `instanceIds` | list<string> | no | length 0..3 | A list of service-generated unique DB Instance Ids belonging to the DB Cluster to reboot. |

Response (`RebootDbClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbClusterStatus` | [ClusterStatus](shapes-1.md#clusterstatus) |  | The status of the DB Cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RebootDbInstance`

- Reboots a Timestream for InfluxDB instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.RebootDbInstance`
- CLI: `aws timestream-influxdb reboot-db-instance`
- boto3: `reboot_db_instance` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:RebootDbInstance`
- Idempotent

Request (`RebootDbInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB instance to reboot. |

Response (`RebootDbInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-supplied name that uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) |  | The status of the DB instance. |
| `endpoint` | string |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) |  | Specifies whether the Timestream for InfluxDB is deployed as Single-AZ or with a MultiAZ Standby for High availability. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB instance. |
| `publiclyAccessible` | boolean |  | Indicates if the DB instance has a public IP to facilitate access. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB instance. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group assigned to your DB instance. |
| `availabilityZone` | string |  | The Availability Zone in which the DB instance resides. |
| `secondaryAvailabilityZone` | string |  | The Availability Zone in which the standby instance is located when deploying with a MultiAZ standby instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Specifies the DbCluster to which this DbInstance belongs to. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) |  | Specifies the DbInstance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | length 1..4 | Specifies the DbInstance's roles in the cluster. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB instance. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB instance. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB instance. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations for the DB instance. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the DB instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreFromDbBackup`

- Restores a Timestream for InfluxDB resource from a backup. By default, a new resource is created. You can optionally restore to the same resource using the REPLACE_EXISTING restore mode.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.RestoreFromDbBackup`
- CLI: `aws timestream-influxdb restore-from-db-backup`
- boto3: `restore_from_db_backup` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:RestoreFromDbBackup`
- Idempotent

Request (`RestoreFromDbBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the new resource to create from the restore. If restoring to an existing resource, the name must match the existing resource name. |
| `dbBackupId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the backup to restore from. |
| `restoreToTime` | timestamp | no |  | The point in time to restore to, for continuous backups. Must be within the backup's retention window. |
| `restoreMode` | [RestoreMode](shapes-1.md#restoremode) | no |  | Specifies whether to restore to a new resource or replace the existing resource. Valid values are NEW_RESOURCE (default) and REPLACE_EXISTING. |
| `vpcSubnetIds` | list<string> | no | length 1..6 | A list of VPC subnet IDs for the restored resource. If not specified, the restored resource uses the same subnets as the backup. |
| `vpcSecurityGroupIds` | list<string> | no | length 1..5 | A list of VPC security group IDs for the restored resource. If not specified, the restored resource uses the same security groups as the backup. |
| `publiclyAccessible` | boolean | no |  | Specifies whether the restored resource is publicly accessible. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) | no |  | Configuration for sending InfluxDB engine logs to the specified S3 bucket for the restored resource. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) | no |  | The maintenance schedule for the restored resource. |
| `tags` | map<string, string> | no | length 1..200 | A list of key-value pairs to associate with the restored resource. |
| `port` | integer | no | range 1024..65535 | The port number on which the restored InfluxDB resource accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies the network type of the restored resource. Valid values are IPV4 and DUAL. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) | no |  | Specifies the deployment type of the restored resource. Valid values are SINGLE_AZ, WITH_MULTIAZ_STANDBY, and MULTI_NODE_READ_REPLICAS. |
| `dbBackupConfigurations` | list<[DbBackupConfiguration](shapes-1.md#dbbackupconfiguration)> | no | length 1..4 | A list of backup configurations to apply to the restored resource. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key identifier to use for encryption of the restored resource. Can be a key ID, key ARN, alias name, or alias ARN. |

Response (`RestoreFromDbBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `restoredDbResourceId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the restored DB resource. |
| `restoreStatus` | [RestoreStatus](shapes-1.md#restorestatus) |  | The status of the restore operation. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) |  | The type of the restored resource. Valid values are DB_INSTANCE and DB_CLUSTER. |
| `engineType` | [EngineType](shapes-1.md#enginetype) |  | The engine type of the restored resource. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) |  | The deployment type of the restored resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags are composed of a Key/Value pairs. You can use tags to categorize and track your Timestream for InfluxDB resources.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.TagResource`
- CLI: `aws timestream-influxdb tag-resource`
- boto3: `tag_resource` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the tagged resource. |
| `tags` | map<string, string> | yes | length 1..200 | A list of tags used to categorize and track resources. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `UntagResource`

- Removes the tag from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.UntagResource`
- CLI: `aws timestream-influxdb untag-resource`
- boto3: `untag_resource` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the tagged resource. |
| `tagKeys` | list<string> | yes | length 1..200 | The keys used to identify the tags. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDbCluster`

- Updates a Timestream for InfluxDB cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.UpdateDbCluster`
- CLI: `aws timestream-influxdb update-db-cluster`
- boto3: `update_db_cluster` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:UpdateDbCluster`, `timestream-influxdb:UpdateDbInstance`
- Idempotent

Request (`UpdateDbClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbClusterId` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster to update. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) | no |  | The log delivery configuration to apply to the DB cluster. |
| `dbParameterGroupIdentifier` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | Update the DB cluster to use the specified DB parameter group. |
| `port` | integer | no | range 1024..65535 | Update the DB cluster to use the specified port. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | Update the DB cluster to use the specified DB instance Type.<br>You can't specify both dbInstanceType and deploymentConfiguration in the same request. When you use deploymentConfiguration, the instance type is specified per node group. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | no |  | The updated compute topology for the cluster, defined as a set of node groups. Use deploymentConfiguration to change the cluster's topology or scale its compute in a single call. You can't specify both deploymentConfiguration and dbInstanceType in the same request. When you provide a deployment configuration, Timestream for InfluxDB ignores any node-count parameters in the associated DB parameter group. |
| `failoverMode` | [FailoverMode](shapes-1.md#failovermode) | no |  | Update the DB cluster's failover behavior. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) | no |  | Specifies the maintenance schedule for the DB cluster, including the preferred maintenance window and timezone. |
| `dbBackupConfigurations` | list<[DbBackupConfiguration](shapes-1.md#dbbackupconfiguration)> | no | length 1..4 | A list of backup configurations to update for the DB cluster. |

Response (`UpdateDbClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbClusterStatus` | [ClusterStatus](shapes-1.md#clusterstatus) |  | The status of the DB cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDbInstance`

- Updates a Timestream for InfluxDB DB instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonTimestreamInfluxDB.UpdateDbInstance`
- CLI: `aws timestream-influxdb update-db-instance`
- boto3: `update_db_instance` (client `timestream-influxdb`)
- IAM actions: `timestream-influxdb:UpdateDbInstance`
- Idempotent

Request (`UpdateDbInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) | no |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `dbParameterGroupIdentifier` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group to assign to your DB instance. DB parameter groups specify how the database is configured. For example, DB parameter groups can specify the limit for query concurrency. |
| `port` | integer | no | range 1024..65535 | The port number on which InfluxDB accepts connections.<br>If you change the Port value, your database restarts immediately.<br>Valid Values: 1024-65535<br>Default: 8086<br>Constraints: The value can't be 2375-2376, 7788-7799, 8090, or 51678-51680 |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | The Timestream for InfluxDB DB instance type to run InfluxDB on. |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | Specifies whether the DB instance will be deployed as a standalone instance or with a Multi-AZ standby for high availability. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | no | range 20..15360 | The amount of storage to allocate for your DB storage type (in gibibytes). |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) | no |  | Specifies the maintenance schedule for the DB instance, including the preferred maintenance window and timezone. |
| `dbBackupConfigurations` | list<[DbBackupConfiguration](shapes-1.md#dbbackupconfiguration)> | no | length 1..4 | A list of backup configurations to update for the DB instance. |

Response (`UpdateDbInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | This customer-supplied name uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) |  | The status of the DB instance. |
| `endpoint` | string |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) |  | The Timestream for InfluxDB instance type that InfluxDB runs on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) |  | Specifies whether the Timestream for InfluxDB is deployed as Single-AZ or with a MultiAZ Standby for High availability. |
| `vpcSubnetIds` | list<string> | length 1..6 | A list of VPC subnet IDs associated with the DB instance. |
| `publiclyAccessible` | boolean |  | Indicates if the DB instance has a public IP to facilitate access. |
| `vpcSecurityGroupIds` | list<string> | length 1..5 | A list of VPC security group IDs associated with the DB instance. |
| `dbParameterGroupIdentifier` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | The id of the DB parameter group assigned to your DB instance. |
| `availabilityZone` | string |  | The Availability Zone in which the DB instance resides. |
| `secondaryAvailabilityZone` | string |  | The Availability Zone in which the standby instance is located when deploying with a MultiAZ standby instance. |
| `logDeliveryConfiguration` | [LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration) |  | Configuration for sending InfluxDB engine logs to send to specified S3 bucket. |
| `influxAuthParametersSecretArn` | string |  | The Amazon Resource Name (ARN) of the Secrets Manager secret containing the initial InfluxDB authorization parameters. The secret value is a JSON formatted key-value pair holding InfluxDB authorization values: organization, bucket, username, and password. |
| `dbClusterId` | string | length 3..64; pattern `^[a-zA-Z0-9]+$` | Specifies the DbCluster to which this DbInstance belongs to. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) |  | Specifies the DbInstance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | length 1..4 | Specifies the DbInstance's roles in the cluster. |
| `maintenanceSchedule` | [MaintenanceSchedule](shapes-1.md#maintenanceschedule) |  | The maintenance schedule for the DB instance. |
| `lastMaintenanceTime` | timestamp |  | The timestamp of the last completed maintenance operation on the DB instance. |
| `nextMaintenanceTime` | timestamp |  | The timestamp of the next scheduled maintenance operation on the DB instance. |
| `dbBackupConfigurations` | list<[DbBackupConfigurationOutput](shapes-1.md#dbbackupconfigurationoutput)> |  | The backup configurations for the DB instance. |
| `kmsKeyId` | string | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the DB instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `CreateDbBackup`: `clusterConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28").
- Deprecated: output members of the operation `DeleteDbBackup`: `clusterConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28").
- Deprecated: output members of the operation `GetDbBackup`: `clusterConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28").
- Deprecated: output members of the operation `GetDbCluster`: `clusterConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream-influxdb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/timestream-influxdb/2023-01-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/timestream-influxdb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
