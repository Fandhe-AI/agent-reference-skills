---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/memorydb/service/2021-01-01/memorydb-2021-01-01.json
---

# Amazon MemoryDB data types (memorydb)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `memorydb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/memorydb/service/2021-01-01/memorydb-2021-01-01.json#L6555-L6565 (shape `ServiceUpdateType`, lines 6555-6565 of the model file, verbatim):

```json
    "com.amazonaws.memorydb#ServiceUpdateType": {
      "type": "enum",
      "members": {
        "SECURITY_UPDATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "security-update"
          }
        }
      }
    },
```

## Options / Props

### ACL

- Kind: structure
- An Access Control List. You can authenticate users with Access Contol Lists. ACLs enable you to control cluster access by grouping users. These Access control lists are designed as a way to organize access to clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Access Control List |
| `Status` | string | no |  | Indicates ACL status. Can be "creating", "active", "modifying", "deleting". |
| `UserNames` | list<string> | no |  | The list of user names that belong to the ACL. |
| `MinimumEngineVersion` | string | no |  | The minimum engine version supported for the ACL |
| `PendingChanges` | [ACLPendingChanges](shapes-1.md#aclpendingchanges) | no |  | A list of updates being applied to the ACL. |
| `Clusters` | list<string> | no |  | A list of clusters associated with the ACL. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the ACL |

### ACLAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- An ACL with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ACLNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified ACL does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ACLPendingChanges

- Kind: structure
- Returns the updates being applied to the ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserNamesToRemove` | list<string> | no |  | A list of user names being removed from the ACL |
| `UserNamesToAdd` | list<string> | no |  | A list of users being added to the ACL |

### ACLQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of ACLs allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ACLsUpdateStatus

- Kind: structure
- The status of the ACL update

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ACLToApply` | string | no | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | A list of ACLs pending to be applied. |

### APICallRateForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The customer has exceeded the maximum number of API requests allowed per time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AZStatus

- Kind: enum

| Value | Description |
|---|---|
| `singleaz` |  |
| `multiaz` |  |

### Authentication

- Kind: structure
- Denotes the user's authentication properties, such as whether it requires a password to authenticate. Used in output responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | Indicates whether the user requires a password to authenticate. |
| `PasswordCount` | integer | no |  | The number of passwords belonging to the user. The maximum is two. |

### AuthenticationMode

- Kind: structure
- Denotes the user's authentication properties, such as whether it requires a password to authenticate. Used in output responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InputAuthenticationType](shapes-1.md#inputauthenticationtype) | no |  | Indicates whether the user requires a password to authenticate. All newly-created users require a password. |
| `Passwords` | list<string> | no | length 1.. | The password(s) used for authentication |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `no-password` |  |
| `iam` |  |

### AvailabilityZone

- Kind: structure
- Indicates if the cluster has a Multi-AZ configuration (multiaz) or not (singleaz).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Availability Zone. |

### Cluster

- Kind: structure
- Contains all of the attributes of a specific cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The user-supplied name of the cluster. This identifier is a unique key that identifies a cluster. |
| `Description` | string | no |  | A description of the cluster |
| `Status` | string | no |  | The status of the cluster. For example, Available, Updating, Creating. |
| `PendingUpdates` | [ClusterPendingUpdates](shapes-1.md#clusterpendingupdates) | no |  | A group of settings that are currently being applied. |
| `MultiRegionClusterName` | string | no |  | The name of the multi-Region cluster that this cluster belongs to. |
| `NumberOfShards` | integer | no |  | The number of shards in the cluster |
| `Shards` | list<[Shard](shapes-1.md#shard)> | no |  | A list of shards that are members of the cluster. |
| `AvailabilityMode` | [AZStatus](shapes-1.md#azstatus) | no |  | Indicates if the cluster has a Multi-AZ configuration (multiaz) or not (singleaz). |
| `ClusterEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The cluster's configuration endpoint |
| `NodeType` | string | no |  | The cluster's node type |
| `Engine` | string | no |  | The name of the engine used by the cluster. |
| `EngineVersion` | string | no |  | The Redis OSS engine version used by the cluster |
| `EnginePatchVersion` | string | no |  | The Redis OSS engine patch version used by the cluster |
| `ParameterGroupName` | string | no |  | The name of the parameter group used by the cluster |
| `ParameterGroupStatus` | string | no |  | The status of the parameter group used by the cluster, for example 'active' or 'applying'. |
| `SecurityGroups` | list<[SecurityGroupMembership](shapes-1.md#securitygroupmembership)> | no |  | A list of security groups used by the cluster |
| `SubnetGroupName` | string | no |  | The name of the subnet group used by the cluster |
| `TLSEnabled` | boolean | no |  | A flag to indicate if In-transit encryption is enabled |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the cluster |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the SNS notification topic |
| `SnsTopicStatus` | string | no |  | The SNS topic must be in Active status to receive notifications |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which MemoryDB retains automatic snapshots before deleting them. For example, if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted. |
| `MaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which MemoryDB begins taking a daily snapshot of your shard. Example: 05:00-09:00 If you do not specify this parameter, MemoryDB automatically chooses an appropriate time range. |
| `ACLName` | string | no | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the Access Control List associated with this cluster. |
| `AutoMinorVersionUpgrade` | boolean | no |  | When set to true, the cluster will automatically receive minor engine version upgrades after launch. |
| `DataTiering` | [DataTieringStatus](shapes-1.md#datatieringstatus) | no |  | Enables data tiering. Data tiering is only supported for clusters using the r6gd node type. This parameter must be set when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/memorydb/latest/devguide/data-tiering.html). |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The IP address type for the cluster. Returns 'ipv4' for IPv4 only, 'ipv6' for IPv6 only, or 'dual-stack' if the cluster supports both IPv4 and IPv6 addressing. |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The mechanism that the cluster uses to discover IP addresses. Returns 'ipv4' when DNS endpoints resolve to IPv4 addresses, or 'ipv6' when DNS endpoints resolve to IPv6 addresses. |

### ClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A cluster with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterConfiguration

- Kind: structure
- A list of cluster configuration options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the cluster |
| `Description` | string | no |  | The description of the cluster configuration |
| `NodeType` | string | no |  | The node type used for the cluster |
| `Engine` | string | no |  | The name of the engine used by the cluster configuration. |
| `EngineVersion` | string | no |  | The Redis OSS engine version used by the cluster |
| `MaintenanceWindow` | string | no |  | The specified maintenance window for the cluster |
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the SNS notification topic for the cluster |
| `Port` | integer | no |  | The port used by the cluster |
| `ParameterGroupName` | string | no |  | The name of parameter group used by the cluster |
| `SubnetGroupName` | string | no |  | The name of the subnet group used by the cluster |
| `VpcId` | string | no |  | The ID of the VPC the cluster belongs to |
| `SnapshotRetentionLimit` | integer | no |  | The snapshot retention limit set by the cluster |
| `SnapshotWindow` | string | no |  | The snapshot window set by the cluster |
| `NumShards` | integer | no |  | The number of shards in the cluster |
| `Shards` | list<[ShardDetail](shapes-1.md#sharddetail)> | no |  | The list of shards in the cluster |
| `MultiRegionParameterGroupName` | string | no |  | The name of the multi-Region parameter group associated with the cluster configuration. |
| `MultiRegionClusterName` | string | no |  | The name for the multi-Region cluster associated with the cluster configuration. |

### ClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified cluster does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterPendingUpdates

- Kind: structure
- A list of updates being applied to the cluster

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resharding` | [ReshardingStatus](shapes-1.md#reshardingstatus) | no |  | The status of an online resharding operation. |
| `ACLs` | [ACLsUpdateStatus](shapes-1.md#aclsupdatestatus) | no |  | A list of ACLs associated with the cluster that are being updated |
| `ServiceUpdates` | list<[PendingModifiedServiceUpdate](shapes-1.md#pendingmodifiedserviceupdate)> | no |  | A list of service updates being applied to the cluster |

### ClusterQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of clusters allowed for this customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataTieringStatus

- Kind: enum

| Value | Description |
|---|---|
| `true` |  |
| `false` |  |

### DefaultUserRequired

- Kind: structure (error, client, HTTP 400)
- A default user is required and must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DuplicateUserNameFault

- Kind: structure (error, client, HTTP 400)
- A user with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Endpoint

- Kind: structure
- Represents the information required for client programs to connect to the cluster and its nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | The DNS hostname of the node. |
| `Port` | integer | no | model default `0` | The port number that the engine is listening on. |

### EngineVersionInfo

- Kind: structure
- Provides details of the Redis OSS engine version

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the engine for which version information is provided. |
| `EngineVersion` | string | no |  | The engine version |
| `EnginePatchVersion` | string | no |  | The patched engine version |
| `ParameterGroupFamily` | string | no |  | Specifies the name of the parameter group family to which the engine default parameters apply. |

### Event

- Kind: structure
- Represents a single occurrence of something interesting within the system. Some examples of events are creating a cluster or adding or removing a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | no |  | The name for the source of the event. For example, if the event occurred at the cluster level, the identifier would be the name of the cluster. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies the origin of this event - a cluster, a parameter group, a security group, etc. |
| `Message` | string | no |  | The text of the event. |
| `Date` | timestamp | no |  | The date and time when the event occurred. |

### Filter

- Kind: structure
- Used to streamline results of a search based on the property being filtered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The property being filtered. For example, UserName. |
| `Values` | list<string> | yes | length 1.. | The property values to filter on. For example, "user-123". |

### InputAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `iam` |  |

### InsufficientClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- The cluster does not have sufficient capacity to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidACLStateFault

- Kind: structure (error, client, HTTP 400)
- The ACL is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidARNFault

- Kind: structure (error, client, HTTP 400)
- The specified Amazon Resource Name (ARN) is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCredentialsException

- Kind: structure (error, client, HTTP 408)
- The provided credentials are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKMSKeyFault

- Kind: structure (error, client, HTTP 400)
- The specified KMS key is not valid or accessible.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidMultiRegionClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The requested operation cannot be performed on the multi-Region cluster in its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNodeStateFault

- Kind: structure (error, client, HTTP 400)
- The node is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- The specified parameter combination is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The parameter group is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The specified parameter value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The snapshot is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- The specified subnet is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidUserStateFault

- Kind: structure (error, client, HTTP 400)
- The user is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The VPC network is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IpDiscovery

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### MultiRegionCluster

- Kind: structure
- Represents a multi-Region cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterName` | string | no |  | The name of the multi-Region cluster. |
| `Description` | string | no |  | The description of the multi-Region cluster. |
| `Status` | string | no |  | The current status of the multi-Region cluster. |
| `NodeType` | string | no |  | The node type used by the multi-Region cluster. |
| `Engine` | string | no |  | The name of the engine used by the multi-Region cluster. |
| `EngineVersion` | string | no |  | The version of the engine used by the multi-Region cluster. |
| `NumberOfShards` | integer | no |  | The number of shards in the multi-Region cluster. |
| `Clusters` | list<[RegionalCluster](shapes-1.md#regionalcluster)> | no |  | The clusters in this multi-Region cluster. |
| `MultiRegionParameterGroupName` | string | no |  | The name of the multi-Region parameter group associated with the cluster. |
| `TLSEnabled` | boolean | no |  | Indiciates if the multi-Region cluster is TLS enabled. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the multi-Region cluster. |

### MultiRegionClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A multi-Region cluster with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MultiRegionClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified multi-Region cluster does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MultiRegionParameter

- Kind: structure
- Describes an individual setting that controls some aspect of MemoryDB behavior across multiple regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the parameter. |
| `Value` | string | no |  | The value of the parameter. |
| `Description` | string | no |  | A description of the parameter. |
| `Source` | string | no |  | Indicates the source of the parameter value. Valid values: user \| system \| engine-default |
| `DataType` | string | no |  | The valid data type for the parameter. |
| `AllowedValues` | string | no |  | The valid range of values for the parameter. |
| `MinimumEngineVersion` | string | no |  | The earliest engine version to which the parameter can apply. |

### MultiRegionParameterGroup

- Kind: structure
- Represents the output of a CreateMultiRegionParameterGroup operation. A multi-region parameter group represents a collection of parameters that can be applied to clusters across multiple regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the multi-region parameter group. |
| `Family` | string | no |  | The name of the parameter group family that this multi-region parameter group is compatible with. |
| `Description` | string | no |  | A description of the multi-region parameter group. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the multi-region parameter group. |

### MultiRegionParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified multi-Region parameter group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dual_stack` |  |

### NoOperationFault

- Kind: structure (error, client, HTTP 400)
- The requested operation would result in no changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Node

- Kind: structure
- Represents an individual node within a cluster. Each node runs its own instance of the cluster's protocol-compliant caching software.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The node identifier. A node name is a numeric identifier (0001, 0002, etc.). The combination of cluster name, shard name and node name uniquely identifies every node used in a customer's Amazon account. |
| `Status` | string | no |  | The status of the service update on the node |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the node resides |
| `CreateTime` | timestamp | no |  | The date and time when the node was created. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The hostname for connecting to this node. |

### NodeQuotaForClusterExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of nodes allowed for this cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of nodes allowed for this customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Parameter

- Kind: structure
- Describes an individual setting that controls some aspect of MemoryDB behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the parameter |
| `Value` | string | no |  | The value of the parameter |
| `Description` | string | no |  | A description of the parameter |
| `DataType` | string | no |  | The parameter's data type |
| `AllowedValues` | string | no |  | The valid range of values for the parameter. |
| `MinimumEngineVersion` | string | no |  | The earliest engine version to which the parameter can apply. |

### ParameterGroup

- Kind: structure
- Represents the output of a CreateParameterGroup operation. A parameter group represents a combination of specific values for the parameters that are passed to the engine software during startup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the parameter group |
| `Family` | string | no |  | The name of the parameter group family that this parameter group is compatible with. |
| `Description` | string | no |  | A description of the parameter group |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the parameter group |

### ParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A parameter group with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified parameter group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of parameter groups allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterNameValue

- Kind: structure
- Describes a name-value pair that is used to update the value of a parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter |
| `ParameterValue` | string | no |  | The value of the parameter |

### PendingModifiedServiceUpdate

- Kind: structure
- Update action that has yet to be processed for the corresponding apply/stop request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `Status` | [ServiceUpdateStatus](shapes-1.md#serviceupdatestatus) | no |  | The status of the service update |

### RecurringCharge

- Kind: structure
- The recurring charge to run this reserved node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no | model default `0` | The amount of the recurring charge to run this reserved node. |
| `RecurringChargeFrequency` | string | no |  | The frequency of the recurring price charged to run this reserved node. |

### RegionalCluster

- Kind: structure
- Represents a Regional cluster

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the Regional cluster |
| `Region` | string | no |  | The Region the current Regional cluster is assigned to. |
| `Status` | string | no |  | The status of the Regional cluster. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) the Regional cluster |

### ReplicaConfigurationRequest

- Kind: structure
- A request to configure the number of replicas in a shard

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicaCount` | integer | no | model default `0` | The number of replicas to scale up or down to |

### ReservedNode

- Kind: structure
- Represents the output of a `PurchaseReservedNodesOffering` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationId` | string | no |  | A customer-specified identifier to track this reservation. |
| `ReservedNodesOfferingId` | string | no |  | The ID of the reserved node offering to purchase. |
| `NodeType` | string | no |  | The node type for the reserved nodes. |
| `StartTime` | timestamp | no |  | The time the reservation started. |
| `Duration` | integer | no | model default `0` | The duration of the reservation in seconds. |
| `FixedPrice` | double | no | model default `0` | The fixed price charged for this reserved node. |
| `NodeCount` | integer | no | model default `0` | The number of nodes that have been reserved. |
| `OfferingType` | string | no |  | The offering type of this reserved node. |
| `State` | string | no |  | The state of the reserved node. |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The recurring price charged to run this reserved node. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the reserved node. |

### ReservedNodeAlreadyExistsFault

- Kind: structure (error, client, HTTP 404)
- You already have a reservation with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested node does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the user's node quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodesOffering

- Kind: structure
- The offering type of this node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodesOfferingId` | string | no |  | The offering identifier. |
| `NodeType` | string | no |  | The node type for the reserved nodes. For more information, see [Supported node types](https://docs.aws.amazon.com/memorydb/latest/devguide/nodes.reserved.html#reserved-nodes-supported). |
| `Duration` | integer | no | model default `0` | The duration of the reservation in seconds. |
| `FixedPrice` | double | no | model default `0` | The fixed price charged for this reserved node. |
| `OfferingType` | string | no |  | The offering type of this reserved node. |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The recurring price charged to run this reserved node. |

### ReservedNodesOfferingNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested node offering does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReshardingStatus

- Kind: structure
- The status of the online resharding

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlotMigration` | [SlotMigration](shapes-1.md#slotmigration) | no |  | The status of the online resharding slot migration |

### SecurityGroupMembership

- Kind: structure
- Represents a single security group and its status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupId` | string | no |  | The identifier of the security group. |
| `Status` | string | no |  | The status of the security group membership. The status changes whenever a security group is modified, or when the security groups assigned to a cluster are modified. |

### ServiceLinkedRoleNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The required service-linked role was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUpdate

- Kind: structure
- An update that you can apply to your MemoryDB clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the cluster to which the service update applies |
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ReleaseDate` | timestamp | no |  | The date when the service update is initially available |
| `Description` | string | no |  | Provides details of the service update |
| `Status` | [ServiceUpdateStatus](shapes-1.md#serviceupdatestatus) | no |  | The status of the service update |
| `Type` | [ServiceUpdateType](shapes-1.md#serviceupdatetype) | no |  | Reflects the nature of the service update |
| `Engine` | string | no |  | The name of the engine for which a service update is available. |
| `NodesUpdated` | string | no |  | A list of nodes updated by the service update |
| `AutoUpdateStartDate` | timestamp | no |  | The date at which the service update will be automatically applied |

### ServiceUpdateNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified service update does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUpdateRequest

- Kind: structure
- A request to apply a service update

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateNameToApply` | string | no |  | The unique ID of the service update |

### ServiceUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `in-progress` |  |
| `complete` |  |
| `scheduled` |  |

### ServiceUpdateType

- Kind: enum

| Value | Description |
|---|---|
| `security-update` |  |

### Shard

- Kind: structure
- Represents a collection of nodes in a cluster. One node in the node group is the read/write primary node. All the other nodes are read-only Replica nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the shard |
| `Status` | string | no |  | The current state of this replication group - creating, available, modifying, deleting. |
| `Slots` | string | no |  | The keyspace for this shard. |
| `Nodes` | list<[Node](shapes-1.md#node)> | no |  | A list containing information about individual nodes within the shard |
| `NumberOfNodes` | integer | no |  | The number of nodes in the shard |

### ShardConfiguration

- Kind: structure
- Shard configuration options. Each shard configuration has the following: Slots and ReplicaCount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Slots` | string | no |  | A string that specifies the keyspace for a particular node group. Keyspaces range from 0 to 16,383. The string is in the format startkey-endkey. |
| `ReplicaCount` | integer | no |  | The number of read replica nodes in this shard. |

### ShardConfigurationRequest

- Kind: structure
- A request to configure the sharding properties of a cluster

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardCount` | integer | no | model default `0` | The number of shards in the cluster |

### ShardDetail

- Kind: structure
- Provides details of a shard in a snapshot

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the shard |
| `Configuration` | [ShardConfiguration](shapes-1.md#shardconfiguration) | no |  | The configuration details of the shard |
| `Size` | string | no |  | The size of the shard's snapshot |
| `SnapshotCreationTime` | timestamp | no |  | The date and time that the shard's snapshot was created |

### ShardNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified shard does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ShardsPerClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of shards allowed per cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SlotMigration

- Kind: structure
- Represents the progress of an online resharding operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProgressPercentage` | double | no | model default `0` | The percentage of the slot migration that is complete. |

### Snapshot

- Kind: structure
- Represents a copy of an entire cluster as of the time when the snapshot was taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the snapshot |
| `Status` | string | no |  | The status of the snapshot. Valid values: creating \| available \| restoring \| copying \| deleting. |
| `Source` | string | no |  | Indicates whether the snapshot is from an automatic backup (automated) or was created manually (manual). |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the snapshot. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the snapshot. |
| `ClusterConfiguration` | [ClusterConfiguration](shapes-1.md#clusterconfiguration) | no |  | The configuration of the cluster from which the snapshot was taken |
| `DataTiering` | [DataTieringStatus](shapes-1.md#datatieringstatus) | no |  | Enables data tiering. Data tiering is only supported for clusters using the r6gd node type. This parameter must be set when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/memorydb/latest/devguide/data-tiering.html). |

### SnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A snapshot with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified snapshot does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of snapshots allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `node` |  |
| `parameter-group` |  |
| `subnet-group` |  |
| `cluster` |  |
| `user` |  |
| `acl` |  |

### Subnet

- Kind: structure
- Represents the subnet associated with a cluster. This parameter refers to subnets defined in Amazon Virtual Private Cloud (Amazon VPC) and used with MemoryDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no |  | The unique identifier for the subnet. |
| `AvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  | The Availability Zone where the subnet resides |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | The network types supported by this subnet. Returns an array of strings that can include 'ipv4', 'ipv6', or both, indicating whether the subnet supports IPv4 only, IPv6 only, or dual-stack deployments. |

### SubnetGroup

- Kind: structure
- Represents the output of one of the following operations:<br>- CreateSubnetGroup<br>- UpdateSubnetGroup<br>A subnet group is a collection of subnets (typically private) that you can designate for your clusters running in an Amazon Virtual Private Cloud (VPC) environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the subnet group |
| `Description` | string | no |  | A description of the subnet group |
| `VpcId` | string | no |  | The Amazon Virtual Private Cloud identifier (VPC ID) of the subnet group. |
| `Subnets` | list<[Subnet](shapes-1.md#subnet)> | no |  | A list of subnets associated with the subnet group. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the subnet group. |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | The network types supported by this subnet group. Returns an array of strings that can include 'ipv4', 'ipv6', or both, indicating the IP address types that can be used for clusters deployed in this subnet group. |

### SubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A subnet group with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupInUseFault

- Kind: structure (error, client, HTTP 400)
- The subnet group is currently in use and cannot be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified subnet group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of subnet groups allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetInUse

- Kind: structure (error, client, HTTP 400)
- The subnet is currently in use and cannot be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetNotAllowedFault

- Kind: structure (error, client, HTTP 400)
- The specified subnet is not allowed for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of subnets allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Tag

- Kind: structure
- A tag that can be added to an MemoryDB resource. Tags are composed of a Key/Value pair. You can use tags to categorize and track all your MemoryDB resources. When you add or remove tags on clusters, those actions will be replicated to all nodes in the cluster. A tag with a null Value is permitted. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/tagging-resources.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for the tag. May not be null. |
| `Value` | string | no |  | The tag's value. May be null. |

### TagNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified tag does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TagQuotaPerResourceExceeded

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of tags allowed per resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TestFailoverNotAvailableFault

- Kind: structure (error, client, HTTP 400)
- Test failover is not available for this cluster configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnprocessedCluster

- Kind: structure
- A cluster whose updates have failed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the cluster |
| `ErrorType` | string | no |  | The error type associated with the update failure |
| `ErrorMessage` | string | no |  | The error message associated with the update failure |

### UpdateStrategy

- Kind: enum

| Value | Description |
|---|---|
| `coordinated` |  |
| `uncoordinated` |  |

### User

- Kind: structure
- You create users and assign them specific permissions by using an access string. You assign the users to Access Control Lists aligned with a specific role (administrators, human resources) that are then deployed to one or more MemoryDB clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the user |
| `Status` | string | no |  | Indicates the user status. Can be "active", "modifying" or "deleting". |
| `AccessString` | string | no |  | Access permissions string used for this user. |
| `ACLNames` | list<string> | no |  | The names of the Access Control Lists to which the user belongs |
| `MinimumEngineVersion` | string | no |  | The minimum engine version supported for the user |
| `Authentication` | [Authentication](shapes-1.md#authentication) | no |  | Denotes whether the user requires a password to authenticate. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the user. |

### UserAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A user with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified user does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of users allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/memorydb/service/2021-01-01/memorydb-2021-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
