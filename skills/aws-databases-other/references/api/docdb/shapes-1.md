---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb/service/2014-10-31/docdb-2014-10-31.json
---

# Amazon DocumentDB with MongoDB compatibility data types (docdb)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `docdb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb/service/2014-10-31/docdb-2014-10-31.json#L1636-L1649 (shape `AvailabilityZone`, lines 1636-1649 of the model file, verbatim):

```json
    "com.amazonaws.docdb#AvailabilityZone": {
      "type": "structure",
      "members": {
        "Name": {
          "target": "com.amazonaws.docdb#String",
          "traits": {
            "smithy.api#documentation": "<p>The name of the Availability Zone.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about an Availability Zone.</p>"
      }
    },
```

## Options / Props

### ApplyMethod

- Kind: enum

| Value | Description |
|---|---|
| `immediate` |  |
| `pending-reboot` |  |

### AuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified CIDR IP or Amazon EC2 security group isn't authorized for the specified security group.<br>Amazon DocumentDB also might not be authorized to perform necessary actions on your behalf using IAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AvailabilityZone

- Kind: structure
- Information about an Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Availability Zone. |

### Certificate

- Kind: structure
- A certificate authority (CA) certificate for an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | The unique key that identifies a certificate.<br>Example: `rds-ca-2019` |
| `CertificateType` | string | no |  | The type of the certificate.<br>Example: `CA` |
| `Thumbprint` | string | no |  | The thumbprint of the certificate. |
| `ValidFrom` | timestamp | no |  | The starting date-time from which the certificate is valid.<br>Example: `2019-07-31T17:57:09Z` |
| `ValidTill` | timestamp | no |  | The date-time after which the certificate is no longer valid.<br>Example: `2024-07-31T17:57:09Z` |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the certificate.<br>Example: `arn:aws:rds:us-east-1::cert:rds-ca-2019` |

### CertificateDetails

- Kind: structure
- Returns the details of the DB instance’s server certificate.<br>For more information, see [Updating Your Amazon DocumentDB TLS Certificates](https://docs.aws.amazon.com/documentdb/latest/devguide/ca_cert_rotation.html) and [Encrypting Data in Transit](https://docs.aws.amazon.com/documentdb/latest/devguide/security.encryption.ssl.html) in the Amazon DocumentDB Developer Guide.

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

### CloudwatchLogsExportConfiguration

- Kind: structure
- The configuration setting for the log types to be enabled for export to Amazon CloudWatch Logs for a specific instance or cluster.<br>The `EnableLogTypes` and `DisableLogTypes` arrays determine which logs are exported (or not exported) to CloudWatch Logs. The values within these arrays depend on the engine that is being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableLogTypes` | list<string> | no |  | The list of log types to enable. |
| `DisableLogTypes` | list<string> | no |  | The list of log types to disable. |

### ClusterMasterUserSecret

- Kind: structure
- Contains the secret managed by Amazon DocumentDB in Amazon Web Services Secrets Manager for the master user password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no |  | The Amazon Resource Name (ARN) of the secret. |
| `SecretStatus` | string | no |  | The status of the secret.<br>The possible status values include the following:<br>- creating - The secret is being created.<br>- active - The secret is available for normal use and rotation.<br>- rotating - The secret is being rotated.<br>- impaired - The secret can be used to access database credentials, but it can't be rotated. A secret might have this status if, for example, permissions are changed so that Amazon DocumentDB can no longer access either the secret or the KMS key for the secret.<br>When a secret has this status, you can correct the condition that caused the status. Alternatively, modify the instance to turn off automatic management of database credentials, and then modify the instance again to turn on automatic management of database credentials. |
| `KmsKeyId` | string | no |  | The Amazon Web Services KMS key identifier that is used to encrypt the secret. |

### DBCluster

- Kind: structure
- Detailed information about a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of Amazon EC2 Availability Zones that instances in the cluster can be created in. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the number of days for which automatic snapshots are retained. |
| `DBClusterIdentifier` | string | no |  | Contains a user-supplied cluster identifier. This identifier is the unique key that identifies a cluster. |
| `DBClusterParameterGroup` | string | no |  | Specifies the name of the cluster parameter group for the cluster. |
| `DBSubnetGroup` | string | no |  | Specifies information on the subnet group that is associated with the cluster, including the name, description, and subnets in the subnet group. |
| `Status` | string | no |  | Specifies the current state of this cluster. |
| `PercentProgress` | string | no |  | Specifies the progress of the operation as a percentage. |
| `EarliestRestorableTime` | timestamp | no |  | The earliest time to which a database can be restored with point-in-time restore. |
| `Endpoint` | string | no |  | Specifies the connection endpoint for the primary instance of the cluster. |
| `ReaderEndpoint` | string | no |  | The reader endpoint for the cluster. The reader endpoint for a cluster load balances connections across the Amazon DocumentDB replicas that are available in a cluster. As clients request new connections to the reader endpoint, Amazon DocumentDB distributes the connection requests among the Amazon DocumentDB replicas in the cluster. This functionality can help balance your read workload across multiple Amazon DocumentDB replicas in your cluster.<br>If a failover occurs, and the Amazon DocumentDB replica that you are connected to is promoted to be the primary instance, your connection is dropped. To continue sending your read workload to other Amazon DocumentDB replicas in the cluster, you can then reconnect to the reader endpoint. |
| `MultiAZ` | boolean | no |  | Specifies whether the cluster has instances in multiple Availability Zones. |
| `Engine` | string | no |  | Provides the name of the database engine to be used for this cluster. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `LatestRestorableTime` | timestamp | no |  | Specifies the latest time to which a database can be restored with point-in-time restore. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `MasterUsername` | string | no |  | Contains the master user name for the cluster. |
| `PreferredBackupWindow` | string | no |  | Specifies the daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `ReplicationSourceIdentifier` | string | no |  | Contains the identifier of the source cluster if this cluster is a secondary cluster. |
| `ReadReplicaIdentifiers` | list<string> | no |  | Contains one or more identifiers of the secondary clusters that are associated with this cluster. |
| `DBClusterMembers` | list<[DBClusterMember](shapes-1.md#dbclustermember)> | no |  | Provides the list of instances that make up the cluster. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-1.md#vpcsecuritygroupmembership)> | no |  | Provides a list of virtual private cloud (VPC) security groups that the cluster belongs to. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the cluster is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is `true`, the KMS key identifier for the encrypted cluster. |
| `DbClusterResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the cluster. This identifier is found in CloudTrail log entries whenever the KMS key for the cluster is accessed. |
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the cluster. |
| `AssociatedRoles` | list<[DBClusterRole](shapes-1.md#dbclusterrole)> | no |  | Provides a list of the Identity and Access Management (IAM) roles that are associated with the cluster. (IAM) roles that are associated with a cluster grant permission for the cluster to access other Amazon Web Services services on your behalf. |
| `CloneGroupId` | string | no |  | Identifies the clone group to which the DB cluster is associated. |
| `ClusterCreateTime` | timestamp | no |  | Specifies the time when the cluster was created, in Universal Coordinated Time (UTC). |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of log types that this cluster is configured to export to Amazon CloudWatch Logs. |
| `DeletionProtection` | boolean | no |  | Specifies whether this cluster can be deleted. If `DeletionProtection` is enabled, the cluster cannot be deleted unless it is modified and `DeletionProtection` is disabled. `DeletionProtection` protects clusters from being accidentally deleted. |
| `IOOptimizedNextAllowedModificationTime` | timestamp | no |  | The next time you can modify the Amazon DocumentDB cluster to use the iopt1 storage type. |
| `StorageType` | string | no |  | Storage type associated with your cluster<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard` |
| `ServerlessV2ScalingConfiguration` | [ServerlessV2ScalingConfigurationInfo](shapes-1.md#serverlessv2scalingconfigurationinfo) | no |  | The scaling configuration of an Amazon DocumentDB Serverless cluster. |
| `ServerlessV2PlatformVersion` | string | no |  | The version of the Amazon DocumentDB Serverless platform used by the cluster. |
| `MasterUserSecret` | [ClusterMasterUserSecret](shapes-1.md#clustermasterusersecret) | no |  | The secret managed by Amazon DocumentDB in Amazon Web Services Secrets Manager for the master user password. |
| `NetworkType` | string | no |  | The network type of the cluster.<br>The network type is determined by the `DBSubnetGroup` specified for the cluster. A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (`DUAL`).<br>For more information, see [DocumentDB clusters in a VPC](https://docs.aws.amazon.com/documentdb/latest/devguide/vpc-clusters.html) in the Amazon DocumentDB Developer Guide.<br>Valid Values: `IPV4` \| `DUAL` |
| `CopyTagsToSnapshot` | boolean | no |  | Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy them. |

### DBClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterMember

- Kind: structure
- Contains information about an instance that is part of a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | Specifies the instance identifier for this member of the cluster. |
| `IsClusterWriter` | boolean | no |  | A value that is `true` if the cluster member is the primary instance for the cluster and `false` otherwise. |
| `DBClusterParameterGroupStatus` | string | no |  | Specifies the status of the cluster parameter group for this member of the DB cluster. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after a failure of the existing primary instance. |

### DBClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterIdentifier` doesn't refer to an existing cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterParameterGroup

- Kind: structure
- Detailed information about a cluster parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterParameterGroupName` | string | no |  | Provides the name of the cluster parameter group. |
| `DBParameterGroupFamily` | string | no |  | Provides the name of the parameter group family that this cluster parameter group is compatible with. |
| `Description` | string | no |  | Provides the customer-specified description for this cluster parameter group. |
| `DBClusterParameterGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the cluster parameter group. |

### DBClusterParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterParameterGroupName` doesn't refer to an existing cluster parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 403)
- The cluster can't be created because you have reached the maximum allowed quota of clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterRole

- Kind: structure
- Describes an Identity and Access Management (IAM) role that is associated with a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAMrole that is associated with the DB cluster. |
| `Status` | string | no |  | Describes the state of association between the IAMrole and the cluster. The `Status` property returns one of the following values:<br>- `ACTIVE` - The IAMrole ARN is associated with the cluster and can be used to access other Amazon Web Services services on your behalf.<br>- `PENDING` - The IAMrole ARN is being associated with the cluster.<br>- `INVALID` - The IAMrole ARN is associated with the cluster, but the cluster cannot assume the IAMrole to access other Amazon Web Services services on your behalf. |

### DBClusterSnapshot

- Kind: structure
- Detailed information about a cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | Provides the list of Amazon EC2 Availability Zones that instances in the cluster snapshot can be restored in. |
| `DBClusterSnapshotIdentifier` | string | no |  | Specifies the identifier for the cluster snapshot. |
| `DBClusterIdentifier` | string | no |  | Specifies the cluster identifier of the cluster that this cluster snapshot was created from. |
| `SnapshotCreateTime` | timestamp | no |  | Provides the time when the snapshot was taken, in UTC. |
| `Engine` | string | no |  | Specifies the name of the database engine. |
| `Status` | string | no |  | Specifies the status of this cluster snapshot. |
| `Port` | integer | no |  | Specifies the port that the cluster was listening on at the time of the snapshot. |
| `VpcId` | string | no |  | Provides the virtual private cloud (VPC) ID that is associated with the cluster snapshot. |
| `ClusterCreateTime` | timestamp | no |  | Specifies the time when the cluster was created, in Universal Coordinated Time (UTC). |
| `MasterUsername` | string | no |  | Provides the master user name for the cluster snapshot. |
| `EngineVersion` | string | no |  | Provides the version of the database engine for this cluster snapshot. |
| `SnapshotType` | string | no |  | Provides the type of the cluster snapshot. |
| `PercentProgress` | integer | no |  | Specifies the percentage of the estimated data that has been transferred. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the cluster snapshot is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is `true`, the KMS key identifier for the encrypted cluster snapshot. |
| `DBClusterSnapshotArn` | string | no |  | The Amazon Resource Name (ARN) for the cluster snapshot. |
| `SourceDBClusterSnapshotArn` | string | no |  | If the cluster snapshot was copied from a source cluster snapshot, the ARN for the source cluster snapshot; otherwise, a null value. |
| `StorageType` | string | no |  | Storage type associated with your cluster snapshot<br>For information on storage types for Amazon DocumentDB clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide.<br>Valid values for storage type - `standard \| iopt1`<br>Default value is `standard` |

### DBClusterSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a cluster snapshot with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBClusterSnapshotAttribute

- Kind: structure
- Contains the name and values of a manual cluster snapshot attribute.<br>Manual cluster snapshot attributes are used to authorize other Amazon Web Services accounts to restore a manual cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the manual cluster snapshot attribute.<br>The attribute named `restore` refers to the list of Amazon Web Services accounts that have permission to copy or restore the manual cluster snapshot. |
| `AttributeValues` | list<string> | no |  | The values for the manual cluster snapshot attribute.<br>If the `AttributeName` field is set to `restore`, then this element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual cluster snapshot. If a value of `all` is in the list, then the manual cluster snapshot is public and available for any Amazon Web Services account to copy or restore. |

### DBClusterSnapshotAttributesResult

- Kind: structure
- Detailed information about the attributes that are associated with a cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterSnapshotIdentifier` | string | no |  | The identifier of the cluster snapshot that the attributes apply to. |
| `DBClusterSnapshotAttributes` | list<[DBClusterSnapshotAttribute](shapes-1.md#dbclustersnapshotattribute)> | no |  | The list of attributes and values for the cluster snapshot. |

### DBClusterSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBClusterSnapshotIdentifier` doesn't refer to an existing cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBEngineVersion

- Kind: structure
- Detailed information about an engine version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the database engine. |
| `EngineVersion` | string | no |  | The version number of the database engine. |
| `DBParameterGroupFamily` | string | no |  | The name of the parameter group family for the database engine. |
| `DBEngineDescription` | string | no |  | The description of the database engine. |
| `DBEngineVersionDescription` | string | no |  | The description of the database engine version. |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-1.md#upgradetarget)> | no |  | A list of engine versions that this database engine version can be upgraded to. |
| `ExportableLogTypes` | list<string> | no |  | The types of logs that the database engine has available for export to Amazon CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean | no |  | A value that indicates whether the engine version supports exporting the log types specified by `ExportableLogTypes` to CloudWatch Logs. |
| `SupportedCACertificateIdentifiers` | list<string> | no |  | A list of the supported CA certificate identifiers.<br>For more information, see [Updating Your Amazon DocumentDB TLS Certificates](https://docs.aws.amazon.com/documentdb/latest/devguide/ca_cert_rotation.html) and [Encrypting Data in Transit](https://docs.aws.amazon.com/documentdb/latest/devguide/security.encryption.ssl.html) in the Amazon DocumentDB Developer Guide. |
| `SupportsCertificateRotationWithoutRestart` | boolean | no |  | Indicates whether the engine version supports rotating the server certificate without rebooting the DB instance. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-1.md#serverlessv2featuressupport) | no |  | Specifies any Amazon DocumentDB Serverless properties or limits that differ between Amazon DocumentDB engine versions. You can test the values of this attribute when deciding which Amazon DocumentDB version to use in a new or upgraded cluster. You can also retrieve the version of an existing cluster and check whether that version supports certain Amazon DocumentDB Serverless features before you attempt to use those features. |

### DBInstance

- Kind: structure
- Detailed information about an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | Contains a user-provided database identifier. This identifier is the unique key that identifies an instance. |
| `DBInstanceClass` | string | no |  | Contains the name of the compute and memory capacity class of the instance. |
| `Engine` | string | no |  | Provides the name of the database engine to be used for this instance. |
| `DBInstanceStatus` | string | no |  | Specifies the current state of this database. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | Specifies the connection endpoint. |
| `InstanceCreateTime` | timestamp | no |  | Provides the date and time that the instance was created. |
| `PreferredBackupWindow` | string | no |  | Specifies the daily time range during which automated backups are created if automated backups are enabled, as determined by the `BackupRetentionPeriod`. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the number of days for which automatic snapshots are retained. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-1.md#vpcsecuritygroupmembership)> | no |  | Provides a list of VPC security group elements that the instance belongs to. |
| `AvailabilityZone` | string | no |  | Specifies the name of the Availability Zone that the instance is located in. |
| `DBSubnetGroup` | [DBSubnetGroup](shapes-1.md#dbsubnetgroup) | no |  | Specifies information on the subnet group that is associated with the instance, including the name, description, and subnets in the subnet group. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). |
| `PendingModifiedValues` | [PendingModifiedValues](shapes-1.md#pendingmodifiedvalues) | no |  | Specifies that changes to the instance are pending. This element is included only when changes are pending. Specific changes are identified by subelements. |
| `LatestRestorableTime` | timestamp | no |  | Specifies the latest time to which a database can be restored with point-in-time restore. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Does not apply. This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor version upgrades regardless of the value set. |
| `PubliclyAccessible` | boolean | no |  | Not supported. Amazon DocumentDB does not currently support public endpoints. The value of `PubliclyAccessible` is always `false`. |
| `StatusInfos` | list<[DBInstanceStatusInfo](shapes-1.md#dbinstancestatusinfo)> | no |  | The status of a read replica. If the instance is not a read replica, this is blank. |
| `DBClusterIdentifier` | string | no |  | Contains the name of the cluster that the instance is a member of if the instance is a member of a cluster. |
| `StorageEncrypted` | boolean | no |  | Specifies whether or not the instance is encrypted. |
| `KmsKeyId` | string | no |  | If `StorageEncrypted` is `true`, the KMS key identifier for the encrypted instance. |
| `DbiResourceId` | string | no |  | The Amazon Web Services Region-unique, immutable identifier for the instance. This identifier is found in CloudTrail log entries whenever the KMS key for the instance is accessed. |
| `CACertificateIdentifier` | string | no |  | The identifier of the CA certificate for this DB instance. |
| `CopyTagsToSnapshot` | boolean | no |  | A value that indicates whether to copy tags from the DB instance to snapshots of the DB instance. By default, tags are not copied. |
| `PromotionTier` | integer | no |  | A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after a failure of the existing primary instance. |
| `DBInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the instance. |
| `EnabledCloudwatchLogsExports` | list<string> | no |  | A list of log types that this instance is configured to export to CloudWatch Logs. |
| `CertificateDetails` | [CertificateDetails](shapes-1.md#certificatedetails) | no |  | The details of the DB instance's server certificate. |
| `PerformanceInsightsEnabled` | boolean | no |  | Set to `true` if Amazon RDS Performance Insights is enabled for the DB instance, and otherwise `false`. |
| `PerformanceInsightsKMSKeyId` | string | no |  | The KMS key identifier for encryption of Performance Insights data. The KMS key ID is the Amazon Resource Name (ARN), KMS key identifier, or the KMS key alias for the KMS encryption key. |

### DBInstanceAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a instance with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBInstanceIdentifier` doesn't refer to an existing instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBInstanceStatusInfo

- Kind: structure
- Provides a list of status information for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | string | no |  | This value is currently "`read replication`." |
| `Normal` | boolean | no |  | A Boolean value that is `true` if the instance is operating normally, or `false` if the instance is in an error state. |
| `Status` | string | no |  | Status of the instance. For a `StatusType` of read replica, the values can be `replicating`, error, `stopped`, or `terminated`. |
| `Message` | string | no |  | Details of the error if there is an error for the instance. If the instance is not in an error state, this value is blank. |

### DBParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A parameter group with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBParameterGroupName` doesn't refer to an existing parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- This request would cause you to exceed the allowed number of parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSecurityGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSecurityGroupName` doesn't refer to an existing security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- `DBSnapshotIdentifier` is already being used by an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSnapshotIdentifier` doesn't refer to an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroup

- Kind: structure
- Detailed information about a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBSubnetGroupName` | string | no |  | The name of the subnet group. |
| `DBSubnetGroupDescription` | string | no |  | Provides the description of the subnet group. |
| `VpcId` | string | no |  | Provides the virtual private cloud (VPC) ID of the subnet group. |
| `SubnetGroupStatus` | string | no |  | Provides the status of the subnet group. |
| `Subnets` | list<[Subnet](shapes-1.md#subnet)> | no |  | Detailed information about one or more subnets within a subnet group. |
| `DBSubnetGroupArn` | string | no |  | The Amazon Resource Name (ARN) for the DB subnet group. |
| `SupportedNetworkTypes` | list<string> | no |  | The network type of the DB subnet group.<br>Valid Values: `IPV4` \| `DUAL`<br>A `DBSubnetGroup` can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (DUAL). |

### DBSubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- `DBSubnetGroupName` is already being used by an existing subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupDoesNotCoverEnoughAZs

- Kind: structure (error, client, HTTP 400)
- Subnets in the subnet group should cover at least two Availability Zones unless there is only one Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- `DBSubnetGroupName` doesn't refer to an existing subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would cause you to exceed the allowed number of subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBSubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would cause you to exceed the allowed number of subnets in a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DBUpgradeDependencyFailureFault

- Kind: structure (error, client, HTTP 400)
- The upgrade failed because a resource that the depends on can't be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Endpoint

- Kind: structure
- Network information for accessing a cluster or instance. Client programs must specify a valid endpoint to access these Amazon DocumentDB resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | Specifies the DNS address of the instance. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `HostedZoneId` | string | no |  | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |

### EngineDefaults

- Kind: structure
- Contains the result of a successful invocation of the `DescribeEngineDefaultClusterParameters` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBParameterGroupFamily` | string | no |  | The name of the cluster parameter group family to return the engine parameter information for. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | The parameters of a particular cluster parameter group family. |

### Event

- Kind: structure
- Detailed information about an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | Provides the identifier for the source of the event. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies the source type for this event. |
| `Message` | string | no |  | Provides the text of this event. |
| `EventCategories` | list<string> | no |  | Specifies the category for the event. |
| `Date` | timestamp | no |  | Specifies the date and time of the event. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) for the event. |

### EventCategoriesMap

- Kind: structure
- An event source type, accompanied by one or more event category names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The source type that the returned categories belong to. |
| `EventCategories` | list<string> | no |  | The event categories for the specified source type. |

### EventSubscription

- Kind: structure
- Detailed information about an event to which you have subscribed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerAwsId` | string | no |  | The Amazon Web Services customer account that is associated with the Amazon DocumentDB event notification subscription. |
| `CustSubscriptionId` | string | no |  | The Amazon DocumentDB event notification subscription ID. |
| `SnsTopicArn` | string | no |  | The topic ARN of the Amazon DocumentDB event notification subscription. |
| `Status` | string | no |  | The status of the Amazon DocumentDB event notification subscription.<br>Constraints:<br>Can be one of the following: `creating`, `modifying`, `deleting`, `active`, `no-permission`, `topic-not-exist`<br>The `no-permission` status indicates that Amazon DocumentDB no longer has permission to post to the SNS topic. The `topic-not-exist` status indicates that the topic was deleted after the subscription was created. |
| `SubscriptionCreationTime` | string | no |  | The time at which the Amazon DocumentDB event notification subscription was created. |
| `SourceType` | string | no |  | The source type for the Amazon DocumentDB event notification subscription. |
| `SourceIdsList` | list<string> | no |  | A list of source IDs for the Amazon DocumentDB event notification subscription. |
| `EventCategoriesList` | list<string> | no |  | A list of event categories for the Amazon DocumentDB event notification subscription. |
| `Enabled` | boolean | no |  | A Boolean value indicating whether the subscription is enabled. A value of `true` indicates that the subscription is enabled. |
| `EventSubscriptionArn` | string | no |  | The Amazon Resource Name (ARN) for the event subscription. |

### EventSubscriptionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of event subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FailoverState

- Kind: structure
- Contains the state of scheduled or in-process operations on an Amazon DocumentDB global cluster. This data type is empty unless a switchover or failover operation is scheduled or is in progress on the global cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FailoverStatus](shapes-1.md#failoverstatus) | no |  | The current status of the global cluster. Possible values are as follows:<br>- pending – The service received a request to switch over or fail over the global cluster. The global cluster's primary cluster and the specified secondary cluster are being verified before the operation starts.<br>- failing-over – The chosen secondary cluster is being promoted to become the new primary cluster to fail over the global cluster.<br>- cancelling – The request to switch over or fail over the global cluster was cancelled and the primary cluster and the selected secondary cluster are returning to their previous states. |
| `FromDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon DocumentDB cluster that is currently being demoted, and which is associated with this state. |
| `ToDbClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon DocumentDB cluster that is currently being promoted, and which is associated with this state. |
| `IsDataLossAllowed` | boolean | no |  | Indicates whether the operation is a global switchover or a global failover. If data loss is allowed, then the operation is a global failover. Otherwise, it's a switchover. |

### FailoverStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `failing-over` |  |
| `cancelling` |  |

### Filter

- Kind: structure
- A named set of filter values, used to return a more specific list of results. You can use a filter to match a set of resources by specific criteria, such as IDs.<br>Wildcards are not supported in filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the filter. Filter names are case sensitive. |
| `Values` | list<string> | yes |  | One or more filter values. Filter values are case sensitive. |

### GlobalCluster

- Kind: structure
- A data type representing an Amazon DocumentDB global cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | Contains a user-supplied global cluster identifier. This identifier is the unique key that identifies a global cluster. |
| `GlobalClusterResourceId` | string | no |  | The Amazon Web Services RegionRegion-unique, immutable identifier for the global database cluster. This identifier is found in CloudTrail log entries whenever the KMS customer master key (CMK) for the cluster is accessed. |
| `GlobalClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the global cluster. |
| `Status` | string | no |  | Specifies the current state of this global cluster. |
| `Engine` | string | no |  | The Amazon DocumentDB database engine used by the global cluster. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `DatabaseName` | string | no |  | The default database name within the new global cluster. |
| `StorageEncrypted` | boolean | no |  | The storage encryption setting for the global cluster. |
| `DeletionProtection` | boolean | no |  | The deletion protection setting for the new global cluster. |
| `GlobalClusterMembers` | list<[GlobalClusterMember](shapes-1.md#globalclustermember)> | no |  | The list of cluster IDs for secondary clusters within the global cluster. Currently limited to one item. |
| `FailoverState` | [FailoverState](shapes-1.md#failoverstate) | no |  | A data object containing all properties for the current state of an in-process or pending switchover or failover process for this global cluster. This object is empty unless the `SwitchoverGlobalCluster` or `FailoverGlobalCluster` operation was called on this global cluster. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no |  | A list of global cluster tags. |

### GlobalClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The `GlobalClusterIdentifier` already exists. Choose a new global cluster identifier (unique name) to create a new global cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalClusterMember

- Kind: structure
- A data structure with information about any primary and secondary clusters associated with an Amazon DocumentDB global clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterArn` | string | no |  | The Amazon Resource Name (ARN) for each Amazon DocumentDB cluster. |
| `Readers` | list<string> | no |  | The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the Amazon DocumentDB global cluster. |
| `IsWriter` | boolean | no |  | Specifies whether the Amazon DocumentDB cluster is the primary cluster (that is, has read-write capability) for the Amazon DocumentDB global cluster with which it is associated. |
| `SynchronizationStatus` | [GlobalClusterMemberSynchronizationStatus](shapes-1.md#globalclustermembersynchronizationstatus) | no |  | The status of synchronization of each Amazon DocumentDB cluster in the global cluster. |

### GlobalClusterMemberSynchronizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `connected` |  |
| `pending-resync` |  |

### GlobalClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The `GlobalClusterIdentifier` doesn't refer to an existing global cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of global clusters for this account is already at the maximum allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InstanceQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would cause you to exceed the allowed number of instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDBClusterCapacityFault

- Kind: structure (error, client, HTTP 403)
- The cluster doesn't have enough capacity for the current operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDBInstanceCapacityFault

- Kind: structure (error, client, HTTP 400)
- The specified instance class isn't available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientStorageClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- There is not enough storage available for the current action. You might be able to resolve this error by updating your subnet group to use different Availability Zones that have more storage available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The provided value isn't a valid cluster snapshot state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster isn't in a valid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBInstanceStateFault

- Kind: structure (error, client, HTTP 400)
- The specified instance isn't in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The parameter group is in use, or it is in a state that is not valid. If you are trying to delete the parameter group, you can't delete it when the parameter group is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSecurityGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the security group doesn't allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the snapshot doesn't allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSubnetGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The subnet group can't be deleted because it's in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDBSubnetStateFault

- Kind: structure (error, client, HTTP 400)
- The subnet isn't in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEventSubscriptionStateFault

- Kind: structure (error, client, HTTP 400)
- Someone else might be modifying a subscription. Wait a few seconds, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidGlobalClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation can't be performed while the cluster is in this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRestoreFault

- Kind: structure (error, client, HTTP 400)
- You cannot restore from a virtual private cloud (VPC) backup to a non-VPC DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- The requested subnet is not valid, or multiple subnets were requested that are not all in a common virtual private cloud (VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The subnet group doesn't cover all Availability Zones after it is created because of changes that were made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSKeyNotAccessibleFault

- Kind: structure (error, client, HTTP 400)
- An error occurred when accessing an KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NetworkTypeNotSupported

- Kind: structure (error, client, HTTP 400)
- The network type is not supported by either `DBSubnetGroup` or the DB engine version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OrderableDBInstanceOption

- Kind: structure
- The options that are available for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The engine type of an instance. |
| `EngineVersion` | string | no |  | The engine version of an instance. |
| `DBInstanceClass` | string | no |  | The instance class for an instance. |
| `LicenseModel` | string | no |  | The license model for an instance. |
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | A list of Availability Zones for an instance. |
| `Vpc` | boolean | no |  | Indicates whether an instance is in a virtual private cloud (VPC). |
| `StorageType` | string | no |  | The storage type to associate with the DB cluster |

### Parameter

- Kind: structure
- Detailed information about an individual parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | Specifies the name of the parameter. |
| `ParameterValue` | string | no |  | Specifies the value of the parameter. Must be one or more of the cluster parameter's `AllowedValues` in CSV format:<br>Valid values are:<br>- `enabled`: The cluster accepts secure connections using TLS version 1.0 through 1.3.<br>- `disabled`: The cluster does not accept secure connections using TLS.<br>- `fips-140-3`: The cluster only accepts secure connections per the requirements of the Federal Information Processing Standards (FIPS) publication 140-3. Only supported starting with Amazon DocumentDB 5.0 (engine version 3.0.3727) clusters in these regions: ca-central-1, us-west-2, us-east-1, us-east-2, us-gov-east-1, us-gov-west-1.<br>- `tls1.2+`: The cluster accepts secure connections using TLS version 1.2 and above. Only supported starting with Amazon DocumentDB 4.0 (engine version 2.0.10980) and Amazon DocumentDB 5.0 (engine version 3.0.11051).<br>- `tls1.3+`: The cluster accepts secure connections using TLS version 1.3 and above. Only supported starting with Amazon DocumentDB 4.0 (engine version 2.0.10980) and Amazon DocumentDB 5.0 (engine version 3.0.11051). |
| `Description` | string | no |  | Provides a description of the parameter. |
| `Source` | string | no |  | Indicates the source of the parameter value. |
| `ApplyType` | string | no |  | Specifies the engine-specific parameters type. |
| `DataType` | string | no |  | Specifies the valid data type for the parameter. |
| `AllowedValues` | string | no |  | Specifies the valid range of values for the parameter. |
| `IsModifiable` | boolean | no |  | Indicates whether (`true`) or not (`false`) the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no |  | The earliest engine version to which the parameter can apply. |
| `ApplyMethod` | [ApplyMethod](shapes-1.md#applymethod) | no |  | Indicates when to apply parameter updates. |

### PendingCloudwatchLogsExports

- Kind: structure
- A list of the log types whose configuration is still pending. These log types are in the process of being activated or deactivated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypesToEnable` | list<string> | no |  | Log types that are in the process of being deactivated. After they are deactivated, these log types aren't exported to CloudWatch Logs. |
| `LogTypesToDisable` | list<string> | no |  | Log types that are in the process of being enabled. After they are enabled, these log types are exported to Amazon CloudWatch Logs. |

### PendingMaintenanceAction

- Kind: structure
- Provides information about a pending maintenance action for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no |  | The type of pending maintenance action that is available for the resource. |
| `AutoAppliedAfterDate` | timestamp | no |  | The date of the maintenance window when the action is applied. The maintenance action is applied to the resource during its first maintenance window after this date. If this date is specified, any `next-maintenance` opt-in requests are ignored. |
| `ForcedApplyDate` | timestamp | no |  | The date when the maintenance action is automatically applied. The maintenance action is applied to the resource on this date regardless of the maintenance window for the resource. If this date is specified, any `immediate` opt-in requests are ignored. |
| `OptInStatus` | string | no |  | Indicates the type of opt-in request that has been received for the resource. |
| `CurrentApplyDate` | timestamp | no |  | The effective date when the pending maintenance action is applied to the resource. |
| `Description` | string | no |  | A description providing more detail about the maintenance action. |

### PendingModifiedValues

- Kind: structure
- One or more modified settings for an instance. These modified settings have been requested, but haven't been applied yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceClass` | string | no |  | Contains the new `DBInstanceClass` for the instance that will be applied or is currently being applied. |
| `AllocatedStorage` | integer | no |  | Contains the new `AllocatedStorage` size for then instance that will be applied or is currently being applied. |
| `MasterUserPassword` | string | no |  | Contains the pending or currently in-progress change of the master credentials for the instance. |
| `Port` | integer | no |  | Specifies the pending port for the instance. |
| `BackupRetentionPeriod` | integer | no |  | Specifies the pending number of days for which automated backups are retained. |
| `MultiAZ` | boolean | no |  | Indicates that the Single-AZ instance is to change to a Multi-AZ deployment. |
| `EngineVersion` | string | no |  | Indicates the database engine version. |
| `LicenseModel` | string | no |  | The license model for the instance.<br>Valid values: `license-included`, `bring-your-own-license`, `general-public-license` |
| `Iops` | integer | no |  | Specifies the new Provisioned IOPS value for the instance that will be applied or is currently being applied. |
| `DBInstanceIdentifier` | string | no |  | Contains the new `DBInstanceIdentifier` for the instance that will be applied or is currently being applied. |
| `StorageType` | string | no |  | Specifies the storage type to be associated with the instance. |
| `CACertificateIdentifier` | string | no |  | Specifies the identifier of the certificate authority (CA) certificate for the DB instance. |
| `DBSubnetGroupName` | string | no |  | The new subnet group for the instance. |
| `PendingCloudwatchLogsExports` | [PendingCloudwatchLogsExports](shapes-1.md#pendingcloudwatchlogsexports) | no |  | A list of the log types whose configuration is still pending. These log types are in the process of being activated or deactivated. |

### ResourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified resource ID was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourcePendingMaintenanceActions

- Kind: structure
- Represents the output of ApplyPendingMaintenanceAction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The Amazon Resource Name (ARN) of the resource that has pending maintenance actions. |
| `PendingMaintenanceActionDetails` | list<[PendingMaintenanceAction](shapes-1.md#pendingmaintenanceaction)> | no |  | A list that provides details about the pending maintenance actions for the resource. |

### SNSInvalidTopicFault

- Kind: structure (error, client, HTTP 400)
- Amazon SNS has responded that there is a problem with the specified topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSNoAuthorizationFault

- Kind: structure (error, client, HTTP 400)
- You do not have permission to publish to the SNS topic Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSTopicArnNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The SNS topic Amazon Resource Name (ARN) does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessV2FeaturesSupport

- Kind: structure
- Specifies any Amazon DocumentDB Serverless properties or limits that differ between Amazon DocumentDB engine versions. You can test the values of this attribute when deciding which Amazon DocumentDB version to use in a new or upgraded cluster. You can also retrieve the version of an existing cluster and check whether that version supports certain Amazon DocumentDB Serverless features before you attempt to use those features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 8, 8.5, 9, and so on. |
| `MaxCapacity` | double | no |  | The maximum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 32, 32.5, 33, and so on. |

### ServerlessV2PlatformVersionInfo

- Kind: structure
- Contains details about a specific Amazon DocumentDB Serverless platform version, including its version number, status, engine, and supported features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | The version number of the serverless platform. |
| `ServerlessV2PlatformVersionDescription` | string | no |  | The description of the serverless platform. |
| `Engine` | string | no |  | The name of the database engine. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-1.md#serverlessv2featuressupport) | no |  | Specifies any Amazon DocumentDB Serverless v2 properties or limits that differ between platform versions. You can retrieve the platform version of an existing cluster and check whether it supports specific features before you use them. |
| `Status` | string | no |  | The status of the serverless platform. Valid statuses are the following:<br>- `enabled` - The platform version is in use.<br>- `disabled` - The platform version is not in use. |
| `IsDefault` | boolean | no |  | Specifies whether this platform version is the default version for the engine. The default platform version is the version used for new DB clusters. |

### ServerlessV2ScalingConfiguration

- Kind: structure
- Sets the scaling configuration of an Amazon DocumentDB Serverless cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 8, 8.5, 9, and so on. |
| `MaxCapacity` | double | no |  | The maximum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 32, 32.5, 33, and so on. |

### ServerlessV2ScalingConfigurationInfo

- Kind: structure
- Retrieves the scaling configuration for an Amazon DocumentDB Serverless cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | double | no |  | The minimum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 8, 8.5, 9, and so on. |
| `MaxCapacity` | double | no |  | The maximum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 32, 32.5, 33, and so on. |

### SharedSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of accounts that you can share a manual DB snapshot with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would cause you to exceed the allowed number of snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested source could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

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

### StorageQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would cause you to exceed the allowed amount of storage available across all instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StorageTypeNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- Storage of the specified `StorageType` can't be associated with the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Subnet

- Kind: structure
- Detailed information about a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | Specifies the identifier of the subnet. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  | Specifies the Availability Zone for the subnet. |
| `SubnetStatus` | string | no |  | Specifies the status of the subnet. |

### SubnetAlreadyInUse

- Kind: structure (error, client, HTTP 400)
- The subnet is already in use in the Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionAlreadyExistFault

- Kind: structure (error, client, HTTP 400)
- The provided subscription name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionCategoryNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The provided category does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The subscription name does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Tag

- Kind: structure
- Metadata assigned to an Amazon DocumentDB resource consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The required name of the tag. The string value can be from 1 to 128 Unicode characters in length and can't be prefixed with "`aws:`" or "`rds:`". The string can contain only the set of Unicode letters, digits, white space, '\_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |
| `Value` | string | no |  | The optional value of the tag. The string value can be from 1 to 256 Unicode characters in length and can't be prefixed with "`aws:`" or "`rds:`". The string can contain only the set of Unicode letters, digits, white space, '\_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |

### UpgradeTarget

- Kind: structure
- The version of the database engine that an instance can be upgraded to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the upgrade target database engine. |
| `EngineVersion` | string | no |  | The version number of the upgrade target database engine. |
| `Description` | string | no |  | The version of the database engine that an instance can be upgraded to. |
| `AutoUpgrade` | boolean | no |  | A value that indicates whether the target version is applied to any source DB instances that have `AutoMinorVersionUpgrade` set to `true`. |
| `IsMajorVersionUpgrade` | boolean | no |  | A value that indicates whether a database engine is upgraded to a major version. |

### VpcSecurityGroupMembership

- Kind: structure
- Used as a response element for queries on virtual private cloud (VPC) security group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no |  | The name of the VPC security group. |
| `Status` | string | no |  | The status of the VPC security group. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb/service/2014-10-31/docdb-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
