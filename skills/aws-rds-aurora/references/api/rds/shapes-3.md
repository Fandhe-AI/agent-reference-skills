---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service data types (rds) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rds`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json#L35803-L35816 (shape `Timezone`, lines 35803-35816 of the model file, verbatim):

```json
    "com.amazonaws.rds#Timezone": {
      "type": "structure",
      "members": {
        "TimezoneName": {
          "target": "com.amazonaws.rds#String",
          "traits": {
            "smithy.api#documentation": "<p>The name of the time zone.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A time zone associated with a <code>DBInstance</code> or a <code>DBSnapshot</code>. This data type is an element in the response to the <code>DescribeDBInstances</code>, the <code>DescribeDBSnapshots</code>, and the <code>DescribeDBEngineVersions</code> actions.</p>"
      }
    },
```

## Options / Props

### BlueGreenDeployment

- Kind: structure
- Details about a blue/green deployment.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenDeploymentIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The unique identifier of the blue/green deployment. |
| `BlueGreenDeploymentName` | string | no | length 1..60; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The user-supplied name of the blue/green deployment. |
| `Source` | string | no | length 1..2048; pattern `^arn:[A-Za-z][0-9A-Za-z-:._]*$` | The source database for the blue/green deployment.<br>Before switchover, the source database is the production database in the blue environment. |
| `Target` | string | no | length 1..2048; pattern `^arn:[A-Za-z][0-9A-Za-z-:._]*$` | The target database for the blue/green deployment.<br>Before switchover, the target database is the clone database in the green environment. |
| `SwitchoverDetails` | list<[SwitchoverDetail](shapes-3.md#switchoverdetail)> | no |  | The details about each source and target resource in the blue/green deployment. |
| `Tasks` | list<[BlueGreenDeploymentTask](shapes-1.md#bluegreendeploymenttask)> | no |  | Either tasks to be performed or tasks that have been completed on the target database before switchover. |
| `Status` | string | no |  | The status of the blue/green deployment.<br>Valid Values:<br>- `PROVISIONING` - Resources are being created in the green environment.<br>- `AVAILABLE` - Resources are available in the green environment.<br>- `SWITCHOVER_IN_PROGRESS` - The deployment is being switched from the blue environment to the green environment.<br>- `SWITCHOVER_COMPLETED` - Switchover from the blue environment to the green environment is complete.<br>- `INVALID_CONFIGURATION` - Resources in the green environment are invalid, so switchover isn't possible.<br>- `SWITCHOVER_FAILED` - Switchover was attempted but failed.<br>- `DELETING` - The blue/green deployment is being deleted. |
| `StatusDetails` | string | no |  | Additional information about the status of the blue/green deployment. |
| `CreateTime` | timestamp | no |  | The time when the blue/green deployment was created, in Universal Coordinated Time (UTC). |
| `DeleteTime` | timestamp | no |  | The time when the blue/green deployment was deleted, in Universal Coordinated Time (UTC). |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### BranchAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster already has a branch with the specified name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BranchNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified branch doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BranchQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You can't create the branch because the quota for branches of the DB cluster, or for branches of the account, has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BranchScalingConfiguration

- Kind: structure
- Specifies the capacity settings of a branch: its maximum capacity in Aurora capacity units (ACUs), and how long it can be idle before it pauses. The minimum capacity of a branch is always 0 ACUs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxCapacity` | double | no |  | The maximum capacity of the branch, in Aurora capacity units (ACUs).<br>Default: 16<br>The following constraints apply to this parameter:<br>- Must be a value from 1 to 64, in steps of 0.5.<br>- For a free plan account, must be a value from 1 to 4. The default is 4. |
| `SecondsUntilAutoPause` | integer | no |  | The number of seconds the branch can be idle before it pauses.<br>Default: 300 (5 minutes)<br>Constraints: Must be a value from 300 (5 minutes) to 86400 (24 hours). |

### BranchStatus

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `available` |  |
| `deleting` |  |
| `failed` |  |
| `insufficient-capacity` |  |
| `incompatible-network` |  |

### DBCapacityReservation

- Kind: structure
- Contains the details of a DB capacity reservation.<br>This data type is used as a response element in the following operations:<br>- `CancelDBCapacityReservation`<br>- `CreateDBCapacityReservation`<br>- `DescribeDBCapacityReservations`<br>- `ModifyDBCapacityReservation`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBCapacityReservationName` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The name that you specified for the DB capacity reservation. |
| `DBInstanceClass` | string | no | length 5..30; pattern `^db\.[0-9a-z]{2,6}\.[0-9a-z\.]{4,20}$` | The DB instance class for the reserved capacity. You specify this value when you create the reservation, and you can't change it afterward. |
| `Engine` | string | no |  | The database engine for the reserved capacity. You specify this value when you create the reservation, and you can't change it afterward. |
| `LicenseModel` | string | no |  | The license model for the reserved capacity. Amazon RDS returns this value only for a reservation that reserves capacity for a specific license model. Amazon RDS doesn't return this value for a reservation whose database engine doesn't support a license model.<br>A DB instance launches into the reservation only when the license model of the DB instance matches this value. For a reservation that holds no license model, Amazon RDS applies no license model check at launch.<br>Valid Values:<br>- RDS for Microsoft SQL Server Enterprise Edition and Standard Edition - `license-included \| bring-your-own-media`<br>- RDS for Microsoft SQL Server Developer Edition - `bring-your-own-license`<br>- RDS for Oracle - `bring-your-own-license \| license-included`<br>- RDS for Db2 Standard Edition and Advanced Edition - `bring-your-own-license \| marketplace-license`<br>For RDS for Db2 Standard Edition and Advanced Edition, a reservation created without a license model holds `bring-your-own-license`. |
| `ReservedCapacityPerAvailabilityZone` | integer | no |  | The number of DB instances that Amazon RDS reserves in each Availability Zone of the reservation. This value matches the `CapacityPerAvailabilityZone` parameter of the request. The total reserved capacity is this value multiplied by the number of Availability Zones of the reservation. |
| `AvailableCapacityPerAvailabilityZoneList` | list<[AvailableCapacityPerAvailabilityZone](shapes-1.md#availablecapacityperavailabilityzone)> | no |  | The unused capacity of the reservation, reported for each Availability Zone of the reservation. Each entry names one Availability Zone, and it reports the number of DB instances that remain available in that Availability Zone.<br>Amazon RDS reports available capacity only for a reservation that is in the `active` state and not past its end date. Otherwise, each entry reports an available capacity of `0`. A future-dated reservation that hasn't started reports `0`, and a reservation that Amazon RDS is modifying reports `0`.<br>A reservation reports the `pending` state while Amazon RDS modifies it. Therefore, a reservation in the `active` state that reports no available capacity has no unused capacity. |
| `EndDate` | timestamp | no |  | The date and time when the reservation expires, in Universal Coordinated Time (UTC). Amazon RDS doesn't return this value if the reservation doesn't expire.<br>Important:<br>A DB instance that uses the reservation keeps running after the reservation expires. It continues on unreserved capacity, and Amazon RDS doesn't stop it or modify it. However, Amazon RDS no longer reserves capacity for the DB instance. Amazon RDS might later move the DB instance to different hardware, for example during hardware maintenance. That move can fail when the Amazon Web Services Region has insufficient capacity for the DB instance class. |
| `CreateDate` | timestamp | no |  | The date and time when the reservation was created, in Universal Coordinated Time (UTC). |
| `StartDate` | timestamp | no |  | The date and time when a future-dated reservation starts, in Universal Coordinated Time (UTC). Amazon RDS doesn't return this value for a reservation that started immediately. |
| `CommitmentInfo` | [DBCapacityReservationCommitmentInfo](shapes-1.md#dbcapacityreservationcommitmentinfo) | no |  | The capacity commitment of the reservation. Amazon RDS returns this object only for a future-dated reservation. |
| `State` | [DBCapacityReservationState](shapes-1.md#dbcapacityreservationstate) | no |  | The current state of the DB capacity reservation. A DB instance can use the reservation in the `active` state only.<br>Valid Values:<br>- `active` - Amazon RDS holds the reserved capacity, and a DB instance can use it.<br>- `pending` - The reservation isn't ready to use yet. Amazon RDS is creating the reserved capacity, or it is applying a requested modification.<br>- `assessing` - Amazon RDS is evaluating the request for a future-dated reservation.<br>- `scheduled` - Amazon RDS accepted a future-dated reservation, and the reservation is waiting for its start date.<br>- `delayed` - Amazon RDS couldn't provide the reserved capacity of a future-dated reservation by its start date.<br>- `unsupported` - Amazon RDS can't fulfill the future-dated reservation as requested.<br>- `expired` - The reservation passed its end date. Amazon RDS releases the reserved capacity.<br>- `cancelled` - You cancelled the reservation, and Amazon RDS released the reserved capacity.<br>- `failed` - Amazon RDS couldn't reserve the capacity.<br>The values `assessing`, `scheduled`, `delayed`, and `unsupported` apply to a future-dated reservation only. |
| `DBCapacityReservationArn` | string | no |  | The Amazon Resource Name (ARN) of the DB capacity reservation. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The unique identifier of the DB capacity reservation. The identifier has the prefix `dbcr-`. Every other DB capacity reservation operation takes this identifier. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  | The tags associated with the DB capacity reservation. |

### DBCluster

- Kind: structure
- Contains the details of an Amazon Aurora DB cluster or Multi-AZ DB cluster.<br>For an Amazon Aurora DB cluster, this data type is used as a response element in the operations `CreateDBCluster`, `DeleteDBCluster`, `DescribeDBClusters`, `FailoverDBCluster`, `ModifyDBCluster`, `PromoteReadReplicaDBCluster`, `RestoreDBClusterFromS3`, `RestoreDBClusterFromSnapshot`, `RestoreDBClusterToPointInTime`, `StartDBCluster`, and `StopDBCluster`.<br>For a Multi-AZ DB cluster, this data type is used as a response element in the operations `CreateDBCluster`, `DeleteDBCluster`, `DescribeDBClusters`, `FailoverDBCluster`, `ModifyDBCluster`, `RebootDBCluster`, `RestoreDBClusterFromSnapshot`, and `RestoreDBClusterToPointInTime`.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ deployments with two readable standby DB instances](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocatedStorage` | integer | no |  | `AllocatedStorage` specifies the allocated storage size in gibibytes (GiB). For Aurora, `AllocatedStorage` can vary because Aurora DB cluster storage size adjusts as needed. |
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones (AZs) where instances in the DB cluster can be created. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `CharacterSetName` | string | no |  | If present, specifies the name of the character set that this cluster is associated with. |
| `DatabaseName` | string | no |  | The name of the initial database that was specified for the DB cluster when it was created, if one was provided. This same name is returned for the life of the DB cluster. |
| `DBClusterIdentifier` | string | no |  | The user-supplied identifier for the DB cluster. This identifier is the unique key that identifies a DB cluster. |
| `DBClusterParameterGroup` | string | no |  | The name of the DB cluster parameter group for the DB cluster. |
| `DBSubnetGroup` | string | no |  | Information about the subnet group associated with the DB cluster, including the name, description, and subnets in the subnet group. |
| `Status` | string | no |  | The current state of this DB cluster. |
| `PercentProgress` | string | no |  | The progress of the operation as a percentage. |
| `EarliestRestorableTime` | timestamp | no |  | The earliest time to which a database can be restored with point-in-time restore. |
| `Endpoint` | string | no |  | The connection endpoint for the primary instance of the DB cluster. |
| `ReaderEndpoint` | string | no |  | The reader endpoint for the DB cluster. The reader endpoint for a DB cluster load-balances connections across the Aurora Replicas that are available in a DB cluster. As clients request new connections to the reader endpoint, Aurora distributes the connection requests among the Aurora Replicas in the DB cluster. This functionality can help balance your read workload across multiple Aurora Replicas in your DB cluster.<br>If a failover occurs, and the Aurora Replica that you are connected to is promoted to be the primary instance, your connection is dropped. To continue sending your read workload to other Aurora Replicas in the cluster, you can then reconnect to the reader endpoint. |
| `CustomEndpoints` | list<string> | no |  | The custom endpoints associated with the DB cluster. |
| `MultiAZ` | boolean | no |  | Indicates whether the DB cluster has instances in multiple Availability Zones. |
| `Engine` | string | no |  | The database engine used for this DB cluster. |
| `EngineVersion` | string | no |  | The version of the database engine. |
| `LatestRestorableTime` | timestamp | no |  | The latest time to which a database can be restored with point-in-time restore. |
| `Port` | integer | no |  | The port that the database engine is listening on. |
| `MasterUsername` | string | no |  | The master username for the DB cluster. |
| `DBClusterOptionGroupMemberships` | list<[DBClusterOptionGroupStatus](shapes-1.md#dbclusteroptiongroupstatus)> | no |  | The list of option group memberships for this DB cluster. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `UpgradeRolloutOrder` | [UpgradeRolloutOrder](shapes-3.md#upgraderolloutorder) | no |  | This data type represents the order in which the clusters are upgraded.<br>- [first] - Typically used for development or testing environments.<br>- [second] - Default order for resources not specifically configured.<br>- [last] - Usually reserved for production environments. |
| `ReplicationSourceIdentifier` | string | no |  | The identifier of the source DB cluster if this DB cluster is a read replica. |
| `ReadReplicaIdentifiers` | list<string> | no |  | Contains one or more identifiers of the read replicas associated with this DB cluster. |
| `StatusInfos` | list<[DBClusterStatusInfo](shapes-1.md#dbclusterstatusinfo)> | no |  | Reserved for future use. |
| `DBClusterMembers` | list<[DBClusterMember](shapes-1.md#dbclustermember)> | no |  | The list of DB instances that make up the DB cluster. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | The list of VPC security groups that the DB cluster belongs to. |
| `HostedZoneId` | string | no |  | The ID that Amazon Route 53 assigns when you create a hosted zone. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster is encrypted with an Amazon Web Services managed key or a customer managed key.<br>If the DB cluster is encrypted with an Amazon Web Services owned key, this value is `false` and `StorageEncryptionType` is `sse-rds`. In that case, the data at rest is still encrypted. To determine how the data at rest is protected, use `StorageEncryptionType`. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the DB cluster. Possible values:<br>- `none` - The DB cluster is not encrypted.<br>- `sse-rds` - The DB cluster is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The DB cluster is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is enabled, the Amazon Web Services KMS key identifier for the encrypted DB cluster.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `DbClusterResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the DB cluster. This identifier is found in Amazon Web Services CloudTrail log entries whenever the KMS key for the DB cluster is accessed. |
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster. |
| `AssociatedRoles` | list<[DBClusterRole](shapes-1.md#dbclusterrole)> | no |  | A list of the Amazon Web Services Identity and Access Management (IAM) roles that are associated with the DB cluster. IAM roles that are associated with a DB cluster grant permission for the DB cluster to access other Amazon Web Services on your behalf. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether the mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `CloneGroupId` | string | no |  | The ID of the clone group with which the DB cluster is associated. For newly created clusters, the ID is typically null.<br>If you clone a DB cluster when the ID is null, the operation populates the ID value for the source cluster and the clone because both clusters become part of the same clone group. Even if you delete the clone cluster, the clone group ID remains for the lifetime of the source cluster to show that it was used in a cloning operation.<br>For PITR, the clone group ID is inherited from the source cluster. For snapshot restore operations, the clone group ID isn't inherited from the source cluster. |
| `ClusterCreateTime` | timestamp | no |  | The time when the DB cluster was created, in Universal Coordinated Time (UTC). |
| `EarliestBacktrackTime` | timestamp | no |  | The earliest time to which a DB cluster can be backtracked. |
| `BacktrackWindow` | long | no |  | The target backtrack window, in seconds. If this value is set to `0`, backtracking is disabled for the DB cluster. Otherwise, backtracking is enabled. |
| `BacktrackConsumedChangeRecords` | long | no |  | The number of change records stored for Backtrack. |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of log types that this DB cluster is configured to export to CloudWatch Logs.<br>Log types vary by DB engine. For information about the log types for each DB engine, see [Amazon RDS Database Log Files](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_LogAccess.html) in the Amazon Aurora User Guide. |
| `Capacity` | integer | no |  | The current capacity of an Aurora Serverless v1 DB cluster. The capacity is `0` (zero) when the cluster is paused.<br>For more information about Aurora Serverless v1, see [Using Amazon Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.html) in the Amazon Aurora User Guide. |
| `PendingModifiedValues` | [ClusterPendingModifiedValues](shapes-2.md#clusterpendingmodifiedvalues) | no |  | Information about pending changes to the DB cluster. This information is returned only when there are pending changes. Specific changes are identified by subelements. |
| `EngineMode` | string | no |  | The DB engine mode of the DB cluster, either `provisioned` or `serverless`.<br>For more information, see [CreateDBCluster](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBCluster.html). |
| `ScalingConfigurationInfo` | [ScalingConfigurationInfo](shapes-2.md#scalingconfigurationinfo) | no |  |  |
| `RdsCustomClusterConfiguration` | [RdsCustomClusterConfiguration](shapes-2.md#rdscustomclusterconfiguration) | no |  | Reserved for future use. |
| `DBClusterInstanceClass` | string | no |  | The name of the compute and memory capacity class of the DB instance.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `StorageType` | string | no |  | The storage type associated with the DB cluster. |
| `Iops` | integer | no |  | The Provisioned IOPS (I/O operations per second) value.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `StorageThroughput` | integer | no |  | The storage throughput for the DB cluster. The throughput is automatically set based on the IOPS that you provision, and is not configurable.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `IOOptimizedNextAllowedModificationTime` | timestamp | no |  | The next time you can modify the DB cluster to use the `aurora-iopt1` storage type.<br>This setting is only for Aurora DB clusters. |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB cluster is publicly accessible.<br>When the DB cluster is publicly accessible and you connect from outside of the DB cluster's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB cluster, the endpoint resolves to the private IP address. Access to the DB cluster is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB cluster isn't publicly accessible, it is an internal DB cluster with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBCluster.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates whether minor version patches are applied automatically.<br>This setting is for Aurora DB clusters and Multi-AZ DB clusters.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `DeletionProtection` | boolean | no |  | Indicates whether the DB cluster has deletion protection enabled. The database can't be deleted when deletion protection is enabled. |
| `HttpEndpointEnabled` | boolean | no |  | Indicates whether the HTTP endpoint is enabled for an Aurora DB cluster.<br>When enabled, the HTTP endpoint provides a connectionless web service API (RDS Data API) for running SQL queries on the DB cluster. You can also query your database from inside the RDS console with the RDS query editor.<br>For more information, see [Using RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide. |
| `ActivityStreamMode` | [ActivityStreamMode](shapes-1.md#activitystreammode) | no |  | The mode of the database activity stream. Database events such as a change or access generate an activity stream event. The database session can handle these events either synchronously or asynchronously. |
| `ActivityStreamStatus` | [ActivityStreamStatus](shapes-1.md#activitystreamstatus) | no |  | The status of the database activity stream. |
| `ActivityStreamKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier used for encrypting messages in the database activity stream.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `ActivityStreamKinesisStreamName` | string | no |  | The name of the Amazon Kinesis data stream used for the database activity stream. |
| `CopyTagsToSnapshot` | boolean | no |  | Indicates whether tags are copied from the DB cluster to snapshots of the DB cluster. |
| `CrossAccountClone` | boolean | no |  | Indicates whether the DB cluster is a clone of a DB cluster owned by a different Amazon Web Services account. |
| `DomainMemberships` | list<[DomainMembership](shapes-1.md#domainmembership)> | no |  | The Active Directory Domain membership records associated with the DB cluster. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a global database cluster. |
| `GlobalWriteForwardingStatus` | [WriteForwardingStatus](shapes-3.md#writeforwardingstatus) | no |  | The status of write forwarding for a secondary cluster in an Aurora global database. |
| `GlobalWriteForwardingRequested` | boolean | no |  | Indicates whether write forwarding is enabled for a secondary cluster in an Aurora global database. Because write forwarding takes time to enable, check the value of `GlobalWriteForwardingStatus` to confirm that the request has completed before using the write forwarding feature for this cluster. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>The network type is determined by the `DBSubnetGroup` specified for the DB cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>This setting is only for Aurora DB clusters.<br>Valid Values: `IPV4 \| DUAL` |
| `AutomaticRestartTime` | timestamp | no |  | The time when a stopped DB cluster is restarted automatically. |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfigurationInfo](shapes-2.md#serverlessv2scalingconfigurationinfo) | no |  |  |
| `ServerlessV2PlatformVersion` | string | no |  | The version of the Aurora Serverless V2 platform used by the DB cluster. For more information, see [Using Aurora Serverless v2](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html) in the Amazon Aurora User Guide. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB cluster.<br>This setting is only for -Aurora DB clusters and Multi-AZ DB clusters. |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs.<br>This setting is only for Aurora DB clusters and Multi-AZ DB clusters. |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | The mode of Database Insights that is enabled for the DB cluster. |
| `PerformanceInsightsEnabled` | boolean | no |  | Indicates whether Performance Insights is enabled for the DB cluster.<br>This setting is only for Aurora DB clusters and Multi-AZ DB clusters. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>This setting is only for Aurora DB clusters and Multi-AZ DB clusters. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>This setting is only for Aurora DB clusters and Multi-AZ DB clusters.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days |
| `DBSystemId` | string | no |  | Reserved for future use. |
| `MasterUserSecret` | [MasterUserSecret](shapes-2.md#masterusersecret) | no |  | The secret managed by RDS in Amazon Web Services Secrets Manager for the master user password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide. |
| `LocalWriteForwardingStatus` | [LocalWriteForwardingStatus](shapes-2.md#localwriteforwardingstatus) | no |  | Indicates whether an Aurora DB cluster has in-cluster write forwarding enabled, not enabled, requested, or is in the process of enabling it. |
| `AwsBackupRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup. |
| `LimitlessDatabase` | [LimitlessDatabase](shapes-2.md#limitlessdatabase) | no |  | The details for Aurora Limitless Database. |
| `ClusterScalabilityType` | [ClusterScalabilityType](shapes-1.md#clusterscalabilitytype) | no |  | The scalability mode of the Aurora DB cluster. When set to `limitless`, the cluster operates as an Aurora Limitless Database. When set to `standard` (the default), the cluster uses normal DB instance creation. |
| `CertificateDetails` | [CertificateDetails](shapes-1.md#certificatedetails) | no |  |  |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for the DB cluster.<br>For more information, see CreateDBCluster. |
| `VPCNetworkingEnabled` | boolean | no |  | Indicates whether the DB cluster uses VPC-based networking. The value is `false` only for an Aurora PostgreSQL DB cluster without VPC networking.<br>Valid for Cluster Type: Aurora DB clusters and Multi-AZ DB clusters |
| `InternetAccessGatewayEnabled` | boolean | no |  | Indicates whether the DB cluster has internet-based connectivity enabled through an internet access gateway.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |
| `DBClusterGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The identifier of the DB cluster group that the DB cluster belongs to.<br>This value is returned only for a DB cluster that belongs to a DB cluster group. |
| `DBClusterGroupUpgradeWave` | integer | no |  | The upgrade wave of the DB cluster in its DB cluster group. When the DB cluster group is upgraded, Amazon RDS upgrades its member DB clusters in waves, in ascending order of wave number.<br>This value is returned only for a DB cluster that belongs to a DB cluster group. |
| `CustomDataGroupPresent` | boolean | no |  | Specifies whether the DB cluster contains data groups that you created. |
| `DataGroupDomainIdentifier` | string | no | length 26..26; pattern `^dg-domain-[a-f0-9]{16}$` | The identifier of the data group domain of the DB cluster. You can move data groups only between DB clusters in the same data group domain. |

### DBClusterAutomatedBackup

- Kind: structure
- An automated backup of a DB cluster. It consists of system backups, transaction logs, and the database cluster properties that existed at the time you deleted the source cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the database engine for this automated backup. |
| `VpcId` | string | no |  | The VPC ID associated with the DB cluster. |
| `DBClusterAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) for the automated backups. |
| `DBClusterIdentifier` | string | no |  | The identifier for the source DB cluster, which can't be changed and which is unique to an Amazon Web Services Region. |
| `RestoreWindow` | [RestoreWindow](shapes-2.md#restorewindow) | no |  |  |
| `MasterUsername` | string | no |  | The master user name of the automated backup. |
| `DbClusterResourceId` | string | no |  | The resource ID for the source DB cluster, which can't be changed and which is unique to an Amazon Web Services Region. |
| `Region` | string | no |  | The Amazon Web Services Region associated with the automated backup. |
| `LicenseModel` | string | no |  | The license model information for this DB cluster automated backup. |
| `Status` | string | no |  | A list of status information for an automated backup:<br>- `retained` - Automated backups for deleted clusters. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `ClusterCreateTime` | timestamp | no |  | The time when the DB cluster was created, in Universal Coordinated Time (UTC). |
| `StorageEncrypted` | boolean | no |  | Indicates whether the source DB cluster is encrypted. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the automated backup. Possible values:<br>- `none` - The automated backup is not encrypted.<br>- `sse-rds` - The automated backup is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The automated backup is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `AllocatedStorage` | integer | no |  | For all database engines except Amazon Aurora, `AllocatedStorage` specifies the allocated storage size in gibibytes (GiB). For Aurora, `AllocatedStorage` always returns 1, because Aurora DB cluster storage size isn't fixed, but instead automatically adjusts as needed. |
| `EngineVersion` | string | no |  | The version of the database engine for the automated backup. |
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the source DB cluster. |
| `BackupRetentionPeriod` | integer | no |  | The retention period for the automated backups. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `EngineMode` | string | no |  | The engine mode of the database engine for the automated backup. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones where instances in the DB cluster can be created. For information on Amazon Web Services Regions and Availability Zones, see [Regions and Availability Zones](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.RegionsAndAvailabilityZones.html). |
| `Port` | integer | no |  | The port number that the automated backup used for connections.<br>Default: Inherits from the source DB cluster<br>Valid Values: `1150-65535` |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key ID for an automated backup.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `StorageType` | string | no |  | The storage type associated with the DB cluster.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `Iops` | integer | no |  | The IOPS (I/O operations per second) value for the automated backup.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `StorageThroughput` | integer | no |  | The storage throughput for the automated backup. The throughput is automatically set based on the IOPS that you provision, and is not configurable.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `AwsBackupRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `CustomDataGroupPresent` | boolean | no |  | Specifies whether the automated backup contains data groups that you created. |

### DBClusterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified DB cluster group identifier is already in use in your Amazon Web Services account in the current Amazon Web Services Region. Specify a different identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupAutomatedBackupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified automated backup of the DB cluster group wasn't found. Verify that the DB cluster group identifier or resource ID is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupAutomatedBackupStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `retained` |  |
| `deleting` |  |
| `creating` |  |

### DBClusterGroupEngine

- Kind: enum

| Value | Description |
|---|---|
| `aurora-postgresql` |  |
| `aurora-mysql` |  |

### DBClusterGroupMember

- Kind: structure
- Contains the details of a DB cluster that is a member of a DB cluster group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster. |

### DBClusterGroupMemberQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster group already has the maximum number of member DB clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified DB cluster group wasn't found. Verify that the DB cluster group identifier is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupPendingModifiedValues

- Kind: structure
- Contains changes to a DB cluster group that are pending.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineVersion` | string | no |  | The engine version that the member DB clusters of the DB cluster group will be upgraded to. |

### DBClusterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in you exceeding the allowed number of DB cluster groups. Delete DB cluster groups that you no longer need, or request a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A DB cluster group snapshot with the specified identifier already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified DB cluster group snapshot wasn't found. Verify that the DB cluster group snapshot identifier is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in you exceeding the allowed number of DB cluster group snapshots. Delete DB cluster group snapshots that you no longer need, or request a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterGroupSnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `creating` |  |
| `deleting` |  |
| `failed` |  |

### DBClusterGroupSnapshotType

- Kind: enum

| Value | Description |
|---|---|
| `manual` |  |
| `automated` |  |
| `awsbackup` |  |

### DBClusterGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `available` |  |
| `deleting` |  |
| `modifying` |  |
| `incompatible-restore` |  |
| `upgrading` |  |

### DBClusterSnapshot

- Kind: structure
- Contains the details for an Amazon RDS DB cluster snapshot<br>This data type is used as a response element in the `DescribeDBClusterSnapshots` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones (AZs) where instances in the DB cluster snapshot can be restored. |
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier for the DB cluster snapshot. |
| `DBClusterIdentifier` | string | no |  | The DB cluster identifier of the DB cluster that this DB cluster snapshot was created from. |
| `SnapshotCreateTime` | timestamp | no |  | The time when the snapshot was taken, in Universal Coordinated Time (UTC). |
| `Engine` | string | no |  | The name of the database engine for this DB cluster snapshot. |
| `EngineMode` | string | no |  | The engine mode of the database engine for this DB cluster snapshot. |
| `AllocatedStorage` | integer | no |  | The allocated storage size of the DB cluster snapshot in gibibytes (GiB). |
| `Status` | string | no |  | The status of this DB cluster snapshot. Valid statuses are the following:<br>- `available`<br>- `copying`<br>- `creating`<br>- `deleted`<br>- `failed` |
| `Port` | integer | no |  | The port that the DB cluster was listening on at the time of the snapshot. |
| `VpcId` | string | no |  | The VPC ID associated with the DB cluster snapshot. |
| `ClusterCreateTime` | timestamp | no |  | The time when the DB cluster was created, in Universal Coordinated Time (UTC). |
| `MasterUsername` | string | no |  | The master username for this DB cluster snapshot. |
| `EngineVersion` | string | no |  | The version of the database engine for this DB cluster snapshot. |
| `LicenseModel` | string | no |  | The license model information for this DB cluster snapshot. |
| `SnapshotType` | string | no |  | The type of the DB cluster snapshot. |
| `PercentProgress` | integer | no |  | The percentage of the estimated data that has been transferred. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB cluster snapshot is encrypted with an Amazon Web Services managed key or a customer managed key.<br>If the DB cluster snapshot is encrypted with an Amazon Web Services owned key, this value is `false` and `StorageEncryptionType` is `sse-rds`. In that case, the data at rest is still encrypted. To determine how the data at rest is protected, use `StorageEncryptionType`. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the DB cluster snapshot. Possible values:<br>- `none` - The DB cluster snapshot is not encrypted.<br>- `sse-rds` - The DB cluster snapshot is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The DB cluster snapshot is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is true, the Amazon Web Services KMS key identifier for the encrypted DB cluster snapshot.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `DBClusterSnapshotArn` | string | no |  | The Amazon Resource Name (ARN) for the DB cluster snapshot. |
| `SourceDBClusterSnapshotArn` | string | no |  | If the DB cluster snapshot was copied from a source DB cluster snapshot, the Amazon Resource Name (ARN) for the source DB cluster snapshot, otherwise, a null value. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `StorageType` | string | no |  | The storage type associated with the DB cluster snapshot.<br>This setting is only for Aurora DB clusters. |
| `StorageThroughput` | integer | no |  | The storage throughput for the DB cluster snapshot. The throughput is automatically set based on the IOPS that you provision, and is not configurable.<br>This setting is only for non-Aurora Multi-AZ DB clusters. |
| `DbClusterResourceId` | string | no |  | The resource ID of the DB cluster that this DB cluster snapshot was created from. |
| `DBSystemId` | string | no |  | Reserved for future use. |
| `CustomDataGroupPresent` | boolean | no |  | Specifies whether the DB cluster snapshot contains data groups that you created. |

### DBClusterSnapshotDataGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Amazon RDS couldn't find the specified data group in the DB cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBEngineVersion

- Kind: structure
- This data type is used as a response element in the action `DescribeDBEngineVersions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the database engine. |
| `MajorEngineVersion` | string | no |  | The major engine version of the CEV. |
| `EngineVersion` | string | no |  | The version number of the database engine. |
| `DatabaseInstallationFilesS3BucketName` | string | no |  | The name of the Amazon S3 bucket that contains your database installation files. |
| `DatabaseInstallationFilesS3Prefix` | string | no |  | The Amazon S3 directory that contains the database installation files. If not specified, then no prefix is assumed. |
| `DatabaseInstallationFiles` | list<string> | no |  | The database installation files (ISO and EXE) that were uploaded to Amazon S3 and used to import the database engine version to Amazon RDS. Returned for RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`) created from customer-supplied installation media. |
| `CustomDBEngineVersionManifest` | string | no | length 1..51000; pattern `^[\s\S]*$` | JSON string that lists the installation files and parameters that RDS Custom uses to create a custom engine version (CEV). RDS Custom applies the patches in the order in which they're listed in the manifest. You can set the Oracle home, Oracle base, and UNIX/Linux user and group using the installation parameters. For more information, see [JSON fields in the CEV manifest](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.preparing.html#custom-cev.preparing.manifest.fields) in the Amazon RDS User Guide. |
| `DBParameterGroupFamily` | string | no |  | The name of the DB parameter group family for the database engine. |
| `DBEngineDescription` | string | no |  | The description of the database engine. |
| `DBEngineVersionArn` | string | no |  | The ARN of the custom engine version. |
| `DBEngineVersionDescription` | string | no |  | The description of the database engine version. |
| `DefaultCharacterSet` | [CharacterSet](shapes-1.md#characterset) | no |  | The default character set for new instances of this engine version, if the `CharacterSetName` parameter of the CreateDBInstance API isn't specified. |
| `FailureReason` | string | no |  | The reason that the custom engine version creation failed with an `incompatible-installation-media` status. Applicable to RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`). |
| `Image` | [CustomDBEngineVersionAMI](shapes-1.md#customdbengineversionami) | no |  | The EC2 image |
| `DBEngineMediaType` | string | no |  | The source of the installation media for this engine version. A value of `Customer Provided` indicates that the engine version was created from customer-supplied installation media using `CreateCustomDBEngineVersion`. Applicable to RDS Custom for SQL Server and to RDS for SQL Server engine versions (`sqlserver-ee` and `sqlserver-se` with the `bring-your-own-media` license model, and `sqlserver-dev-ee`). |
| `KMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for an encrypted CEV. This parameter is required for RDS Custom, but optional for Amazon RDS. |
| `CreateTime` | timestamp | no |  | The creation time of the DB engine version. |
| `SupportedCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> | no |  | A list of the character sets supported by this engine for the `CharacterSetName` parameter of the `CreateDBInstance` operation. |
| `SupportedNcharCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> | no |  | A list of the character sets supported by the Oracle DB engine for the `NcharCharacterSetName` parameter of the `CreateDBInstance` operation. |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-3.md#upgradetarget)> | no |  | A list of engine versions that this database engine version can be upgraded to. |
| `SupportedTimezones` | list<[Timezone](shapes-3.md#timezone)> | no |  | A list of the time zones supported by this engine for the `Timezone` parameter of the `CreateDBInstance` action. |
| `ExportableLogTypes` | list<string> | no |  | The types of logs that the database engine has available for export to CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean | no |  | Indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs. |
| `SupportsReadReplica` | boolean | no |  | Indicates whether the database engine version supports read replicas. |
| `SupportedEngineModes` | list<string> | no |  | A list of the supported DB engine modes. |
| `SupportedFeatureNames` | list<string> | no |  | A list of features supported by the DB engine.<br>The supported features vary by DB engine and DB engine version.<br>To determine the supported features for a specific DB engine and DB engine version using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine <engine_name> --engine-version <engine_version>`<br>For example, to determine the supported features for RDS for PostgreSQL version 13.3 using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --engine-version 13.3`<br>The supported features are listed under `SupportedFeatureNames` in the output. |
| `Status` | string | no |  | The status of the DB engine version, either `available` or `deprecated`. |
| `SupportsParallelQuery` | boolean | no |  | Indicates whether you can use Aurora parallel query with a specific DB engine version. |
| `SupportsGlobalDatabases` | boolean | no |  | Indicates whether you can use Aurora global databases with a specific DB engine version. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `SupportsBabelfish` | boolean | no |  | Indicates whether the engine version supports Babelfish for Aurora PostgreSQL. |
| `SupportsLimitlessDatabase` | boolean | no |  | Indicates whether the DB engine version supports Aurora Limitless Database. |
| `SupportsCertificateRotationWithoutRestart` | boolean | no |  | Indicates whether the engine version supports rotating the server certificate without rebooting the DB instance. |
| `SupportedCACertificateIdentifiers` | list<string> | no |  | A list of the supported CA certificate identifiers.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `SupportsLocalWriteForwarding` | boolean | no |  | Indicates whether the DB engine version supports forwarding write operations from reader DB instances to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `SupportsIntegrations` | boolean | no |  | Indicates whether the DB engine version supports zero-ETL integrations with Amazon Redshift. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-2.md#serverlessv2featuressupport) | no |  | Specifies any Aurora Serverless v2 properties or limits that differ between Aurora engine versions. You can test the values of this attribute when deciding which Aurora version to use in a new or upgraded DB cluster. You can also retrieve the version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features. |

### DBInstance

- Kind: structure
- Contains the details of an Amazon RDS DB instance.<br>This data type is used as a response element in the operations `CreateDBInstance`, `CreateDBInstanceReadReplica`, `DeleteDBInstance`, `DescribeDBInstances`, `ModifyDBInstance`, `PromoteReadReplica`, `RebootDBInstance`, `RestoreDBInstanceFromDBSnapshot`, `RestoreDBInstanceFromS3`, `RestoreDBInstanceToPointInTime`, `StartDBInstance`, and `StopDBInstance`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The user-supplied database identifier. This identifier is the unique key that identifies a DB instance. |
| `DBInstanceClass` | string | no |  | The name of the compute and memory capacity class of the DB instance. |
| `Engine` | string | no |  | The database engine used for this DB instance. |
| `DBInstanceStatus` | string | no |  | The current state of this database.<br>For information about DB instance statuses, see [Viewing DB instance status](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/accessing-monitoring.html#Overview.DBInstance.Status) in the Amazon RDS User Guide. |
| `MasterUsername` | string | no |  | The master username for the DB instance. |
| `DBName` | string | no |  | The initial database name that you provided (if required) when you created the DB instance. This name is returned for the life of your DB instance. For an RDS for Oracle CDB instance, the name identifies the PDB rather than the CDB. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The connection endpoint for the DB instance.<br>Note:<br>The endpoint might not be shown for instances with the status of `creating`. |
| `PrimaryEndpoint` | [PrimaryEndpoint](shapes-2.md#primaryendpoint) | no |  | Specifies the connection endpoint for the DB instance that currently has the primary role.<br>This endpoint points to the new primary DB instance after a switchover, so you don't have to connect to a different DNS name.<br>A read replica reports the same primary endpoint as the DB instance it replicates from. When you promote a read replica, it reports its own primary endpoint. |
| `AllocatedStorage` | integer | no |  | The amount of storage in gibibytes (GiB) allocated for the DB instance. |
| `InstanceCreateTime` | timestamp | no |  | The date and time when the DB instance was created. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `DBSecurityGroups` | list<[DBSecurityGroupMembership](shapes-1.md#dbsecuritygroupmembership)> | no |  | A list of DB security group elements containing `DBSecurityGroup.Name` and `DBSecurityGroup.Status` subelements. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | The list of Amazon EC2 VPC security groups that the DB instance belongs to. |
| `DBParameterGroups` | list<[DBParameterGroupStatus](shapes-1.md#dbparametergroupstatus)> | no |  | The list of DB parameter groups applied to this DB instance. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the DB instance is located. |
| `DBSubnetGroup` | [DBSubnetGroup](shapes-3.md#dbsubnetgroup) | no |  | Information about the subnet group associated with the DB instance, including the name, description, and subnets in the subnet group. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `UpgradeRolloutOrder` | [UpgradeRolloutOrder](shapes-3.md#upgraderolloutorder) | no |  | This data type represents the order in which the instances are upgraded.<br>- [first] - Typically used for development or testing environments.<br>- [second] - Default order for resources not specifically configured.<br>- [last] - Usually reserved for production environments. |
| `PendingModifiedValues` | [PendingModifiedValues](shapes-2.md#pendingmodifiedvalues) | no |  | Information about pending changes to the DB instance. This information is returned only when there are pending changes. Specific changes are identified by subelements. |
| `LatestRestorableTime` | timestamp | no |  | The latest time to which a database in this DB instance can be restored with point-in-time restore. |
| `MultiAZ` | boolean | no |  | Indicates whether the DB instance is a Multi-AZ deployment. This setting doesn't apply to RDS Custom DB instances. |
| `EngineVersion` | string | no |  | The version of the database engine. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates whether minor version patches are applied automatically.<br>For more information about automatic minor version upgrades, see [Automatically upgrading the minor engine version](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html#USER_UpgradeDBInstance.Upgrading.AutoMinorVersionUpgrades). |
| `ReadReplicaSourceDBInstanceIdentifier` | string | no |  | The identifier of the source DB instance if this DB instance is a read replica. |
| `ReadReplicaDBInstanceIdentifiers` | list<string> | no |  | The identifiers of the read replicas associated with this DB instance. |
| `ReadReplicaDBClusterIdentifiers` | list<string> | no |  | The identifiers of Aurora DB clusters to which the RDS DB instance is replicated as a read replica. For example, when you create an Aurora read replica of an RDS for MySQL DB instance, the Aurora MySQL DB cluster for the Aurora read replica is shown. This output doesn't contain information about cross-Region Aurora read replicas.<br>Note:<br>Currently, each RDS DB instance can have only one Aurora read replica. |
| `ReplicaMode` | [ReplicaMode](shapes-2.md#replicamode) | no |  | The open mode of a Db2 or an Oracle read replica. The default is `open-read-only`. For more information, see [Working with replicas for Amazon RDS for Db2](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/db2-replication.html) and [Working with read replicas for Amazon RDS for Oracle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-read-replicas.html) in the Amazon RDS User Guide.<br>Note:<br>This attribute is only supported in RDS for Db2, RDS for Oracle, and RDS Custom for Oracle. |
| `LicenseModel` | string | no |  | The license model information for this DB instance. This setting doesn't apply to Amazon Aurora or RDS Custom DB instances. |
| `Iops` | integer | no |  | The Provisioned IOPS (I/O operations per second) value for the DB instance. |
| `StorageThroughput` | integer | no |  | The storage throughput for the DB instance.<br>This setting applies only to the `gp3` storage type. |
| `OptionGroupMemberships` | list<[OptionGroupMembership](shapes-2.md#optiongroupmembership)> | no |  | The list of option group memberships for this DB instance. |
| `CharacterSetName` | string | no |  | If present, specifies the name of the character set that this instance is associated with. |
| `NcharCharacterSetName` | string | no |  | The name of the NCHAR character set for the Oracle DB instance. This character set specifies the Unicode encoding for data stored in table columns of type NCHAR, NCLOB, or NVARCHAR2. |
| `SecondaryAvailabilityZone` | string | no |  | If present, specifies the name of the secondary Availability Zone for a DB instance with multi-AZ support. |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB instance is publicly accessible.<br>When the DB instance is publicly accessible and you connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint resolves to the private IP address. Access to the DB cluster is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it.<br>When the DB instance isn't publicly accessible, it is an internal DB instance with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBInstance. |
| `StatusInfos` | list<[DBInstanceStatusInfo](shapes-1.md#dbinstancestatusinfo)> | no |  | The status of a read replica. If the DB instance isn't a read replica, the value is blank. |
| `StorageType` | string | no |  | The storage type associated with the DB instance. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the DB instance. Possible values:<br>- `none` - The DB instance is not encrypted.<br>- `sse-rds` - The DB instance is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The DB instance is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which the instance is associated for TDE encryption. |
| `DbInstancePort` | integer | no |  | The port that the DB instance listens on. If the DB instance is part of a DB cluster, this can be a different port than the DB cluster port. |
| `DBClusterIdentifier` | string | no |  | If the DB instance is a member of a DB cluster, indicates the name of the DB cluster that the DB instance is a member of. |
| `StorageEncrypted` | boolean | no |  | Indicates whether the DB instance is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is enabled, the Amazon Web Services KMS key identifier for the encrypted DB instance.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `DbiResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the DB instance. This identifier is found in Amazon Web Services CloudTrail log entries whenever the Amazon Web Services KMS key for the DB instance is accessed. |
| `CACertificateIdentifier` | string | no |  | The identifier of the CA certificate for this DB instance.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `DomainMemberships` | list<[DomainMembership](shapes-1.md#domainmembership)> | no |  | The Active Directory Domain membership records associated with the DB instance. |
| `CopyTagsToSnapshot` | boolean | no |  | Indicates whether tags are copied from the DB instance to snapshots of the DB instance.<br>This setting doesn't apply to Amazon Aurora DB instances. Copying tags to snapshots is managed by the DB cluster. Setting this value for an Aurora DB instance has no effect on the DB cluster setting. For more information, see `DBCluster`. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. |
| `EnhancedMonitoringResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log stream that receives the Enhanced Monitoring metrics data for the DB instance. |
| `MonitoringRoleArn` | string | no |  | The ARN for the IAM role that permits RDS to send Enhanced Monitoring metrics to Amazon CloudWatch Logs. |
| `PromotionTier` | integer | no |  | The order of priority in which an Aurora Replica is promoted to the primary instance after a failure of the existing primary instance. For more information, see [Fault Tolerance for an Aurora DB Cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html#Aurora.Managing.FaultTolerance) in the Amazon Aurora User Guide. |
| `DBInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the DB instance. |
| `Timezone` | string | no |  | The time zone of the DB instance. In most cases, the `Timezone` element is empty. `Timezone` content appears only for RDS for Db2 and RDS for SQL Server DB instances that were created with a time zone specified. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled for the DB instance.<br>For a list of engine versions that support IAM database authentication, see [IAM database authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RDS_Fea_Regions_DB-eng.Feature.IamDatabaseAuthentication.html) in the Amazon RDS User Guide and [IAM database authentication in Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.Aurora_Fea_Regions_DB-eng.Feature.IAMdbauth.html) in the Amazon Aurora User Guide. |
| `DatabaseInsightsMode` | [DatabaseInsightsMode](shapes-1.md#databaseinsightsmode) | no |  | The mode of Database Insights that is enabled for the instance. |
| `PerformanceInsightsEnabled` | boolean | no |  | Indicates whether Performance Insights is enabled for the DB instance. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The Amazon Web Services KMS key identifier for encryption of Performance Insights data.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data.<br>Valid Values:<br>- `7`<br>- month \* 31, where month is a number of months from 1-23. Examples: `93` (3 months \* 31), `341` (11 months \* 31), `589` (19 months \* 31)<br>- `731`<br>Default: `7` days |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of log types that this DB instance is configured to export to CloudWatch Logs.<br>Log types vary by DB engine. For information about the log types for each DB engine, see [Monitoring Amazon RDS log files](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html) in the Amazon RDS User Guide. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance. |
| `DeletionProtection` | boolean | no |  | Indicates whether the DB instance has deletion protection enabled. The database can't be deleted when deletion protection is enabled. For more information, see [Deleting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html). |
| `AssociatedRoles` | list<[DBInstanceRole](shapes-1.md#dbinstancerole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) roles associated with the DB instance. |
| `ListenerEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The listener connection endpoint for SQL Server Always On. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `AutomationMode` | [AutomationMode](shapes-1.md#automationmode) | no |  | The automation mode of the RDS Custom DB instance: `full` or `all paused`. If `full`, the DB instance automates monitoring and instance recovery. If `all paused`, the instance pauses automation for the duration set by `--resume-full-automation-mode-minutes`. |
| `ResumeFullAutomationModeTime` | timestamp | no |  | The number of minutes to pause the automation. When the time period ends, RDS Custom resumes full automation. The minimum value is 60 (default). The maximum value is 1,440. |
| `CustomerOwnedIpEnabled` | boolean | no |  | Indicates whether a customer-owned IP address (CoIP) is enabled for an RDS on Outposts DB instance.<br>A CoIP provides local or external connectivity to resources in your Outpost subnets through your on-premises network. For some use cases, a CoIP can provide lower latency for connections to the DB instance from outside of its virtual private cloud (VPC) on your local network.<br>For more information about RDS on Outposts, see [Working with Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.<br>For more information about CoIPs, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the Amazon Web Services Outposts User Guide. |
| `NetworkType` | string | no |  | The network type of the DB instance.<br>The network type is determined by the `DBSubnetGroup` specified for the DB instance. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide and [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon Aurora User Guide.<br>Valid Values: `IPV4 \| DUAL` |
| `ActivityStreamStatus` | [ActivityStreamStatus](shapes-1.md#activitystreamstatus) | no |  | The status of the database activity stream. |
| `ActivityStreamKmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier used for encrypting messages in the database activity stream. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `ActivityStreamKinesisStreamName` | string | no |  | The name of the Amazon Kinesis data stream used for the database activity stream. |
| `ActivityStreamMode` | [ActivityStreamMode](shapes-1.md#activitystreammode) | no |  | The mode of the database activity stream. Database events such as a change or access generate an activity stream event. RDS for Oracle always handles these events asynchronously. |
| `ActivityStreamEngineNativeAuditFieldsIncluded` | boolean | no |  | Indicates whether engine-native audit fields are included in the database activity stream. |
| `AwsBackupRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup. |
| `DBInstanceAutomatedBackupsReplications` | list<[DBInstanceAutomatedBackupsReplication](shapes-1.md#dbinstanceautomatedbackupsreplication)> | no |  | The list of replicated automated backups associated with the DB instance. |
| `BackupTarget` | string | no |  | The location where automated backups and manual snapshots are stored: Dedicated Local Zones, Amazon Web Services Outposts or the Amazon Web Services Region. |
| `AutomaticRestartTime` | timestamp | no |  | The time when a stopped DB instance is restarted automatically. |
| `CustomIamInstanceProfile` | string | no |  | The instance profile associated with the underlying Amazon EC2 instance of an RDS Custom DB instance. The instance profile must meet the following requirements:<br>- The profile must exist in your account.<br>- The profile must have an IAM role that Amazon EC2 has permissions to assume.<br>- The instance profile name and the associated IAM role name must start with the prefix `AWSRDSCustom`.<br>For the list of permissions required for the IAM role, see [Configure IAM and your VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-setup-orcl.html#custom-setup-orcl.iam-vpc) in the Amazon RDS User Guide. |
| `ActivityStreamPolicyStatus` | [ActivityStreamPolicyStatus](shapes-1.md#activitystreampolicystatus) | no |  | The status of the policy state of the activity stream. |
| `CertificateDetails` | [CertificateDetails](shapes-1.md#certificatedetails) | no |  | The details of the DB instance's server certificate. |
| `DBSystemId` | string | no |  | The Oracle system ID (Oracle SID) for a container database (CDB). The Oracle SID is also the name of the CDB. This setting is only valid for RDS Custom DB instances. |
| `MasterUserSecret` | [MasterUserSecret](shapes-2.md#masterusersecret) | no |  | The secret managed by RDS in Amazon Web Services Secrets Manager for the master user password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide. |
| `ReadReplicaSourceDBClusterIdentifier` | string | no |  | The identifier of the source DB cluster if this DB instance is a read replica. |
| `PercentProgress` | string | no |  | The progress of the storage optimization operation as a percentage. |
| `MultiTenant` | boolean | no |  | Specifies whether the DB instance is in the multi-tenant configuration (TRUE) or the single-tenant configuration (FALSE). |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `IsStorageConfigUpgradeAvailable` | boolean | no |  | Indicates whether an upgrade is recommended for the storage file system configuration on the DB instance. To migrate to the preferred configuration, you can either create a blue/green deployment, or create a read replica from the DB instance. For more information, see [Upgrading the storage file system for a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html#USER_PIOPS.UpgradeFileSystem). |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for the DB instance.<br>For more information, see CreateDBInstance. |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolumeOutput](shapes-1.md#additionalstoragevolumeoutput)> | no |  | The additional storage volumes associated with the DB instance. RDS supports additional storage volumes for RDS for Oracle and RDS for SQL Server. |
| `StorageVolumeStatus` | string | no |  | The detailed status information for storage volumes associated with the DB instance. This information helps identify which specific volume is causing the instance to be in a storage-full state. |
| `StorageOperationStatus` | string | no |  | The status of an in-progress storage operation on the DB instance. This field appears only while a storage operation is in progress. It isn't present when no storage operation is active. Possible values:<br>- `Initializing` - The volume is initializing from a snapshot, such as during a snapshot restore, point-in-time restore, read replica creation, or blue/green deployment. Performance can be lower than provisioned until initialization completes.<br>- `Optimizing` - The volume is optimizing following a storage scaling or modification operation. |
| `StorageOperationPercentProgress` | integer | no |  | The percentage of the in-progress storage operation on the DB instance that has completed, from `0` to `100`. This field appears only while a storage operation is in progress. It isn't present when no storage operation is active. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier of the DB capacity reservation associated with this DB instance. Amazon RDS doesn't return this value if the DB instance doesn't use a DB capacity reservation. |
| `VPCNetworkingEnabled` | boolean | no |  | Indicates whether the DB instance uses VPC networking. For a DB instance in an Aurora PostgreSQL DB cluster without VPC networking, the value is `false`. |

### DBInstanceAutomatedBackup

- Kind: structure
- An automated backup of a DB instance. It consists of system backups, transaction logs, and the database instance properties that existed at the time you deleted the source instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the automated backups. |
| `DbiResourceId` | string | no |  | The resource ID for the source DB instance, which can't be changed and which is unique to an Amazon Web Services Region. |
| `Region` | string | no |  | The Amazon Web Services Region associated with the automated backup. |
| `DBInstanceIdentifier` | string | no |  | The identifier for the source DB instance, which can't be changed and which is unique to an Amazon Web Services Region. |
| `RestoreWindow` | [RestoreWindow](shapes-2.md#restorewindow) | no |  | The earliest and latest time a DB instance can be restored to. |
| `AllocatedStorage` | integer | no |  | The allocated storage size for the automated backup in gibibytes (GiB). |
| `Status` | string | no |  | A list of status information for an automated backup:<br>- `active` - Automated backups for current instances.<br>- `retained` - Automated backups for deleted instances.<br>- `creating` - Automated backups that are waiting for the first automated snapshot to be available. |
| `Port` | integer | no |  | The port number that the automated backup used for connections.<br>Default: Inherits from the source DB instance<br>Valid Values: `1150-65535` |
| `AvailabilityZone` | string | no |  | The Availability Zone that the automated backup was created in. For information on Amazon Web Services Regions and Availability Zones, see [Regions and Availability Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html). |
| `VpcId` | string | no |  | The VPC ID associated with the DB instance. |
| `InstanceCreateTime` | timestamp | no |  | The date and time when the DB instance was created. |
| `MasterUsername` | string | no |  | The master user name of an automated backup. |
| `Engine` | string | no |  | The name of the database engine for this automated backup. |
| `EngineVersion` | string | no |  | The version of the database engine for the automated backup. |
| `LicenseModel` | string | no |  | The license model information for the automated backup. |
| `Iops` | integer | no |  | The IOPS (I/O operations per second) value for the automated backup. |
| `StorageThroughput` | integer | no |  | The storage throughput for the automated backup. |
| `OptionGroupName` | string | no |  | The option group the automated backup is associated with. If omitted, the default option group for the engine specified is used. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which the automated backup is associated for TDE encryption. |
| `Encrypted` | boolean | no |  | Indicates whether the automated backup is encrypted. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the automated backup. Possible values:<br>- `none` - The automated backup is not encrypted.<br>- `sse-rds` - The automated backup is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The automated backup is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `StorageType` | string | no |  | The storage type associated with the automated backup. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key ID for an automated backup.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `Timezone` | string | no |  | The time zone of the automated backup. In most cases, the `Timezone` element is empty. `Timezone` content appears only for Microsoft SQL Server DB instances that were created with a time zone specified. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | True if mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled, and otherwise false. |
| `BackupRetentionPeriod` | integer | no |  | The retention period for the automated backups. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `DBInstanceAutomatedBackupsArn` | string | no |  | The Amazon Resource Name (ARN) for the replicated automated backups. |
| `DBInstanceAutomatedBackupsReplications` | list<[DBInstanceAutomatedBackupsReplication](shapes-1.md#dbinstanceautomatedbackupsreplication)> | no |  | The list of replications to different Amazon Web Services Regions associated with the automated backup. |
| `BackupTarget` | string | no |  | The location where automated backups are stored: Dedicated Local Zones, Amazon Web Services Outposts or the Amazon Web Services Region. |
| `MultiTenant` | boolean | no |  | Specifies whether the automatic backup is for a DB instance in the multi-tenant configuration (TRUE) or the single-tenant configuration (FALSE). |
| `AwsBackupRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the recovery point in Amazon Web Services Backup. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | The additional storage volumes associated with the automated backup.<br>Valid Values: `GP3 \| IO2` |

### DBMajorEngineVersion

- Kind: structure
- This data type is used as a response element in the operation `DescribeDBMajorEngineVersions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the database engine. |
| `MajorEngineVersion` | string | no |  | The major version number of the database engine. |
| `SupportedEngineLifecycles` | list<[SupportedEngineLifecycle](shapes-3.md#supportedenginelifecycle)> | no |  | A list of the lifecycles supported by this engine for the `DescribeDBMajorEngineVersions` operation. |

### DBProxy

- Kind: structure
- The data structure representing a proxy managed by the RDS Proxy.<br>This data type is used as a response element in the `DescribeDBProxies` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBProxyName` | string | no |  | The identifier for the proxy. This name must be unique for all proxies owned by your Amazon Web Services account in the specified Amazon Web Services Region. |
| `DBProxyArn` | string | no |  | The Amazon Resource Name (ARN) for the proxy. |
| `Status` | [DBProxyStatus](shapes-1.md#dbproxystatus) | no |  | The current status of this proxy. A status of `available` means the proxy is ready to handle requests. Other values indicate that you must wait for the proxy to be ready, or take some action to resolve an issue. |
| `EngineFamily` | string | no |  | The kinds of databases that the proxy can connect to. This value determines which database network protocol the proxy recognizes when it interprets network traffic to and from the database. `MYSQL` supports Aurora MySQL, RDS for MariaDB, and RDS for MySQL databases. `POSTGRESQL` supports Aurora PostgreSQL and RDS for PostgreSQL databases. `SQLSERVER` supports RDS for Microsoft SQL Server databases. |
| `VpcId` | string | no |  | Provides the VPC ID of the DB proxy. |
| `VpcSecurityGroupIds` | list<string> | no |  | Provides a list of VPC security groups that the proxy belongs to. |
| `VpcSubnetIds` | list<string> | no |  | The EC2 subnet IDs for the proxy. |
| `DefaultAuthScheme` | string | no |  | The default authentication scheme that the proxy uses for client connections to the proxy and connections from the proxy to the underlying database. Valid values are `NONE` and `IAM_AUTH`. When set to `IAM_AUTH`, the proxy uses end-to-end IAM authentication to connect to the database. |
| `Auth` | list<[UserAuthConfigInfo](shapes-3.md#userauthconfiginfo)> | no |  | One or more data structures specifying the authorization mechanism to connect to the associated RDS DB instance or Aurora DB cluster. |
| `RoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role that the proxy uses to access Amazon Secrets Manager. |
| `Endpoint` | string | no |  | The endpoint that you can use to connect to the DB proxy. You include the endpoint value in the connection string for a database client application. |
| `RequireTLS` | boolean | no |  | Indicates whether Transport Layer Security (TLS) encryption is required for connections to the proxy. |
| `IdleClientTimeout` | integer | no |  | The number of seconds a connection to the proxy can have no activity before the proxy drops the client connection. The proxy keeps the underlying database connection open and puts it back into the connection pool for reuse by later connection requests.<br>Default: 1800 (30 minutes)<br>Constraints: 1 to 28,800 |
| `DebugLogging` | boolean | no |  | Specifies whether the proxy logs detailed connection and query information. When you enable `DebugLogging`, the proxy captures connection details and connection pool behavior from your queries. Debug logging increases CloudWatch costs and can impact proxy performance. Enable this option only when you need to troubleshoot connection or performance issues. |
| `CreatedDate` | timestamp | no |  | The date and time when the proxy was first created. |
| `UpdatedDate` | timestamp | no |  | The date and time when the proxy was last updated. |
| `EndpointNetworkType` | [EndpointNetworkType](shapes-1.md#endpointnetworktype) | no |  | The network type of the DB proxy endpoint. The network type determines the IP version that the proxy endpoint supports.<br>Valid values:<br>- `IPV4` - The proxy endpoint supports IPv4 only.<br>- `IPV6` - The proxy endpoint supports IPv6 only.<br>- `DUAL` - The proxy endpoint supports both IPv4 and IPv6. |
| `TargetConnectionNetworkType` | [TargetConnectionNetworkType](shapes-3.md#targetconnectionnetworktype) | no |  | The network type that the proxy uses to connect to the target database. The network type determines the IP version that the proxy uses for connections to the database.<br>Valid values:<br>- `IPV4` - The proxy connects to the database using IPv4 only.<br>- `IPV6` - The proxy connects to the database using IPv6 only. |

### DBProxyTarget

- Kind: structure
- Contains the details for an RDS Proxy target. It represents an RDS DB instance or Aurora DB cluster that the proxy can connect to. One or more targets are associated with an RDS Proxy target group.<br>This data type is used as a response element in the `DescribeDBProxyTargets` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetArn` | string | no |  | The Amazon Resource Name (ARN) for the RDS DB instance or Aurora DB cluster. |
| `Endpoint` | string | no |  | The writer endpoint for the RDS DB instance or Aurora DB cluster. |
| `TrackedClusterId` | string | no |  | The DB cluster identifier when the target represents an Aurora DB cluster. This field is blank when the target represents an RDS DB instance. |
| `RdsResourceId` | string | no |  | The identifier representing the target. It can be the instance identifier for an RDS DB instance, or the cluster identifier for an Aurora DB cluster. |
| `Port` | integer | no |  | The port that the RDS Proxy uses to connect to the target RDS DB instance or Aurora DB cluster. |
| `Type` | [TargetType](shapes-3.md#targettype) | no |  | Specifies the kind of database, such as an RDS DB instance or an Aurora DB cluster, that the target represents. |
| `Role` | [TargetRole](shapes-3.md#targetrole) | no |  | A value that indicates whether the target of the proxy can be used for read/write or read-only operations. |
| `TargetHealth` | [TargetHealth](shapes-3.md#targethealth) | no |  | Information about the connection health of the RDS Proxy target. |

### DBShardGroup

- Kind: structure
- Contains the details for an Amazon RDS DB shard group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBShardGroupResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the DB shard group. |
| `DBShardGroupIdentifier` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the DB shard group. |
| `DBClusterIdentifier` | string | no |  | The name of the primary DB cluster for the DB shard group. |
| `MaxACU` | double | no |  | The maximum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `MinACU` | double | no |  | The minimum capacity of the DB shard group in Aurora capacity units (ACUs). |
| `ComputeRedundancy` | integer | no |  | Specifies whether to create standby DB shard groups for the DB shard group. Valid values are the following:<br>- 0 - Creates a DB shard group without a standby DB shard group. This is the default value.<br>- 1 - Creates a DB shard group with a standby DB shard group in a different Availability Zone (AZ).<br>- 2 - Creates a DB shard group with two standby DB shard groups in two different AZs. |
| `Status` | string | no |  | The status of the DB shard group. |
| `PubliclyAccessible` | boolean | no |  | Indicates whether the DB shard group is publicly accessible.<br>When the DB shard group is publicly accessible, its Domain Name System (DNS) endpoint resolves to the private IP address from within the DB shard group's virtual private cloud (VPC). It resolves to the public IP address from outside of the DB shard group's VPC. Access to the DB shard group is ultimately controlled by the security group it uses. That public access isn't permitted if the security group assigned to the DB shard group doesn't permit it.<br>When the DB shard group isn't publicly accessible, it is an internal DB shard group with a DNS name that resolves to a private IP address.<br>For more information, see CreateDBShardGroup.<br>This setting is only for Aurora Limitless Database. |
| `Endpoint` | string | no |  | The connection endpoint for the DB shard group. |
| `DBShardGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB shard group. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### DBSnapshot

- Kind: structure
- Contains the details of an Amazon RDS DB snapshot.<br>This data type is used as a response element in the `DescribeDBSnapshots` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | no |  | Specifies the identifier for the DB snapshot. |
| `DBInstanceIdentifier` | string | no |  | Specifies the DB instance identifier of the DB instance this DB snapshot was created from. |
| `SnapshotCreateTime` | timestamp | no |  | Specifies when the snapshot was taken in Coordinated Universal Time (UTC). Changes for the copy when the snapshot is copied. |
| `Engine` | string | no |  | Specifies the name of the database engine. |
| `AllocatedStorage` | integer | no |  | Specifies the allocated storage size in gibibytes (GiB). |
| `Status` | string | no |  | The status of this DB snapshot. Valid statuses are the following:<br>- `available` - The DB snapshot is complete. You can restore from it, copy it, or share it.<br>- `creating` - Amazon RDS is creating the DB snapshot or copying data into it.<br>- `pending` - A cross-Region copy of the DB snapshot is scheduled but hasn't started yet.<br>- `upgrading` - Amazon RDS is upgrading the engine version of the DB snapshot.<br>- `sharing` - Amazon RDS is modifying the accounts that the RDS Custom DB snapshot is shared with.<br>- `deleted` - Amazon RDS is deleting the DB snapshot. The `DeleteDBSnapshot` operation returns this status.<br>- `failed` - The DB snapshot couldn't be created, copied, or upgraded. You can delete the DB snapshot.<br>- `unavailable` - The DB snapshot can't be used, for example because the snapshot is corrupted. You can't recover the DB snapshot from this state. |
| `Port` | integer | no |  | Specifies the port that the database engine was listening on at the time of the snapshot. |
| `AvailabilityZone` | string | no |  | Specifies the name of the Availability Zone the DB instance was located in at the time of the DB snapshot. |
| `VpcId` | string | no |  | Provides the VPC ID associated with the DB snapshot. |
| `InstanceCreateTime` | timestamp | no |  | Specifies the time in Coordinated Universal Time (UTC) when the DB instance, from which the snapshot was taken, was created. |
| `MasterUsername` | string | no |  | Provides the master username for the DB snapshot. |
| `EngineVersion` | string | no |  | Specifies the version of the database engine. |
| `LicenseModel` | string | no |  | License model information for the restored DB instance. |
| `SnapshotType` | string | no |  | Provides the type of the DB snapshot. |
| `Iops` | integer | no |  | Specifies the Provisioned IOPS (I/O operations per second) value of the DB instance at the time of the snapshot. |
| `StorageThroughput` | integer | no |  | Specifies the storage throughput for the DB snapshot. |
| `OptionGroupName` | string | no |  | Provides the option group name for the DB snapshot. |
| `PercentProgress` | integer | no |  | The percentage of the estimated data that has been transferred. |
| `SourceRegion` | string | no |  | The Amazon Web Services Region that the DB snapshot was created in or copied from. |
| `SourceDBSnapshotIdentifier` | string | no |  | The DB snapshot Amazon Resource Name (ARN) that the DB snapshot was copied from. It only has a value in the case of a cross-account or cross-Region copy. |
| `StorageType` | string | no |  | Specifies the storage type associated with DB snapshot. |
| `TdeCredentialArn` | string | no |  | The ARN from the key store with which to associate the instance for TDE encryption. |
| `Encrypted` | boolean | no |  | Indicates whether the DB snapshot is encrypted. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the DB snapshot. Possible values:<br>- `none` - The DB snapshot is not encrypted.<br>- `sse-rds` - The DB snapshot is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The DB snapshot is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `PreferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `KmsKeyId` | string | no |  | If `Encrypted` is true, the Amazon Web Services KMS key identifier for the encrypted DB snapshot.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key. |
| `DBSnapshotArn` | string | no |  | The Amazon Resource Name (ARN) for the DB snapshot. |
| `Timezone` | string | no |  | The time zone of the DB snapshot. In most cases, the `Timezone` element is empty. `Timezone` content appears only for snapshots taken from Microsoft SQL Server DB instances that were created with a time zone specified. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance when the DB snapshot was created. |
| `DbiResourceId` | string | no |  | The identifier for the source DB instance, which can't be changed and which is unique to an Amazon Web Services Region. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `SnapshotTarget` | string | no |  | Specifies where manual snapshots are stored: Dedicated Local Zones, Amazon Web Services Outposts or the Amazon Web Services Region. |
| `OriginalSnapshotCreateTime` | timestamp | no |  | Specifies the time of the CreateDBSnapshot operation in Coordinated Universal Time (UTC). Doesn't change when the snapshot is copied. |
| `SnapshotDatabaseTime` | timestamp | no |  | The timestamp of the most recent transaction applied to the database that you're backing up. Thus, if you restore a snapshot, SnapshotDatabaseTime is the most recent transaction in the restored DB instance. In contrast, originalSnapshotCreateTime specifies the system time that the snapshot completed.<br>If you back up a read replica, you can determine the replica lag by comparing SnapshotDatabaseTime with originalSnapshotCreateTime. For example, if originalSnapshotCreateTime is two hours later than SnapshotDatabaseTime, then the replica lag is two hours. |
| `DBSystemId` | string | no |  | The Oracle system identifier (SID), which is the name of the Oracle database instance that manages your database files. The Oracle SID is also the name of your CDB. |
| `MultiTenant` | boolean | no |  | Indicates whether the snapshot is of a DB instance using the multi-tenant configuration (TRUE) or the single-tenant configuration (FALSE). |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled. |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | The additional storage volumes associated with the DB snapshot. RDS supports additional storage volumes for RDS for Oracle and RDS for SQL Server. |
| `SnapshotAvailabilityZone` | string | no |  | Specifies the name of the Availability Zone where RDS stores the DB snapshot. This value is valid only for snapshots that RDS stores on a Dedicated Local Zone. |
| `FullSnapshotSizeInBytes` | long | no |  | The full size of the DB snapshot, in bytes.<br>Important:<br>This is not the incremental size of the snapshot. This is the full snapshot size and represents the size of all the blocks that were written to the source volume at the time the snapshot was created. |

### DBSnapshotTenantDatabase

- Kind: structure
- Contains the details of a tenant database in a snapshot of a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSnapshotIdentifier` | string | no |  | The identifier for the snapshot of the DB instance. |
| `DBInstanceIdentifier` | string | no |  | The ID for the DB instance that contains the tenant databases. |
| `DbiResourceId` | string | no |  | The resource identifier of the source CDB instance. This identifier can't be changed and is unique to an Amazon Web Services Region. |
| `EngineName` | string | no |  | The name of the database engine. |
| `SnapshotType` | string | no |  | The type of DB snapshot. |
| `TenantDatabaseCreateTime` | timestamp | no |  | The time the DB snapshot was taken, specified in Coordinated Universal Time (UTC). If you copy the snapshot, the creation time changes. |
| `TenantDBName` | string | no |  | The name of the tenant database. |
| `MasterUsername` | string | no |  | The master username of the tenant database. |
| `TenantDatabaseResourceId` | string | no |  | The resource ID of the tenant database. |
| `CharacterSetName` | string | no |  | The name of the character set of a tenant database. |
| `DBSnapshotTenantDatabaseARN` | string | no |  | The Amazon Resource Name (ARN) for the snapshot tenant database. |
| `NcharCharacterSetName` | string | no |  | The `NCHAR` character set name of the tenant database. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### DBSubnetGroup

- Kind: structure
- Contains the details of an Amazon RDS DB subnet group.<br>This data type is used as a response element in the `DescribeDBSubnetGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the DB subnet group. |
| `DBSubnetGroupDescription` | string | no |  | Provides the description of the DB subnet group. |
| `VpcId` | string | no |  | Provides the VpcId of the DB subnet group. |
| `SubnetGroupStatus` | string | no |  | Provides the status of the DB subnet group. |
| `Subnets` | list<[Subnet](shapes-3.md#subnet)> | no |  | Contains a list of `Subnet` elements. The list of subnets shown here might not reflect the current state of your VPC. For the most up-to-date information, we recommend checking your VPC configuration directly. |
| `DBSubnetGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB subnet group. |
| `SupportedNetworkTypes` | list<string> | no |  | The network type of the DB subnet group.<br>Valid values:<br>- `IPV4`<br>- `DUAL`<br>A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide. |

### DataGroupEndpointAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified data group endpoint name is already in use in your Amazon Web Services account in the current Amazon Web Services Region. Specify a different name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupEndpointNameRequiredFault

- Kind: structure (error, client, HTTP 400)
- You must specify `DataGroupEndpointName` when you enable the data group endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupEndpointQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in you exceeding the allowed number of data group endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupNameInUseFault

- Kind: structure (error, client, HTTP 400)
- The specified data group name is already in use on the DB cluster. For a move, the name is in use on the target DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Amazon RDS couldn't find the specified data group. Verify that the data group identifier is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster already has the maximum number of data groups. For a move, the target DB cluster already has the maximum number of data groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupRestoreConfiguration

- Kind: structure
- Specifies a data group to restore with a DB cluster, and its encryption settings.<br>This data type is used as a request parameter in the `RestoreDBClusterFromSnapshot` and `RestoreDBClusterToPointInTime` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataGroupIdentifier` | string | yes | length 1..255; pattern `^(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the data group in the source DB cluster snapshot or automated backup. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key-value pairs that contains additional contextual information about the data. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for the key to use to encrypt the restored data group. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>If you don't specify a KMS key, a data group that has its own KMS key keeps that key, and a data group that uses the KMS key of the DB cluster uses the KMS key of the restored DB cluster. |

### DataGroupRestoreWindowNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Amazon RDS didn't find a restore window for the specified data group or automated backup. If you specified `RestoreToTime`, no restore window contains that time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `create-failed` |  |
| `active` |  |
| `inaccessible-encryption-credentials` |  |
| `preparing-for-move` |  |
| `cancelling-move` |  |
| `ready-to-move` |  |
| `move-in-progress` |  |
| `deleting` |  |
| `restoring` |  |
| `modifying` |  |

### GlobalCluster

- Kind: structure
- A data type representing an Aurora global database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a global database cluster. |
| `GlobalClusterResourceId` | string | no |  | The Amazon Web Services [partition](https://docs.aws.amazon.com/glossary/latest/reference/glos-chap.html?id=docs_gateway#partition)-unique, immutable identifier for the global database cluster. This identifier is found in Amazon Web Services CloudTrail log entries whenever the Amazon Web Services KMS key for the DB cluster is accessed. |
| `GlobalClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the global database cluster. |
| `Status` | string | no |  | Specifies the current state of this global database cluster. |
| `Engine` | string | no |  | The Aurora database engine used by the global database cluster. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `EngineLifecycleSupport` | string | no |  | The lifecycle type for the global cluster.<br>For more information, see CreateGlobalCluster. |
| `DatabaseName` | string | no |  | The default database name within the new global database cluster. |
| `StorageEncrypted` | boolean | no |  | The storage encryption setting for the global database cluster. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-3.md#storageencryptiontype) | no |  | The type of encryption used to protect data at rest in the global database cluster. Possible values:<br>- `none` - The global database cluster is not encrypted.<br>- `sse-rds` - The global database cluster is encrypted using an Amazon Web Services owned KMS key.<br>- `sse-kms` - The global database cluster is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key. |
| `DeletionProtection` | boolean | no |  | The deletion protection setting for the new global database cluster. |
| `GlobalClusterMembers` | list<[GlobalClusterMember](shapes-3.md#globalclustermember)> | no |  | The list of primary and secondary clusters within the global database cluster. |
| `Endpoint` | string | no |  | The writer endpoint for the new global database cluster. This endpoint always points to the writer DB instance in the current primary cluster. |
| `FailoverState` | [FailoverState](shapes-2.md#failoverstate) | no |  | A data object containing all properties for the current state of an in-process or pending switchover or failover process for this global cluster (Aurora global database). This object is empty unless the `SwitchoverGlobalCluster` or `FailoverGlobalCluster` operation was called on this global cluster. |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### GlobalClusterMember

- Kind: structure
- A data structure with information about any primary and secondary clusters associated with a global cluster (Aurora global database).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for each Aurora DB cluster in the global cluster. |
| `Readers` | list<string> | no |  | The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the global cluster. |
| `IsWriter` | boolean | no |  | Indicates whether the Aurora DB cluster is the primary cluster (that is, has read-write capability) for the global cluster with which it is associated. |
| `GlobalWriteForwardingStatus` | [WriteForwardingStatus](shapes-3.md#writeforwardingstatus) | no |  | The status of write forwarding for a secondary cluster in the global cluster. |
| `SynchronizationStatus` | [GlobalClusterMemberSynchronizationStatus](shapes-2.md#globalclustermembersynchronizationstatus) | no |  | The status of synchronization of each Aurora DB cluster in the global cluster. |

### InsufficientCapacityFault

- Kind: structure (error, client, HTTP 400)
- There isn't enough capacity to create the branch. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Integration

- Kind: structure
- A zero-ETL integration with Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:(cluster\|db):[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The Amazon Resource Name (ARN) of the database used as the source for replication. |
| `TargetArn` | string | no | length 20..2048 | The ARN of the Redshift data warehouse used as the target for replication. |
| `IntegrationName` | string | no | length 1..63; pattern `^[a-zA-Z](?:-?[a-zA-Z0-9]+)*$` | The name of the integration. |
| `IntegrationArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the integration. |
| `KMSKeyId` | string | no |  | The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key used to to encrypt the integration. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Status` | [IntegrationStatus](shapes-2.md#integrationstatus) | no |  | The current status of the integration. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |
| `ErrorMessage` | string | no |  | A message describing any error that occurred for the integration. |
| `IntegrationCreateTime` | timestamp | no |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `DataFilter` | string | no | length 1..25600; pattern `^[a-zA-Z0-9_ "\\\-$,*.:?+\/]*$` | Data filters for the integration. These filters determine which tables from the source database are sent to the target Amazon Redshift data warehouse. |
| `Description` | string | no | length 0..1000; pattern `.*` | A description of the integration. |
| `DataRules` | string | no | length 1..2097152 | Data rules for the integration, provided as a JSON string. |
| `CreateTime` | timestamp | no |  | The time when the integration was created, in Universal Coordinated Time (UTC). |
| `Errors` | list<[IntegrationError](shapes-2.md#integrationerror)> | no |  | Any errors associated with the integration. |
| `Statistics` | [IntegrationStatistics](shapes-3.md#integrationstatistics) | no |  | Replication statistics for the integration. The service returns this field only for integrations with an Amazon S3 Tables target, and only when you describe a single integration. |

### IntegrationStatistics

- Kind: structure
- Statistics for an integration with an Amazon S3 Tables target, such as replication lag and table counts. The service returns them only when you describe a single integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationLagMilliseconds` | long | no |  | The replication lag, in milliseconds, between the source and the Amazon S3 Tables target. |
| `TablesReplicating` | long | no |  | The number of tables that the integration is currently replicating. |
| `TablesErrored` | long | no |  | The number of tables that are in an error state. |
| `TablesDropped` | long | no |  | The number of tables that the integration has dropped from replication. |

### InvalidBranchSourceFault

- Kind: structure (error, client, HTTP 400)
- You can't create a branch from the specified source because its configuration doesn't support branches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidBranchStateFault

- Kind: structure (error, client, HTTP 400)
- The branch isn't in a valid state for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterGroupAutomatedBackupStateFault

- Kind: structure (error, client, HTTP 400)
- The automated backup of the DB cluster group isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterGroupSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The DB cluster group snapshot isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Option

- Kind: structure
- The details of an option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionName` | string | no |  | The name of the option. |
| `OptionDescription` | string | no |  | The description of the option. |
| `Persistent` | boolean | no |  | Indicates whether this option is persistent. |
| `Permanent` | boolean | no |  | Indicates whether this option is permanent. |
| `Port` | integer | no |  | If required, the port configured for this option to use. |
| `OptionVersion` | string | no |  | The version of the option. |
| `OptionSettings` | list<[OptionSetting](shapes-2.md#optionsetting)> | no |  | The option settings for this option. |
| `DBSecurityGroupMemberships` | list<[DBSecurityGroupMembership](shapes-1.md#dbsecuritygroupmembership)> | no |  | If the option requires access to a port, then this DB security group allows access to the port. |
| `VpcSecurityGroupMemberships` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | If the option requires access to a port, then this VPC security group allows access to the port. |

### OptionGroup

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | no |  | Specifies the name of the option group. |
| `OptionGroupDescription` | string | no |  | Provides a description of the option group. |
| `EngineName` | string | no |  | Indicates the name of the engine that this option group can be applied to. |
| `MajorEngineVersion` | string | no |  | Indicates the major engine version associated with this option group. |
| `Options` | list<[Option](shapes-3.md#option)> | no |  | Indicates what options are available in the option group. |
| `AllowsVpcAndNonVpcInstanceMemberships` | boolean | no |  | Indicates whether this option group can be applied to both VPC and non-VPC instances. The value `true` indicates the option group can be applied to both VPC and non-VPC instances. |
| `VpcId` | string | no |  | If AllowsVpcAndNonVpcInstanceMemberships is `false`, this field is blank. If AllowsVpcAndNonVpcInstanceMemberships is `true` and this field is blank, then this option group can be applied to both VPC and non-VPC instances. If this field contains a value, then this option group can only be applied to instances that are in the VPC indicated by this field. |
| `OptionGroupArn` | string | no |  | Specifies the Amazon Resource Name (ARN) for the option group. |
| `SourceOptionGroup` | string | no |  | Specifies the name of the option group from which this option group is copied. |
| `SourceAccountId` | string | no |  | Specifies the Amazon Web Services account ID for the option group from which this option group is copied. |
| `CopyTimestamp` | timestamp | no |  | Indicates when the option group was copied. |
| `SourceRegion` | string | no |  | Specifies the Amazon Web Services Region for the option group from which this option group is copied. |

### StorageEncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `sse-kms` |  |
| `sse-rds` |  |

### StorageQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed amount of storage available across all DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StorageTypeNotAvailableFault

- Kind: structure (error, client, HTTP 400)
- The `aurora-iopt1` storage type isn't available, because you modified the DB cluster to use this storage type less than one month ago.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StorageTypeNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- The specified `StorageType` can't be associated with the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Subnet

- Kind: structure
- This data type is used as a response element for the `DescribeDBSubnetGroups` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | The identifier of the subnet. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  |  |
| `SubnetOutpost` | [Outpost](shapes-2.md#outpost) | no |  | If the subnet is associated with an Outpost, this value specifies the Outpost.<br>For more information about RDS on Outposts, see [Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide. |
| `SubnetStatus` | string | no |  | The status of the subnet. |

### SubnetAlreadyInUse

- Kind: structure (error, client, HTTP 400)
- The DB subnet is already in use in the Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionAlreadyExistFault

- Kind: structure (error, client, HTTP 400)
- The supplied subscription name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionCategoryNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The supplied category does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The subscription name does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SupportedEngineLifecycle

- Kind: structure
- This data type is used as a response element in the operation `DescribeDBMajorEngineVersions`.<br>You can use the information that this data type returns to plan for upgrades.<br>This data type only returns information for the open source engines Amazon RDS for MariaDB, Amazon RDS for MySQL, Amazon RDS for PostgreSQL, Aurora MySQL, and Aurora PostgreSQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleSupportName` | [LifecycleSupportName](shapes-2.md#lifecyclesupportname) | yes |  | The type of lifecycle support that the engine version is in.<br>This parameter returns the following values:<br>- `open-source-rds-standard-support` - Indicates RDS standard support or Aurora standard support.<br>- `open-source-rds-extended-support` - Indicates Amazon RDS Extended Support.<br>For Amazon RDS for MySQL, Amazon RDS for PostgreSQL, Aurora MySQL, and Aurora PostgreSQL, this parameter returns both `open-source-rds-standard-support` and `open-source-rds-extended-support`.<br>For Amazon RDS for MariaDB, this parameter only returns the value `open-source-rds-standard-support`.<br>For information about Amazon RDS Extended Support, see [Amazon RDS Extended Support with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html) in the Amazon RDS User Guide and [Amazon RDS Extended Support with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/extended-support.html) in the Amazon Aurora User Guide. |
| `LifecycleSupportStartDate` | timestamp | yes |  | The start date for the type of support returned by `LifecycleSupportName`. |
| `LifecycleSupportEndDate` | timestamp | yes |  | The end date for the type of support returned by `LifecycleSupportName`. |

### SwitchoverDetail

- Kind: structure
- Contains the details about a blue/green deployment.<br>For more information, see [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) in the Amazon RDS User Guide and [Using Amazon RDS Blue/Green Deployments for database updates](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceMember` | string | no | length 1..2048; pattern `^arn:[A-Za-z][0-9A-Za-z-:._]*$` | The Amazon Resource Name (ARN) of a resource in the blue environment. |
| `TargetMember` | string | no | length 1..2048; pattern `^arn:[A-Za-z][0-9A-Za-z-:._]*$` | The Amazon Resource Name (ARN) of a resource in the green environment. |
| `Status` | string | no |  | The switchover status of a resource in a blue/green deployment.<br>Values:<br>- `PROVISIONING` - The resource is being prepared to switch over.<br>- `AVAILABLE` - The resource is ready to switch over.<br>- `SWITCHOVER_IN_PROGRESS` - The resource is being switched over.<br>- `SWITCHOVER_COMPLETED` - The resource has been switched over.<br>- `SWITCHOVER_FAILED` - The resource attempted to switch over but failed.<br>- `MISSING_SOURCE` - The source resource has been deleted.<br>- `MISSING_TARGET` - The target resource has been deleted. |

### Tag

- Kind: structure
- Metadata assigned to an Amazon RDS resource consisting of a key-value pair.<br>For more information, see [Tagging Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the Amazon RDS User Guide or [Tagging Amazon Aurora and Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | A key is the required name of the tag. The string value can be from 1 to 128 Unicode characters in length and can't be prefixed with `aws:` or `rds:`. The string can only contain only the set of Unicode letters, digits, white-space, '\_', '.', ':', '/', '=', '+', '-', '@' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-@]\*)$"). |
| `Value` | string | no |  | A value is the optional value of the tag. The string value can be from 1 to 256 Unicode characters in length and can't be prefixed with `aws:` or `rds:`. The string can only contain only the set of Unicode letters, digits, white-space, '\_', '.', ':', '/', '=', '+', '-', '@' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-@]\*)$"). |

### TagSpecification

- Kind: structure
- The tags to apply to resources when creating or modifying a DB instance or DB cluster, or when copying a DB instance snapshot. When you specify a tag, you must specify the resource type to tag, otherwise the request will fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The type of resource to tag on creation.<br>Valid Values:<br>- `auto-backup` - The DB instance's automated backup.<br>- `cluster-auto-backup` - The DB cluster's automated backup.<br>- `og` - The copied option group. Valid only for `CopyDBSnapshot`. |
| `Tags` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### TargetConnectionNetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### TargetHealth

- Kind: structure
- Information about the connection health of an RDS Proxy target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [TargetState](shapes-3.md#targetstate) | no |  | The current state of the connection health lifecycle for the RDS Proxy target. The following is a typical lifecycle example for the states of an RDS Proxy target:<br>`registering` > `unavailable` > `available` > `unavailable` > `available` |
| `Reason` | [TargetHealthReason](shapes-3.md#targethealthreason) | no |  | The reason for the current health `State` of the RDS Proxy target. |
| `Description` | string | no |  | A description of the health of the RDS Proxy target. If the `State` is `AVAILABLE`, a description is not included. |

### TargetHealthReason

- Kind: enum

| Value | Description |
|---|---|
| `UNREACHABLE` |  |
| `CONNECTION_FAILED` |  |
| `AUTH_FAILURE` |  |
| `PENDING_PROXY_CAPACITY` |  |
| `INVALID_REPLICATION_STATE` |  |
| `PROMOTED` |  |

### TargetResourceConfiguration

- Kind: structure
- The configuration for a single resource in the green environment of a blue/green deployment.<br>Use `SourceArn` to identify a resource in the blue environment. Amazon RDS creates the corresponding resource in the green environment using this configuration.<br>This data type is a request parameter of the `CreateBlueGreenDeployment` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 39..255; pattern `^arn:aws[a-z-]*:rds(-[a-z]+)?:[a-z0-9-]*:[0-9]{12}:(cluster\|db):[a-zA-Z][a-zA-Z0-9-]{0,62}$` | The Amazon Resource Name (ARN) of the DB cluster or DB instance in the blue environment to which this configuration applies. |
| `TargetKmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:\-\/]+$` | The Amazon Web Services KMS key identifier for encryption of the corresponding resource in the green environment.<br>The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.<br>Specify this setting in either of the following cases:<br>- You want the green resource to use a different KMS key than the blue resource.<br>- The blue resource is unencrypted and you want to encrypt the green resource.<br>For Aurora, encryption applies at the DB cluster level. Specify a DB cluster ARN in `SourceArn`. All DB instances in that cluster use the same KMS key.<br>For RDS, encryption applies at the DB instance level. Specify a DB instance ARN in `SourceArn`. To encrypt read replicas, include a separate entry for each one. Each entry can specify a different KMS key. |

### TargetRole

- Kind: enum

| Value | Description |
|---|---|
| `READ_WRITE` |  |
| `READ_ONLY` |  |
| `UNKNOWN` |  |

### TargetState

- Kind: enum

| Value | Description |
|---|---|
| `REGISTERING` |  |
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |
| `UNUSED` |  |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `RDS_INSTANCE` |  |
| `RDS_SERVERLESS_ENDPOINT` |  |
| `TRACKED_CLUSTER` |  |

### TenantDatabase

- Kind: structure
- A tenant database in the DB instance. This data type is an element in the response to the `DescribeTenantDatabases` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantDatabaseCreateTime` | timestamp | no |  | The creation time of the tenant database. |
| `DBInstanceIdentifier` | string | no |  | The ID of the DB instance that contains the tenant database. |
| `TenantDBName` | string | no |  | The database name of the tenant database. |
| `Status` | string | no |  | The status of the tenant database. |
| `MasterUsername` | string | no |  | The master username of the tenant database. |
| `DbiResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the DB instance. |
| `TenantDatabaseResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the tenant database. |
| `TenantDatabaseARN` | string | no |  | The Amazon Resource Name (ARN) for the tenant database. |
| `CharacterSetName` | string | no |  | The character set of the tenant database. |
| `NcharCharacterSetName` | string | no |  | The `NCHAR` character set name of the tenant database. |
| `DeletionProtection` | boolean | no |  | Specifies whether deletion protection is enabled for the DB instance. |
| `PendingModifiedValues` | [TenantDatabasePendingModifiedValues](shapes-3.md#tenantdatabasependingmodifiedvalues) | no |  | Information about pending changes for a tenant database. |
| `MasterUserSecret` | [MasterUserSecret](shapes-2.md#masterusersecret) | no |  |  |
| `TagList` | list<[Tag](shapes-3.md#tag)> | no |  |  |

### TenantDatabaseAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You attempted to either create a tenant database that already exists or modify a tenant database to use the name of an existing tenant database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TenantDatabaseNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified tenant database wasn't found in the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TenantDatabasePendingModifiedValues

- Kind: structure
- A response element in the `ModifyTenantDatabase` operation that describes changes that will be applied. Specific changes are identified by subelements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterUserPassword` | string | no | sensitive | The master password for the tenant database. |
| `TenantDBName` | string | no |  | The name of the tenant database. |

### TenantDatabaseQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You attempted to create more tenant databases than are permitted in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Timezone

- Kind: structure
- A time zone associated with a `DBInstance` or a `DBSnapshot`. This data type is an element in the response to the `DescribeDBInstances`, the `DescribeDBSnapshots`, and the `DescribeDBEngineVersions` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimezoneName` | string | no |  | The name of the time zone. |

### UnsupportedDBEngineVersionFault

- Kind: structure (error, client, HTTP 400)
- The specified DB engine version isn't supported for Aurora Limitless Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpgradeRolloutOrder

- Kind: enum

| Value | Description |
|---|---|
| `first` |  |
| `second` |  |
| `last` |  |

### UpgradeTarget

- Kind: structure
- The version of the database engine that a DB instance can be upgraded to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the upgrade target database engine. |
| `EngineVersion` | string | no |  | The version number of the upgrade target database engine. |
| `Description` | string | no |  | The version of the database engine that a DB instance can be upgraded to. |
| `AutoUpgrade` | boolean | no |  | Indicates whether the target version is applied to any source DB instances that have `AutoMinorVersionUpgrade` set to true.<br>This parameter is dynamic, and is set by RDS. |
| `IsMajorVersionUpgrade` | boolean | no |  | Indicates whether upgrading to the target version requires upgrading the major version of the database engine. |
| `SupportedEngineModes` | list<string> | no |  | A list of the supported DB engine modes for the target engine version. |
| `SupportsParallelQuery` | boolean | no |  | Indicates whether you can use Aurora parallel query with the target engine version. |
| `SupportsGlobalDatabases` | boolean | no |  | Indicates whether you can use Aurora global databases with the target engine version. |
| `SupportsBabelfish` | boolean | no |  | Indicates whether you can use Babelfish for Aurora PostgreSQL with the target engine version. |
| `SupportsLimitlessDatabase` | boolean | no |  | Indicates whether the DB engine version supports Aurora Limitless Database. |
| `SupportsLocalWriteForwarding` | boolean | no |  | Indicates whether the target engine version supports forwarding write operations from reader DB instances to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `SupportsIntegrations` | boolean | no |  | Indicates whether the DB engine version supports zero-ETL integrations with Amazon Redshift. |

### UserAuthConfig

- Kind: structure
- Specifies the details of authentication used by a proxy to log in as a specific database user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..1000; pattern `.*` | A user-specified description about the authentication used by a proxy to log in as a specific database user. |
| `UserName` | string | no | length 1..128 | The name of the database user to which the proxy connects. |
| `AuthScheme` | [AuthScheme](shapes-1.md#authscheme) | no |  | The type of authentication that the proxy uses for connections from the proxy to the underlying database. |
| `SecretArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) representing the secret that the proxy uses to authenticate to the RDS DB instance or Aurora DB cluster. These secrets are stored within Amazon Secrets Manager. |
| `IAMAuth` | [IAMAuthMode](shapes-2.md#iamauthmode) | no |  | A value that indicates whether to require or disallow Amazon Web Services Identity and Access Management (IAM) authentication for connections to the proxy. The `ENABLED` value is valid only for proxies with RDS for Microsoft SQL Server. |
| `ClientPasswordAuthType` | [ClientPasswordAuthType](shapes-1.md#clientpasswordauthtype) | no |  | The type of authentication the proxy uses for connections from clients. The following values are defaults for the corresponding engines:<br>- RDS for MySQL: `MYSQL_CACHING_SHA2_PASSWORD`<br>- RDS for SQL Server: `SQL_SERVER_AUTHENTICATION`<br>- RDS for PostgreSQL: `POSTGRES_SCRAM_SHA2_256` |

### UserAuthConfigInfo

- Kind: structure
- Returns the details of authentication used by a proxy to log in as a specific database user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A user-specified description about the authentication used by a proxy to log in as a specific database user. |
| `UserName` | string | no |  | The name of the database user to which the proxy connects. |
| `AuthScheme` | [AuthScheme](shapes-1.md#authscheme) | no |  | The type of authentication that the proxy uses for connections from the proxy to the underlying database. |
| `SecretArn` | string | no |  | The Amazon Resource Name (ARN) representing the secret that the proxy uses to authenticate to the RDS DB instance or Aurora DB cluster. These secrets are stored within Amazon Secrets Manager. |
| `IAMAuth` | [IAMAuthMode](shapes-2.md#iamauthmode) | no |  | Whether to require or disallow Amazon Web Services Identity and Access Management (IAM) authentication for connections to the proxy. |
| `ClientPasswordAuthType` | [ClientPasswordAuthType](shapes-1.md#clientpasswordauthtype) | no |  | The type of authentication the proxy uses for connections from clients. |

### ValidAdditionalStorageOptions

- Kind: structure
- Contains the valid options for additional storage volumes for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportsAdditionalStorageVolumes` | boolean | no |  | Indicates whether the DB instance supports additional storage volumes. |
| `Volumes` | list<[ValidVolumeOptions](shapes-3.md#validvolumeoptions)> | no |  | The valid additional storage volume options for the DB instance. |

### ValidDBInstanceModificationsMessage

- Kind: structure
- Information about valid modifications that you can make to your DB instance. Contains the result of a successful call to the `DescribeValidDBInstanceModifications` action. You can use this information when you call `ModifyDBInstance`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Storage` | list<[ValidStorageOptions](shapes-3.md#validstorageoptions)> | no |  | Valid storage options for your DB instance. |
| `ValidProcessorFeatures` | list<[AvailableProcessorFeature](shapes-1.md#availableprocessorfeature)> | no |  | Valid processor features for your DB instance. |
| `SupportsDedicatedLogVolume` | boolean | no |  | Indicates whether a DB instance supports using a dedicated log volume (DLV). |
| `AdditionalStorage` | [ValidAdditionalStorageOptions](shapes-3.md#validadditionalstorageoptions) | no |  | The valid additional storage options for the DB instance. |

### ValidStorageOptions

- Kind: structure
- Information about valid modifications that you can make to your DB instance. Contains the result of a successful call to the `DescribeValidDBInstanceModifications` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageType` | string | no |  | The valid storage types for your DB instance. For example: gp2, gp3, io1, io2. |
| `StorageSize` | list<[Range](shapes-2.md#range)> | no |  | The valid range of storage in gibibytes (GiB). For example, 100 to 16,384. |
| `ProvisionedIops` | list<[Range](shapes-2.md#range)> | no |  | The valid range of provisioned IOPS. For example, 1000-256,000. |
| `IopsToStorageRatio` | list<[DoubleRange](shapes-1.md#doublerange)> | no |  | The valid range of Provisioned IOPS to gibibytes of storage multiplier. For example, 3-10, which means that provisioned IOPS can be between 3 and 10 times storage. |
| `ProvisionedStorageThroughput` | list<[Range](shapes-2.md#range)> | no |  | The valid range of provisioned storage throughput. For example, 500-4,000 mebibytes per second (MiBps). |
| `StorageThroughputToIopsRatio` | list<[DoubleRange](shapes-1.md#doublerange)> | no |  | The valid range of storage throughput to provisioned IOPS ratios. For example, 0-0.25. |
| `SupportsStorageAutoscaling` | boolean | no |  | Indicates whether or not Amazon RDS can automatically scale storage for DB instances that use the new instance class. |

### ValidVolumeOptions

- Kind: structure
- Contains the valid options for an additional storage volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeName` | string | no |  | The name of the additional storage volume. |
| `Storage` | list<[ValidStorageOptions](shapes-3.md#validstorageoptions)> | no |  | The valid storage options for the additional storage volume. |

### VpcEncryptionControlViolationException

- Kind: structure (error, client, HTTP 400)
- The operation violates VPC encryption control settings. Make sure that your DB instance type supports the Nitro encryption-in-transit capability, or modify your VPC's encryption controls to not enforce encryption-in-transit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VpcSecurityGroupMembership

- Kind: structure
- This data type is used as a response element for queries on VPC security group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no |  | The name of the VPC security group. |
| `Status` | string | no |  | The membership status of the VPC security group.<br>Currently, the only valid status is `active`. |

### WriteForwardingStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |
| `unknown` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `DBEngineVersion`: the model description of `Status` says "The status of the DB engine version, either available or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Interim update: the sections `BranchAlreadyExistsFault`, `BranchNotFoundFault`, `BranchQuotaExceededFault`, `BranchScalingConfiguration`, `BranchStatus`, `DBCluster`, `DBClusterAutomatedBackup`, `DBClusterGroupAlreadyExistsFault`, `DBClusterGroupAutomatedBackupNotFoundFault`, `DBClusterGroupAutomatedBackupStatus`, `DBClusterGroupEngine`, `DBClusterGroupMember`, `DBClusterGroupMemberQuotaExceededFault`, `DBClusterGroupNotFoundFault`, `DBClusterGroupPendingModifiedValues`, `DBClusterGroupQuotaExceededFault`, `DBClusterGroupSnapshotAlreadyExistsFault`, `DBClusterGroupSnapshotNotFoundFault`, `DBClusterGroupSnapshotQuotaExceededFault`, `DBClusterGroupSnapshotStatus`, `DBClusterGroupSnapshotType`, `DBClusterGroupStatus`, `DBClusterSnapshot`, `DBClusterSnapshotDataGroupNotFoundFault`, `DBInstance`, `DBInstanceAutomatedBackup`, `DBSnapshot`, `DataGroupEndpointAlreadyExistsFault`, `DataGroupEndpointNameRequiredFault`, `DataGroupEndpointQuotaExceededFault`, `DataGroupNameInUseFault`, `DataGroupNotFoundFault`, `DataGroupQuotaExceededFault`, `DataGroupRestoreConfiguration`, `DataGroupRestoreWindowNotFoundFault`, `DataGroupStatus`, `GlobalCluster`, `InsufficientCapacityFault`, `Integration`, `IntegrationStatistics`, `InvalidBranchSourceFault`, `InvalidBranchStateFault`, `InvalidDBClusterGroupAutomatedBackupStateFault`, `InvalidDBClusterGroupSnapshotStateFault`, `StorageEncryptionType` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
