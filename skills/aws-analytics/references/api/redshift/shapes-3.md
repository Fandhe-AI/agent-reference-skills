---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift data types (redshift) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `redshift`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json#L21146-L21162 (shape `UsageLimitLimitType`, lines 21146-21162 of the model file, verbatim):

```json
    "com.amazonaws.redshift#UsageLimitLimitType": {
      "type": "enum",
      "members": {
        "TIME": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "time"
          }
        },
        "DATA_SCANNED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "data-scanned"
          }
        }
      }
    },
```

## Options / Props

### Cluster

- Kind: structure
- Describes a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster. |
| `IdentityConfiguration` | [IdentityConfiguration](shapes-2.md#identityconfiguration) | no |  | The identity configuration of the cluster. |
| `NodeType` | string | no | length 0..2147483647 | The node type for the nodes in the cluster. |
| `ClusterStatus` | string | no | length 0..2147483647 | The current state of the cluster. Possible values are the following:<br>- `available`<br>- `available, prep-for-resize`<br>- `available, resize-cleanup`<br>- `cancelling-resize`<br>- `creating`<br>- `deleting`<br>- `final-snapshot`<br>- `hardware-failure`<br>- `incompatible-hsm`<br>- `incompatible-network`<br>- `incompatible-parameters`<br>- `incompatible-restore`<br>- `modifying`<br>- `paused`<br>- `rebooting`<br>- `renaming`<br>- `resizing`<br>- `rotating-keys`<br>- `storage-full`<br>- `updating-hsm` |
| `ClusterAvailabilityStatus` | string | no | length 0..2147483647 | The availability status of the cluster for queries. Possible values are the following:<br>- Available - The cluster is available for queries.<br>- Unavailable - The cluster is not available for queries.<br>- Maintenance - The cluster is intermittently available for queries due to maintenance activities.<br>- Modifying - The cluster is intermittently available for queries due to changes that modify the cluster.<br>- Failed - The cluster failed and is not available for queries. |
| `ModifyStatus` | string | no | length 0..2147483647 | The status of a modify operation, if any, initiated for the cluster. |
| `MasterUsername` | string | no | length 0..2147483647 | The admin user name for the cluster. This name is used to connect to the database that is specified in the DBName parameter. |
| `DBName` | string | no | length 0..2147483647 | The name of the initial database that was created when the cluster was created. This same name is returned for the life of the cluster. If an initial database was not specified, a database named `dev`dev was created by default. |
| `Endpoint` | [Endpoint](shapes-3.md#endpoint) | no |  | The connection endpoint. |
| `ClusterCreateTime` | timestamp | no |  | The date and time that the cluster was created. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The number of days that automatic cluster snapshots are retained. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The default number of days to retain a manual snapshot. If the value is -1, the snapshot is retained indefinitely. This setting doesn't change the retention period of existing snapshots.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `ClusterSecurityGroups` | list<[ClusterSecurityGroupMembership](shapes-1.md#clustersecuritygroupmembership)> | no |  | A list of cluster security group that are associated with the cluster. Each security group is represented by an element that contains `ClusterSecurityGroup.Name` and `ClusterSecurityGroup.Status` subelements.<br>Cluster security groups are used when the cluster is not created in an Amazon Virtual Private Cloud (VPC). Clusters that are created in a VPC use VPC security groups, which are listed by the VpcSecurityGroups parameter. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | A list of Amazon Virtual Private Cloud (Amazon VPC) security groups that are associated with the cluster. This parameter is returned only if the cluster is in a VPC. |
| `ClusterParameterGroups` | list<[ClusterParameterGroupStatus](shapes-1.md#clusterparametergroupstatus)> | no |  | The list of cluster parameter groups that are associated with this cluster. Each parameter group in the list is returned with its status. |
| `ClusterSubnetGroupName` | string | no | length 0..2147483647 | The name of the subnet group that is associated with the cluster. This parameter is valid only when the cluster is in a VPC. |
| `VpcId` | string | no | length 0..2147483647 | The identifier of the VPC the cluster is in, if the cluster is in a VPC. |
| `AvailabilityZone` | string | no | length 0..2147483647 | The name of the Availability Zone in which the cluster is located. |
| `PreferredMaintenanceWindow` | string | no | length 0..2147483647 | The weekly time range, in Universal Coordinated Time (UTC), during which system maintenance can occur. |
| `PendingModifiedValues` | [PendingModifiedValues](shapes-2.md#pendingmodifiedvalues) | no |  | A value that, if present, indicates that changes to the cluster are pending. Specific pending changes are identified by subelements. |
| `ClusterVersion` | string | no | length 0..2147483647 | The version ID of the Amazon Redshift engine that is running on the cluster. |
| `AllowVersionUpgrade` | boolean | no |  | A boolean value that, if `true`, indicates that major version upgrades will be applied automatically to the cluster during the maintenance window. |
| `NumberOfNodes` | integer | no |  | The number of compute nodes in the cluster. |
| `PubliclyAccessible` | boolean | no |  | A boolean value that, if `true`, indicates that the cluster can be accessed from a public network.<br>Default: false |
| `Encrypted` | boolean | no |  | A boolean value that, if `true`, indicates that data in the cluster is encrypted at rest. |
| `RestoreStatus` | [RestoreStatus](shapes-2.md#restorestatus) | no |  | A value that describes the status of a cluster restore action. This parameter returns null if the cluster was not created by restoring a snapshot. |
| `DataTransferProgress` | [DataTransferProgress](shapes-1.md#datatransferprogress) | no |  |  |
| `HsmStatus` | [HsmStatus](shapes-1.md#hsmstatus) | no |  | A value that reports whether the Amazon Redshift cluster has finished applying any hardware security module (HSM) settings changes specified in a modify cluster command.<br>Values: active, applying |
| `ClusterSnapshotCopyStatus` | [ClusterSnapshotCopyStatus](shapes-1.md#clustersnapshotcopystatus) | no |  | A value that returns the destination region and retention period that are configured for cross-region snapshot copy. |
| `ClusterPublicKey` | string | no | length 0..2147483647 | The public key for the cluster. |
| `ClusterNodes` | list<[ClusterNode](shapes-1.md#clusternode)> | no |  | The nodes in the cluster. |
| `ElasticIpStatus` | [ElasticIpStatus](shapes-1.md#elasticipstatus) | no |  | The status of the elastic IP (EIP) address. |
| `ClusterRevisionNumber` | string | no | length 0..2147483647 | The specific revision number of the database in the cluster. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the cluster. |
| `KmsKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key ID of the encryption key used to encrypt data in the cluster. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `IamRoles` | list<[ClusterIamRole](shapes-1.md#clusteriamrole)> | no |  | A list of Identity and Access Management (IAM) roles that can be used by the cluster to access other Amazon Web Services services. |
| `PendingActions` | list<string> | no |  | Cluster operations that are waiting to be started. |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track for the cluster. |
| `ElasticResizeNumberOfNodeOptions` | string | no | length 0..2147483647 | The number of nodes that you can resize the cluster to with the elastic resize method. |
| `DeferredMaintenanceWindows` | list<[DeferredMaintenanceWindow](shapes-1.md#deferredmaintenancewindow)> | no |  | Describes a group of `DeferredMaintenanceWindow` objects. |
| `SnapshotScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for the cluster snapshot schedule. |
| `SnapshotScheduleState` | [ScheduleState](shapes-2.md#schedulestate) | no |  | The current state of the cluster snapshot schedule. |
| `ExpectedNextSnapshotScheduleTime` | timestamp | no |  | The date and time when the next snapshot is expected to be taken for clusters with a valid snapshot schedule and backups enabled. |
| `ExpectedNextSnapshotScheduleTimeStatus` | string | no | length 0..2147483647 | The status of next expected snapshot for clusters having a valid snapshot schedule and backups enabled. Possible values are the following:<br>- OnTrack - The next snapshot is expected to be taken on time.<br>- Pending - The next snapshot is pending to be taken. |
| `NextMaintenanceWindowStartTime` | timestamp | no |  | The date and time in UTC when system maintenance can begin. |
| `ResizeInfo` | [ResizeInfo](shapes-2.md#resizeinfo) | no |  | Returns the following:<br>- AllowCancelResize: a boolean value indicating if the resize operation can be cancelled.<br>- ResizeType: Returns ClassicResize |
| `AvailabilityZoneRelocationStatus` | string | no | length 0..2147483647 | Describes the status of the Availability Zone relocation operation. |
| `ClusterNamespaceArn` | string | no | length 0..2147483647 | The namespace Amazon Resource Name (ARN) of the cluster. |
| `TotalStorageCapacityInMegaBytes` | long | no |  | The total storage capacity of the cluster in megabytes. |
| `AquaConfiguration` | [AquaConfiguration](shapes-1.md#aquaconfiguration) | no |  | This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |
| `DefaultIamRoleArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the IAM role set as default for the cluster. |
| `ReservedNodeExchangeStatus` | [ReservedNodeExchangeStatus](shapes-2.md#reservednodeexchangestatus) | no |  | The status of the reserved-node exchange request. Statuses include in-progress and requested. |
| `CustomDomainName` | string | no | length 0..2147483647 | The custom domain name associated with the cluster. |
| `CustomDomainCertificateArn` | string | no | length 0..2147483647 | The certificate Amazon Resource Name (ARN) for the custom domain name. |
| `CustomDomainCertificateExpiryDate` | timestamp | no |  | The expiration date for the certificate associated with the custom domain name. |
| `MasterPasswordSecretArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the cluster's admin user credentials secret. |
| `MasterPasswordSecretKmsKeyId` | string | no | length 0..2147483647 | The ID of the Key Management Service (KMS) key used to encrypt and store the cluster's admin credentials secret. |
| `IpAddressType` | string | no | length 0..2147483647 | The IP address type for the cluster. Possible values are `ipv4` and `dualstack`. |
| `MultiAZ` | string | no | length 0..2147483647 | A boolean value that, if true, indicates that the cluster is deployed in two Availability Zones. |
| `MultiAZSecondary` | [SecondaryClusterInfo](shapes-2.md#secondaryclusterinfo) | no |  | The secondary compute unit of a cluster, if Multi-AZ deployment is turned on. |
| `LakehouseRegistrationStatus` | string | no | length 0..2147483647 | The status of the lakehouse registration for the cluster. Indicates whether the cluster is successfully registered with Amazon Redshift federated permissions. |
| `CatalogArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the Glue data catalog associated with the cluster enabled with Amazon Redshift federated permissions. |
| `ExtraComputeForAutomaticOptimization` | string | no | length 0..2147483647 | A boolean value that, if `true`, indicates that the cluster allocates additional compute resources to run automatic optimization operations.<br>Default: false |
| `LoggingPublishStatus` | [LoggingPublishStatus](shapes-2.md#loggingpublishstatus) | no |  | The status of system table publishing for the cluster. This field is present only when system table publishing is configured. |

### Endpoint

- Kind: structure
- Describes a connection endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | length 0..2147483647 | The DNS address of the Cluster. |
| `Port` | integer | no |  | The port that the database engine is listening on. |
| `VpcEndpoints` | list<[VpcEndpoint](shapes-3.md#vpcendpoint)> | no |  | Describes a connection endpoint. |

### EndpointAccess

- Kind: structure
- Describes a Redshift-managed VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier of the cluster associated with the endpoint. |
| `ResourceOwner` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the owner of the cluster. |
| `SubnetGroupName` | string | no | length 0..2147483647 | The subnet group name where Amazon Redshift chooses to deploy the endpoint. |
| `EndpointStatus` | string | no | length 0..2147483647 | The status of the endpoint. |
| `EndpointName` | string | no | length 0..2147483647 | The name of the endpoint. |
| `EndpointCreateTime` | timestamp | no |  | The time (UTC) that the endpoint was created. |
| `Port` | integer | no |  | The port number on which the cluster accepts incoming connections. |
| `Address` | string | no | length 0..2147483647 | The DNS address of the endpoint. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> | no |  | The security groups associated with the endpoint. |
| `VpcEndpoint` | [VpcEndpoint](shapes-3.md#vpcendpoint) | no |  |  |

### InboundIntegration

- Kind: structure
- The content of an inbound integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:.+:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of an inbound integration. |
| `SourceArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the source of an inbound integration. |
| `TargetArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:redshift(-serverless)?:[a-z0-9\-]+:[0-9]{12}:(namespace\/\|namespace:)[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the target of an inbound integration. |
| `Status` | [ZeroETLIntegrationStatus](shapes-3.md#zeroetlintegrationstatus) | no |  | The status of an inbound integration. |
| `Errors` | list<[IntegrationError](shapes-1.md#integrationerror)> | no |  | The outstanding errors of an inbound integration. Each item is an "IntegrationError". This is null if there is no error. |
| `CreateTime` | timestamp | no |  | The creation time of an inbound integration. |

### Integration

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:redshift:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the integration. |
| `IntegrationName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the integration. |
| `SourceArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:(s3\|dynamodb):.*:.*:[a-zA-Z0-9._\-\/]+$` | The Amazon Resource Name (ARN) of the database used as the source for replication. |
| `TargetArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:redshift(-serverless)?:[a-z0-9\-]+:[0-9]{12}:(namespace\/\|namespace:)[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the Amazon Redshift data warehouse to use as the target for replication. |
| `Status` | [ZeroETLIntegrationStatus](shapes-3.md#zeroetlintegrationstatus) | no |  | The current status of the integration. |
| `Errors` | list<[IntegrationError](shapes-1.md#integrationerror)> | no |  | Any errors associated with the integration. |
| `CreateTime` | timestamp | no |  | The time (UTC) when the integration was created. |
| `Description` | string | no | length 1..1000; pattern `^.*$` | The description of the integration. |
| `KMSKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key identifier for the key used to encrypt the integration. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags associated with the integration. |

### UsageLimit

- Kind: structure
- Describes a usage limit object for a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageLimitId` | string | no | length 0..2147483647 | The identifier of the usage limit. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster with a usage limit. |
| `FeatureType` | [UsageLimitFeatureType](shapes-2.md#usagelimitfeaturetype) | no |  | The Amazon Redshift feature to which the limit applies. |
| `LimitType` | [UsageLimitLimitType](shapes-3.md#usagelimitlimittype) | no |  | The type of limit. Depending on the feature type, this can be based on a time duration or data size. |
| `Amount` | long | no |  | The limit amount. If time-based, this amount is in minutes. If data-based, this amount is in terabytes (TB). |
| `Period` | [UsageLimitPeriod](shapes-3.md#usagelimitperiod) | no |  | The time period that the amount applies to. A `weekly` period begins on Sunday. The default is `monthly`. |
| `BreachAction` | [UsageLimitBreachAction](shapes-2.md#usagelimitbreachaction) | no |  | The action that Amazon Redshift takes when the limit is reached. Possible values are:<br>- log - To log an event in a system table. The default is log.<br>- emit-metric - To emit CloudWatch metrics.<br>- disable - To disable the feature until the next usage period begins. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

### UsageLimitLimitType

- Kind: enum

| Value | Description |
|---|---|
| `time` |  |
| `data-scanned` |  |

### UsageLimitNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The usage limit identifier can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UsageLimitPeriod

- Kind: enum

| Value | Description |
|---|---|
| `daily` |  |
| `weekly` |  |
| `monthly` |  |

### VpcEndpoint

- Kind: structure
- The connection endpoint for connecting to an Amazon Redshift cluster through the proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | length 0..2147483647 | The connection endpoint ID for connecting an Amazon Redshift cluster through the proxy. |
| `VpcId` | string | no | length 0..2147483647 | The VPC identifier that the endpoint is associated. |
| `NetworkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | One or more network interfaces of the endpoint. Also known as an interface endpoint. |

### VpcSecurityGroupMembership

- Kind: structure
- Describes the members of a VPC security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no | length 0..2147483647 | The identifier of the VPC security group. |
| `Status` | string | no | length 0..2147483647 | The status of the VPC security group. |

### ZeroETLIntegrationStatus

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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Cluster`: the model description of `AquaConfiguration` says "This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".

## Related

- [README](README.md)
