---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service data types (rds) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rds`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json#L23643-L23656 (shape `IssueDetails`, lines 23643-23656 of the model file, verbatim):

```json
    "com.amazonaws.rds#IssueDetails": {
      "type": "structure",
      "members": {
        "PerformanceIssueDetails": {
          "target": "com.amazonaws.rds#PerformanceIssueDetails",
          "traits": {
            "smithy.api#documentation": "<p>A detailed description of the issue when the recommendation category is <code>performance</code>.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The details of an issue with your DB instances, DB clusters, and DB parameter groups.</p>"
      }
    },
```

## Options / Props

### ClusterPendingModifiedValues

- Kind: structure
- This data type is used as a response element in the `ModifyDBCluster` operation and contains changes that will be applied during the next maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PendingCloudwatchLogsExports` | [PendingCloudwatchLogsExports](shapes-2.md#pendingcloudwatchlogsexports) | no |  |  |
| `DBClusterIdentifier` | string | no |  | The DBClusterIdentifier value for the DB cluster. |
| `MasterUserPassword` | string | no | sensitive | The master credentials for the DB cluster. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `EngineVersion` | string | no |  | The database engine version. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automatic DB snapshots are retained. |
| `StorageType` | string | no |  | The storage type for the DB cluster. |
| `AllocatedStorage` | integer | no |  | The allocated storage size in gibibytes (GiB) for all database engines except Amazon Aurora. For Aurora, `AllocatedStorage` always returns 1, because Aurora DB cluster storage size isn't fixed, but instead automatically adjusts as needed. |
| `RdsCustomClusterConfiguration` | [RdsCustomClusterConfiguration](shapes-2.md#rdscustomclusterconfiguration) | no |  | Reserved for future use. |
| `Iops` | integer | no |  | The Provisioned IOPS (I/O operations per second) value. This setting is only for non-Aurora Multi-AZ DB clusters. |
| `CertificateDetails` | [CertificateDetails](shapes-1.md#certificatedetails) | no |  |  |
| `VPCNetworkingEnabled` | boolean | no |  | Indicates whether the DB cluster will use VPC networking after a pending networking change completes. For a pending move to a different DB subnet group, the value is `true`.<br>Valid for Cluster Type: Aurora DB clusters only |
| `InternetAccessGatewayEnabled` | boolean | no |  | Indicates whether the DB cluster will use an internet access gateway after a pending networking change completes.<br>Valid for Cluster Type: Aurora PostgreSQL DB clusters only |

### DBRecommendation

- Kind: structure
- The recommendation for your DB instances, DB clusters, and DB parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no |  | The unique identifier of the recommendation. |
| `TypeId` | string | no |  | A value that indicates the type of recommendation. This value determines how the description is rendered. |
| `Severity` | string | no |  | The severity level of the recommendation. The severity level can help you decide the urgency with which to address the recommendation.<br>Valid values:<br>- `high`<br>- `medium`<br>- `low`<br>- `informational` |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the RDS resource associated with the recommendation. |
| `Status` | string | no |  | The current status of the recommendation.<br>Valid values:<br>- `active` - The recommendations which are ready for you to apply.<br>- `pending` - The applied or scheduled recommendations which are in progress.<br>- `resolved` - The recommendations which are completed.<br>- `dismissed` - The recommendations that you dismissed. |
| `CreatedTime` | timestamp | no |  | The time when the recommendation was created. For example, `2023-09-28T01:13:53.931000+00:00`. |
| `UpdatedTime` | timestamp | no |  | The time when the recommendation was last updated. |
| `Detection` | string | no |  | A short description of the issue identified for this recommendation. The description might contain markdown. |
| `Recommendation` | string | no |  | A short description of the recommendation to resolve an issue. The description might contain markdown. |
| `Description` | string | no |  | A detailed description of the recommendation. The description might contain markdown. |
| `Reason` | string | no |  | The reason why this recommendation was created. The information might contain markdown. |
| `RecommendedActions` | list<[RecommendedAction](shapes-2.md#recommendedaction)> | no |  | A list of recommended actions. |
| `Category` | string | no |  | The category of the recommendation.<br>Valid values:<br>- `performance efficiency`<br>- `security`<br>- `reliability`<br>- `cost optimization`<br>- `operational excellence`<br>- `sustainability` |
| `Source` | string | no |  | The Amazon Web Services service that generated the recommendations. |
| `TypeDetection` | string | no |  | A short description of the recommendation type. The description might contain markdown. |
| `TypeRecommendation` | string | no |  | A short description that summarizes the recommendation to fix all the issues of the recommendation type. The description might contain markdown. |
| `Impact` | string | no |  | A short description that explains the possible impact of an issue. |
| `AdditionalInfo` | string | no |  | Additional information about the recommendation. The information might contain markdown. |
| `Links` | list<[DocLink](shapes-1.md#doclink)> | no |  | A link to documentation that provides additional information about the recommendation. |
| `IssueDetails` | [IssueDetails](shapes-2.md#issuedetails) | no |  | Details of the issue that caused the recommendation. |

### DBSecurityGroup

- Kind: structure
- Contains the details for an Amazon RDS DB security group.<br>This data type is used as a response element in the `DescribeDBSecurityGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | Provides the Amazon Web Services ID of the owner of a specific DB security group. |
| `DBSecurityGroupName` | string | no |  | Specifies the name of the DB security group. |
| `DBSecurityGroupDescription` | string | no |  | Provides the description of the DB security group. |
| `VpcId` | string | no |  | Provides the VpcId of the DB security group. |
| `EC2SecurityGroups` | list<[EC2SecurityGroup](shapes-1.md#ec2securitygroup)> | no |  | Contains a list of `EC2SecurityGroup` elements. |
| `IPRanges` | list<[IPRange](shapes-2.md#iprange)> | no |  | Contains a list of `IPRange` elements. |
| `DBSecurityGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB security group. |

### EngineDefaults

- Kind: structure
- Contains the result of a successful invocation of the `DescribeEngineDefaultParameters` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | no |  | Specifies the name of the DB parameter group family that the engine default parameters apply to. |
| `Marker` | string | no |  | An optional pagination token provided by a previous EngineDefaults request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` . |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | Contains a list of engine default parameters. |

### Event

- Kind: structure
- This data type is used as a response element in the [DescribeEvents](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeEvents.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | Provides the identifier for the source of the event. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | Specifies the source type for this event. |
| `Message` | string | no |  | Provides the text of this event. |
| `EventCategories` | list<string> | no |  | Specifies the category for the event. |
| `Date` | timestamp | no |  | Specifies the date and time of the event. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) for the event. |

### FailoverState

- Kind: structure
- Contains the state of scheduled or in-process operations on a global cluster (Aurora global database). This data type is empty unless a switchover or failover operation is scheduled or is in progress on the Aurora global database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FailoverStatus](shapes-1.md#failoverstatus) | no |  | The current status of the global cluster. Possible values are as follows:<br>- pending – The service received a request to switch over or fail over the global cluster. The global cluster's primary DB cluster and the specified secondary DB cluster are being verified before the operation starts.<br>- failing-over – Aurora is promoting the chosen secondary Aurora DB cluster to become the new primary DB cluster to fail over the global cluster.<br>- cancelling – The request to switch over or fail over the global cluster was cancelled and the primary Aurora DB cluster and the selected secondary Aurora DB cluster are returning to their previous states.<br>- switching-over – This status covers the range of Aurora internal operations that take place during the switchover process, such as demoting the primary Aurora DB cluster, promoting the secondary Aurora DB cluster, and synchronizing replicas. |
| `FromDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Aurora DB cluster that is currently being demoted, and which is associated with this state. |
| `ToDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Aurora DB cluster that is currently being promoted, and which is associated with this state. |
| `IsDataLossAllowed` | boolean | no |  | Indicates whether the operation is a global switchover or a global failover. If data loss is allowed, then the operation is a global failover. Otherwise, it's a switchover. |

### Filter

- Kind: structure
- A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>Note:<br>Currently, wildcards are not supported in filters.<br>The following actions can be filtered:<br>- `DescribeDBCapacityReservations`<br>- `DescribeDBClusterBacktracks`<br>- `DescribeDBClusterEndpoints`<br>- `DescribeDBClusters`<br>- `DescribeDBInstances`<br>- `DescribeDBRecommendations`<br>- `DescribeDBShardGroups`<br>- `DescribePendingMaintenanceActions`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | yes |  | One or more filter values. Filter values are case-sensitive. |

### GlobalClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The `GlobalClusterIdentifier` already exists. Specify a new global database identifier (unique name) to create a new global database cluster or to rename an existing one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalClusterMemberSynchronizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `connected` |  |
| `pending-resync` |  |

### GlobalClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The `GlobalClusterIdentifier` doesn't refer to an existing global database cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of global database clusters for this account is already at the maximum allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IAMAuthMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `REQUIRED` |  |
| `ENABLED` |  |

### IPRange

- Kind: structure
- This data type is used as a response element in the `DescribeDBSecurityGroups` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The status of the IP range. Status can be "authorizing", "authorized", "revoking", and "revoked". |
| `CIDRIP` | string | no |  | The IP range. |

### IamRoleMissingPermissionsFault

- Kind: structure (error, client, HTTP 400)
- The IAM role requires additional permissions to export to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IamRoleNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The IAM role is missing for exporting to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InstanceQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientAvailableIPsInSubnetFault

- Kind: structure (error, client, HTTP 400)
- The requested operation can't be performed because there aren't enough available IP addresses in the proxy's subnets. Add more CIDR blocks to the VPC or remove IP address that aren't required from the subnets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDBClusterCapacityFault

- Kind: structure (error, client, HTTP 403)
- The DB cluster doesn't have enough capacity for the current operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDBInstanceCapacityFault

- Kind: structure (error, client, HTTP 400)
- The specified DB instance class isn't available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientStorageClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- There is insufficient storage available for the current action. You might be able to resolve this error by updating your subnet group to use different Availability Zones that have more storage available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The integration you are trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationConflictOperationFault

- Kind: structure (error, client, HTTP 400)
- A conflicting conditional operation is currently in progress against this resource. Typically occurs when there are multiple requests being made to the same resource at the same time, and these requests conflict with each other.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationError

- Kind: structure
- An error associated with a zero-ETL integration with Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes |  | The error code associated with the integration. |
| `ErrorMessage` | string | no |  | A message explaining the error. |

### IntegrationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified integration could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You can't crate any more zero-ETL integrations because the quota has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `active` |  |
| `modifying` |  |
| `failed` |  |
| `deleting` |  |
| `syncing` |  |
| `needs_attention` |  |

### InvalidBlueGreenDeploymentStateFault

- Kind: structure (error, client, HTTP 400)
- The blue/green deployment can't be switched over or deleted because there is an invalid configuration in the green environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCustomDBEngineVersionStateFault

- Kind: structure (error, client, HTTP 400)
- You can't delete the CEV.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBCapacityReservationStateFault

- Kind: structure (error, client, HTTP 400)
- The DB capacity reservation isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterAutomatedBackupStateFault

- Kind: structure (error, client, HTTP 400)
- The automated backup is in an invalid state. For example, this automated backup is associated with an active cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- `Capacity` isn't a valid Aurora Serverless DB cluster capacity. Valid capacity values are `2`, `4`, `8`, `16`, `32`, `64`, `128`, and `256`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterEndpointStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation can't be performed on the endpoint while the endpoint is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The supplied value isn't a valid DB cluster snapshot state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation can't be performed while the cluster is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBInstanceAutomatedBackupStateFault

- Kind: structure (error, client, HTTP 400)
- The automated backup is in an invalid state. For example, this automated backup is associated with an active instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBInstanceStateFault

- Kind: structure (error, client, HTTP 400)
- The DB instance isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB parameter group is in use or is in an invalid state. If you are attempting to delete the parameter group, you can't delete it when the parameter group is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBProxyEndpointStateFault

- Kind: structure (error, client, HTTP 400)
- You can't perform this operation while the DB proxy endpoint is in a particular state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBProxyStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation can't be performed while the proxy is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSecurityGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the DB security group doesn't allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBShardGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB shard group must be in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the DB snapshot doesn't allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSubnetGroupFault

- Kind: structure (error, client, HTTP 400)
- The DBSubnetGroup doesn't belong to the same VPC as that of an existing cross-region read replica of the same source instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSubnetGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The DB subnet group cannot be deleted because it's in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSubnetStateFault

- Kind: structure (error, client, HTTP 400)
- The DB subnet isn't in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEventSubscriptionStateFault

- Kind: structure (error, client, HTTP 400)
- This error can occur if someone else is modifying a subscription. You should retry the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidExportOnlyFault

- Kind: structure (error, client, HTTP 400)
- The export is invalid for exporting to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidExportSourceStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the export snapshot is invalid for exporting to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidExportTaskStateFault

- Kind: structure (error, client, HTTP 400)
- You can't cancel an export task that has completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidGlobalClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The global cluster is in an invalid state and can't perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidIntegrationStateFault

- Kind: structure (error, client, HTTP 400)
- The integration is in an invalid state and can't perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidOptionGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The option group isn't in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidResourceStateFault

- Kind: structure (error, client, HTTP 400)
- The operation can't be performed because another operation is in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRestoreFault

- Kind: structure (error, client, HTTP 400)
- Cannot restore from VPC backup to non-VPC DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidS3BucketFault

- Kind: structure (error, client, HTTP 400)
- The specified Amazon S3 bucket name can't be found or Amazon RDS isn't authorized to access the specified Amazon S3 bucket. Verify the SourceS3BucketName and S3IngestionRoleArn values and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- The requested subnet is invalid, or multiple subnets were requested that are not all in a common VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The DB subnet group doesn't cover all Availability Zones after it's created because of users' change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IssueDetails

- Kind: structure
- The details of an issue with your DB instances, DB clusters, and DB parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PerformanceIssueDetails` | [PerformanceIssueDetails](shapes-2.md#performanceissuedetails) | no |  | A detailed description of the issue when the recommendation category is `performance`. |

### KMSKeyNotAccessibleFault

- Kind: structure (error, client, HTTP 400)
- An error occurred accessing an Amazon Web Services KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecycleSupportName

- Kind: enum

| Value | Description |
|---|---|
| `open-source-rds-standard-support` |  |
| `open-source-rds-extended-support` |  |

### LimitlessDatabase

- Kind: structure
- Contains details for Aurora Limitless Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [LimitlessDatabaseStatus](shapes-2.md#limitlessdatabasestatus) | no |  | The status of Aurora Limitless Database. |
| `MinRequiredACU` | double | no |  | The minimum required capacity for Aurora Limitless Database in Aurora capacity units (ACUs). |

### LimitlessDatabaseStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `not-in-use` |  |
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |
| `modifying-max-capacity` |  |
| `error` |  |

### LocalWriteForwardingStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |
| `requested` |  |

### MasterUserAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `iam-db-auth` |  |

### MasterUserSecret

- Kind: structure
- Contains the secret managed by RDS in Amazon Web Services Secrets Manager for the master user password.<br>For more information, see [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html) in the Amazon RDS User Guide and [Password management with Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no |  | The Amazon Resource Name (ARN) of the secret. |
| `SecretStatus` | string | no |  | The status of the secret.<br>The possible status values include the following:<br>- `creating` - The secret is being created.<br>- `active` - The secret is available for normal use and rotation.<br>- `rotating` - The secret is being rotated.<br>- `impaired` - The secret can be used to access database credentials, but it can't be rotated. A secret might have this status if, for example, permissions are changed so that RDS can no longer access either the secret or the KMS key for the secret.<br>When a secret has this status, you can correct the condition that caused the status. Alternatively, modify the DB instance to turn off automatic management of database credentials, and then modify the DB instance again to turn on automatic management of database credentials. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier that is used to encrypt the secret. |

### MaxDBShardGroupLimitReached

- Kind: structure (error, client, HTTP 400)
- The maximum number of DB shard groups for your Amazon Web Services account in the specified Amazon Web Services Region has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Metric

- Kind: structure
- The representation of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a metric. |
| `References` | list<[MetricReference](shapes-2.md#metricreference)> | no |  | A list of metric references (thresholds). |
| `StatisticsDetails` | string | no |  | The details of different statistics for a metric. The description might contain markdown. |
| `MetricQuery` | [MetricQuery](shapes-2.md#metricquery) | no |  | The query to retrieve metric data points. |

### MetricQuery

- Kind: structure
- The query to retrieve metric data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PerformanceInsightsMetricQuery` | [PerformanceInsightsMetricQuery](shapes-2.md#performanceinsightsmetricquery) | no |  | The Performance Insights query that you can use to retrieve Performance Insights metric data points. |

### MetricReference

- Kind: structure
- The reference (threshold) for a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the metric reference. |
| `ReferenceDetails` | [ReferenceDetails](shapes-2.md#referencedetails) | no |  | The details of a performance issue. |

### MinimumEngineVersionPerAllowedValue

- Kind: structure
- The minimum DB engine version required for each corresponding allowed value for an option setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedValue` | string | no |  | The allowed value for an option setting. |
| `MinimumEngineVersion` | string | no |  | The minimum DB engine version required for the allowed value. |

### ModifyAdditionalStorageVolume

- Kind: structure
- Contains details about the modification of an additional storage volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeName` | string | yes |  | The name of the additional storage volume that you want to modify.<br>Valid Values: `RDSDBDATA2 \| RDSDBDATA3 \| RDSDBDATA4` |
| `AllocatedStorage` | integer | no |  | The amount of storage allocated for the additional storage volume, in gibibytes (GiB). The minimum is 20 GiB. The maximum is 65,536 GiB (64 TiB). |
| `IOPS` | integer | no |  | The number of I/O operations per second (IOPS) provisioned for the additional storage volume. This setting is only supported for Provisioned IOPS SSD (`io1` and `io2`) storage types. |
| `MaxAllocatedStorage` | integer | no |  | The upper limit in gibibytes (GiB) to which RDS can automatically scale the storage of the additional storage volume. You must provide a value greater than or equal to `AllocatedStorage`. |
| `StorageThroughput` | integer | no |  | The storage throughput value for the additional storage volume, in mebibytes per second (MiBps). This setting applies only to the General Purpose SSD (`gp3`) storage type. |
| `StorageType` | string | no |  | The new storage type for the additional storage volume.<br>Valid Values: `GP3 \| IO2` |
| `SetForDelete` | boolean | no |  | Indicates whether to delete the additional storage volume. The value `true` schedules the volume for deletion. You can delete an additional storage volume only when it doesn't contain database files or other data. |

### NetworkTypeNotSupported

- Kind: structure (error, client, HTTP 400)
- The network type is invalid for the DB instance. Valid nework type values are `IPV4` and `DUAL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptionConfiguration

- Kind: structure
- A list of all available options for an option group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionName` | string | yes |  | The configuration of options to include in a group. |
| `Port` | integer | no |  | The optional port for the option. |
| `OptionVersion` | string | no |  | The version for the option. |
| `DBSecurityGroupMemberships` | list<string> | no |  | A list of DB security groups used for this option. |
| `VpcSecurityGroupMemberships` | list<string> | no |  | A list of VPC security group names used for this option. |
| `OptionSettings` | list<[OptionSetting](shapes-2.md#optionsetting)> | no |  | The option settings to include in an option group. |

### OptionGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The option group you are trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptionGroupMembership

- Kind: structure
- Provides information on the option groups the DB instance is a member of.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | no |  | The name of the option group that the instance belongs to. |
| `Status` | string | no |  | The status of the DB instance's option group membership. Valid values are: `in-sync`, `pending-apply`, `pending-removal`, `pending-maintenance-apply`, `pending-maintenance-removal`, `applying`, `removing`, and `failed`. |

### OptionGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified option group could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptionGroupOption

- Kind: structure
- Available option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the option. |
| `Description` | string | no |  | The description of the option. |
| `EngineName` | string | no |  | The name of the engine that this option can be applied to. |
| `MajorEngineVersion` | string | no |  | Indicates the major engine version that the option is available for. |
| `MinimumRequiredMinorEngineVersion` | string | no |  | The minimum required engine version for the option to be applied. |
| `PortRequired` | boolean | no |  | Indicates whether the option requires a port. |
| `DefaultPort` | integer | no |  | If the option requires a port, specifies the default port for the option. |
| `OptionsDependedOn` | list<string> | no |  | The options that are prerequisites for this option. |
| `OptionsConflictsWith` | list<string> | no |  | The options that conflict with this option. |
| `Persistent` | boolean | no |  | Persistent options can't be removed from an option group while DB instances are associated with the option group. If you disassociate all DB instances from the option group, your can remove the persistent option from the option group. |
| `Permanent` | boolean | no |  | Permanent options can never be removed from an option group. An option group containing a permanent option can't be removed from a DB instance. |
| `RequiresAutoMinorEngineVersionUpgrade` | boolean | no |  | If true, you must enable the Auto Minor Version Upgrade setting for your DB instance before you can use this option. You can enable Auto Minor Version Upgrade when you first create your DB instance, or by modifying your DB instance later. |
| `VpcOnly` | boolean | no |  | If true, you can only use this option with a DB instance that is in a VPC. |
| `SupportsOptionVersionDowngrade` | boolean | no |  | If true, you can change the option to an earlier version of the option. This only applies to options that have different versions available. |
| `OptionGroupOptionSettings` | list<[OptionGroupOptionSetting](shapes-2.md#optiongroupoptionsetting)> | no |  | The option settings that are available (and the default value) for each option in an option group. |
| `OptionGroupOptionVersions` | list<[OptionVersion](shapes-2.md#optionversion)> | no |  | The versions that are available for the option. |
| `CopyableCrossAccount` | boolean | no |  | Indicates whether the option can be copied across Amazon Web Services accounts. |
| `CopyableCrossRegion` | boolean | no |  | Indicates whether the option can be copied across Amazon Web Services Regions. |

### OptionGroupOptionSetting

- Kind: structure
- Option group option settings are used to display settings available for each option with their default values and other information. These values are used with the DescribeOptionGroupOptions action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SettingName` | string | no |  | The name of the option group option. |
| `SettingDescription` | string | no |  | The description of the option group option. |
| `DefaultValue` | string | no |  | The default value for the option group option. |
| `ApplyType` | string | no |  | The DB engine specific parameter type for the option group option. |
| `AllowedValues` | string | no |  | Indicates the acceptable values for the option group option. |
| `IsModifiable` | boolean | no |  | Indicates whether this option group option can be changed from the default value. |
| `IsRequired` | boolean | no |  | Indicates whether a value must be specified for this option setting of the option group option. |
| `MinimumEngineVersionPerAllowedValue` | list<[MinimumEngineVersionPerAllowedValue](shapes-2.md#minimumengineversionperallowedvalue)> | no |  | The minimum DB engine version required for the corresponding allowed value for this option setting. |

### OptionGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota of 20 option groups was exceeded for this Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptionSetting

- Kind: structure
- Option settings are the actual settings being applied or configured for that option. It is used when you modify an option group or describe option groups. For example, the NATIVE_NETWORK_ENCRYPTION option has a setting called SQLNET.ENCRYPTION_SERVER that can have several different values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the option that has settings that you can set. |
| `Value` | string | no | sensitive | The current value of the option setting. |
| `DefaultValue` | string | no |  | The default value of the option setting. |
| `Description` | string | no |  | The description of the option setting. |
| `ApplyType` | string | no |  | The DB engine specific parameter type. |
| `DataType` | string | no |  | The data type of the option setting. |
| `AllowedValues` | string | no |  | The allowed values of the option setting. |
| `IsModifiable` | boolean | no |  | Indicates whether the option setting can be modified from the default. |
| `IsCollection` | boolean | no |  | Indicates whether the option setting is part of a collection. |

### OptionVersion

- Kind: structure
- The version for an option. Option group option versions are returned by the `DescribeOptionGroupOptions` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no |  | The version of the option. |
| `IsDefault` | boolean | no |  | Indicates whether the version is the default version of the option. |

### OrderableDBInstanceOption

- Kind: structure
- Contains a list of available options for a DB instance.<br>This data type is used as a response element in the `DescribeOrderableDBInstanceOptions` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The engine type of a DB instance. |
| `EngineVersion` | string | no |  | The engine version of a DB instance. |
| `DBInstanceClass` | string | no |  | The DB instance class for a DB instance. |
| `LicenseModel` | string | no |  | The license model for a DB instance. |
| `AvailabilityZoneGroup` | string | no |  | The Availability Zone group for a DB instance. |
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | A list of Availability Zones for a DB instance. |
| `MultiAZCapable` | boolean | no |  | Indicates whether a DB instance is Multi-AZ capable. |
| `ReadReplicaCapable` | boolean | no |  | Indicates whether a DB instance can have a read replica. |
| `Vpc` | boolean | no |  | Indicates whether a DB instance is in a VPC. |
| `SupportsStorageEncryption` | boolean | no |  | Indicates whether a DB instance supports encrypted storage. |
| `StorageType` | string | no |  | The storage type for a DB instance. |
| `SupportsIops` | boolean | no |  | Indicates whether a DB instance supports provisioned IOPS. |
| `SupportsStorageThroughput` | boolean | no |  | Indicates whether a DB instance supports storage throughput. |
| `SupportsEnhancedMonitoring` | boolean | no |  | Indicates whether a DB instance supports Enhanced Monitoring at intervals from 1 to 60 seconds. |
| `SupportsIAMDatabaseAuthentication` | boolean | no |  | Indicates whether a DB instance supports IAM database authentication. |
| `SupportsPerformanceInsights` | boolean | no |  | Indicates whether a DB instance supports Performance Insights. |
| `MinStorageSize` | integer | no |  | Minimum storage size for a DB instance. |
| `MaxStorageSize` | integer | no |  | Maximum storage size for a DB instance. |
| `MinIopsPerDbInstance` | integer | no |  | Minimum total provisioned IOPS for a DB instance. |
| `MaxIopsPerDbInstance` | integer | no |  | Maximum total provisioned IOPS for a DB instance. |
| `MinIopsPerGib` | double | no |  | Minimum provisioned IOPS per GiB for a DB instance. |
| `MaxIopsPerGib` | double | no |  | Maximum provisioned IOPS per GiB for a DB instance. |
| `MinStorageThroughputPerDbInstance` | integer | no |  | Minimum storage throughput for a DB instance. |
| `MaxStorageThroughputPerDbInstance` | integer | no |  | Maximum storage throughput for a DB instance. |
| `MinStorageThroughputPerIops` | double | no |  | Minimum storage throughput to provisioned IOPS ratio for a DB instance. |
| `MaxStorageThroughputPerIops` | double | no |  | Maximum storage throughput to provisioned IOPS ratio for a DB instance. |
| `AvailableProcessorFeatures` | list<[AvailableProcessorFeature](shapes-1.md#availableprocessorfeature)> | no |  | A list of the available processor features for the DB instance class of a DB instance. |
| `SupportedEngineModes` | list<string> | no |  | A list of the supported DB engine modes. |
| `SupportsStorageAutoscaling` | boolean | no |  | Indicates whether Amazon RDS can automatically scale storage for DB instances that use the specified DB instance class. |
| `SupportsKerberosAuthentication` | boolean | no |  | Indicates whether a DB instance supports Kerberos Authentication. |
| `OutpostCapable` | boolean | no |  | Indicates whether a DB instance supports RDS on Outposts.<br>For more information about RDS on Outposts, see [Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide. |
| `SupportedActivityStreamModes` | list<string> | no |  | The list of supported modes for Database Activity Streams. Aurora PostgreSQL returns the value `[sync, async]`. Aurora MySQL and RDS for Oracle return `[async]` only. If Database Activity Streams isn't supported, the return value is an empty list. |
| `SupportsGlobalDatabases` | boolean | no |  | Indicates whether you can use Aurora global databases with a specific combination of other DB engine attributes. |
| `SupportedNetworkTypes` | list<string> | no |  | The network types supported by the DB instance (`IPV4` or `DUAL`).<br>A DB instance can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [Working with a DB instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the Amazon RDS User Guide. |
| `SupportsClusters` | boolean | no |  | Indicates whether DB instances can be configured as a Multi-AZ DB cluster.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ deployments with two readable standby DB instances](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide. |
| `SupportsDedicatedLogVolume` | boolean | no |  | Indicates whether a DB instance supports using a dedicated log volume (DLV). |
| `SupportsAdditionalStorageVolumes` | boolean | no |  | Indicates whether the DB instance class supports additional storage volumes. |
| `SupportsHttpEndpoint` | boolean | no |  | Indicates whether a DB instance supports HTTP endpoints. |
| `AvailableAdditionalStorageVolumesOptions` | list<[AvailableAdditionalStorageVolumesOption](shapes-1.md#availableadditionalstoragevolumesoption)> | no |  | The available options for additional storage volumes for the DB instance class. |

### Outpost

- Kind: structure
- A data type that represents an Outpost.<br>For more information about RDS on Outposts, see [Amazon RDS on Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-on-outposts.html) in the Amazon RDS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |

### Parameter

- Kind: structure
- This data type is used as a request parameter in the `ModifyDBParameterGroup` and `ResetDBParameterGroup` actions.<br>This data type is used as a response element in the `DescribeEngineDefaultParameters` and `DescribeDBParameters` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `ParameterValue` | string | no |  | The value of the parameter. |
| `Description` | string | no |  | Provides a description of the parameter. |
| `Source` | string | no |  | The source of the parameter value. |
| `ApplyType` | string | no |  | Specifies the engine specific parameters type. |
| `DataType` | string | no |  | Specifies the valid data type for the parameter. |
| `AllowedValues` | string | no |  | Specifies the valid range of values for the parameter. |
| `IsModifiable` | boolean | no |  | Indicates whether (`true`) or not (`false`) the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no |  | The earliest engine version to which the parameter can apply. |
| `ApplyMethod` | [ApplyMethod](shapes-1.md#applymethod) | no |  | Indicates when to apply parameter updates. |
| `SupportedEngineModes` | list<string> | no |  | The valid DB engine modes. |

### PendingCloudwatchLogsExports

- Kind: structure
- A list of the log types whose configuration is still pending. In other words, these log types are in the process of being activated or deactivated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypesToEnable` | list<string> | no |  | Log types that are in the process of being deactivated. After they are deactivated, these log types aren't exported to CloudWatch Logs. |
| `LogTypesToDisable` | list<string> | no |  | Log types that are in the process of being enabled. After they are enabled, these log types are exported to CloudWatch Logs. |

### PendingMaintenanceAction

- Kind: structure
- Provides information about a pending maintenance action for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no |  | The type of pending maintenance action that is available for the resource.<br>For more information about maintenance actions, see [Maintaining a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html).<br>Valid Values:<br>- `ca-certificate-rotation`<br>- `db-upgrade`<br>- `hardware-maintenance`<br>- `os-upgrade`<br>- `serverless-platform-version-update`<br>- `system-update`<br>For more information about these actions, see [Maintenance actions for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_UpgradeDBInstance.Maintenance.html#maintenance-actions-aurora) or [Maintenance actions for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Maintenance.html#maintenance-actions-rds). |
| `AutoAppliedAfterDate` | timestamp | no |  | The date of the maintenance window when the action is applied. The maintenance action is applied to the resource during its first maintenance window after this date. |
| `ForcedApplyDate` | timestamp | no |  | The date when the maintenance action is automatically applied.<br>On this date, the maintenance action is applied to the resource as soon as possible, regardless of the maintenance window for the resource. There might be a delay of one or more days from this date before the maintenance action is applied. |
| `OptInStatus` | string | no |  | Indicates the type of opt-in request that has been received for the resource. |
| `CurrentApplyDate` | timestamp | no |  | The effective date when the pending maintenance action is applied to the resource. This date takes into account opt-in requests received from the `ApplyPendingMaintenanceAction` API, the `AutoAppliedAfterDate`, and the `ForcedApplyDate`. This value is blank if an opt-in request has not been received and nothing has been specified as `AutoAppliedAfterDate` or `ForcedApplyDate`. |
| `Description` | string | no |  | A description providing more detail about the maintenance action. |

### PendingModifiedValues

- Kind: structure
- This data type is used as a response element in the `ModifyDBInstance` operation and contains changes that will be applied during the next maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceClass` | string | no |  | The name of the compute and memory capacity class for the DB instance. |
| `AllocatedStorage` | integer | no |  | The allocated storage size for the DB instance specified in gibibytes (GiB). |
| `MasterUserPassword` | string | no | sensitive | The master credentials for the DB instance. |
| `Port` | integer | no |  | The port for the DB instance. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. |
| `MultiAZ` | boolean | no |  | Indicates whether the Single-AZ DB instance will change to a Multi-AZ deployment. |
| `EngineVersion` | string | no |  | The database engine version. |
| `LicenseModel` | string | no |  | The license model for the DB instance.<br>Valid values: `license-included` \| `bring-your-own-license` \| `general-public-license` \| `bring-your-own-media` |
| `Iops` | integer | no |  | The Provisioned IOPS value for the DB instance. |
| `StorageThroughput` | integer | no |  | The storage throughput of the DB instance. |
| `DBInstanceIdentifier` | string | no |  | The database identifier for the DB instance. |
| `StorageType` | string | no |  | The storage type of the DB instance. |
| `CACertificateIdentifier` | string | no |  | The identifier of the CA certificate for the DB instance.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `DBSubnetGroupName` | string | no |  | The DB subnet group for the DB instance. |
| `PendingCloudwatchLogsExports` | [PendingCloudwatchLogsExports](shapes-2.md#pendingcloudwatchlogsexports) | no |  |  |
| `ProcessorFeatures` | list<[ProcessorFeature](shapes-2.md#processorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance. |
| `AutomationMode` | [AutomationMode](shapes-1.md#automationmode) | no |  | The automation mode of the RDS Custom DB instance: `full` or `all-paused`. If `full`, the DB instance automates monitoring and instance recovery. If `all-paused`, the instance pauses automation for the duration set by `--resume-full-automation-mode-minutes`. |
| `ResumeFullAutomationModeTime` | timestamp | no |  | The number of minutes to pause the automation. When the time period ends, RDS Custom resumes full automation. The minimum value is 60 (default). The maximum value is 1,440. |
| `MultiTenant` | boolean | no |  | Indicates whether the DB instance will change to the multi-tenant configuration (TRUE) or the single-tenant configuration (FALSE). |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled. |
| `DedicatedLogVolume` | boolean | no |  | Indicates whether the DB instance has a dedicated log volume (DLV) enabled.> |
| `Engine` | string | no |  | The database engine of the DB instance. |
| `AdditionalStorageVolumes` | list<[AdditionalStorageVolume](shapes-1.md#additionalstoragevolume)> | no |  | The additional storage volume modifications that are pending for the DB instance. |
| `DBCapacityReservationIdentifier` | string | no | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier of the DB capacity reservation that the DB instance uses after a pending modification completes. Amazon RDS returns this value when a `ModifyDBInstance` request changes the DB capacity reservation, and the change hasn't been applied yet. |

### PerformanceInsightsMetricDimensionGroup

- Kind: structure
- A logical grouping of Performance Insights metrics for a related subject area. For example, the `db.sql` dimension group consists of the following dimensions:<br>- `db.sql.id` - The hash of a running SQL statement, generated by Performance Insights.<br>- `db.sql.db_id` - Either the SQL ID generated by the database engine, or a value generated by Performance Insights that begins with `pi-`.<br>- `db.sql.statement` - The full text of the SQL statement that is running, for example, `SELECT * FROM employees`.<br>- `db.sql_tokenized.id` - The hash of the SQL digest generated by Performance Insights.<br>Note:<br>Each response element returns a maximum of 500 bytes. For larger elements, such as SQL statements, only the first 500 bytes are returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<string> | no |  | A list of specific dimensions from a dimension group. If this list isn't included, then all of the dimensions in the group were requested, or are present in the response. |
| `Group` | string | no |  | The available dimension groups for Performance Insights metric type. |
| `Limit` | integer | no |  | The maximum number of items to fetch for this dimension group. |

### PerformanceInsightsMetricQuery

- Kind: structure
- A single Performance Insights metric query to process. You must provide the metric to the query. If other parameters aren't specified, Performance Insights returns all data points for the specified metric. Optionally, you can request the data points to be aggregated by dimension group (`GroupBy`) and return only those data points that match your criteria (`Filter`).<br>Constraints:<br>- Must be a valid Performance Insights query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | [PerformanceInsightsMetricDimensionGroup](shapes-2.md#performanceinsightsmetricdimensiongroup) | no |  | A specification for how to aggregate the data points from a query result. You must specify a valid dimension group. Performance Insights will return all of the dimensions within that group, unless you provide the names of specific dimensions within that group. You can also request that Performance Insights return a limited number of values for a dimension. |
| `Metric` | string | no |  | The name of a Performance Insights metric to be measured.<br>Valid Values:<br>- `db.load.avg` - A scaled representation of the number of active sessions for the database engine.<br>- `db.sampledload.avg` - The raw number of active sessions for the database engine.<br>- The counter metrics listed in [Performance Insights operating system counters](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights_Counters.html#USER_PerfInsights_Counters.OS) in the Amazon Aurora User Guide.<br>If the number of active sessions is less than an internal Performance Insights threshold, `db.load.avg` and `db.sampledload.avg` are the same value. If the number of active sessions is greater than the internal threshold, Performance Insights samples the active sessions, with `db.load.avg` showing the scaled values, `db.sampledload.avg` showing the raw values, and `db.sampledload.avg` less than `db.load.avg`. For most use cases, you can query `db.load.avg` only. |

### PerformanceIssueDetails

- Kind: structure
- Details of the performance issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The time when the performance issue started. |
| `EndTime` | timestamp | no |  | The time when the performance issue stopped. |
| `Metrics` | list<[Metric](shapes-2.md#metric)> | no |  | The metrics that are relevant to the performance issue. |
| `Analysis` | string | no |  | The analysis of the performance issue. The information might contain markdown. |

### PointInTimeRestoreNotEnabledFault

- Kind: structure (error, client, HTTP 400)
- `SourceDBInstanceIdentifier` refers to a DB instance with `BackupRetentionPeriod` equal to 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PrimaryEndpoint

- Kind: structure
- Contains the information you need to connect to the DB instance that currently has the primary role. The endpoint stays the same when the primary role moves to another DB instance, so you don't have to connect to a different DNS name after a switchover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | Specifies the DNS address of the DB instance that currently has the primary role. This address doesn't change when the DB instance is renamed. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |

### ProcessorFeature

- Kind: structure
- Contains the processor features of a DB instance class.<br>To specify the number of CPU cores, use the `coreCount` feature name for the `Name` parameter. To specify the number of threads per core, use the `threadsPerCore` feature name for the `Name` parameter.<br>You can set the processor features of the DB instance class for a DB instance when you call one of the following actions:<br>- `CreateDBInstance`<br>- `ModifyDBInstance`<br>- `RestoreDBInstanceFromDBSnapshot`<br>- `RestoreDBInstanceFromS3`<br>- `RestoreDBInstanceToPointInTime`<br>You can view the valid processor values for a particular instance class by calling the `DescribeOrderableDBInstanceOptions` action and specifying the instance class for the `DBInstanceClass` parameter.<br>In addition, you can use the following actions for DB instance class processor information:<br>- `DescribeDBInstances`<br>- `DescribeDBSnapshots`<br>- `DescribeValidDBInstanceModifications`<br>If you call `DescribeDBInstances`, `ProcessorFeature` returns non-null values only if the following conditions are met:<br>- You are accessing an Oracle or SQL Server DB instance.<br>- Your Oracle or SQL Server DB instance class supports configuring the number of CPU cores and threads per core.<br>- The current number CPU cores and threads is set to a non-default value.<br>For more information, see [Configuring the processor for a DB instance class in RDS for Oracle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html#USER_ConfigureProcessor), [Optimizing your RDS for SQL Server CPU](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/SQLServer.Concepts.General.OptimizeCPU.html), and [DB instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.DBInstanceClass.html) in the Amazon RDS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the processor feature. Valid names are `coreCount` and `threadsPerCore`. |
| `Value` | string | no |  | The value of a processor feature. |

### ProvisionedIopsNotAvailableInAZFault

- Kind: structure (error, client, HTTP 400)
- Provisioned IOPS not available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Range

- Kind: structure
- A range of integer values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The minimum value in the range. |
| `To` | integer | no |  | The maximum value in the range. |
| `Step` | integer | no |  | The step value for the range. For example, if you have a range of 5,000 to 10,000, with a step value of 1,000, the valid values start at 5,000 and step up by 1,000. Even though 7,500 is within the range, it isn't a valid value for the range. The valid values are 5,000, 6,000, 7,000, 8,000... |

### RdsCustomClusterConfiguration

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InterconnectSubnetId` | string | no |  | Reserved for future use. |
| `TransitGatewayMulticastDomainId` | string | no |  | Reserved for future use. |
| `ReplicaMode` | [ReplicaMode](shapes-2.md#replicamode) | no |  | Reserved for future use. |

### RecommendedAction

- Kind: structure
- The recommended actions to apply to resolve the issues associated with your DB instances, DB clusters, and DB parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionId` | string | no |  | The unique identifier of the recommended action. |
| `Title` | string | no |  | A short description to summarize the action. The description might contain markdown. |
| `Description` | string | no |  | A detailed description of the action. The description might contain markdown. |
| `Operation` | string | no |  | An API operation for the action. |
| `Parameters` | list<[RecommendedActionParameter](shapes-2.md#recommendedactionparameter)> | no |  | The parameters for the API operation. |
| `ApplyModes` | list<string> | no |  | The methods to apply the recommended action.<br>Valid values:<br>- `manual` - The action requires you to resolve the recommendation manually.<br>- `immediately` - The action is applied immediately.<br>- `next-maintainance-window` - The action is applied during the next scheduled maintainance. |
| `Status` | string | no |  | The status of the action.<br>- `ready`<br>- `applied`<br>- `scheduled`<br>- `resolved` |
| `IssueDetails` | [IssueDetails](shapes-2.md#issuedetails) | no |  | The details of the issue. |
| `ContextAttributes` | list<[ContextAttribute](shapes-1.md#contextattribute)> | no |  | The supporting attributes to explain the recommended action. |

### RecommendedActionParameter

- Kind: structure
- A single parameter to use with the `RecommendedAction` API operation to apply the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the parameter to use with the `RecommendedAction` API operation. |
| `Value` | string | no |  | The value of the parameter to use with the `RecommendedAction` API operation. |

### RecommendedActionUpdate

- Kind: structure
- The recommended status to update for the specified recommendation action ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionId` | string | yes |  | A unique identifier of the updated recommendation action. |
| `Status` | string | yes |  | The status of the updated recommendation action.<br>- `applied`<br>- `scheduled` |

### RecurringCharge

- Kind: structure
- This data type is used as a response element in the `DescribeReservedDBInstances` and `DescribeReservedDBInstancesOfferings` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no |  | The amount of the recurring charge. |
| `RecurringChargeFrequency` | string | no |  | The frequency of the recurring charge. |

### ReferenceDetails

- Kind: structure
- The reference details of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalarReferenceDetails` | [ScalarReferenceDetails](shapes-2.md#scalarreferencedetails) | no |  | The metric reference details when the reference is a scalar. |

### ReplicaMode

- Kind: enum

| Value | Description |
|---|---|
| `open-read-only` |  |
| `mounted` |  |

### ReservedDBInstance

- Kind: structure
- This data type is used as a response element in the `DescribeReservedDBInstances` and `PurchaseReservedDBInstancesOffering` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedDBInstanceId` | string | no |  | The unique identifier for the reservation. |
| `ReservedDBInstancesOfferingId` | string | no |  | The offering identifier. |
| `DBInstanceClass` | string | no |  | The DB instance class for the reserved DB instance. |
| `StartTime` | timestamp | no |  | The time the reservation started. |
| `Duration` | integer | no |  | The duration of the reservation in seconds. |
| `FixedPrice` | double | no |  | The fixed price charged for this reserved DB instance. |
| `UsagePrice` | double | no |  | The hourly price charged for this reserved DB instance. |
| `CurrencyCode` | string | no |  | The currency code for the reserved DB instance. |
| `DBInstanceCount` | integer | no |  | The number of reserved DB instances. |
| `ProductDescription` | string | no |  | The description of the reserved DB instance. |
| `OfferingType` | string | no |  | The offering type of this reserved DB instance. |
| `MultiAZ` | boolean | no |  | Indicates whether the reservation applies to Multi-AZ deployments. |
| `State` | string | no |  | The state of the reserved DB instance. |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The recurring price charged to run this reserved DB instance. |
| `ReservedDBInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the reserved DB instance. |
| `LeaseId` | string | no |  | The unique identifier for the lease associated with the reserved DB instance.<br>Note:<br>Amazon Web Services Support might request the lease ID for an issue related to a reserved DB instance. |

### ReservedDBInstanceAlreadyExistsFault

- Kind: structure (error, client, HTTP 404)
- User already has a reservation with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedDBInstanceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified reserved DB Instance not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedDBInstanceQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would exceed the user's DB Instance quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedDBInstancesOffering

- Kind: structure
- This data type is used as a response element in the `DescribeReservedDBInstancesOfferings` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedDBInstancesOfferingId` | string | no |  | The offering identifier. |
| `DBInstanceClass` | string | no |  | The DB instance class for the reserved DB instance. |
| `Duration` | integer | no |  | The duration of the offering in seconds. |
| `FixedPrice` | double | no |  | The fixed price charged for this offering. |
| `UsagePrice` | double | no |  | The hourly price charged for this offering. |
| `CurrencyCode` | string | no |  | The currency code for the reserved DB instance offering. |
| `ProductDescription` | string | no |  | The database engine used by the offering. |
| `OfferingType` | string | no |  | The offering type. |
| `MultiAZ` | boolean | no |  | Indicates whether the offering applies to Multi-AZ deployments. |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The recurring price charged to run this reserved DB instance. |

### ReservedDBInstancesOfferingNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Specified offering does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified resource ID was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourcePendingMaintenanceActions

- Kind: structure
- Describes the pending maintenance actions for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The ARN of the resource that has pending maintenance actions. |
| `PendingMaintenanceActionDetails` | list<[PendingMaintenanceAction](shapes-2.md#pendingmaintenanceaction)> | no |  | A list that provides details about the pending maintenance actions for the resource. |

### RestoreWindow

- Kind: structure
- Earliest and latest time an instance can be restored to:

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EarliestTime` | timestamp | no |  | The earliest time you can restore an instance to. |
| `LatestTime` | timestamp | no |  | The latest time you can restore an instance to. |

### SNSInvalidTopicFault

- Kind: structure (error, client, HTTP 400)
- SNS has responded that there is a problem with the SNS topic specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSNoAuthorizationFault

- Kind: structure (error, client, HTTP 400)
- You do not have permission to publish to the SNS topic ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSTopicArnNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The SNS topic ARN does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScalarReferenceDetails

- Kind: structure
- The metric reference details when the reference is a scalar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | no |  | The value of a scalar reference. |

### ScalingConfiguration

- Kind: structure
- Contains the scaling configuration of an Aurora Serverless v1 DB cluster.<br>For more information, see [Using Amazon Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | integer | no |  | The minimum capacity for an Aurora DB cluster in `serverless` DB engine mode.<br>For Aurora MySQL, valid capacity values are `1`, `2`, `4`, `8`, `16`, `32`, `64`, `128`, and `256`.<br>For Aurora PostgreSQL, valid capacity values are `2`, `4`, `8`, `16`, `32`, `64`, `192`, and `384`.<br>The minimum capacity must be less than or equal to the maximum capacity. |
| `MaxCapacity` | integer | no |  | The maximum capacity for an Aurora DB cluster in `serverless` DB engine mode.<br>For Aurora MySQL, valid capacity values are `1`, `2`, `4`, `8`, `16`, `32`, `64`, `128`, and `256`.<br>For Aurora PostgreSQL, valid capacity values are `2`, `4`, `8`, `16`, `32`, `64`, `192`, and `384`.<br>The maximum capacity must be greater than or equal to the minimum capacity. |
| `AutoPause` | boolean | no |  | Indicates whether to allow or disallow automatic pause for an Aurora DB cluster in `serverless` DB engine mode. A DB cluster can be paused only when it's idle (it has no connections).<br>Note:<br>If a DB cluster is paused for more than seven days, the DB cluster might be backed up with a snapshot. In this case, the DB cluster is restored when there is a request to connect to it. |
| `SecondsUntilAutoPause` | integer | no |  | The time, in seconds, before an Aurora DB cluster in `serverless` mode is paused.<br>Specify a value between 300 and 86,400 seconds. |
| `TimeoutAction` | string | no |  | The action to take when the timeout is reached, either `ForceApplyCapacityChange` or `RollbackCapacityChange`.<br>`ForceApplyCapacityChange` sets the capacity to the specified value as soon as possible.<br>`RollbackCapacityChange`, the default, ignores the capacity change if a scaling point isn't found in the timeout period.<br>Important:<br>If you specify `ForceApplyCapacityChange`, connections that prevent Aurora Serverless v1 from finding a scaling point might be dropped.<br>For more information, see [Autoscaling for Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.how-it-works.html#aurora-serverless.how-it-works.auto-scaling) in the Amazon Aurora User Guide. |
| `SecondsBeforeTimeout` | integer | no |  | The amount of time, in seconds, that Aurora Serverless v1 tries to find a scaling point to perform seamless scaling before enforcing the timeout action. The default is 300.<br>Specify a value between 60 and 600 seconds. |

### ScalingConfigurationInfo

- Kind: structure
- The scaling configuration for an Aurora DB cluster in `serverless` DB engine mode.<br>For more information, see [Using Amazon Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | integer | no |  | The minimum capacity for an Aurora DB cluster in `serverless` DB engine mode. |
| `MaxCapacity` | integer | no |  | The maximum capacity for an Aurora DB cluster in `serverless` DB engine mode. |
| `AutoPause` | boolean | no |  | Indicates whether automatic pause is allowed for the Aurora DB cluster in `serverless` DB engine mode.<br>When the value is set to false for an Aurora Serverless v1 DB cluster, the DB cluster automatically resumes. |
| `SecondsUntilAutoPause` | integer | no |  | The remaining amount of time, in seconds, before the Aurora DB cluster in `serverless` mode is paused. A DB cluster can be paused only when it's idle (it has no connections). |
| `TimeoutAction` | string | no |  | The action that occurs when Aurora times out while attempting to change the capacity of an Aurora Serverless v1 cluster. The value is either `ForceApplyCapacityChange` or `RollbackCapacityChange`.<br>`ForceApplyCapacityChange`, the default, sets the capacity to the specified value as soon as possible.<br>`RollbackCapacityChange` ignores the capacity change if a scaling point isn't found in the timeout period. |
| `SecondsBeforeTimeout` | integer | no |  | The number of seconds before scaling times out. What happens when an attempted scaling action times out is determined by the `TimeoutAction` setting. |

### ServerlessV2FeaturesSupport

- Kind: structure
- Specifies any Aurora Serverless v2 properties or limits that differ between Aurora engine versions and platform versions. You can test the values of this attribute when deciding which Aurora version to use in a new or upgraded DB cluster. You can also retrieve the version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | If the minimum capacity is 0 ACUs, the engine version or platform version supports the automatic pause/resume feature of Aurora Serverless v2. |
| `MaxCapacity` | double | no |  | Specifies the upper Aurora Serverless v2 capacity limit for a particular engine version or platform version. Depending on the engine version, the maximum capacity for an Aurora Serverless v2 cluster might be `256` or `128`. |

### ServerlessV2PlatformVersionInfo

- Kind: structure
- This data type is used as a response element in the action `DescribeServerlessV2PlatformVersions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | The version number of the serverless platform. |
| `ServerlessV2PlatformVersionDescription` | string | no |  | The description of the serverless platform. |
| `Engine` | string | no |  | The name of the database engine. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-2.md#serverlessv2featuressupport) | no |  | Specifies any Aurora Serverless v2 properties or limits that differ between Aurora Serverless v2 platform versions. You can retrieve the platform version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features. |
| `Status` | string | no |  | The status of the serverless platform. Valid statuses are the following:<br>- `enabled` - The platform version is in use.<br>- `disabled` - The platform version is not in use. |
| `IsDefault` | boolean | no |  | Indicates whether this platform version is the default version for the engine. The default platform version is the version used for new DB clusters. |

### ServerlessV2ScalingConfiguration

- Kind: structure
- Contains the scaling configuration of an Aurora Serverless v2 DB cluster.<br>For more information, see [Using Amazon Aurora Serverless v2](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Aurora capacity units (ACUs) for a DB instance in an Aurora Serverless v2 cluster. You can specify ACU values in half-step increments, such as 8, 8.5, 9, and so on. For Aurora versions that support the Aurora Serverless v2 auto-pause feature, the smallest value that you can use is 0. For versions that don't support Aurora Serverless v2 auto-pause, the smallest value that you can use is 0.5. |
| `MaxCapacity` | double | no |  | The maximum number of Aurora capacity units (ACUs) for a DB instance in an Aurora Serverless v2 cluster. You can specify ACU values in half-step increments, such as 32, 32.5, 33, and so on. The largest value that you can use is 256 for recent Aurora versions, or 128 for older versions. You can check the attributes of your engine version or platform version to determine the specific maximum capacity supported. |
| `SecondsUntilAutoPause` | integer | no |  | Specifies the number of seconds an Aurora Serverless v2 DB instance must be idle before Aurora attempts to automatically pause it.<br>Specify a value between 300 seconds (five minutes) and 86,400 seconds (one day). The default is 300 seconds. |

### ServerlessV2ScalingConfigurationInfo

- Kind: structure
- The scaling configuration for an Aurora Serverless v2 DB cluster.<br>For more information, see [Using Amazon Aurora Serverless v2](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html) in the Amazon Aurora User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Aurora capacity units (ACUs) for a DB instance in an Aurora Serverless v2 cluster. You can specify ACU values in half-step increments, such as 8, 8.5, 9, and so on. For Aurora versions that support the Aurora Serverless v2 auto-pause feature, the smallest value that you can use is 0. For versions that don't support Aurora Serverless v2 auto-pause, the smallest value that you can use is 0.5. |
| `MaxCapacity` | double | no |  | The maximum number of Aurora capacity units (ACUs) for a DB instance in an Aurora Serverless v2 cluster. You can specify ACU values in half-step increments, such as 32, 32.5, 33, and so on. The largest value that you can use is 256 for recent Aurora versions, or 128 for older versions. You can check the attributes of your engine version or platform version to determine the specific maximum capacity supported. |
| `SecondsUntilAutoPause` | integer | no |  | The number of seconds an Aurora Serverless v2 DB instance must be idle before Aurora attempts to automatically pause it. This property is only shown when the minimum capacity for the cluster is set to 0 ACUs. Changing the minimum capacity to a nonzero value removes this property. If you later change the minimum capacity back to 0 ACUs, this property is reset to its default value unless you specify it again.<br>This value ranges between 300 seconds (five minutes) and 86,400 seconds (one day). The default is 300 seconds. |

### SharedSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of accounts that you can share a manual DB snapshot with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of DB snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceClusterNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- The source DB cluster isn't supported for a blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceDatabaseNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- The source DB instance isn't supported for a blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested source could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceRegion

- Kind: structure
- Contains an Amazon Web Services Region name as the result of a successful call to the `DescribeSourceRegions` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the source Amazon Web Services Region. |
| `Endpoint` | string | no |  | The endpoint for the source Amazon Web Services Region endpoint. |
| `Status` | string | no |  | The status of the source Amazon Web Services Region. |
| `SupportsDBInstanceAutomatedBackupsReplication` | boolean | no |  | Indicates whether the source Amazon Web Services Region supports replicating automated backups to the current Amazon Web Services Region. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `db-instance` |  |
| `db-parameter-group` |  |
| `db-security-group` |  |
| `db-snapshot` |  |
| `db-cluster` |  |
| `db-cluster-snapshot` |  |
| `custom-engine-version` |  |
| `db-proxy` |  |
| `blue-green-deployment` |  |
| `db-shard-group` |  |
| `zero-etl` |  |
| `db-cluster-group` |  |
| `integration-s3tables` |  |
| `db-cluster-group-snapshot` |  |
| `data-group` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Interim update: the sections `SourceType` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
