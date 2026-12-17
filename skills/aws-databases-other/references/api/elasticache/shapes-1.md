---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache data types (elasticache) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elasticache`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json#L5421-L5431 (shape `DataStorageUnit`, lines 5421-5431 of the model file, verbatim):

```json
    "com.amazonaws.elasticache#DataStorageUnit": {
      "type": "enum",
      "members": {
        "GB": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "GB"
          }
        }
      }
    },
```

## Options / Props

### APICallRateForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The customer has exceeded the allowed rate of API calls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AZMode

- Kind: enum

| Value | Description |
|---|---|
| `single-az` |  |
| `cross-az` |  |

### AuthTokenUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `SETTING` |  |
| `ROTATING` |  |

### AuthTokenUpdateStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `SET` |  |
| `ROTATE` |  |
| `DELETE` |  |

### Authentication

- Kind: structure
- Indicates whether the user requires a password to authenticate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | Indicates whether the user requires a password to authenticate. |
| `PasswordCount` | integer | no |  | The number of passwords belonging to the user. The maximum is two. |

### AuthenticationMode

- Kind: structure
- Specifies the authentication mode to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InputAuthenticationType](shapes-1.md#inputauthenticationtype) | no |  | Specifies the authentication type. Possible options are IAM authentication, password and no password. |
| `Passwords` | list<string> | no | length 1.. | Specifies the passwords to use for authentication if `Type` is set to `password`. |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `no-password` |  |
| `iam` |  |

### AuthorizationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified Amazon EC2 security group is already authorized for the specified cache security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified Amazon EC2 security group is not authorized for the specified cache security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AutomaticFailoverStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |

### AvailabilityZone

- Kind: structure
- Describes an Availability Zone in which the cluster is launched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Availability Zone. |

### CacheClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested cluster ID does not refer to an existing cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheEngineVersion

- Kind: structure
- Provides all of the details about a particular cache engine version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the cache engine. |
| `EngineVersion` | string | no |  | The version number of the cache engine. |
| `CacheParameterGroupFamily` | string | no |  | The name of the cache parameter group family associated with this cache engine.<br>Valid values are: `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.x` \| `redis7` |
| `CacheEngineDescription` | string | no |  | The description of the cache engine. |
| `CacheEngineVersionDescription` | string | no |  | The description of the cache engine version. |

### CacheNode

- Kind: structure
- Represents an individual cache node within a cluster. Each cache node runs its own instance of the cluster's protocol-compliant caching software - either Memcached, Valkey or Redis OSS.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheNodeId` | string | no |  | The cache node identifier. A node ID is a numeric identifier (0001, 0002, etc.). The combination of cluster ID and node ID uniquely identifies every cache node used in a customer's Amazon account. |
| `CacheNodeStatus` | string | no |  | The current state of this cache node, one of the following values: `available`, `creating`, `rebooting`, or `deleting`. |
| `CacheNodeCreateTime` | timestamp | no |  | The date and time when the cache node was created. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The hostname for connecting to this cache node. |
| `ParameterGroupStatus` | string | no |  | The status of the parameter group applied to this cache node. |
| `SourceCacheNodeId` | string | no |  | The ID of the primary node to which this read replica node is synchronized. If this field is empty, this node is not associated with a primary cluster. |
| `CustomerAvailabilityZone` | string | no |  | The Availability Zone where this node was created and now resides. |
| `CustomerOutpostArn` | string | no |  | The customer outpost ARN of the cache node. |

### CacheNodeTypeSpecificParameter

- Kind: structure
- A parameter that has a different value for each cache node type it is applied to. For example, in a Valkey or Redis OSS cluster, a `cache.m1.large` cache node type would have a larger `maxmemory` value than a `cache.m1.small` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `Description` | string | no |  | A description of the parameter. |
| `Source` | string | no |  | The source of the parameter value. |
| `DataType` | string | no |  | The valid data type for the parameter. |
| `AllowedValues` | string | no |  | The valid range of values for the parameter. |
| `IsModifiable` | boolean | no |  | Indicates whether (`true`) or not (`false`) the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no |  | The earliest cache engine version to which the parameter can apply. |
| `CacheNodeTypeSpecificValues` | list<[CacheNodeTypeSpecificValue](shapes-1.md#cachenodetypespecificvalue)> | no |  | A list of cache node types and their corresponding values for this parameter. |
| `ChangeType` | [ChangeType](shapes-1.md#changetype) | no |  | Indicates whether a change to the parameter is applied immediately or requires a reboot for the change to be applied. You can force a reboot or wait until the next maintenance window's reboot. For more information, see [Rebooting a Cluster](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.Rebooting.html). |

### CacheNodeTypeSpecificValue

- Kind: structure
- A value that applies only to a certain cache node type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheNodeType` | string | no |  | The cache node type for which this value applies. |
| `Value` | string | no |  | The value for the cache node type. |

### CacheNodeUpdateStatus

- Kind: structure
- The status of the service update on the cache node

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheNodeId` | string | no |  | The node ID of the cache cluster |
| `NodeUpdateStatus` | [NodeUpdateStatus](shapes-1.md#nodeupdatestatus) | no |  | The update status of the node |
| `NodeDeletionDate` | timestamp | no |  | The deletion date of the node |
| `NodeUpdateStartDate` | timestamp | no |  | The start date of the update for a node |
| `NodeUpdateEndDate` | timestamp | no |  | The end date of the update for a node |
| `NodeUpdateInitiatedBy` | [NodeUpdateInitiatedBy](shapes-1.md#nodeupdateinitiatedby) | no |  | Reflects whether the update was initiated by the customer or automatically applied |
| `NodeUpdateInitiatedDate` | timestamp | no |  | The date when the update is triggered |
| `NodeUpdateStatusModifiedDate` | timestamp | no |  | The date when the NodeUpdateStatus was last modified> |

### CacheParameterGroup

- Kind: structure
- Represents the output of a `CreateCacheParameterGroup` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | no |  | The name of the cache parameter group. |
| `CacheParameterGroupFamily` | string | no |  | The name of the cache parameter group family that this cache parameter group is compatible with.<br>Valid values are: `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.x` \| `redis7` |
| `Description` | string | no |  | The description for this cache parameter group. |
| `IsGlobal` | boolean | no |  | Indicates whether the parameter group is associated with a Global datastore |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the cache parameter group. |

### CacheParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A cache parameter group with the requested name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested cache parameter group name does not refer to an existing cache parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of cache security groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheParameterGroupStatus

- Kind: structure
- Status of the cache parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | no |  | The name of the cache parameter group. |
| `ParameterApplyStatus` | string | no |  | The status of parameter updates. |
| `CacheNodeIdsToReboot` | list<string> | no |  | A list of the cache node IDs which need to be rebooted for parameter changes to be applied. A node ID is a numeric identifier (0001, 0002, etc.). |

### CacheSecurityGroup

- Kind: structure
- Represents the output of one of the following operations:<br>- `AuthorizeCacheSecurityGroupIngress`<br>- `CreateCacheSecurityGroup`<br>- `RevokeCacheSecurityGroupIngress`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The Amazon account ID of the cache security group owner. |
| `CacheSecurityGroupName` | string | no |  | The name of the cache security group. |
| `Description` | string | no |  | The description of the cache security group. |
| `EC2SecurityGroups` | list<[EC2SecurityGroup](shapes-1.md#ec2securitygroup)> | no |  | A list of Amazon EC2 security groups that are associated with this cache security group. |
| `ARN` | string | no |  | The ARN of the cache security group, |

### CacheSecurityGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A cache security group with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSecurityGroupMembership

- Kind: structure
- Represents a cluster's status within a particular cache security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | no |  | The name of the cache security group. |
| `Status` | string | no |  | The membership status in the cache security group. The status changes when a cache security group is modified, or when the cache security groups assigned to a cluster are modified. |

### CacheSecurityGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested cache security group name does not refer to an existing cache security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSecurityGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of cache security groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The requested cache subnet group name is already in use by an existing cache subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSubnetGroupInUse

- Kind: structure (error, client, HTTP 400)
- The requested cache subnet group is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The requested cache subnet group name does not refer to an existing cache subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of cache subnet groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheSubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of subnets in a cache subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CacheUsageLimits

- Kind: structure
- The usage limits for storage and ElastiCache Processing Units for the cache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataStorage` | [DataStorage](shapes-1.md#datastorage) | no |  | The maximum data storage limit in the cache, expressed in Gigabytes. |
| `ECPUPerSecond` | [ECPUPerSecond](shapes-1.md#ecpupersecond) | no |  |  |

### ChangeType

- Kind: enum

| Value | Description |
|---|---|
| `immediate` |  |
| `requires-reboot` |  |

### CloudWatchLogsDestinationDetails

- Kind: structure
- The configuration details of the CloudWatch Logs destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroup` | string | no |  | The name of the CloudWatch Logs log group. |

### ClusterMode

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `compatible` |  |

### ClusterQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of clusters per customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConfigureShard

- Kind: structure
- Node group (shard) configuration options when adding or removing replicas. Each node group (shard) configuration has the following members: NodeGroupId, NewReplicaCount, and PreferredAvailabilityZones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeGroupId` | string | yes | length 1..4; pattern `^\d+$` | The 4-digit id for the node group you are configuring. For Valkey or Redis OSS (cluster mode disabled) replication groups, the node group id is always 0001. To find a Valkey or Redis OSS (cluster mode enabled)'s node group's (shard's) id, see [Finding a Shard's Id](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/shard-find-id.html). |
| `NewReplicaCount` | integer | yes |  | The number of replicas you want in this node group at the end of this operation. The maximum value for `NewReplicaCount` is 5. The minimum value depends upon the type of Valkey or Redis OSS replication group you are working with.<br>The minimum number of replicas in a shard or replication group is:<br>- Valkey or Redis OSS (cluster mode disabled)<br>- If Multi-AZ: 1<br>- If Multi-AZ: 0<br>- Valkey or Redis OSS (cluster mode enabled): 0 (though you will not be able to failover to a replica if your primary node fails) |
| `PreferredAvailabilityZones` | list<string> | no |  | A list of `PreferredAvailabilityZone` strings that specify which availability zones the replication group's nodes are to be in. The nummber of `PreferredAvailabilityZone` values must equal the value of `NewReplicaCount` plus 1 to account for the primary node. If this member of `ReplicaConfiguration` is omitted, ElastiCache selects the availability zone for each of the replicas. |
| `PreferredOutpostArns` | list<string> | no |  | The outpost ARNs in which the cache cluster is created. |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |
| `public` |  |

### CustomerNodeEndpoint

- Kind: structure
- The endpoint from which data should be migrated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | The address of the node endpoint |
| `Port` | integer | no |  | The port of the node endpoint |

### DataStorage

- Kind: structure
- The data storage limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Maximum` | integer | no |  | The upper limit for data storage the cache is set to use. |
| `Minimum` | integer | no |  | The lower limit for data storage the cache is set to use. |
| `Unit` | [DataStorageUnit](shapes-1.md#datastorageunit) | yes |  | The unit that the storage is measured in, in GB. |

### DataStorageUnit

- Kind: enum

| Value | Description |
|---|---|
| `GB` |  |

### DataTieringStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### DefaultUserAssociatedToUserGroupFault

- Kind: structure (error, client, HTTP 400)
- The default user assigned to the user group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DefaultUserRequired

- Kind: structure (error, client, HTTP 400)
- You must add default user to a user group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DestinationDetails

- Kind: structure
- Configuration details of either a CloudWatch Logs destination or Kinesis Data Firehose destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsDetails` | [CloudWatchLogsDestinationDetails](shapes-1.md#cloudwatchlogsdestinationdetails) | no |  | The configuration details of the CloudWatch Logs destination. |
| `KinesisFirehoseDetails` | [KinesisFirehoseDestinationDetails](shapes-1.md#kinesisfirehosedestinationdetails) | no |  | The configuration details of the Kinesis Data Firehose destination. |

### DestinationType

- Kind: enum

| Value | Description |
|---|---|
| `cloudwatch-logs` |  |
| `kinesis-firehose` |  |

### DuplicateUserNameFault

- Kind: structure (error, client, HTTP 400)
- A user with this username already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Durability

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `async` |  |
| `sync` |  |
| `disabled` |  |

### EC2SecurityGroup

- Kind: structure
- Provides ownership and status information for an Amazon EC2 security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The status of the Amazon EC2 security group. |
| `EC2SecurityGroupName` | string | no |  | The name of the Amazon EC2 security group. |
| `EC2SecurityGroupOwnerId` | string | no |  | The Amazon account ID of the Amazon EC2 security group owner. |

### ECPUPerSecond

- Kind: structure
- The configuration for the number of ElastiCache Processing Units (ECPU) the cache can consume per second.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Maximum` | integer | no |  | The configuration for the maximum number of ECPUs the cache can consume per second. |
| `Minimum` | integer | no |  | The configuration for the minimum number of ECPUs the cache should be able consume per second. |

### EffectiveDurability

- Kind: enum

| Value | Description |
|---|---|
| `async` |  |
| `sync` |  |
| `disabled` |  |

### Endpoint

- Kind: structure
- Represents the information required for client programs to connect to a cache node. This value is read-only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | The DNS hostname of the cache node. |
| `Port` | integer | no |  | The port number that the cache engine is listening on. |

### EngineDefaults

- Kind: structure
- Represents the output of a `DescribeEngineDefaultParameters` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupFamily` | string | no |  | Specifies the name of the cache parameter group family to which the engine default parameters apply.<br>Valid values are: `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.0` \| `redis6.x` \| `redis7` |
| `Marker` | string | no |  | Provides an identifier to allow retrieval of paginated results. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | Contains a list of engine default parameters. |
| `CacheNodeTypeSpecificParameters` | list<[CacheNodeTypeSpecificParameter](shapes-1.md#cachenodetypespecificparameter)> | no |  | A list of parameters specific to a particular cache node type. Each element in the list contains detailed information about one parameter. |

### Filter

- Kind: structure
- Used to streamline results of a search based on the property being filtered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The property being filtered. For example, UserId. |
| `Values` | list<string> | yes | length 1.. | The property values to filter on. For example, "user-123". |

### GlobalNodeGroup

- Kind: structure
- Indicates the slot configuration and global identifier for a slice group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNodeGroupId` | string | no |  | The name of the global node group |
| `Slots` | string | no |  | The keyspace for this node group |

### GlobalReplicationGroup

- Kind: structure
- Consists of a primary cluster that accepts writes and an associated secondary cluster that resides in a different Amazon region. The secondary cluster accepts only reads. The primary cluster automatically replicates updates to the secondary cluster.<br>- The GlobalReplicationGroupIdSuffix represents the name of the Global datastore, which is what you use to associate a secondary cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | no |  | The name of the Global datastore |
| `GlobalReplicationGroupDescription` | string | no |  | The optional description of the Global datastore |
| `Status` | string | no |  | The status of the Global datastore |
| `CacheNodeType` | string | no |  | The cache node type of the Global datastore |
| `Engine` | string | no |  | The ElastiCache engine. For Valkey or Redis OSS only. |
| `EngineVersion` | string | no |  | The ElastiCache engine version. |
| `Members` | list<[GlobalReplicationGroupMember](shapes-1.md#globalreplicationgroupmember)> | no |  | The replication groups that comprise the Global datastore. |
| `ClusterEnabled` | boolean | no |  | A flag that indicates whether the Global datastore is cluster enabled. |
| `GlobalNodeGroups` | list<[GlobalNodeGroup](shapes-1.md#globalnodegroup)> | no |  | Indicates the slot configuration and global identifier for each slice group. |
| `AuthTokenEnabled` | boolean | no |  | A flag that enables using an `AuthToken` (password) when issuing Valkey or Redis OSS commands.<br>Default: `false` |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to true.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later. |
| `AtRestEncryptionEnabled` | boolean | no |  | A flag that enables encryption at rest when set to `true`.<br>You cannot modify the value of `AtRestEncryptionEnabled` after the replication group is created. To enable encryption at rest on a replication group you must set `AtRestEncryptionEnabled` to `true` when you create the replication group.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the global replication group. |

### GlobalReplicationGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The Global datastore name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalReplicationGroupInfo

- Kind: structure
- The name of the Global datastore and role of this replication group in the Global datastore.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | no |  | The name of the Global datastore |
| `GlobalReplicationGroupMemberRole` | string | no |  | The role of the replication group in a Global datastore. Can be primary or secondary. |

### GlobalReplicationGroupMember

- Kind: structure
- A member of a Global datastore. It contains the Replication Group Id, the Amazon region and the role of the replication group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The replication group id of the Global datastore member. |
| `ReplicationGroupRegion` | string | no |  | The Amazon region of the Global datastore member. |
| `Role` | string | no |  | Indicates the role of the replication group, primary or secondary. |
| `AutomaticFailover` | [AutomaticFailoverStatus](shapes-1.md#automaticfailoverstatus) | no |  | Indicates whether automatic failover is enabled for the replication group. |
| `Status` | string | no |  | The status of the membership of the replication group. |

### GlobalReplicationGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The Global datastore does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InputAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `password` |  |
| `no-password-required` |  |
| `iam` |  |

### InsufficientCacheClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- The requested cache node type is not available in the specified Availability Zone. For more information, see [InsufficientCacheClusterCapacity](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ErrorMessages.html#ErrorMessages.INSUFFICIENT_CACHE_CLUSTER_CAPACITY) in the ElastiCache User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Integration

- Kind: structure
- An integration configured on the serverless cache, and its current status. ElastiCache supports DynamoDB integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | The integration type. ElastiCache supports `dynamodb`. |
| `Status` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | The current status of the integration. Valid values are:<br>- `enabled` – The integration is enabled.<br>- `disabled` – The integration is disabled. |

### IntegrationRequest

- Kind: structure
- Specifies an integration to enable on the serverless cache when you create it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | The integration type to enable. Must be `dynamodb`. |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |
| `failed` |  |

### IntegrationType

- Kind: enum

| Value | Description |
|---|---|
| `dynamodb` |  |

### InvalidARNFault

- Kind: structure (error, client, HTTP 400)
- The requested Amazon Resource Name (ARN) does not refer to an existing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCacheClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The requested cluster is not in the `available` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCacheParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The current state of the cache parameter group does not allow the requested operation to occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCacheSecurityGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The current state of the cache security group does not allow deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCredentialsException

- Kind: structure (error, client, HTTP 408)
- You must enter valid credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidGlobalReplicationGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The Global datastore is not available or in primary-only state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKMSKeyFault

- Kind: structure (error, client, HTTP 400)
- The KMS key supplied is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- Two or more incompatible parameters were specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Two or more parameters that must not be used together were used together. |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value for a parameter is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A parameter value is invalid. |

### InvalidReplicationGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The requested replication group is not in the `available` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidServerlessCacheSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the serverless cache snapshot was not received. Available for Valkey, Redis OSS and Serverless Memcached only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidServerlessCacheStateFault

- Kind: structure (error, client, HTTP 400)
- The account for these credentials is not currently active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The current state of the snapshot does not allow the requested operation to occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- An invalid subnet identifier was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidUserGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The user group is not in an active state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidUserStateFault

- Kind: structure (error, client, HTTP 400)
- The user is not in active state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The VPC network is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IpDiscovery

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### KinesisFirehoseDestinationDetails

- Kind: structure
- The configuration details of the Kinesis Data Firehose destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStream` | string | no |  | The name of the Kinesis Data Firehose delivery stream. |

### LogDeliveryConfiguration

- Kind: structure
- Returns the destination, format and type of the logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Refers to [slow-log](https://redis.io/commands/slowlog) or engine-log. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | no |  | Returns the destination type, either `cloudwatch-logs` or `kinesis-firehose`. |
| `DestinationDetails` | [DestinationDetails](shapes-1.md#destinationdetails) | no |  | Configuration details of either a CloudWatch Logs destination or Kinesis Data Firehose destination. |
| `LogFormat` | [LogFormat](shapes-1.md#logformat) | no |  | Returns the log format, either JSON or TEXT. |
| `Status` | [LogDeliveryConfigurationStatus](shapes-1.md#logdeliveryconfigurationstatus) | no |  | Returns the log delivery configuration status. Values are one of `enabling` \| `disabling` \| `modifying` \| `active` \| `error` |
| `Message` | string | no |  | Returns an error message for the log delivery configuration. |

### LogDeliveryConfigurationRequest

- Kind: structure
- Specifies the destination, format and type of the logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Refers to [slow-log](https://redis.io/commands/slowlog) or engine-log.. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | no |  | Specify either `cloudwatch-logs` or `kinesis-firehose` as the destination type. |
| `DestinationDetails` | [DestinationDetails](shapes-1.md#destinationdetails) | no |  | Configuration details of either a CloudWatch Logs destination or Kinesis Data Firehose destination. |
| `LogFormat` | [LogFormat](shapes-1.md#logformat) | no |  | Specifies either JSON or TEXT |
| `Enabled` | boolean | no |  | Specify if log delivery is enabled. Default `true`. |

### LogDeliveryConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `enabling` |  |
| `modifying` |  |
| `disabling` |  |
| `error` |  |

### LogFormat

- Kind: enum

| Value | Description |
|---|---|
| `text` |  |
| `json` |  |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `slow-log` |  |
| `engine-log` |  |

### MigrationHealthFault

- Kind: structure (error, client, HTTP 400)
- The migration is not healthy. Check the events for this serverless cache for more details. For `CompleteMigration`, set `Force` to true to bypass this check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MigrationSummary

- Kind: structure
- Provides a summary of the current migration status for a serverless cache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The current status of the migration. |
| `MigrationEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The migration endpoint, which is the standard endpoint of the serverless cache. Point your application at this endpoint during the migration. Until cutover, ElastiCache routes requests on this endpoint to your source. |
| `CutoverMode` | string | no |  | The cutover configuration for the migration. |

### MultiAZStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dual_stack` |  |

### NoOperationFault

- Kind: structure (error, client, HTTP 400)
- The operation was not performed because no changes were required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeGroup

- Kind: structure
- Represents a collection of cache nodes in a replication group. One node in the node group is the read/write primary node. All the other nodes are read-only Replica nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeGroupId` | string | no |  | The identifier for the node group (shard). A Valkey or Redis OSS (cluster mode disabled) replication group contains only 1 node group; therefore, the node group ID is 0001. A Valkey or Redis OSS (cluster mode enabled) replication group contains 1 to 90 node groups numbered 0001 to 0090. Optionally, the user can provide the id for a node group. |
| `Status` | string | no |  | The current state of this replication group - `creating`, `available`, `modifying`, `deleting`. |
| `PrimaryEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The endpoint of the primary node in this node group (shard). |
| `ReaderEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The endpoint of the replica nodes in this node group (shard). This value is read-only. |
| `Slots` | string | no |  | The keyspace for this node group (shard). |
| `NodeGroupMembers` | list<[NodeGroupMember](shapes-1.md#nodegroupmember)> | no |  | A list containing information about individual nodes within the node group (shard). |

### NodeGroupConfiguration

- Kind: structure
- Node group (shard) configuration options. Each node group (shard) configuration has the following: `Slots`, `PrimaryAvailabilityZone`, `ReplicaAvailabilityZones`, `ReplicaCount`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeGroupId` | string | no | length 1..4; pattern `^\d+$` | Either the ElastiCache supplied 4-digit id or a user supplied id for the node group these configuration values apply to. |
| `Slots` | string | no |  | A string that specifies the keyspace for a particular node group. Keyspaces range from 0 to 16,383. The string is in the format `startkey-endkey`.<br>Example: `"0-3999"` |
| `ReplicaCount` | integer | no |  | The number of read replica nodes in this node group (shard). |
| `PrimaryAvailabilityZone` | string | no |  | The Availability Zone where the primary node of this node group (shard) is launched. |
| `ReplicaAvailabilityZones` | list<string> | no |  | A list of Availability Zones to be used for the read replicas. The number of Availability Zones in this list must match the value of `ReplicaCount` or `ReplicasPerNodeGroup` if not specified. |
| `PrimaryOutpostArn` | string | no |  | The outpost ARN of the primary node. |
| `ReplicaOutpostArns` | list<string> | no |  | The outpost ARN of the node replicas. |

### NodeGroupMember

- Kind: structure
- Represents a single node within a node group (shard).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | The ID of the cluster to which the node belongs. |
| `CacheNodeId` | string | no |  | The ID of the node within its cluster. A node ID is a numeric identifier (0001, 0002, etc.). |
| `ReadEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The information required for client programs to connect to a node for read operations. The read endpoint is only applicable on Valkey or Redis OSS (cluster mode disabled) clusters. |
| `PreferredAvailabilityZone` | string | no |  | The name of the Availability Zone in which the node is located. |
| `PreferredOutpostArn` | string | no |  | The outpost ARN of the node group member. |
| `CurrentRole` | string | no |  | The role that is currently assigned to the node - `primary` or `replica`. This member is only applicable for Valkey or Redis OSS (cluster mode disabled) replication groups. |

### NodeGroupMemberUpdateStatus

- Kind: structure
- The status of the service update on the node group member

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | The cache cluster ID |
| `CacheNodeId` | string | no |  | The node ID of the cache cluster |
| `NodeUpdateStatus` | [NodeUpdateStatus](shapes-1.md#nodeupdatestatus) | no |  | The update status of the node |
| `NodeDeletionDate` | timestamp | no |  | The deletion date of the node |
| `NodeUpdateStartDate` | timestamp | no |  | The start date of the update for a node |
| `NodeUpdateEndDate` | timestamp | no |  | The end date of the update for a node |
| `NodeUpdateInitiatedBy` | [NodeUpdateInitiatedBy](shapes-1.md#nodeupdateinitiatedby) | no |  | Reflects whether the update was initiated by the customer or automatically applied |
| `NodeUpdateInitiatedDate` | timestamp | no |  | The date when the update is triggered |
| `NodeUpdateStatusModifiedDate` | timestamp | no |  | The date when the NodeUpdateStatus was last modified |

### NodeGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The node group specified by the `NodeGroupId` parameter could not be found. Please verify that the node group exists and that you spelled the `NodeGroupId` value correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeGroupUpdateStatus

- Kind: structure
- The status of the service update on the node group

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeGroupId` | string | no |  | The ID of the node group |
| `NodeGroupMemberUpdateStatus` | list<[NodeGroupMemberUpdateStatus](shapes-1.md#nodegroupmemberupdatestatus)> | no |  | The status of the service update on the node group member |

### NodeGroupsPerReplicationGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum allowed number of node groups (shards) in a single replication group. The default maximum is 90

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeQuotaForClusterExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of cache nodes in a single cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of cache nodes per customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeSnapshot

- Kind: structure
- Represents an individual cache node in a snapshot of a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | A unique identifier for the source cluster. |
| `NodeGroupId` | string | no |  | A unique identifier for the source node group (shard). |
| `CacheNodeId` | string | no |  | The cache node identifier for the node in the source cluster. |
| `NodeGroupConfiguration` | [NodeGroupConfiguration](shapes-1.md#nodegroupconfiguration) | no |  | The configuration for the source node group (shard). |
| `CacheSize` | string | no |  | The size of the cache on the source cache node. |
| `CacheNodeCreateTime` | timestamp | no |  | The date and time when the cache node was created in the source cluster. |
| `SnapshotCreateTime` | timestamp | no |  | The date and time when the source node's metadata and cache data set was obtained for the snapshot. |

### NodeUpdateInitiatedBy

- Kind: enum

| Value | Description |
|---|---|
| `system` |  |
| `customer` |  |

### NodeUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `not-applied` |  |
| `waiting-to-start` |  |
| `in-progress` |  |
| `stopping` |  |
| `stopped` |  |
| `complete` |  |

### NotificationConfiguration

- Kind: structure
- Describes a notification topic and its status. Notification topics are used for publishing ElastiCache events to subscribers using Amazon Simple Notification Service (SNS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the topic. |
| `TopicStatus` | string | no |  | The current state of the topic. |

### OutpostMode

- Kind: enum

| Value | Description |
|---|---|
| `single-outpost` |  |
| `cross-outpost` |  |

### Parameter

- Kind: structure
- Describes an individual setting that controls some aspect of ElastiCache behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `ParameterValue` | string | no |  | The value of the parameter. |
| `Description` | string | no |  | A description of the parameter. |
| `Source` | string | no |  | The source of the parameter. |
| `DataType` | string | no |  | The valid data type for the parameter. |
| `AllowedValues` | string | no |  | The valid range of values for the parameter. |
| `IsModifiable` | boolean | no |  | Indicates whether (`true`) or not (`false`) the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no |  | The earliest cache engine version to which the parameter can apply. |
| `ChangeType` | [ChangeType](shapes-1.md#changetype) | no |  | Indicates whether a change to the parameter is applied immediately or requires a reboot for the change to be applied. You can force a reboot or wait until the next maintenance window's reboot. For more information, see [Rebooting a Cluster](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.Rebooting.html). |

### ParameterNameValue

- Kind: structure
- Describes a name-value pair that is used to update the value of a parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `ParameterValue` | string | no |  | The value of the parameter. |

### PendingAutomaticFailoverStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### PendingLogDeliveryConfiguration

- Kind: structure
- The log delivery configurations being modified

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Refers to [slow-log](https://redis.io/commands/slowlog) or engine-log.. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | no |  | Returns the destination type, either CloudWatch Logs or Kinesis Data Firehose. |
| `DestinationDetails` | [DestinationDetails](shapes-1.md#destinationdetails) | no |  | Configuration details of either a CloudWatch Logs destination or Kinesis Data Firehose destination. |
| `LogFormat` | [LogFormat](shapes-1.md#logformat) | no |  | Returns the log format, either JSON or TEXT |

### RecurringCharge

- Kind: structure
- Contains the specific price and frequency of a recurring charges for a reserved cache node, or for a reserved cache node offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no |  | The monetary amount of the recurring charge. |
| `RecurringChargeFrequency` | string | no |  | The frequency of the recurring charge. |

### RegionalConfiguration

- Kind: structure
- A list of the replication groups

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The name of the secondary cluster |
| `ReplicationGroupRegion` | string | yes |  | The Amazon region where the cluster is stored |
| `ReshardingConfiguration` | list<[ReshardingConfiguration](shapes-1.md#reshardingconfiguration)> | yes |  | A list of `PreferredAvailabilityZones` objects that specifies the configuration of a node group in the resharded cluster. |

### ReplicationGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified replication group already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicationGroupAlreadyUnderMigrationFault

- Kind: structure (error, client, HTTP 400)
- The targeted replication group is not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicationGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified replication group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicationGroupNotUnderMigrationFault

- Kind: structure (error, client, HTTP 400)
- The designated replication group is not available for data migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedCacheNode

- Kind: structure
- Represents the output of a `PurchaseReservedCacheNodesOffering` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCacheNodeId` | string | no |  | The unique identifier for the reservation. |
| `ReservedCacheNodesOfferingId` | string | no |  | The offering identifier. |
| `CacheNodeType` | string | no |  | The cache node type for the reserved cache nodes.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `StartTime` | timestamp | no |  | The time the reservation started. |
| `Duration` | integer | no |  | The duration of the reservation in seconds. |
| `FixedPrice` | double | no |  | The fixed price charged for this reserved cache node. |
| `UsagePrice` | double | no |  | The hourly price charged for this reserved cache node. |
| `CacheNodeCount` | integer | no |  | The number of cache nodes that have been reserved. |
| `ProductDescription` | string | no |  | The description of the reserved cache node. |
| `OfferingType` | string | no |  | The offering type of this reserved cache node. |
| `State` | string | no |  | The state of the reserved cache node. |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The recurring price charged to run this reserved cache node. |
| `ReservationARN` | string | no |  | The Amazon Resource Name (ARN) of the reserved cache node.<br>Example: `arn:aws:elasticache:us-east-1:123456789012:reserved-instance:ri-2017-03-27-08-33-25-582` |

### ReservedCacheNodeAlreadyExistsFault

- Kind: structure (error, client, HTTP 404)
- You already have a reservation with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedCacheNodeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested reserved cache node was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedCacheNodeQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the user's cache node quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedCacheNodesOffering

- Kind: structure
- Describes all of the attributes of a reserved cache node offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCacheNodesOfferingId` | string | no |  | A unique identifier for the reserved cache node offering. |
| `CacheNodeType` | string | no |  | The cache node type for the reserved cache node.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Duration` | integer | no |  | The duration of the offering. in seconds. |
| `FixedPrice` | double | no |  | The fixed price charged for this offering. |
| `UsagePrice` | double | no |  | The hourly price charged for this offering. |
| `ProductDescription` | string | no |  | The cache engine used by the offering. |
| `OfferingType` | string | no |  | The offering type. |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The recurring price charged to run this reserved cache node. |

### ReservedCacheNodesOfferingNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested cache node offering does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReshardingConfiguration

- Kind: structure
- A list of `PreferredAvailabilityZones` objects that specifies the configuration of a node group in the resharded cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeGroupId` | string | no | length 1..4; pattern `^\d+$` | Either the ElastiCache supplied 4-digit id or a user supplied id for the node group these configuration values apply to. |
| `PreferredAvailabilityZones` | list<string> | no |  | A list of preferred availability zones for the nodes in this cluster. |

### ScaleConfig

- Kind: structure
- Configuration settings for horizontal or vertical scaling operations on Memcached clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalePercentage` | integer | no |  | The percentage by which to scale the Memcached cluster, either horizontally by adding nodes or vertically by increasing resources. |
| `ScaleIntervalMinutes` | integer | no |  | The time interval in seconds between scaling operations when performing gradual scaling for a Memcached cluster. |

### SecretManagerAuthConfig

- Kind: structure
- Configuration for authenticating with the source using Secrets Manager during migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no |  | The ARN of the secret in Secrets Manager that contains the credentials for authenticating with the source. |

### SecurityGroupMembership

- Kind: structure
- Represents a single cache security group and its status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupId` | string | no |  | The identifier of the cache security group. |
| `Status` | string | no |  | The status of the cache security group membership. The status changes whenever a cache security group is modified, or when the cache security groups assigned to a cluster are modified. |

### ServerlessCacheAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A serverless cache with this name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheAlreadyUnderMigrationFault

- Kind: structure (error, client, HTTP 400)
- A migration is already in progress for this serverless cache. You cannot start another migration until the current one completes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheConfiguration

- Kind: structure
- The configuration settings for a specific serverless cache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | no |  | The identifier of a serverless cache. |
| `Engine` | string | no |  | The engine that the serverless cache is configured with. |
| `MajorEngineVersion` | string | no |  | The engine version number that the serverless cache is configured with. |

### ServerlessCacheNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The serverless cache was not found or does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheNotUnderMigrationFault

- Kind: structure (error, client, HTTP 400)
- The serverless cache is not currently under migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of serverless caches exceeds the customer quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheSnapshot

- Kind: structure
- The resource representing a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheSnapshotName` | string | no |  | The identifier of a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `KmsKeyId` | string | no |  | The ID of the Amazon Web Services Key Management Service (KMS) key of a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `SnapshotType` | string | no |  | The type of snapshot of serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `Status` | string | no |  | The current status of the serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `CreateTime` | timestamp | no |  | The date and time that the source serverless cache's metadata and cache data set was obtained for the snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ExpiryTime` | timestamp | no |  | The time that the serverless cache snapshot will expire. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `BytesUsedForCache` | string | no |  | The total size of a serverless cache snapshot, in bytes. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ServerlessCacheConfiguration` | [ServerlessCacheConfiguration](shapes-1.md#serverlesscacheconfiguration) | no |  | The configuration of the serverless cache, at the time the snapshot was taken. Available for Valkey, Redis OSS and Serverless Memcached only. |

### ServerlessCacheSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A serverless cache snapshot with this name already exists. Available for Valkey, Redis OSS and Serverless Memcached only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
