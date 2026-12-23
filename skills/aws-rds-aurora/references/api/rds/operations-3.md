---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 3/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteDBInstanceAutomatedBackup`

- Deletes automated backups using the `DbiResourceId` value of the source DB instance or the Amazon Resource Name (ARN) of the automated backups.
- HTTP: `POST /` with `Action=DeleteDBInstanceAutomatedBackup`
- CLI: `aws rds delete-db-instance-automated-backup`
- boto3: `delete_db_instance_automated_backup` (client `rds`)
- IAM actions: `rds:DeleteDBInstanceAutomatedBackup`

Request (`DeleteDBInstanceAutomatedBackupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbiResourceId` | string | no |  | The identifier for the source DB instance, which can't be changed and which is unique to an Amazon Web Services Region. |
| `DBInstanceAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) of the automated backups to delete, for example, `arn:aws:rds:us-east-1:123456789012:auto-backup:ab-L2IJCEXJP7XQ7HOJ4SIEXAMPLE`.<br>This setting doesn't apply to RDS Custom. |

Response (`DeleteDBInstanceAutomatedBackupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBInstanceAutomatedBackup` | [DBInstanceAutomatedBackup](shapes-3.md#dbinstanceautomatedbackup) |  |  |

Errors: [`DBInstanceAutomatedBackupNotFoundFault`](shapes-1.md#dbinstanceautomatedbackupnotfoundfault), [`InvalidDBInstanceAutomatedBackupStateFault`](shapes-2.md#invaliddbinstanceautomatedbackupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBInstanceAutomatedBackup`, lines 17443-17474 of the model file, verbatim): To delete a replicated automated backup from a Region

```json
          {
            "title": "To delete a replicated automated backup from a Region",
            "documentation": "The following example deletes the automated backup with the specified Amazon Resource Name (ARN).",
            "input": {
              "DBInstanceAutomatedBackupsArn": "arn:aws:rds:us-west-2:123456789012:auto-backup:ab-jkib2gfq5rv7replzadausbrktni2bn4example"
            },
            "output": {
              "DBInstanceAutomatedBackup": {
                "DBInstanceArn": "arn:aws:rds:us-east-1:123456789012:db:new-orcl-db",
                "DbiResourceId": "db-JKIB2GFQ5RV7REPLZA4EXAMPLE",
                "Region": "us-east-1",
                "DBInstanceIdentifier": "new-orcl-db",
                "RestoreWindow": {},
                "AllocatedStorage": 20,
                "Status": "deleting",
                "Port": 1521,
                "AvailabilityZone": "us-east-1b",
                "VpcId": "vpc-########",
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

### `DeleteDBParameterGroup`

- Deletes a specified DB parameter group. The DB parameter group to be deleted can't be associated with any DB instances.
- HTTP: `POST /` with `Action=DeleteDBParameterGroup`
- CLI: `aws rds delete-db-parameter-group`
- boto3: `delete_db_parameter_group` (client `rds`)
- IAM actions: `rds:DeleteDBParameterGroup`

Request (`DeleteDBParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupName` | string | yes |  | The name of the DB parameter group.<br>Constraints:<br>- Must be the name of an existing DB parameter group<br>- You can't delete a default DB parameter group<br>- Can't be associated with any DB instances |

Response: none

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault), [`InvalidDBParameterGroupStateFault`](shapes-2.md#invaliddbparametergroupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBParameterGroup`, lines 14777-14783 of the model file, verbatim): To delete a DB parameter group

```json
          {
            "title": "To delete a DB parameter group",
            "documentation": "The following example deletes a DB parameter group.",
            "input": {
              "DBParameterGroupName": "mydbparametergroup"
            }
          }
```

### `DeleteDBProxy`

- Deletes an existing DB proxy.
- HTTP: `POST /` with `Action=DeleteDBProxy`
- CLI: `aws rds delete-db-proxy`
- boto3: `delete_db_proxy` (client `rds`)
- IAM actions: `rds:DeleteDBProxy`

Request (`DeleteDBProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy to delete. |

Response (`DeleteDBProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxy` | [DBProxy](shapes-3.md#dbproxy) |  | The data structure representing the details of the DB proxy that you delete. |

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `DeleteDBProxyEndpoint`

- Deletes a `DBProxyEndpoint`. Doing so removes the ability to access the DB proxy using the endpoint that you defined. The endpoint that you delete might have provided capabilities such as read/write or read-only operations, or using a different VPC than the DB proxy's default VPC.
- HTTP: `POST /` with `Action=DeleteDBProxyEndpoint`
- CLI: `aws rds delete-db-proxy-endpoint`
- boto3: `delete_db_proxy_endpoint` (client `rds`)
- IAM actions: `rds:DeleteDBProxyEndpoint`

Request (`DeleteDBProxyEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyEndpointName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB proxy endpoint to delete. |

Response (`DeleteDBProxyEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBProxyEndpoint` | [DBProxyEndpoint](shapes-1.md#dbproxyendpoint) |  | The data structure representing the details of the DB proxy endpoint that you delete. |

Errors: [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`InvalidDBProxyEndpointStateFault`](shapes-2.md#invaliddbproxyendpointstatefault)

### `DeleteDBSecurityGroup`

- Deletes a DB security group.<br>The specified DB security group must not be associated with any DB instances.<br>Note:<br>EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 User Guide, the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/), and [Moving a DB instance not in a VPC into a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DeleteDBSecurityGroup`
- CLI: `aws rds delete-db-security-group`
- boto3: `delete_db_security_group` (client `rds`)
- IAM actions: `rds:DeleteDBSecurityGroup`

Request (`DeleteDBSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSecurityGroupName` | string | yes |  | The name of the DB security group to delete.<br>Note:<br>You can't delete the default DB security group.<br>Constraints:<br>- Must be 1 to 255 letters, numbers, or hyphens.<br>- First character must be a letter<br>- Can't end with a hyphen or contain two consecutive hyphens<br>- Must not be "Default" |

Response: none

Errors: [`DBSecurityGroupNotFoundFault`](shapes-1.md#dbsecuritygroupnotfoundfault), [`InvalidDBSecurityGroupStateFault`](shapes-2.md#invaliddbsecuritygroupstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBSecurityGroup`, lines 14923-14929 of the model file, verbatim): To delete a DB security group

```json
          {
            "title": "To delete a DB security group",
            "documentation": "The following example deletes a DB security group.",
            "input": {
              "DBSecurityGroupName": "mysecgroup"
            }
          }
```

### `DeleteDBShardGroup`

- Deletes an Aurora Limitless Database DB shard group.
- HTTP: `POST /` with `Action=DeleteDBShardGroup`
- CLI: `aws rds delete-db-shard-group`
- boto3: `delete_db_shard_group` (client `rds`)
- IAM actions: `rds:DeleteDBShardGroup`

Request (`DeleteDBShardGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupIdentifier` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group to delete. |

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

Errors: [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBShardGroupStateFault`](shapes-2.md#invaliddbshardgroupstatefault)

### `DeleteDBSnapshot`

- Deletes a DB snapshot. If the snapshot is being copied, the copy operation is terminated.<br>Note:<br>The DB snapshot must be in the `available` state to be deleted.
- HTTP: `POST /` with `Action=DeleteDBSnapshot`
- CLI: `aws rds delete-db-snapshot`
- boto3: `delete_db_snapshot` (client `rds`)
- IAM actions: `rds:DeleteDBSnapshot`

Request (`DeleteDBSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | yes |  | The DB snapshot identifier.<br>Constraints: Must be the name of an existing DB snapshot in the `available` state. |

Response (`DeleteDBSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBSnapshot` | [DBSnapshot](shapes-3.md#dbsnapshot) |  |  |

Errors: [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`InvalidDBSnapshotStateFault`](shapes-2.md#invaliddbsnapshotstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBSnapshot`, lines 17806-17840 of the model file, verbatim): To delete a DB snapshot

```json
          {
            "title": "To delete a DB snapshot",
            "documentation": "The following example deletes the specified DB snapshot.",
            "input": {
              "DBSnapshotIdentifier": "mydbsnapshot"
            },
            "output": {
              "DBSnapshot": {
                "DBSnapshotIdentifier": "mydbsnapshot",
                "DBInstanceIdentifier": "database-mysql",
                "SnapshotCreateTime": "2019-06-18T22:08:40.702Z",
                "Engine": "mysql",
                "AllocatedStorage": 100,
                "Status": "deleted",
                "Port": 3306,
                "AvailabilityZone": "us-east-1b",
                "VpcId": "vpc-6594f31c",
                "InstanceCreateTime": "2019-04-30T15:45:53.663Z",
                "MasterUsername": "admin",
                "EngineVersion": "5.6.40",
                "LicenseModel": "general-public-license",
                "SnapshotType": "manual",
                "Iops": 1000,
                "OptionGroupName": "default:mysql-5-6",
                "PercentProgress": 100,
                "StorageType": "io1",
                "Encrypted": true,
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/AKIAIOSFODNN7EXAMPLE",
                "DBSnapshotArn": "arn:aws:rds:us-east-1:123456789012:snapshot:mydbsnapshot",
                "IAMDatabaseAuthenticationEnabled": false,
                "ProcessorFeatures": [],
                "DbiResourceId": "db-AKIAIOSFODNN7EXAMPLE"
              }
            }
          }
```

### `DeleteDBSubnetGroup`

- Deletes a DB subnet group.<br>Note:<br>The specified database subnet group must not be associated with any DB instances.
- HTTP: `POST /` with `Action=DeleteDBSubnetGroup`
- CLI: `aws rds delete-db-subnet-group`
- boto3: `delete_db_subnet_group` (client `rds`)
- IAM actions: `rds:DeleteDBSubnetGroup`

Request (`DeleteDBSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | yes |  | The name of the database subnet group to delete.<br>Note:<br>You can't delete the default subnet group.<br>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.<br>Example: `mydbsubnetgroup` |

Response: none

Errors: [`DBSubnetGroupNotFoundFault`](shapes-1.md#dbsubnetgroupnotfoundfault), [`InvalidDBSubnetGroupStateFault`](shapes-2.md#invaliddbsubnetgroupstatefault), [`InvalidDBSubnetStateFault`](shapes-2.md#invaliddbsubnetstatefault)

Example from the model (`smithy.api#examples` of `DeleteDBSubnetGroup`, lines 15096-15102 of the model file, verbatim): To delete a DB subnet group

```json
          {
            "title": "To delete a DB subnet group",
            "documentation": "The following example deletes the DB subnet group called mysubnetgroup.",
            "input": {
              "DBSubnetGroupName": "mysubnetgroup"
            }
          }
```

### `DeleteEventSubscription`

- Deletes an RDS event notification subscription.
- HTTP: `POST /` with `Action=DeleteEventSubscription`
- CLI: `aws rds delete-event-subscription`
- boto3: `delete_event_subscription` (client `rds`)
- IAM actions: `rds:DeleteEventSubscription`

Request (`DeleteEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the RDS event notification subscription you want to delete. |

Response (`DeleteEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  |  |

Errors: [`InvalidEventSubscriptionStateFault`](shapes-2.md#invalideventsubscriptionstatefault), [`SubscriptionNotFoundFault`](shapes-3.md#subscriptionnotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteEventSubscription`, lines 15142-15167 of the model file, verbatim): To delete an event subscription

```json
          {
            "title": "To delete an event subscription",
            "documentation": "The following example deletes the specified event subscription.",
            "input": {
              "SubscriptionName": "my-instance-events"
            },
            "output": {
              "EventSubscription": {
                "EventSubscriptionArn": "arn:aws:rds:us-east-1:123456789012:es:my-instance-events",
                "CustomerAwsId": "123456789012",
                "Enabled": false,
                "SourceIdsList": [
                  "test-instance"
                ],
                "SourceType": "db-instance",
                "EventCategoriesList": [
                  "backup",
                  "recovery"
                ],
                "SubscriptionCreationTime": "2018-07-31 23:22:01.893",
                "CustSubscriptionId": "my-instance-events",
                "SnsTopicArn": "arn:aws:sns:us-east-1:123456789012:interesting-events",
                "Status": "deleting"
              }
            }
          }
```

### `DeleteGlobalCluster`

- Deletes a global database cluster. The primary and secondary clusters must already be detached or destroyed first.<br>Note:<br>This action only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=DeleteGlobalCluster`
- CLI: `aws rds delete-global-cluster`
- boto3: `delete_global_cluster` (client `rds`)
- IAM actions: `rds:DeleteGlobalCluster`

Request (`DeleteGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The cluster identifier of the global database cluster being deleted. |

Response (`DeleteGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault)

Example from the model (`smithy.api#examples` of `DeleteGlobalCluster`, lines 15218-15237 of the model file, verbatim): To delete a global DB cluster

```json
          {
            "title": "To delete a global DB cluster",
            "documentation": "The following example deletes an Aurora MySQL-compatible global DB cluster.",
            "input": {
              "GlobalClusterIdentifier": "myglobalcluster"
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
                "DeletionProtection": false,
                "GlobalClusterMembers": []
              }
            }
          }
```

### `DeleteIntegration`

- Deletes a zero-ETL integration with Amazon Redshift.
- HTTP: `POST /` with `Action=DeleteIntegration`
- CLI: `aws rds delete-integration`
- boto3: `delete_integration` (client `rds`)
- IAM actions: `rds:DeleteIntegration`

Request (`DeleteIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_:\-\/]+$` | The unique identifier of the integration. |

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

Example from the model (`smithy.api#examples` of `DeleteIntegration`, lines 18168-18184 of the model file, verbatim): To delete a zero-ETL integration

```json
          {
            "title": "To delete a zero-ETL integration",
            "documentation": "The following example deletes a zero-ETL integration with Amazon Redshift.",
            "input": {
              "IntegrationIdentifier": "5b9f3d79-7392-4a3e-896c-58eaa1b53231"
            },
            "output": {
              "SourceArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-cluster",
              "IntegrationName": "my-integration",
              "IntegrationArn": "arn:aws:rds:us-east-1:123456789012:integration:5b9f3d79-7392-4a3e-896c-58eaa1b53231",
              "TargetArn": "arn:aws:redshift-serverless:us-east-1:123456789012:namespace/62c70612-0302-4db7-8414-b5e3e049f0d8",
              "Tags": [],
              "CreateTime": "2023-12-28T17:20:20.629Z",
              "KMSKeyId": "arn:aws:kms:us-east-1:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
              "Status": "deleting"
            }
          }
```

### `DeleteOptionGroup`

- Deletes an existing option group.
- HTTP: `POST /` with `Action=DeleteOptionGroup`
- CLI: `aws rds delete-option-group`
- boto3: `delete_option_group` (client `rds`)
- IAM actions: `rds:DeleteOptionGroup`

Request (`DeleteOptionGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | yes |  | The name of the option group to be deleted.<br>Note:<br>You can't delete default option groups. |

Response: none

Errors: [`InvalidOptionGroupStateFault`](shapes-2.md#invalidoptiongroupstatefault), [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteOptionGroup`, lines 18223-18229 of the model file, verbatim): To delete an option group

```json
          {
            "title": "To delete an option group",
            "documentation": "The following example deletes the specified option group.",
            "input": {
              "OptionGroupName": "myoptiongroup"
            }
          }
```

### `DeleteTenantDatabase`

- Deletes a tenant database from your DB instance. This command only applies to RDS for Oracle container database (CDB) instances.<br>You can't delete a tenant database when it is the only tenant in the DB instance.
- HTTP: `POST /` with `Action=DeleteTenantDatabase`
- CLI: `aws rds delete-tenant-database`
- boto3: `delete_tenant_database` (client `rds`)
- IAM actions: `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteTenantDatabase`

Request (`DeleteTenantDatabaseMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The user-supplied identifier for the DB instance that contains the tenant database that you want to delete. |
| `TenantDBName` | string | yes |  | The user-supplied name of the tenant database that you want to remove from your DB instance. Amazon RDS deletes the tenant database with this name. This parameter isn’t case-sensitive. |
| `SkipFinalSnapshot` | boolean | no |  | Specifies whether to skip the creation of a final DB snapshot before removing the tenant database from your DB instance. If you enable this parameter, RDS doesn't create a DB snapshot. If you don't enable this parameter, RDS creates a DB snapshot before it deletes the tenant database. By default, RDS doesn't skip the final snapshot. If you don't enable this parameter, you must specify the `FinalDBSnapshotIdentifier` parameter. |
| `FinalDBSnapshotIdentifier` | string | no |  | The `DBSnapshotIdentifier` of the new `DBSnapshot` created when the `SkipFinalSnapshot` parameter is disabled.<br>Note:<br>If you enable this parameter and also enable `SkipFinalShapshot`, the command results in an error. |

Response (`DeleteTenantDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TenantDatabase` | [TenantDatabase](shapes-3.md#tenantdatabase) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBSnapshotAlreadyExistsFault`](shapes-1.md#dbsnapshotalreadyexistsfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`TenantDatabaseNotFoundFault`](shapes-3.md#tenantdatabasenotfoundfault)

### `DeregisterDBProxyTargets`

- Remove the association between one or more `DBProxyTarget` data structures and a `DBProxyTargetGroup`.
- HTTP: `POST /` with `Action=DeregisterDBProxyTargets`
- CLI: `aws rds deregister-db-proxy-targets`
- boto3: `deregister_db_proxy_targets` (client `rds`)
- IAM actions: `rds:DeregisterDBProxyTargets`

Request (`DeregisterDBProxyTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | yes | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxy` that is associated with the `DBProxyTargetGroup`. |
| `TargetGroupName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the `DBProxyTargetGroup`. |
| `DBInstanceIdentifiers` | list<string> | no |  | One or more DB instance identifiers. |
| `DBClusterIdentifiers` | list<string> | no |  | One or more DB cluster identifiers. |

Response (`DeregisterDBProxyTargetsResponse`):

(no members)

Errors: [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`DBProxyTargetNotFoundFault`](shapes-1.md#dbproxytargetnotfoundfault), [`InvalidDBProxyStateFault`](shapes-2.md#invaliddbproxystatefault)

### `DescribeAccountAttributes`

- Lists all of the attributes for a customer account. The attributes include Amazon RDS quotas for the account, such as the number of DB instances allowed. The description for a quota includes the quota name, current usage toward that quota, and the quota's maximum value.<br>This command doesn't take any parameters.
- HTTP: `POST /` with `Action=DescribeAccountAttributes`
- CLI: `aws rds describe-account-attributes`
- boto3: `describe_account_attributes` (client `rds`)
- IAM actions: `rds:DescribeAccountAttributes`

Request (`DescribeAccountAttributesMessage`):

(no members)

Response (`AccountAttributesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountQuotas` | list<[AccountQuota](shapes-1.md#accountquota)> |  | A list of `AccountQuota` objects. Within this list, each quota has a name, a count of usage toward the quota maximum, and a maximum value for the quota. |

Example from the model (`smithy.api#examples` of `DescribeAccountAttributes`, lines 15523-15605 of the model file, verbatim): To describe account attributes

```json
          {
            "title": "To describe account attributes",
            "documentation": "The following example retrieves the attributes for the current AWS account.",
            "output": {
              "AccountQuotas": [
                {
                  "Max": 40,
                  "Used": 4,
                  "AccountQuotaName": "DBInstances"
                },
                {
                  "Max": 40,
                  "Used": 0,
                  "AccountQuotaName": "ReservedDBInstances"
                },
                {
                  "Max": 100000,
                  "Used": 40,
                  "AccountQuotaName": "AllocatedStorage"
                },
                {
                  "Max": 25,
                  "Used": 0,
                  "AccountQuotaName": "DBSecurityGroups"
                },
                {
                  "Max": 20,
                  "Used": 0,
                  "AccountQuotaName": "AuthorizationsPerDBSecurityGroup"
                },
                {
                  "Max": 50,
                  "Used": 1,
                  "AccountQuotaName": "DBParameterGroups"
                },
                {
                  "Max": 100,
                  "Used": 3,
                  "AccountQuotaName": "ManualSnapshots"
                },
                {
                  "Max": 20,
                  "Used": 0,
                  "AccountQuotaName": "EventSubscriptions"
                },
                {
                  "Max": 50,
                  "Used": 1,
                  "AccountQuotaName": "DBSubnetGroups"
                },
                {
                  "Max": 20,
                  "Used": 1,
                  "AccountQuotaName": "OptionGroups"
                },
                {
                  "Max": 20,
                  "Used": 6,
                  "AccountQuotaName": "SubnetsPerDBSubnetGroup"
                },
                {
                  "Max": 5,
                  "Used": 0,
                  "AccountQuotaName": "ReadReplicasPerMaster"
                },
                {
                  "Max": 40,
                  "Used": 1,
                  "AccountQuotaName": "DBClusters"
                },
                {
                  "Max": 50,
                  "Used": 0,
                  "AccountQuotaName": "DBClusterParameterGroups"
                },
                {
                  "Max": 5,
                  "Used": 0,
                  "AccountQuotaName": "DBClusterRoles"
                }
              ]
            }
          }
```

### `DescribeBlueGreenDeployments`

- Describes one or more blue/green deployments.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=DescribeBlueGreenDeployments`
- CLI: `aws rds describe-blue-green-deployments`
- boto3: `describe_blue_green_deployments` (client `rds`)
- IAM actions: `rds:DescribeBlueGreenDeployments`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `BlueGreenDeployments`, pageSize `MaxRecords`

Request (`DescribeBlueGreenDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenDeploymentIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The blue/green deployment identifier. If you specify this parameter, the response only includes information about the specific blue/green deployment. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match an existing blue/green deployment identifier. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more blue/green deployments to describe.<br>Valid Values:<br>- `blue-green-deployment-identifier` - Accepts system-generated identifiers for blue/green deployments. The results list only includes information about the blue/green deployments with the specified identifiers.<br>- `blue-green-deployment-name` - Accepts user-supplied names for blue/green deployments. The results list only includes information about the blue/green deployments with the specified names.<br>- `source` - Accepts source databases for a blue/green deployment. The results list only includes information about the blue/green deployments with the specified source databases.<br>- `target` - Accepts target databases for a blue/green deployment. The results list only includes information about the blue/green deployments with the specified target databases. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeBlueGreenDeployments` request. If you specify this parameter, the response only includes records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints:<br>- Must be a minimum of 20.<br>- Can't exceed 100. |

Response (`DescribeBlueGreenDeploymentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueGreenDeployments` | list<[BlueGreenDeployment](shapes-3.md#bluegreendeployment)> |  | A list of blue/green deployments in the current account and Amazon Web Services Region. |
| `Marker` | string |  | A pagination token that can be used in a later `DescribeBlueGreenDeployments` request. |

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeBlueGreenDeployments`, lines 15633-15691 of the model file, verbatim): To describe a blue/green deployment of an RDS DB instance after creation completes

```json
          {
            "title": "To describe a blue/green deployment of an RDS DB instance after creation completes",
            "documentation": "The following example retrieves the details of a blue/green deployment after creation completes.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake"
            },
            "output": {
              "BlueGreenDeployments": [
                {
                  "BlueGreenDeploymentIdentifier": "bgd-v53303651eexfake",
                  "BlueGreenDeploymentName": "bgd-cli-test-instance",
                  "Source": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                  "Target": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-rkfbpe",
                  "SwitchoverDetails": [
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-green-rkfbpe",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-1-green-j382ha",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-2-green-ejv4ao",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-db-instance-replica-3-green-vlpz3t",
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
                  "Status": "AVAILABLE",
                  "CreateTime": "2022-02-25T21:18:51.183Z"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeBlueGreenDeployments`, lines 15692-15760 of the model file, verbatim): To describe a blue/green deployment for an Aurora MySQL DB cluster

```json
          {
            "title": "To describe a blue/green deployment for an Aurora MySQL DB cluster",
            "documentation": "The following example retrieves the details of a blue/green deployment.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake"
            },
            "output": {
              "BlueGreenDeployments": [
                {
                  "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
                  "BlueGreenDeploymentName": "my-blue-green-deployment",
                  "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                  "Target": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3rnukl",
                  "SwitchoverDetails": [
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-green-3rnukl",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1-green-gpmaxf",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2-green-j2oajq",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3-green-mkxies",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint-green-4sqjrq",
                      "Status": "AVAILABLE"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint-green-gwwzlg",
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
                  "Status": "AVAILABLE",
                  "CreateTime": "2022-02-25T21:12:00.288Z"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeBlueGreenDeployments`, lines 15761-15829 of the model file, verbatim): To describe a blue/green deployment for an Aurora MySQL cluster after switchover

```json
          {
            "title": "To describe a blue/green deployment for an Aurora MySQL cluster after switchover",
            "documentation": "The following example retrieves the details about a blue/green deployment after the green environment is promoted to be the production environment.",
            "input": {
              "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake"
            },
            "output": {
              "BlueGreenDeployments": [
                {
                  "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
                  "BlueGreenDeploymentName": "my-blue-green-deployment",
                  "Source": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-old1",
                  "Target": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                  "SwitchoverDetails": [
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-mysql-cluster",
                      "Status": "SWITCHOVER_COMPLETED"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-1",
                      "Status": "SWITCHOVER_COMPLETED"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-2",
                      "Status": "SWITCHOVER_COMPLETED"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:db:my-aurora-mysql-cluster-3",
                      "Status": "SWITCHOVER_COMPLETED"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                      "Status": "SWITCHOVER_COMPLETED"
                    },
                    {
                      "SourceMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint-old1",
                      "TargetMember": "arn:aws:rds:us-east-1:123456789012:cluster-endpoint:my-reader-endpoint",
                      "Status": "SWITCHOVER_COMPLETED"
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
                  "Status": "SWITCHOVER_COMPLETED",
                  "CreateTime": "2022-02-25T22:38:49.522Z"
                }
              ]
            }
          }
```

### `DescribeCertificates`

- Lists the set of certificate authority (CA) certificates provided by Amazon RDS for this Amazon Web Services account.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=DescribeCertificates`
- CLI: `aws rds describe-certificates`
- boto3: `describe_certificates` (client `rds`)
- IAM actions: `rds:DescribeCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Certificates`, pageSize `MaxRecords`

Request (`DescribeCertificatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | The user-supplied certificate identifier. If this parameter is specified, information for only the identified certificate is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match an existing CertificateIdentifier. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeCertificates` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CertificateMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DefaultCertificateForNewLaunches` | string |  | The default root CA for new databases created by your Amazon Web Services account. This is either the root CA override set on your Amazon Web Services account or the system default CA for the Region if no override exists. To override the default CA, use the `ModifyCertificates` operation. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> |  | The list of `Certificate` objects for the Amazon Web Services account. |
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeCertificates` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |

Errors: [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeCertificates`, lines 15907-15951 of the model file, verbatim): To describe certificates

```json
          {
            "title": "To describe certificates",
            "documentation": "The following example retrieves the details of the certificate associated with the user's default region.",
            "output": {
              "Certificates": [
                {
                  "CertificateIdentifier": "rds-ca-ecc384-g1",
                  "CertificateType": "CA",
                  "Thumbprint": "24a97b91cbe86911190576c35c36aab4fEXAMPLE",
                  "ValidFrom": "2021-05-25T22:41:55Z",
                  "ValidTill": "2121-05-25T23:41:55Z",
                  "CertificateArn": "arn:aws:rds:us-east-1::cert:rds-ca-ecc384-g1",
                  "CustomerOverride": false
                },
                {
                  "CertificateIdentifier": "rds-ca-rsa4096-g1",
                  "CertificateType": "CA",
                  "Thumbprint": "9da6fa7fd2ec09c569a400d876b01b0c1EXAMPLE",
                  "ValidFrom": "2021-05-25T22:38:35Z",
                  "ValidTill": "2121-05-25T23:38:35Z",
                  "CertificateArn": "arn:aws:rds:us-east-1::cert:rds-ca-rsa4096-g1",
                  "CustomerOverride": false
                },
                {
                  "CertificateIdentifier": "rds-ca-rsa2048-g1",
                  "CertificateType": "CA",
                  "Thumbprint": "2fa77ef894d983ba9d37ad699c84ab0f6EXAMPLE",
                  "ValidFrom": "2021-05-25T22:34:57Z",
                  "ValidTill": "2061-05-25T23:34:57Z",
                  "CertificateArn": "arn:aws:rds:us-east-1::cert:rds-ca-rsa2048-g1",
                  "CustomerOverride": true,
                  "CustomerOverrideValidTill": "2061-05-25T23:34:57Z"
                },
                {
                  "CertificateIdentifier": "rds-ca-2019",
                  "CertificateType": "CA",
                  "Thumbprint": "f0ed823ed14447bab557fdf3e49274669EXAMPLE",
                  "ValidFrom": "2019-09-19T18:16:53Z",
                  "ValidTill": "2024-08-22T17:08:50Z",
                  "CertificateArn": "arn:aws:rds:us-east-1::cert:rds-ca-2019",
                  "CustomerOverride": false
                }
              ]
            }
          }
```

### `DescribeDBCapacityReservations`

- Describes one or more DB capacity reservations. A DB capacity reservation reserves capacity for Amazon RDS DB instances in one or more Availability Zones.<br>If you don't specify a `DBCapacityReservationIdentifier`, this operation returns information about all DB capacity reservations for your Amazon Web Services account.<br>This operation supports pagination.
- HTTP: `POST /` with `Action=DescribeDBCapacityReservations`
- CLI: `aws rds describe-db-capacity-reservations`
- boto3: `describe_db_capacity_reservations` (client `rds`)
- IAM actions: `rds:DescribeDBCapacityReservations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBCapacityReservations`, pageSize `MaxRecords`

Request (`DescribeDBCapacityReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to describe. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBCapacityReservations` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints:<br>- Must be a minimum of 20.<br>- Can't exceed 100. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies which DB capacity reservations to describe.<br>Supported filters:<br>- `db-capacity-reservation-name` - Accepts DB capacity reservation names. The response includes only the reservations that these names identify. Use this filter to describe several reservations by name in one request.<br>- `state` - Accepts reservation states. The response includes only the reservations in these states.<br>- `engine` - Accepts database engine names. The response includes only the reservations that reserve capacity for these engines.<br>- `db-instance-class` - Accepts DB instance classes. The response includes only the reservations that reserve capacity for these DB instance classes.<br>- `availability-zone` - Accepts Availability Zone names. The response includes only the reservations that cover these Availability Zones.<br>When you specify more than one value for a filter, the response includes the reservations that match any of those values. When you specify more than one filter, the response includes only the reservations that match every filter.<br>Amazon RDS rejects the request when a filter name isn't in this list, or when a filter specifies no values.<br>Note:<br>The `state` filter doesn't accept `expired`. To find an expired reservation, compare `EndDate` against the current date and time. |

Response (`DescribeDBCapacityReservationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCapacityReservations` | list<[DBCapacityReservation](shapes-3.md#dbcapacityreservation)> |  | A list of DB capacity reservations. |
| `Marker` | string |  | A pagination token that you can use in a later `DescribeDBCapacityReservations` request. If this value is returned, more records are available beyond this response. |

Errors: [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBCapacityReservations`, lines 16010-16041 of the model file, verbatim): To describe a DB capacity reservation

```json
          {
            "title": "To describe a DB capacity reservation",
            "documentation": "The following example retrieves the details of the specified DB capacity reservation. The response reports the reserved capacity and the available capacity for each Availability Zone of the reservation.",
            "input": {
              "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a"
            },
            "output": {
              "DBCapacityReservations": [
                {
                  "DBCapacityReservationName": "my-mysql-reservation",
                  "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                  "DBCapacityReservationArn": "arn:aws:rds:us-east-1:123456789012:db-capacity-reservation:dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
                  "DBInstanceClass": "db.m5.large",
                  "Engine": "mysql",
                  "ReservedCapacityPerAvailabilityZone": 2,
                  "AvailableCapacityPerAvailabilityZoneList": [
                    {
                      "AvailabilityZone": "us-east-1a",
                      "AvailableCapacity": 1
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
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeDBCapacityReservations`, lines 16042-16083 of the model file, verbatim): To list DB capacity reservations one page at a time

```json
          {
            "title": "To list DB capacity reservations one page at a time",
            "documentation": "The following example lists the active DB capacity reservations for the AWS account, 20 records at a time. The Marker value comes from the response of the previous DescribeDBCapacityReservations request. Omit Marker for the first request. A Marker is an opaque token. Pass it back without any change, and don't parse it or build one yourself. A Marker expires 24 hours after Amazon RDS issues it. The Marker values in this example are shortened for readability.",
            "input": {
              "Filters": [
                {
                  "Name": "state",
                  "Values": [
                    "active"
                  ]
                }
              ],
              "MaxRecords": 20,
              "Marker": "eyJ2ZXJzaW9uIjoxLCJ0b2tlbkRldGFpbCI6IkFRSUNBSGhWdjlWNG1RM3JLY0xwWjh0Mlh5RjdiTjB3UmpTNXVF..."
            },
            "output": {
              "DBCapacityReservations": [
                {
                  "DBCapacityReservationName": "my-postgres-reservation",
                  "DBCapacityReservationIdentifier": "dbcr-3npv8ck1zt6wq9db4mhx2js7fr5gy0ea",
                  "DBCapacityReservationArn": "arn:aws:rds:us-east-1:123456789012:db-capacity-reservation:dbcr-3npv8ck1zt6wq9db4mhx2js7fr5gy0ea",
                  "DBInstanceClass": "db.r6g.xlarge",
                  "Engine": "postgres",
                  "ReservedCapacityPerAvailabilityZone": 4,
                  "AvailableCapacityPerAvailabilityZoneList": [
                    {
                      "AvailabilityZone": "us-east-1c",
                      "AvailableCapacity": 4
                    },
                    {
                      "AvailabilityZone": "us-east-1d",
                      "AvailableCapacity": 4
                    }
                  ],
                  "State": "active",
                  "CreateDate": "2026-09-08T11:04:07.335Z",
                  "TagList": []
                }
              ],
              "Marker": "eyJ2ZXJzaW9uIjoxLCJ0b2tlbkRldGFpbCI6IkFRSUNBSGkyWnBRN25SeERrVDN2WWJHY0w5c1dtRTB1SmZIYU41..."
            }
          }
```

### `DescribeDBClusterAutomatedBackups`

- Displays backups for both current and deleted DB clusters. For example, use this operation to find details about automated backups for previously deleted clusters. Current clusters are returned for both the `DescribeDBClusterAutomatedBackups` and `DescribeDBClusters` operations.<br>All parameters are optional.
- HTTP: `POST /` with `Action=DescribeDBClusterAutomatedBackups`
- CLI: `aws rds describe-db-cluster-automated-backups`
- boto3: `describe_db_cluster_automated_backups` (client `rds`)
- IAM actions: `rds:DescribeDBClusterAutomatedBackups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterAutomatedBackups`, pageSize `MaxRecords`

Request (`DescribeDBClusterAutomatedBackupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbClusterResourceId` | string | no |  | The resource ID of the DB cluster that is the source of the automated backup. This parameter isn't case-sensitive. |
| `DBClusterIdentifier` | string | no |  | (Optional) The user-supplied DB cluster identifier. If this parameter is specified, it must match the identifier of an existing DB cluster. It returns information from the specific DB cluster's automated backup. This parameter isn't case-sensitive. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies which resources to return based on status.<br>Supported filters are the following:<br>- `status`<br>- `retained` - Automated backups for deleted clusters and after backup replication is stopped.<br>- `db-cluster-id` - Accepts DB cluster identifiers and Amazon Resource Names (ARNs). The results list includes only information about the DB cluster automated backups identified by these ARNs.<br>- `db-cluster-resource-id` - Accepts DB resource identifiers and Amazon Resource Names (ARNs). The results list includes only information about the DB cluster resources identified by these ARNs.<br>Returns all resources by default. The status for each resource is specified in the response. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | The pagination token provided in the previous request. If this parameter is specified the response includes only records beyond the marker, up to `MaxRecords`. |

Response (`DBClusterAutomatedBackupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | The pagination token provided in the previous request. If this parameter is specified the response includes only records beyond the marker, up to `MaxRecords`. |
| `DBClusterAutomatedBackups` | list<[DBClusterAutomatedBackup](shapes-3.md#dbclusterautomatedbackup)> |  | A list of `DBClusterAutomatedBackup` backups. |

Errors: [`DBClusterAutomatedBackupNotFoundFault`](shapes-1.md#dbclusterautomatedbackupnotfoundfault)

### `DescribeDBClusterBacktracks`

- Returns information about backtracks for a DB cluster.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>Note:<br>This action only applies to Aurora MySQL DB clusters.
- HTTP: `POST /` with `Action=DescribeDBClusterBacktracks`
- CLI: `aws rds describe-db-cluster-backtracks`
- boto3: `describe_db_cluster_backtracks` (client `rds`)
- IAM actions: `rds:DescribeDBClusterBacktracks`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterBacktracks`, pageSize `MaxRecords`

Request (`DescribeDBClusterBacktracksMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier of the DB cluster to be described. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Can't end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster1` |
| `BacktrackIdentifier` | string | no |  | If specified, this value is the backtrack identifier of the backtrack to be described.<br>Constraints:<br>- Must contain a valid universally unique identifier (UUID). For more information about UUIDs, see [Universally unique identifier](https://en.wikipedia.org/wiki/Universally_unique_identifier).<br>Example: `123e4567-e89b-12d3-a456-426655440000` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB clusters to describe. Supported filters include the following:<br>- `db-cluster-backtrack-id` - Accepts backtrack identifiers. The results list includes information about only the backtracks identified by these identifiers.<br>- `db-cluster-backtrack-status` - Accepts any of the following backtrack status values:<br>- `applying`<br>- `completed`<br>- `failed`<br>- `pending`<br>The results list includes information about only the backtracks identified by these values. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterBacktracks` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterBacktrackMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token that can be used in a later `DescribeDBClusterBacktracks` request. |
| `DBClusterBacktracks` | list<[DBClusterBacktrack](shapes-1.md#dbclusterbacktrack)> |  | Contains a list of backtracks for the user. |

Errors: [`DBClusterBacktrackNotFoundFault`](shapes-1.md#dbclusterbacktracknotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterBacktracks`, lines 16225-16251 of the model file, verbatim): To describe backtracks for a DB cluster

```json
          {
            "title": "To describe backtracks for a DB cluster",
            "documentation": "The following example retrieves details about the specified DB cluster.",
            "input": {
              "DBClusterIdentifier": "mydbcluster"
            },
            "output": {
              "DBClusterBacktracks": [
                {
                  "DBClusterIdentifier": "mydbcluster",
                  "BacktrackIdentifier": "2f5f5294-0dd2-44c9-9f50-EXAMPLE",
                  "BacktrackTo": "2021-02-12T04:59:22Z",
                  "BacktrackedFrom": "2021-02-12T14:37:31.640Z",
                  "BacktrackRequestCreationTime": "2021-02-12T14:36:18.819Z",
                  "Status": "COMPLETED"
                },
                {
                  "DBClusterIdentifier": "mydbcluster",
                  "BacktrackIdentifier": "3c7a6421-af2a-4ea3-ae95-EXAMPLE",
                  "BacktrackTo": "2021-02-11T22:53:46Z",
                  "BacktrackedFrom": "2021-02-12T00:09:27.006Z",
                  "BacktrackRequestCreationTime": "2021-02-12T00:07:53.487Z",
                  "Status": "COMPLETED"
                }
              ]
            }
          }
```

### `DescribeDBClusterEndpoints`

- Returns information about endpoints for an Amazon Aurora DB cluster.<br>Note:<br>This action only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=DescribeDBClusterEndpoints`
- CLI: `aws rds describe-db-cluster-endpoints`
- boto3: `describe_db_cluster_endpoints` (client `rds`)
- IAM actions: `rds:DescribeDBClusterEndpoints`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterEndpoints`, pageSize `MaxRecords`

Request (`DescribeDBClusterEndpointsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | no |  | The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase string. |
| `DBClusterEndpointIdentifier` | string | no |  | The identifier of the endpoint to describe. This parameter is stored as a lowercase string. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A set of name-value pairs that define which endpoints to include in the output. The filters are specified as name-value pairs, in the format `Name=endpoint_type,Values=endpoint_type1,endpoint_type2,...`. `Name` can be one of: `db-cluster-endpoint-type`, `db-cluster-endpoint-custom-type`, `db-cluster-endpoint-id`, `db-cluster-endpoint-status`. `Values` for the `db-cluster-endpoint-type` filter can be one or more of: `reader`, `writer`, `custom`. `Values` for the `db-cluster-endpoint-custom-type` filter can be one or more of: `reader`, `any`. `Values` for the `db-cluster-endpoint-status` filter can be one or more of: `available`, `creating`, `deleting`, `inactive`, `modifying`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterEndpoints` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterEndpointMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterEndpoints` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterEndpoints` | list<[DBClusterEndpoint](shapes-1.md#dbclusterendpoint)> |  | Contains the details of the endpoints associated with the cluster and matching any filter conditions. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterEndpoints`, lines 16318-16349 of the model file, verbatim): To describe DB cluster endpoints

```json
          {
            "title": "To describe DB cluster endpoints",
            "documentation": "The following example retrieves details for your DB cluster endpoints. The most common kinds of Aurora clusters have two endpoints. One endpoint has type WRITER. You can use this endpoint for all SQL statements. The other endpoint has type READER. You can use this endpoint only for SELECT and other read-only SQL statements.",
            "output": {
              "DBClusterEndpoints": [
                {
                  "DBClusterIdentifier": "my-database-1",
                  "Endpoint": "my-database-1.cluster-cnpexample.us-east-1.rds.amazonaws.com",
                  "Status": "creating",
                  "EndpointType": "WRITER"
                },
                {
                  "DBClusterIdentifier": "my-database-1",
                  "Endpoint": "my-database-1.cluster-ro-cnpexample.us-east-1.rds.amazonaws.com",
                  "Status": "creating",
                  "EndpointType": "READER"
                },
                {
                  "DBClusterIdentifier": "mydbcluster",
                  "Endpoint": "mydbcluster.cluster-cnpexamle.us-east-1.rds.amazonaws.com",
                  "Status": "available",
                  "EndpointType": "WRITER"
                },
                {
                  "DBClusterIdentifier": "mydbcluster",
                  "Endpoint": "mydbcluster.cluster-ro-cnpexample.us-east-1.rds.amazonaws.com",
                  "Status": "available",
                  "EndpointType": "READER"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeDBClusterEndpoints`, lines 16350-16366 of the model file, verbatim): To describe DB cluster endpoints of a single DB cluster

```json
          {
            "title": "To describe DB cluster endpoints of a single DB cluster",
            "documentation": "The following example retrieves details for the DB cluster endpoints of a single specified DB cluster. Aurora Serverless clusters have only a single endpoint with a type of WRITER.",
            "input": {
              "DBClusterIdentifier": "serverless-cluster"
            },
            "output": {
              "DBClusterEndpoints": [
                {
                  "Status": "available",
                  "Endpoint": "serverless-cluster.cluster-cnpexample.us-east-1.rds.amazonaws.com",
                  "DBClusterIdentifier": "serverless-cluster",
                  "EndpointType": "WRITER"
                }
              ]
            }
          }
```

### `DescribeDBClusterParameterGroups`

- Returns a list of `DBClusterParameterGroup` descriptions. If a `DBClusterParameterGroupName` parameter is specified, the list will contain only the description of the specified DB cluster parameter group.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DescribeDBClusterParameterGroups`
- CLI: `aws rds describe-db-cluster-parameter-groups`
- boto3: `describe_db_cluster_parameter_groups` (client `rds`)
- IAM actions: `rds:DescribeDBClusterParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DBClusterParameterGroups`, pageSize `MaxRecords`

Request (`DescribeDBClusterParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | The name of a specific DB cluster parameter group to return details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterParameterGroups` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DBClusterParameterGroups` | list<[DBClusterParameterGroup](shapes-1.md#dbclusterparametergroup)> |  | A list of DB cluster parameter groups. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterParameterGroups`, lines 16430-16467 of the model file, verbatim): To describe DB cluster parameter groups

```json
          {
            "title": "To describe DB cluster parameter groups",
            "documentation": "The following example retrieves details for your DB cluster parameter groups.",
            "output": {
              "DBClusterParameterGroups": [
                {
                  "DBClusterParameterGroupName": "default.aurora-mysql5.7",
                  "DBParameterGroupFamily": "aurora-mysql5.7",
                  "Description": "Default cluster parameter group for aurora-mysql5.7",
                  "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:default.aurora-mysql5.7"
                },
                {
                  "DBClusterParameterGroupName": "default.aurora-postgresql9.6",
                  "DBParameterGroupFamily": "aurora-postgresql9.6",
                  "Description": "Default cluster parameter group for aurora-postgresql9.6",
                  "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:default.aurora-postgresql9.6"
                },
                {
                  "DBClusterParameterGroupName": "default.aurora5.6",
                  "DBParameterGroupFamily": "aurora5.6",
                  "Description": "Default cluster parameter group for aurora5.6",
                  "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:default.aurora5.6"
                },
                {
                  "DBClusterParameterGroupName": "mydbclusterpg",
                  "DBParameterGroupFamily": "aurora-mysql5.7",
                  "Description": "My DB cluster parameter group",
                  "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:mydbclusterpg"
                },
                {
                  "DBClusterParameterGroupName": "mydbclusterpgcopy",
                  "DBParameterGroupFamily": "aurora-mysql5.7",
                  "Description": "Copy of mydbclusterpg parameter group",
                  "DBClusterParameterGroupArn": "arn:aws:rds:us-east-1:123456789012:cluster-pg:mydbclusterpgcopy"
                }
              ]
            }
          }
```

### `DescribeDBClusterParameters`

- Returns the detailed parameter list for a particular DB cluster parameter group.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=DescribeDBClusterParameters`
- CLI: `aws rds describe-db-cluster-parameters`
- boto3: `describe_db_cluster_parameters` (client `rds`)
- IAM actions: `rds:DescribeDBClusterParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeDBClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | yes |  | The name of a specific DB cluster parameter group to return parameter details for.<br>Constraints:<br>- If supplied, must match the name of an existing DBClusterParameterGroup. |
| `Source` | string | no |  | A specific source to return parameters for.<br>Valid Values:<br>- `engine-default`<br>- `system`<br>- `user` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more DB cluster parameters to describe.<br>The only supported filter is `parameter-name`. The results list only includes information about the DB cluster parameters with these names. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeDBClusterParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DBClusterParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> |  | Provides a list of parameters for the DB cluster parameter group. |
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeDBClusterParameters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`DBParameterGroupNotFoundFault`](shapes-1.md#dbparametergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterParameters`, lines 16526-16563 of the model file, verbatim): To describe the parameters in a DB cluster parameter group

```json
          {
            "title": "To describe the parameters in a DB cluster parameter group",
            "documentation": "The following example retrieves details about the parameters in a DB cluster parameter group.",
            "input": {
              "DBClusterParameterGroupName": "mydbclusterpg"
            },
            "output": {
              "Parameters": [
                {
                  "ParameterName": "allow-suspicious-udfs",
                  "Description": "Controls whether user-defined functions that have only an xxx symbol for the main function can be loaded",
                  "Source": "engine-default",
                  "ApplyType": "static",
                  "DataType": "boolean",
                  "AllowedValues": "0,1",
                  "IsModifiable": false,
                  "ApplyMethod": "pending-reboot",
                  "SupportedEngineModes": [
                    "provisioned"
                  ]
                },
                {
                  "ParameterName": "aurora_lab_mode",
                  "ParameterValue": "0",
                  "Description": "Enables new features in the Aurora engine.",
                  "Source": "engine-default",
                  "ApplyType": "static",
                  "DataType": "boolean",
                  "AllowedValues": "0,1",
                  "IsModifiable": true,
                  "ApplyMethod": "pending-reboot",
                  "SupportedEngineModes": [
                    "provisioned"
                  ]
                }
              ]
            }
          }
```

### `DescribeDBClusterSnapshotAttributes`

- Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot.<br>When sharing snapshots with other Amazon Web Services accounts, `DescribeDBClusterSnapshotAttributes` returns the `restore` attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the manual DB cluster snapshot. If `all` is included in the list of values for the `restore` attribute, then the manual DB cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.<br>To add or remove access for an Amazon Web Services account to copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use the `ModifyDBClusterSnapshotAttribute` API action.
- HTTP: `POST /` with `Action=DescribeDBClusterSnapshotAttributes`
- CLI: `aws rds describe-db-cluster-snapshot-attributes`
- boto3: `describe_db_cluster_snapshot_attributes` (client `rds`)
- IAM actions: `rds:DescribeDBClusterSnapshotAttributes`

Request (`DescribeDBClusterSnapshotAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | yes |  | The identifier for the DB cluster snapshot to describe the attributes for. |

Response (`DescribeDBClusterSnapshotAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterSnapshotAttributesResult` | [DBClusterSnapshotAttributesResult](shapes-1.md#dbclustersnapshotattributesresult) |  |  |

Errors: [`DBClusterSnapshotNotFoundFault`](shapes-1.md#dbclustersnapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDBClusterSnapshotAttributes`, lines 16630-16649 of the model file, verbatim): To describe the attribute names and values for a DB cluster snapshot

```json
          {
            "title": "To describe the attribute names and values for a DB cluster snapshot",
            "documentation": "The following example retrieves details of the attribute names and values for the specified DB cluster snapshot.",
            "input": {
              "DBClusterSnapshotIdentifier": "myclustersnapshot"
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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `DeleteDBInstanceAutomatedBackup`, `DeleteDBSnapshot`, `DeleteIntegration`, `DeleteOptionGroup` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
