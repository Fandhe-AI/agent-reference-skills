---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache data types (elasticache) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elasticache`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json#L15801-L15811 (shape `ServiceUpdateType`, lines 15801-15811 of the model file, verbatim):

```json
    "com.amazonaws.elasticache#ServiceUpdateType": {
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

### CacheCluster

- Kind: structure
- Contains all of the attributes of a specific cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | The user-supplied identifier of the cluster. This identifier is a unique key that identifies a cluster. |
| `ConfigurationEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | Represents a Memcached cluster endpoint which can be used by an application to connect to any node in the cluster. The configuration endpoint will always have `.cfg` in it.<br>Example: `mem-3.9dvc4r.cfg.usw2.cache.amazonaws.com:11211` |
| `ClientDownloadLandingPage` | string | no |  | The URL of the web page where you can download the latest ElastiCache client library. |
| `CacheNodeType` | string | no |  | The name of the compute and memory capacity node type for the cluster.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Engine` | string | no |  | The name of the cache engine (`memcached` or `redis`) to be used for this cluster. |
| `EngineVersion` | string | no |  | The version of the cache engine that is used in this cluster. |
| `CacheClusterStatus` | string | no |  | The current state of this cluster, one of the following values: `available`, `creating`, `deleted`, `deleting`, `incompatible-network`, `modifying`, `rebooting cluster nodes`, `restore-failed`, or `snapshotting`. |
| `NumCacheNodes` | integer | no |  | The number of cache nodes in the cluster.<br>For clusters running Valkey or Redis OSS, this value must be 1. For clusters running Memcached, this value must be between 1 and 40. |
| `PreferredAvailabilityZone` | string | no |  | The name of the Availability Zone in which the cluster is located or "Multiple" if the cache nodes are located in different Availability Zones. |
| `PreferredOutpostArn` | string | no |  | The outpost ARN in which the cache cluster is created. |
| `CacheClusterCreateTime` | timestamp | no |  | The date and time when the cluster was created. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `PendingModifiedValues` | [PendingModifiedValues](shapes-2.md#pendingmodifiedvalues) | no |  |  |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | no |  | Describes a notification topic and its status. Notification topics are used for publishing ElastiCache events to subscribers using Amazon Simple Notification Service (SNS). |
| `CacheSecurityGroups` | list<[CacheSecurityGroupMembership](shapes-1.md#cachesecuritygroupmembership)> | no |  | A list of cache security group elements, composed of name and status sub-elements. |
| `CacheParameterGroup` | [CacheParameterGroupStatus](shapes-1.md#cacheparametergroupstatus) | no |  | Status of the cache parameter group. |
| `CacheSubnetGroupName` | string | no |  | The name of the cache subnet group associated with the cluster. |
| `CacheNodes` | list<[CacheNode](shapes-1.md#cachenode)> | no |  | A list of cache nodes that are members of the cluster. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey or Redis OSS engine version 6.0 or later, set this parameter to yes if you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SecurityGroups` | list<[SecurityGroupMembership](shapes-1.md#securitygroupmembership)> | no |  | A list of VPC Security Groups associated with the cluster. |
| `ReplicationGroupId` | string | no |  | The replication group to which this cluster belongs. If this field is empty, the cluster is not associated with any replication group. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot that was taken today is retained for 5 days before being deleted.<br>Important:<br>If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your cluster.<br>Example: `05:00-09:00` |
| `AuthTokenEnabled` | boolean | no |  | A flag that enables using an `AuthToken` (password) when issuing Valkey or Redis OSS commands.<br>Default: `false` |
| `AuthTokenLastModifiedDate` | timestamp | no |  | The date the auth token was last modified |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to `true`.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later.<br>Default: `false` |
| `AtRestEncryptionEnabled` | boolean | no |  | A flag that enables encryption at-rest when set to `true`.<br>You cannot modify the value of `AtRestEncryptionEnabled` after the cluster is created. To enable at-rest encryption on a cluster you must set `AtRestEncryptionEnabled` to `true` when you create a cluster.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later.<br>Default: `false` |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the cache cluster. |
| `ReplicationGroupLogDeliveryEnabled` | boolean | no |  | A boolean value indicating whether log delivery is enabled for the replication group. |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration)> | no |  | Returns the destination, format and type of the logs. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Must be either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type associated with the cluster, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. |

### CacheSubnetGroup

- Kind: structure
- Represents the output of one of the following operations:<br>- `CreateCacheSubnetGroup`<br>- `ModifyCacheSubnetGroup`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSubnetGroupName` | string | no |  | The name of the cache subnet group. |
| `CacheSubnetGroupDescription` | string | no |  | The description of the cache subnet group. |
| `VpcId` | string | no |  | The Amazon Virtual Private Cloud identifier (VPC ID) of the cache subnet group. |
| `Subnets` | list<[Subnet](shapes-2.md#subnet)> | no |  | A list of subnets associated with the cache subnet group. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the cache subnet group. |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | Either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |

### Event

- Kind: structure
- Represents a single occurrence of something interesting within the system. Some examples of events are creating a cluster, adding or removing a cache node, or rebooting a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier for the source of the event. For example, if the event occurred at the cluster level, the identifier would be the name of the cluster. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | Specifies the origin of this event - a cluster, a parameter group, a security group, etc. |
| `Message` | string | no |  | The text of the event. |
| `Date` | timestamp | no |  | The date and time when the event occurred. |

### PendingModifiedValues

- Kind: structure
- A group of settings that are applied to the cluster in the future, or that are currently being applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumCacheNodes` | integer | no |  | The new number of cache nodes for the cluster.<br>For clusters running Valkey or Redis OSS, this value must be 1. For clusters running Memcached, this value must be between 1 and 40. |
| `CacheNodeIdsToRemove` | list<string> | no |  | A list of cache node IDs that are being removed (or will be removed) from the cluster. A node ID is a 4-digit numeric identifier (0001, 0002, etc.). |
| `EngineVersion` | string | no |  | The new cache engine version that the cluster runs. |
| `CacheNodeType` | string | no |  | The cache node type that this cluster or replication group is scaled to. |
| `AuthTokenStatus` | [AuthTokenUpdateStatus](shapes-1.md#authtokenupdatestatus) | no |  | The auth token status |
| `LogDeliveryConfigurations` | list<[PendingLogDeliveryConfiguration](shapes-1.md#pendinglogdeliveryconfiguration)> | no |  | The log delivery configurations being modified |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to true. |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. |
| `ScaleConfig` | [ScaleConfig](shapes-1.md#scaleconfig) | no |  | The scaling configuration changes that are pending for the Memcached cluster. |

### ProcessedUpdateAction

- Kind: structure
- Update action that has been processed for the corresponding apply/stop request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The ID of the replication group |
| `CacheClusterId` | string | no |  | The ID of the cache cluster |
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `UpdateActionStatus` | [UpdateActionStatus](shapes-2.md#updateactionstatus) | no |  | The status of the update action on the Valkey or Redis OSS cluster |

### ReplicationGroup

- Kind: structure
- Contains all of the attributes of a specific Valkey or Redis OSS replication group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The identifier for the replication group. |
| `Description` | string | no |  | The user supplied description of the replication group. |
| `GlobalReplicationGroupInfo` | [GlobalReplicationGroupInfo](shapes-1.md#globalreplicationgroupinfo) | no |  | The name of the Global datastore and role of this replication group in the Global datastore. |
| `Status` | string | no |  | The current state of this replication group - `creating`, `available`, `modifying`, `deleting`, `create-failed`, `snapshotting`. |
| `PendingModifiedValues` | [ReplicationGroupPendingModifiedValues](shapes-2.md#replicationgrouppendingmodifiedvalues) | no |  | A group of settings to be applied to the replication group, either immediately or during the next maintenance window. |
| `MemberClusters` | list<string> | no |  | The names of all the cache clusters that are part of this replication group. |
| `NodeGroups` | list<[NodeGroup](shapes-1.md#nodegroup)> | no |  | A list of node groups in this replication group. For Valkey or Redis OSS (cluster mode disabled) replication groups, this is a single-element list. For Valkey or Redis OSS (cluster mode enabled) replication groups, the list contains an entry for each node group (shard). |
| `SnapshottingClusterId` | string | no |  | The cluster ID that is used as the daily snapshot source for the replication group. |
| `AutomaticFailover` | [AutomaticFailoverStatus](shapes-1.md#automaticfailoverstatus) | no |  | Indicates the status of automatic failover for this Valkey or Redis OSS replication group. |
| `MultiAZ` | [MultiAZStatus](shapes-1.md#multiazstatus) | no |  | A flag indicating if you have Multi-AZ enabled to enhance fault tolerance. For more information, see [Minimizing Downtime: Multi-AZ](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/AutoFailover.html) |
| `ConfigurationEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The configuration endpoint for this replication group. Use the configuration endpoint to connect to this replication group. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot that was taken today is retained for 5 days before being deleted.<br>Important:<br>If the value of `SnapshotRetentionLimit` is set to zero (0), backups are turned off. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).<br>Example: `05:00-09:00`<br>If you do not specify this parameter, ElastiCache automatically chooses an appropriate time range.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`. |
| `ClusterEnabled` | boolean | no |  | A flag indicating whether or not this replication group is cluster enabled; i.e., whether its data can be partitioned across multiple shards (API/CLI: node groups).<br>Valid values: `true` \| `false` |
| `CacheNodeType` | string | no |  | The name of the compute and memory capacity node type for each node in the replication group. |
| `AuthTokenEnabled` | boolean | no |  | A flag that enables using an `AuthToken` (password) when issuing Valkey or Redis OSS commands.<br>Default: `false` |
| `AuthTokenLastModifiedDate` | timestamp | no |  | The date the auth token was last modified |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to `true`.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later.<br>Default: `false` |
| `AtRestEncryptionEnabled` | boolean | no |  | A flag that enables encryption at-rest on the cluster when set to `true`. In some cases, encryption at-rest may be enabled even when this value is false. Use `StorageEncryptionType` to view the effective encryption state of a cluster.<br>You cannot modify the value of `AtRestEncryptionEnabled` after the cluster is created.<br>Default: `true` when using Valkey, `false` when using Redis OSS |
| `MemberClustersOutpostArns` | list<string> | no |  | The outpost ARNs of the replication group's member clusters. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the disk in the cluster. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-2.md#storageencryptiontype) | no |  | Indicates the type of encryption for data stored at rest in the replication group. The value is `none` if at-rest encryption is not enabled, `sse-elasticache` if an ElastiCache service-managed key is used, or `sse-kms` if a customer-managed KMS key is used. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the replication group. |
| `UserGroupIds` | list<string> | no |  | The ID of the user group associated to the replication group. |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfiguration](shapes-1.md#logdeliveryconfiguration)> | no |  | Returns the destination, format and type of the logs. |
| `ReplicationGroupCreateTime` | timestamp | no |  | The date and time when the cluster was created. |
| `DataTiering` | [DataTieringStatus](shapes-1.md#datatieringstatus) | no |  | Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This parameter must be set to true when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/data-tiering.html). |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey 7.2 and above, or Redis OSS engine version 6.0 and above, set this parameter to yes if you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Must be either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type you choose when modifying a cluster, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. |
| `ClusterMode` | [ClusterMode](shapes-1.md#clustermode) | no |  | Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then complete cluster mode configuration and set the cluster mode to Enabled. |
| `Engine` | string | no |  | The engine used in a replication group. The options are valkey, memcached or redis. |
| `Durability` | [Durability](shapes-1.md#durability) | no |  | The durability setting of the replication group. For more information, see [Durability](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/durability.html). |
| `EffectiveDurability` | [EffectiveDurability](shapes-1.md#effectivedurability) | no |  | The effective durability of the replication group. When `Durability` is set to `default`, the service resolves the actual durability based on the engine version, cluster mode, and other parameters. This field reflects the resolved value. For more information, see [Configuring Durability](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Durability.Configuring.html). |

### ReplicationGroupPendingModifiedValues

- Kind: structure
- The settings to be applied to the Valkey or Redis OSS replication group, either immediately or during the next maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryClusterId` | string | no |  | The primary cluster ID that is applied immediately (if `--apply-immediately` was specified), or during the next maintenance window. |
| `AutomaticFailoverStatus` | [PendingAutomaticFailoverStatus](shapes-1.md#pendingautomaticfailoverstatus) | no |  | Indicates the status of automatic failover for this Valkey or Redis OSS replication group. |
| `Resharding` | [ReshardingStatus](shapes-2.md#reshardingstatus) | no |  | The status of an online resharding operation. |
| `AuthTokenStatus` | [AuthTokenUpdateStatus](shapes-1.md#authtokenupdatestatus) | no |  | The auth token status |
| `UserGroups` | [UserGroupsUpdateStatus](shapes-2.md#usergroupsupdatestatus) | no |  | The user group being modified. |
| `LogDeliveryConfigurations` | list<[PendingLogDeliveryConfiguration](shapes-1.md#pendinglogdeliveryconfiguration)> | no |  | The log delivery configurations being modified |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to true. |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. |
| `ClusterMode` | [ClusterMode](shapes-1.md#clustermode) | no |  | Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then complete cluster mode configuration and set the cluster mode to Enabled. |

### ReshardingStatus

- Kind: structure
- The status of an online resharding operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlotMigration` | [SlotMigration](shapes-2.md#slotmigration) | no |  | Represents the progress of an online resharding operation. |

### ServerlessCache

- Kind: structure
- The resource representing a serverless cache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | no |  | The unique identifier of the serverless cache. |
| `Description` | string | no |  | A description of the serverless cache. |
| `CreateTime` | timestamp | no |  | When the serverless cache was created. |
| `Status` | string | no |  | The current status of the serverless cache. The allowed values are CREATING, AVAILABLE, DELETING, CREATE-FAILED and MODIFYING. |
| `Engine` | string | no |  | The engine the serverless cache is compatible with. |
| `MajorEngineVersion` | string | no |  | The version number of the engine the serverless cache is compatible with. |
| `FullEngineVersion` | string | no |  | The name and version number of the engine the serverless cache is compatible with. |
| `CacheUsageLimits` | [CacheUsageLimits](shapes-1.md#cacheusagelimits) | no |  | The cache usage limit for the serverless cache. |
| `KmsKeyId` | string | no |  | The ID of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt data at rest in the serverless cache. |
| `StorageEncryptionType` | [StorageEncryptionType](shapes-2.md#storageencryptiontype) | no |  | Indicates the type of encryption for data stored at rest in the serverless cache. Serverless caches are always encrypted at rest. The value is `sse-elasticache` if an ElastiCache service-managed key is used, or `sse-kms` if a customer-managed KMS key is used. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the EC2 security groups associated with the serverless cache. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  |  |
| `ReaderEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  |  |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the serverless cache. |
| `UserGroupId` | string | no |  | The identifier of the user group associated with the serverless cache. Available for Valkey and Redis OSS only. Default is NULL. |
| `SubnetIds` | list<string> | no |  | If no subnet IDs are given and your VPC is in us-west-1, then ElastiCache will select 2 default subnets across AZs in your VPC. For all other Regions, if no subnet IDs are given then ElastiCache will select 3 default subnets across AZs in your default VPC. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic snapshots before deleting them. Available for Valkey, Redis OSS and Serverless Memcached only. The maximum value allowed is 35 days. |
| `DailySnapshotTime` | string | no |  | The daily time that a cache snapshot will be created. Default is NULL, i.e. snapshots will not be created at a specific time on a daily basis. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The type of IP address protocol used by the serverless cache. Must be either `ipv4` \| `ipv6` \| `dual_stack`. `ipv6` is only supported with IPv6-only subnets. If not specified, defaults to `ipv4`, unless all provided subnets are IPv6-only, in which case it defaults to `ipv6`. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The connection type for the serverless cache. Must be either `vpc` \| `public`. If not specified, defaults to `vpc`. |
| `Migration` | [MigrationSummary](shapes-1.md#migrationsummary) | no |  | Provides a summary of the migration status for the serverless cache. |
| `Integrations` | list<[Integration](shapes-1.md#integration)> | no |  | Configured integrations and their status. |

### ServerlessCacheSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- This serverless cache snapshot could not be found or does not exist. Available for Valkey, Redis OSS and Serverless Memcached only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerlessCacheSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of serverless cache snapshots exceeds the customer snapshot quota. Available for Valkey, Redis OSS and Serverless Memcached only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceLinkedRoleNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified service linked role (SLR) was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUpdate

- Kind: structure
- An update that you can apply to your Valkey or Redis OSS clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ServiceUpdateReleaseDate` | timestamp | no |  | The date when the service update is initially available |
| `ServiceUpdateEndDate` | timestamp | no |  | The date after which the service update is no longer available |
| `ServiceUpdateSeverity` | [ServiceUpdateSeverity](shapes-2.md#serviceupdateseverity) | no |  | The severity of the service update |
| `ServiceUpdateRecommendedApplyByDate` | timestamp | no |  | The recommendend date to apply the service update in order to ensure compliance. For information on compliance, see [Self-Service Security Updates for Compliance](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-compliance.html#elasticache-compliance-self-service). |
| `ServiceUpdateStatus` | [ServiceUpdateStatus](shapes-2.md#serviceupdatestatus) | no |  | The status of the service update |
| `ServiceUpdateDescription` | string | no |  | Provides details of the service update |
| `ServiceUpdateType` | [ServiceUpdateType](shapes-2.md#serviceupdatetype) | no |  | Reflects the nature of the service update |
| `Engine` | string | no |  | The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached. |
| `EngineVersion` | string | no |  | The Elasticache engine version to which the update applies. Either Valkey, Redis OSS or Memcached engine version. |
| `AutoUpdateAfterRecommendedApplyByDate` | boolean | no |  | Indicates whether the service update will be automatically applied once the recommended apply-by date has expired. |
| `EstimatedUpdateTime` | string | no |  | The estimated length of time the service update will take |

### ServiceUpdateNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The service update doesn't exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUpdateSeverity

- Kind: enum

| Value | Description |
|---|---|
| `critical` |  |
| `important` |  |
| `medium` |  |
| `low` |  |

### ServiceUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `cancelled` |  |
| `expired` |  |

### ServiceUpdateType

- Kind: enum

| Value | Description |
|---|---|
| `security-update` |  |

### SlaMet

- Kind: enum

| Value | Description |
|---|---|
| `yes` |  |
| `no` |  |
| `n/a` |  |

### SlotMigration

- Kind: structure
- Represents the progress of an online resharding operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProgressPercentage` | double | no |  | The percentage of the slot migration that is complete. |

### Snapshot

- Kind: structure
- Represents a copy of an entire Valkey or Redis OSS cluster as of the time when the snapshot was taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | no |  | The name of a snapshot. For an automatic snapshot, the name is system-generated. For a manual snapshot, this is the user-provided name. |
| `ReplicationGroupId` | string | no |  | The unique identifier of the source replication group. |
| `ReplicationGroupDescription` | string | no |  | A description of the source replication group. |
| `CacheClusterId` | string | no |  | The user-supplied identifier of the source cluster. |
| `SnapshotStatus` | string | no |  | The status of the snapshot. Valid values: `creating` \| `available` \| `restoring` \| `copying` \| `deleting`. |
| `SnapshotSource` | string | no |  | Indicates whether the snapshot is from an automatic backup (`automated`) or was created manually (`manual`). |
| `CacheNodeType` | string | no |  | The name of the compute and memory capacity node type for the source cluster.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Engine` | string | no |  | The name of the cache engine (`memcached` or `redis`) used by the source cluster. |
| `EngineVersion` | string | no |  | The version of the cache engine version that is used by the source cluster. |
| `NumCacheNodes` | integer | no |  | The number of cache nodes in the source cluster.<br>For clusters running Valkey or Redis OSS, this value must be 1. For clusters running Memcached, this value must be between 1 and 40. |
| `PreferredAvailabilityZone` | string | no |  | The name of the Availability Zone in which the source cluster is located. |
| `PreferredOutpostArn` | string | no |  | The ARN (Amazon Resource Name) of the preferred outpost. |
| `CacheClusterCreateTime` | timestamp | no |  | The date and time when the source cluster was created. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) for the topic used by the source cluster for publishing notifications. |
| `Port` | integer | no |  | The port number used by each cache nodes in the source cluster. |
| `CacheParameterGroupName` | string | no |  | The cache parameter group that is associated with the source cluster. |
| `CacheSubnetGroupName` | string | no |  | The name of the cache subnet group associated with the source cluster. |
| `VpcId` | string | no |  | The Amazon Virtual Private Cloud identifier (VPC ID) of the cache subnet group for the source cluster. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes if you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SnapshotRetentionLimit` | integer | no |  | For an automatic snapshot, the number of days for which ElastiCache retains the snapshot before deleting it.<br>For manual snapshots, this field reflects the `SnapshotRetentionLimit` for the source cluster when the snapshot was created. This field is otherwise ignored: Manual snapshots do not expire, and can only be deleted using the `DeleteSnapshot` operation.<br>Important If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off. |
| `SnapshotWindow` | string | no |  | The daily time range during which ElastiCache takes daily snapshots of the source cluster. |
| `NumNodeGroups` | integer | no |  | The number of node groups (shards) in this snapshot. When restoring from a snapshot, the number of node groups (shards) in the snapshot and in the restored replication group must be the same. |
| `AutomaticFailover` | [AutomaticFailoverStatus](shapes-1.md#automaticfailoverstatus) | no |  | Indicates the status of automatic failover for the source Valkey or Redis OSS replication group. |
| `NodeSnapshots` | list<[NodeSnapshot](shapes-1.md#nodesnapshot)> | no |  | A list of the cache nodes in the source cluster. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the snapshot. |
| `ARN` | string | no |  | The ARN (Amazon Resource Name) of the snapshot. |
| `DataTiering` | [DataTieringStatus](shapes-1.md#datatieringstatus) | no |  | Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This parameter must be set to true when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/data-tiering.html). |
| `Durability` | [Durability](shapes-1.md#durability) | no |  | The durability setting of the cluster when the snapshot was taken. When restoring from this snapshot, the cluster uses this durability setting unless overridden in the restore request. For more information, see [Durability](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/durability.html). |

### SnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a snapshot with the given name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotFeatureNotSupportedFault

- Kind: structure (error, client, HTTP 400)
- You attempted one of the following operations:<br>- Creating a snapshot of a Valkey or Redis OSS cluster running on a `cache.t1.micro` cache node.<br>- Creating a snapshot of a cluster that is running Memcached rather than Valkey or Redis OSS.<br>Neither of these are supported by ElastiCache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested snapshot name does not refer to an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the maximum number of snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceAuthenticationConfiguration

- Kind: structure
- The authentication configuration for connecting to the source during migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretManagerConfig` | [SecretManagerAuthConfig](shapes-1.md#secretmanagerauthconfig) | no |  | The Secrets Manager configuration used for authenticating with the source during migration. |

### SourceTlsConfiguration

- Kind: structure
- The TLS configuration for connecting to the source during migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTlsMode` | [TlsMode](shapes-2.md#tlsmode) | no |  | The TLS mode to use when connecting to the source. Valid values are `none` and `verify-ca`. |
| `SourceTlsCertificate` | string | no |  | The TLS certificate used to verify the identity of the source during migration. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `cache-cluster` |  |
| `cache-parameter-group` |  |
| `cache-security-group` |  |
| `cache-subnet-group` |  |
| `replication-group` |  |
| `serverless-cache` |  |
| `serverless-cache-snapshot` |  |
| `user` |  |
| `user-group` |  |

### StorageEncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `sse-elasticache` |  |
| `sse-kms` |  |

### Subnet

- Kind: structure
- Represents the subnet associated with a cluster. This parameter refers to subnets defined in Amazon Virtual Private Cloud (Amazon VPC) and used with ElastiCache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | The unique identifier for the subnet. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-1.md#availabilityzone) | no |  | The Availability Zone associated with the subnet. |
| `SubnetOutpost` | [SubnetOutpost](shapes-2.md#subnetoutpost) | no |  | The outpost ARN of the subnet. |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | Either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |

### SubnetInUse

- Kind: structure (error, client, HTTP 400)
- The requested subnet is being used by another cache subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetNotAllowedFault

- Kind: structure (error, client, HTTP 400)
- At least one subnet ID does not match the other subnet IDs. This mismatch typically occurs when a user sets one subnet ID to a regional Availability Zone and a different one to an outpost. Or when a user sets the subnet ID to an Outpost when not subscribed on this service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetOutpost

- Kind: structure
- The ID of the outpost subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetOutpostArn` | string | no |  | The outpost ARN of the subnet. |

### Tag

- Kind: structure
- A tag that can be added to an ElastiCache cluster or replication group. Tags are composed of a Key/Value pair. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. A tag with a null Value is permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for the tag. May not be null. |
| `Value` | string | no |  | The tag's value. May be null. |

### TagNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested tag was not found on this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TagQuotaPerResourceExceeded

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would cause the resource to have more than the allowed number of tags. The maximum number of tags permitted on a resource is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TestFailoverNotAvailableFault

- Kind: structure (error, client, HTTP 400)
- The `TestFailover` action is not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TimeRangeFilter

- Kind: structure
- Filters update actions from the service updates that are in available status during the time range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The start time of the time range filter |
| `EndTime` | timestamp | no |  | The end time of the time range filter |

### TlsMode

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `verify-ca` |  |

### TransitEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `preferred` |  |
| `required` |  |

### UnprocessedUpdateAction

- Kind: structure
- Update action that has failed to be processed for the corresponding apply/stop request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The replication group ID |
| `CacheClusterId` | string | no |  | The ID of the cache cluster |
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ErrorType` | string | no |  | The error type for requests that are not processed |
| `ErrorMessage` | string | no |  | The error message that describes the reason the request was not processed |

### UpdateAction

- Kind: structure
- The status of the service update for a specific replication group

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The ID of the replication group |
| `CacheClusterId` | string | no |  | The ID of the cache cluster |
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ServiceUpdateReleaseDate` | timestamp | no |  | The date the update is first available |
| `ServiceUpdateSeverity` | [ServiceUpdateSeverity](shapes-2.md#serviceupdateseverity) | no |  | The severity of the service update |
| `ServiceUpdateStatus` | [ServiceUpdateStatus](shapes-2.md#serviceupdatestatus) | no |  | The status of the service update |
| `ServiceUpdateRecommendedApplyByDate` | timestamp | no |  | The recommended date to apply the service update to ensure compliance. For information on compliance, see [Self-Service Security Updates for Compliance](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-compliance.html#elasticache-compliance-self-service). |
| `ServiceUpdateType` | [ServiceUpdateType](shapes-2.md#serviceupdatetype) | no |  | Reflects the nature of the service update |
| `UpdateActionAvailableDate` | timestamp | no |  | The date that the service update is available to a replication group |
| `UpdateActionStatus` | [UpdateActionStatus](shapes-2.md#updateactionstatus) | no |  | The status of the update action |
| `NodesUpdated` | string | no |  | The progress of the service update on the replication group |
| `UpdateActionStatusModifiedDate` | timestamp | no |  | The date when the UpdateActionStatus was last modified |
| `SlaMet` | [SlaMet](shapes-2.md#slamet) | no |  | If yes, all nodes in the replication group have been updated by the recommended apply-by date. If no, at least one node in the replication group have not been updated by the recommended apply-by date. If N/A, the replication group was created after the recommended apply-by date. |
| `NodeGroupUpdateStatus` | list<[NodeGroupUpdateStatus](shapes-1.md#nodegroupupdatestatus)> | no |  | The status of the service update on the node group |
| `CacheNodeUpdateStatus` | list<[CacheNodeUpdateStatus](shapes-1.md#cachenodeupdatestatus)> | no |  | The status of the service update on the cache node |
| `EstimatedUpdateTime` | string | no |  | The estimated length of time for the update to complete |
| `Engine` | string | no |  | The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached. |

### UpdateActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `not-applied` |  |
| `waiting-to-start` |  |
| `in-progress` |  |
| `stopping` |  |
| `stopped` |  |
| `complete` |  |
| `scheduling` |  |
| `scheduled` |  |
| `not-applicable` |  |

### User

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no |  | The ID of the user. |
| `UserName` | string | no |  | The username of the user. |
| `Status` | string | no |  | Indicates the user status. Can be "active", "modifying" or "deleting". |
| `Engine` | string | no | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `MinimumEngineVersion` | string | no |  | The minimum engine version required, which is Redis OSS 6.0 |
| `AccessString` | string | no |  | Access permissions string used for this user. |
| `UserGroupIds` | list<string> | no |  | Returns a list of the user group IDs the user belongs to. |
| `Authentication` | [Authentication](shapes-1.md#authentication) | no |  | Denotes whether the user requires a password to authenticate. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the user. |

### UserAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A user with this ID already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserGroup

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupId` | string | no |  | The ID of the user group. |
| `Status` | string | no |  | Indicates user group status. Can be "creating", "active", "modifying", "deleting". |
| `Engine` | string | no | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `UserIds` | list<string> | no |  | The list of user IDs that belong to the user group. |
| `MinimumEngineVersion` | string | no |  | The minimum engine version required, which is Redis OSS 6.0 |
| `PendingChanges` | [UserGroupPendingChanges](shapes-2.md#usergrouppendingchanges) | no |  | A list of updates being applied to the user group. |
| `ReplicationGroups` | list<string> | no |  | A list of replication groups that the user group can access. |
| `ServerlessCaches` | list<string> | no |  | Indicates which serverless caches the specified user group is associated with. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the user group. |

### UserGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The user group with this ID already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The user group was not found or does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserGroupPendingChanges

- Kind: structure
- Returns the updates being applied to the user group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserIdsToRemove` | list<string> | no |  | The list of user IDs to remove. |
| `UserIdsToAdd` | list<string> | no |  | The list of user IDs to add. |

### UserGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of users exceeds the user group limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserGroupsUpdateStatus

- Kind: structure
- The status of the user group update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupIdsToAdd` | list<string> | no |  | The ID of the user group to add. |
| `UserGroupIdsToRemove` | list<string> | no |  | The ID of the user group to remove. |

### UserNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The user does not exist or could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota of users has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
