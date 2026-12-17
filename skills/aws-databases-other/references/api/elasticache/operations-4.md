---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache operations (elasticache) (part 4/4)

## Signature / Usage

Operations of `elasticache` (sdkId `ElastiCache`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeUserGroups`

- Returns a list of user groups.
- HTTP: `POST /` with `Action=DescribeUserGroups`
- CLI: `aws elasticache describe-user-groups`
- boto3: `describe_user_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeUserGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `UserGroups`, pageSize `MaxRecords`

Request (`DescribeUserGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupId` | string | no |  | The ID of the user group. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. > |

Response (`DescribeUserGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserGroups` | list<[UserGroup](shapes-2.md#usergroup)> |  | Returns a list of user groups. |
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords.> |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

### `DescribeUsers`

- Returns a list of users.
- HTTP: `POST /` with `Action=DescribeUsers`
- CLI: `aws elasticache describe-users`
- boto3: `describe_users` (client `elasticache`)
- IAM actions: `elasticache:DescribeUsers`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Users`, pageSize `MaxRecords`

Request (`DescribeUsersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no | pattern `^[a-zA-Z]*$` | The engine. |
| `UserId` | string | no | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The ID of the user. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filter to determine the list of User IDs to return. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. > |

Response (`DescribeUsersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[User](shapes-2.md#user)> |  | A list of users. |
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. > |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

### `DisassociateGlobalReplicationGroup`

- Remove a secondary cluster from the Global datastore using the Global datastore name. The secondary cluster will no longer receive updates from the primary cluster, but will remain as a standalone cluster in that Amazon region.
- HTTP: `POST /` with `Action=DisassociateGlobalReplicationGroup`
- CLI: `aws elasticache disassociate-global-replication-group`
- boto3: `disassociate_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:DisassociateGlobalReplicationGroup`

Request (`DisassociateGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `ReplicationGroupId` | string | yes |  | The name of the secondary cluster you wish to remove from the Global datastore |
| `ReplicationGroupRegion` | string | yes |  | The Amazon region of secondary cluster you wish to remove from the Global datastore |

Response (`DisassociateGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `ExportServerlessCacheSnapshot`

- Provides the functionality to export the serverless cache snapshot data to Amazon S3. Available for Valkey and Redis OSS only.
- HTTP: `POST /` with `Action=ExportServerlessCacheSnapshot`
- CLI: `aws elasticache export-serverless-cache-snapshot`
- boto3: `export_serverless_cache_snapshot` (client `elasticache`)
- IAM actions: `elasticache:ExportServerlessCacheSnapshot`

Request (`ExportServerlessCacheSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheSnapshotName` | string | yes |  | The identifier of the serverless cache snapshot to be exported to S3. Available for Valkey and Redis OSS only. |
| `S3BucketName` | string | yes |  | Name of the Amazon S3 bucket to export the snapshot to. The Amazon S3 bucket must also be in same region as the snapshot. Available for Valkey and Redis OSS only. |

Response (`ExportServerlessCacheSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCacheSnapshot` | [ServerlessCacheSnapshot](shapes-1.md#serverlesscachesnapshot) |  | The state of a serverless cache at a specific point in time, to the millisecond. Available for Valkey, Redis OSS and Serverless Memcached only. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault)

### `FailoverGlobalReplicationGroup`

- Used to failover the primary region to a secondary region. The secondary region will become primary, and all other clusters will become secondary.
- HTTP: `POST /` with `Action=FailoverGlobalReplicationGroup`
- CLI: `aws elasticache failover-global-replication-group`
- boto3: `failover_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:FailoverGlobalReplicationGroup`

Request (`FailoverGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `PrimaryRegion` | string | yes |  | The Amazon region of the primary cluster of the Global datastore |
| `PrimaryReplicationGroupId` | string | yes |  | The name of the primary replication group |

Response (`FailoverGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `IncreaseNodeGroupsInGlobalReplicationGroup`

- Increase the number of node groups in the Global datastore
- HTTP: `POST /` with `Action=IncreaseNodeGroupsInGlobalReplicationGroup`
- CLI: `aws elasticache increase-node-groups-in-global-replication-group`
- boto3: `increase_node_groups_in_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:IncreaseNodeGroupsInGlobalReplicationGroup`

Request (`IncreaseNodeGroupsInGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `NodeGroupCount` | integer | yes |  | Total number of node groups you want |
| `RegionalConfigurations` | list<[RegionalConfiguration](shapes-1.md#regionalconfiguration)> | no |  | Describes the replication group IDs, the Amazon regions where they are stored and the shard configuration for each that comprise the Global datastore |
| `ApplyImmediately` | boolean | yes |  | Indicates that the process begins immediately. At present, the only permitted value for this parameter is true. |

Response (`IncreaseNodeGroupsInGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `IncreaseReplicaCount`

- Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode enabled) replication group. This operation is performed with no cluster down time.
- HTTP: `POST /` with `Action=IncreaseReplicaCount`
- CLI: `aws elasticache increase-replica-count`
- boto3: `increase_replica_count` (client `elasticache`)
- IAM actions: `elasticache:IncreaseReplicaCount`

Request (`IncreaseReplicaCountMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The id of the replication group to which you want to add replica nodes. |
| `NewReplicaCount` | integer | no |  | The number of read replica nodes you want at the completion of this operation. For Valkey or Redis OSS (cluster mode disabled) replication groups, this is the number of replica nodes in the replication group. For Valkey or Redis OSS (cluster mode enabled) replication groups, this is the number of replica nodes in each of the replication group's node groups. |
| `ReplicaConfiguration` | list<[ConfigureShard](shapes-1.md#configureshard)> | no |  | A list of `ConfigureShard` objects that can be used to configure each shard in a Valkey or Redis OSS (cluster mode enabled) replication group. The `ConfigureShard` has three members: `NewReplicaCount`, `NodeGroupId`, and `PreferredAvailabilityZones`. |
| `ApplyImmediately` | boolean | yes |  | If `True`, the number of replica nodes is increased immediately. `ApplyImmediately=False` is not currently supported. |

Response (`IncreaseReplicaCountResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeGroupsPerReplicationGroupQuotaExceededFault`](shapes-1.md#nodegroupsperreplicationgroupquotaexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`NoOperationFault`](shapes-1.md#nooperationfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault)

### `ListAllowedNodeTypeModifications`

- Lists all available node types that you can scale with your cluster's replication group's current node type.<br>When you use the `ModifyCacheCluster` or `ModifyReplicationGroup` operations to scale your cluster or replication group, the value of the `CacheNodeType` parameter must be one of the node types returned by this operation.
- HTTP: `POST /` with `Action=ListAllowedNodeTypeModifications`
- CLI: `aws elasticache list-allowed-node-type-modifications`
- boto3: `list_allowed_node_type_modifications` (client `elasticache`)
- IAM actions: `elasticache:ListAllowedNodeTypeModifications`

Request (`ListAllowedNodeTypeModificationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | The name of the cluster you want to scale up to a larger node instanced type. ElastiCache uses the cluster id to identify the current node type of this cluster and from that to create a list of node types you can scale up to.<br>Important:<br>You must provide a value for either the `CacheClusterId` or the `ReplicationGroupId`. |
| `ReplicationGroupId` | string | no |  | The name of the replication group want to scale up to a larger node type. ElastiCache uses the replication group id to identify the current node type being used by this replication group, and from that to create a list of node types you can scale up to.<br>Important:<br>You must provide a value for either the `CacheClusterId` or the `ReplicationGroupId`. |

Response (`AllowedNodeTypeModificationsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScaleUpModifications` | list<string> |  | A string list, each element of which specifies a cache node type which you can use to scale your cluster or replication group.<br>When scaling up a Valkey or Redis OSS cluster or replication group using `ModifyCacheCluster` or `ModifyReplicationGroup`, use a value from this list for the `CacheNodeType` parameter. |
| `ScaleDownModifications` | list<string> |  | A string list, each element of which specifies a cache node type which you can use to scale your cluster or replication group. When scaling down a Valkey or Redis OSS cluster or replication group using ModifyCacheCluster or ModifyReplicationGroup, use a value from this list for the CacheNodeType parameter. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault)

Example from the model (`smithy.api#examples` of `ListAllowedNodeTypeModifications`, lines 11279-11288 of the model file, verbatim): ListAllowedNodeTypeModifications

```json
          {
            "title": "ListAllowedNodeTypeModifications",
            "documentation": "Lists all available node types that you can scale your Redis cluster's or replication group's current node type up to.",
            "input": {
              "CacheClusterId": "mycluster"
            },
            "output": {
              "ScaleUpModifications": []
            }
          },
```

Example from the model (`smithy.api#examples` of `ListAllowedNodeTypeModifications`, lines 11289-11307 of the model file, verbatim): ListAllowedNodeTypeModifications

```json
          {
            "title": "ListAllowedNodeTypeModifications",
            "documentation": "Lists all available node types that you can scale your Redis cluster's or replication group's current node type up to.",
            "input": {
              "ReplicationGroupId": "myreplgroup"
            },
            "output": {
              "ScaleUpModifications": [
                "cache.m4.10xlarge",
                "cache.m4.2xlarge",
                "cache.m4.4xlarge",
                "cache.m4.xlarge",
                "cache.r3.2xlarge",
                "cache.r3.4xlarge",
                "cache.r3.8xlarge",
                "cache.r3.xlarge"
              ]
            }
          }
```

### `ListTagsForResource`

- Lists all tags currently on a named resource.<br>A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see [Resource-level permissions](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/IAM.ResourceLevelPermissions.html).<br>If the cluster is not in the available state, `ListTagsForResource` returns an error.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws elasticache list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `elasticache`)
- IAM actions: `elasticache:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Resource Name (ARN) of the resource for which you want the list of tags, for example `arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster` or `arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot`.<br>For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-2.md#tag)> |  | A list of tags as key-value pairs. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ReservedCacheNodeNotFoundFault`](shapes-1.md#reservedcachenodenotfoundfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 11396-11414 of the model file, verbatim): ListTagsForResource

```json
          {
            "title": "ListTagsForResource",
            "documentation": "Lists all cost allocation tags currently on the named resource. A cost allocation tag is a key-value pair where the key is case-sensitive and the value is optional. You can use cost allocation tags to categorize and track your AWS costs.",
            "input": {
              "ResourceName": "arn:aws:elasticache:us-west-2:<my-account-id>:cluster:mycluster"
            },
            "output": {
              "TagList": [
                {
                  "Value": "20150202",
                  "Key": "APIVersion"
                },
                {
                  "Value": "ElastiCache",
                  "Key": "Service"
                }
              ]
            }
          }
```

### `ModifyCacheCluster`

- Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration parameters by specifying the parameters and the new values.
- HTTP: `POST /` with `Action=ModifyCacheCluster`
- CLI: `aws elasticache modify-cache-cluster`
- boto3: `modify_cache_cluster` (client `elasticache`)
- IAM actions: `elasticache:ModifyCacheCluster`

Request (`ModifyCacheClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | yes |  | The cluster identifier. This value is stored as a lowercase string. |
| `NumCacheNodes` | integer | no |  | The number of cache nodes that the cluster should have. If the value for `NumCacheNodes` is greater than the sum of the number of current cache nodes and the number of cache nodes pending creation (which may be zero), more nodes are added. If the value is less than the number of existing cache nodes, nodes are removed. If the value is equal to the number of current cache nodes, any pending add or remove requests are canceled.<br>If you are removing cache nodes, you must use the `CacheNodeIdsToRemove` parameter to provide the IDs of the specific cache nodes to remove.<br>For clusters running Valkey or Redis OSS, this value must be 1. For clusters running Memcached, this value must be between 1 and 40.<br>Note:<br>Adding or removing Memcached cache nodes can be applied immediately or as a pending operation (see `ApplyImmediately`).<br>A pending operation to modify the number of cache nodes in a cluster during its maintenance window, whether by adding or removing nodes in accordance with the scale out architecture, is not queued. The customer's latest request to add or remove nodes to the cluster overrides any previous pending operations to modify the number of cache nodes in the cluster. For example, a request to remove 2 nodes would override a previous pending operation to remove 3 nodes. Similarly, a request to add 2 nodes would override a previous pending operation to remove 3 nodes and vice versa. As Memcached cache nodes may now be provisioned in different Availability Zones with flexible cache node placement, a request to add nodes does not automatically override a previous pending operation to add nodes. The customer can modify the previous pending operation to add more nodes or explicitly cancel the pending request and retry the new request. To cancel pending operations to modify the number of cache nodes in a cluster, use the `ModifyCacheCluster` request and set `NumCacheNodes` equal to the number of cache nodes currently in the cluster. |
| `CacheNodeIdsToRemove` | list<string> | no |  | A list of cache node IDs to be removed. A node ID is a numeric identifier (0001, 0002, etc.). This parameter is only valid when `NumCacheNodes` is less than the existing number of cache nodes. The number of cache node IDs supplied in this parameter must match the difference between the existing number of cache nodes in the cluster or pending cache nodes, whichever is greater, and the value of `NumCacheNodes` in the request.<br>For example: If you have 3 active cache nodes, 7 pending cache nodes, and the number of cache nodes in this `ModifyCacheCluster` call is 5, you must list 2 (7 - 5) cache node IDs to remove. |
| `AZMode` | [AZMode](shapes-1.md#azmode) | no |  | Specifies whether the new nodes in this Memcached cluster are all created in a single Availability Zone or created across multiple Availability Zones.<br>Valid values: `single-az` \| `cross-az`.<br>This option is only supported for Memcached clusters.<br>Note:<br>You cannot specify `single-az` if the Memcached cluster already has cache nodes in different Availability Zones. If `cross-az` is specified, existing Memcached nodes remain in their current Availability Zone.<br>Only newly created nodes are located in different Availability Zones. |
| `NewAvailabilityZones` | list<string> | no |  | Note:<br>This option is only supported on Memcached clusters.<br>The list of Availability Zones where the new Memcached cache nodes are created.<br>This parameter is only valid when `NumCacheNodes` in the request is greater than the sum of the number of active cache nodes and the number of cache nodes pending creation (which may be zero). The number of Availability Zones supplied in this list must match the cache nodes being added in this request.<br>Scenarios:<br>- Scenario 1: You have 3 active nodes and wish to add 2 nodes. Specify `NumCacheNodes=5` (3 + 2) and optionally specify two Availability Zones for the two new nodes.<br>- Scenario 2: You have 3 active nodes and 2 nodes pending creation (from the scenario 1 call) and want to add 1 more node. Specify `NumCacheNodes=6` ((3 + 2) + 1) and optionally specify an Availability Zone for the new node.<br>- Scenario 3: You want to cancel all pending operations. Specify `NumCacheNodes=3` to cancel all pending operations.<br>The Availability Zone placement of nodes pending creation cannot be modified. If you wish to cancel any nodes pending creation, add 0 nodes by setting `NumCacheNodes` to the number of current nodes.<br>If `cross-az` is specified, existing Memcached nodes remain in their current Availability Zone. Only newly created nodes can be located in different Availability Zones. For guidance on how to move existing Memcached nodes to different Availability Zones, see the Availability Zone Considerations section of [Cache Node Considerations for Memcached](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html).<br>Impact of new add/remove requests upon pending requests<br>- Scenario-1<br>- Pending Action: Delete<br>- New Request: Delete<br>- Result: The new delete, pending or immediate, replaces the pending delete.<br>- Scenario-2<br>- Pending Action: Delete<br>- New Request: Create<br>- Result: The new create, pending or immediate, replaces the pending delete.<br>- Scenario-3<br>- Pending Action: Create<br>- New Request: Delete<br>- Result: The new delete, pending or immediate, replaces the pending create.<br>- Scenario-4<br>- Pending Action: Create<br>- New Request: Create<br>- Result: The new create is added to the pending create.<br>Important:<br>Important: If the new create request is Apply Immediately - Yes, all creates are performed immediately. If the new create request is Apply Immediately - No, all creates are pending. |
| `CacheSecurityGroupNames` | list<string> | no |  | A list of cache security group names to authorize on this cluster. This change is asynchronously applied as soon as possible.<br>You can use this parameter only with clusters that are created outside of an Amazon Virtual Private Cloud (Amazon VPC).<br>Constraints: Must contain no more than 255 alphanumeric characters. Must not be "Default". |
| `SecurityGroupIds` | list<string> | no |  | Specifies the VPC Security Groups associated with the cluster.<br>This parameter can be used only with clusters that are created in an Amazon Virtual Private Cloud (Amazon VPC). |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications are sent.<br>Note:<br>The Amazon SNS topic owner must be same as the cluster owner. |
| `CacheParameterGroupName` | string | no |  | The name of the cache parameter group to apply to this cluster. This change is asynchronously applied as soon as possible for parameters when the `ApplyImmediately` parameter is specified as `true` for this request. |
| `NotificationTopicStatus` | string | no |  | The status of the Amazon SNS notification topic. Notifications are sent only if the status is `active`.<br>Valid values: `active` \| `inactive` |
| `ApplyImmediately` | boolean | no |  | If `true`, this parameter causes the modifications in this request and any pending modifications to be applied, asynchronously and as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the cluster.<br>If `false`, changes to the cluster are applied on the next maintenance reboot, or the next failure reboot, whichever occurs first.<br>Important:<br>If you perform a `ModifyCacheCluster` before a pending modification is applied, the pending modification is replaced by the newer modification. However, a pending node-count increase on Memcached clusters cannot be superseded by a request to add fewer nodes. To change a pending node addition, first cancel it by setting `NumCacheNodes` equal to the current number of nodes in the cluster, then submit the new request. See the `NumCacheNodes` parameter for details on node scaling behavior.<br>Valid values: `true` \| `false`<br>Default: `false` |
| `Engine` | string | no |  | The engine type used by the cache cluster. The options are valkey, memcached or redis. |
| `EngineVersion` | string | no |  | The upgraded version of the cache engine to be run on the cache nodes.<br>Important: You can upgrade to a newer engine version (see [Selecting a Cache Engine and Version](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html#VersionManagement)), but you cannot downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing cluster and create it anew with the earlier engine version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey 7.2 or Redis OSS engine version 6.0 or later, set this parameter to yes to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot that was taken today is retained for 5 days before being deleted.<br>Note:<br>If the value of `SnapshotRetentionLimit` is set to zero (0), backups are turned off. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your cluster. |
| `CacheNodeType` | string | no |  | A valid cache node type that you want to scale this cluster up to. |
| `AuthToken` | string | no |  | Reserved parameter. The password used to access a password protected server. This parameter must be specified with the `auth-token-update` parameter. Password constraints:<br>- Must be only printable ASCII characters<br>- Must be at least 16 characters and no more than 128 characters in length<br>- Cannot contain any of the following characters: '/', '"', or '@', '%'<br>For more information, see AUTH password at [AUTH](http://redis.io/commands/AUTH). |
| `AuthTokenUpdateStrategy` | [AuthTokenUpdateStrategyType](shapes-1.md#authtokenupdatestrategytype) | no |  | Specifies the strategy to use to update the AUTH token. This parameter must be specified with the `auth-token` parameter. Possible values:<br>- ROTATE - default, if no update strategy is provided<br>- SET - allowed only after ROTATE<br>- DELETE - allowed only when transitioning to RBAC<br>For more information, see [Authenticating Users with AUTH](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/auth.html) |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfigurationRequest](shapes-1.md#logdeliveryconfigurationrequest)> | no |  | Specifies the destination, format and type of the logs. |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type you choose when modifying a cluster, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `ScaleConfig` | [ScaleConfig](shapes-1.md#scaleconfig) | no |  | Configures horizontal or vertical scaling for Memcached clusters, specifying the scaling percentage and interval. |

Response (`ModifyCacheClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheCluster` | [CacheCluster](shapes-2.md#cachecluster) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidCacheSecurityGroupStateFault`](shapes-1.md#invalidcachesecuritygroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault)

Example from the model (`smithy.api#examples` of `ModifyCacheCluster`, lines 11693-11726 of the model file, verbatim): ModifyCacheCluster

```json
          {
            "title": "ModifyCacheCluster",
            "documentation": "Copies a snapshot to a specified name.",
            "input": {
              "CacheClusterId": "redis-cluster",
              "ApplyImmediately": true,
              "SnapshotRetentionLimit": 14
            },
            "output": {
              "CacheCluster": {
                "Engine": "redis",
                "CacheParameterGroup": {
                  "CacheNodeIdsToReboot": [],
                  "CacheParameterGroupName": "default.redis3.2",
                  "ParameterApplyStatus": "in-sync"
                },
                "SnapshotRetentionLimit": 14,
                "CacheClusterId": "redis-cluster",
                "CacheSecurityGroups": [],
                "NumCacheNodes": 1,
                "SnapshotWindow": "07:00-08:00",
                "CacheClusterCreateTime": "2016-12-22T16:27:56.078Z",
                "AutoMinorVersionUpgrade": true,
                "CacheClusterStatus": "available",
                "PreferredAvailabilityZone": "us-east-1e",
                "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                "CacheSubnetGroupName": "default",
                "EngineVersion": "3.2.4",
                "PendingModifiedValues": {},
                "PreferredMaintenanceWindow": "fri:09:00-fri:10:00",
                "CacheNodeType": "cache.r3.large"
              }
            }
          }
```

### `ModifyCacheParameterGroup`

- Modifies the parameters of a cache parameter group. You can modify up to 20 parameters in a single request by submitting a list parameter name and value pairs.
- HTTP: `POST /` with `Action=ModifyCacheParameterGroup`
- CLI: `aws elasticache modify-cache-parameter-group`
- boto3: `modify_cache_parameter_group` (client `elasticache`)
- IAM actions: `elasticache:ModifyCacheParameterGroup`

Request (`ModifyCacheParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | yes |  | The name of the cache parameter group to modify. |
| `ParameterNameValues` | list<[ParameterNameValue](shapes-1.md#parameternamevalue)> | yes |  | An array of parameter names and values for the parameter update. You must supply at least one parameter name and value; subsequent arguments are optional. A maximum of 20 parameters may be modified per request. |

Response (`CacheParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheParameterGroupName` | string |  | The name of the cache parameter group. |

Errors: [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`InvalidCacheParameterGroupStateFault`](shapes-1.md#invalidcacheparametergroupstatefault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `ModifyCacheParameterGroup`, lines 11918-11937 of the model file, verbatim): ModifyCacheParameterGroup

```json
          {
            "title": "ModifyCacheParameterGroup",
            "documentation": "Modifies one or more parameter values in the specified parameter group. You cannot modify any default parameter group.",
            "input": {
              "CacheParameterGroupName": "custom-mem1-4",
              "ParameterNameValues": [
                {
                  "ParameterName": "binding_protocol",
                  "ParameterValue": "ascii"
                },
                {
                  "ParameterName": "chunk_size",
                  "ParameterValue": "96"
                }
              ]
            },
            "output": {
              "CacheParameterGroupName": "custom-mem1-4"
            }
          }
```

### `ModifyCacheSubnetGroup`

- Modifies an existing cache subnet group.
- HTTP: `POST /` with `Action=ModifyCacheSubnetGroup`
- CLI: `aws elasticache modify-cache-subnet-group`
- boto3: `modify_cache_subnet_group` (client `elasticache`)
- IAM actions: `elasticache:ModifyCacheSubnetGroup`

Request (`ModifyCacheSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSubnetGroupName` | string | yes |  | The name for the cache subnet group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 alphanumeric characters or hyphens.<br>Example: `mysubnetgroup` |
| `CacheSubnetGroupDescription` | string | no |  | A description of the cache subnet group. |
| `SubnetIds` | list<string> | no |  | The EC2 subnet IDs for the cache subnet group. |

Response (`ModifyCacheSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheSubnetGroup` | [CacheSubnetGroup](shapes-2.md#cachesubnetgroup) |  |  |

Errors: [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`CacheSubnetQuotaExceededFault`](shapes-1.md#cachesubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`SubnetInUse`](shapes-2.md#subnetinuse), [`SubnetNotAllowedFault`](shapes-2.md#subnetnotallowedfault)

Example from the model (`smithy.api#examples` of `ModifyCacheSubnetGroup`, lines 11994-12042 of the model file, verbatim): ModifyCacheSubnetGroup

```json
          {
            "title": "ModifyCacheSubnetGroup",
            "documentation": "Modifies an existing ElastiCache subnet group.",
            "input": {
              "CacheSubnetGroupName": "my-sn-grp",
              "SubnetIds": [
                "subnet-bcde2345"
              ]
            },
            "output": {
              "CacheSubnetGroup": {
                "VpcId": "vpc-91280df6",
                "CacheSubnetGroupDescription": "My subnet group.",
                "Subnets": [
                  {
                    "SubnetIdentifier": "subnet-a1b2c3d4",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1c"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-1a2b3c4d",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1e"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-bcde2345",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1e"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-1234abcd",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1c"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-abcd1234",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1b"
                    }
                  }
                ],
                "CacheSubnetGroupName": "my-sn-grp"
              }
            }
          }
```

### `ModifyGlobalReplicationGroup`

- Modifies the settings for a Global datastore.
- HTTP: `POST /` with `Action=ModifyGlobalReplicationGroup`
- CLI: `aws elasticache modify-global-replication-group`
- boto3: `modify_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:ModifyGlobalReplicationGroup`

Request (`ModifyGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `ApplyImmediately` | boolean | yes |  | This parameter causes the modifications in this request and any pending modifications to be applied, asynchronously and as soon as possible. Modifications to Global Replication Groups cannot be requested to be applied in PreferredMaintenceWindow. |
| `CacheNodeType` | string | no |  | A valid cache node type that you want to scale this Global datastore to. |
| `Engine` | string | no |  | Modifies the engine listed in a global replication group message. The options are valkey, memcached or redis. |
| `EngineVersion` | string | no |  | The upgraded version of the cache engine to be run on the clusters in the Global datastore. |
| `CacheParameterGroupName` | string | no |  | The name of the cache parameter group to use with the Global datastore. It must be compatible with the major engine version used by the Global datastore. |
| `GlobalReplicationGroupDescription` | string | no |  | A description of the Global datastore |
| `AutomaticFailoverEnabled` | boolean | no |  | Determines whether a read replica is automatically promoted to read/write primary if the existing primary encounters a failure. |

Response (`ModifyGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `ModifyReplicationGroup`

- Modifies the settings for a replication group. This is limited to Valkey and Redis OSS 7 and above.<br>- [Scaling for Valkey or Redis OSS (cluster mode enabled)](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/scaling-redis-cluster-mode-enabled.html) in the ElastiCache User Guide<br>- [ModifyReplicationGroupShardConfiguration](https://docs.aws.amazon.com/AmazonElastiCache/latest/APIReference/API_ModifyReplicationGroupShardConfiguration.html) in the ElastiCache API Reference<br>Note:<br>This operation is valid for Valkey or Redis OSS only.
- HTTP: `POST /` with `Action=ModifyReplicationGroup`
- CLI: `aws elasticache modify-replication-group`
- boto3: `modify_replication_group` (client `elasticache`)
- IAM actions: `elasticache:ModifyReplicationGroup`

Request (`ModifyReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The identifier of the replication group to modify. |
| `ReplicationGroupDescription` | string | no |  | A description for the replication group. Maximum length is 255 characters. |
| `PrimaryClusterId` | string | no |  | For replication groups with a single primary, if this parameter is specified, ElastiCache promotes the specified cluster in the specified replication group to the primary role. The nodes of all other clusters in the replication group are read replicas. |
| `SnapshottingClusterId` | string | no |  | The cluster ID that is used as the daily snapshot source for the replication group. This parameter cannot be set for Valkey or Redis OSS (cluster mode enabled) replication groups. |
| `AutomaticFailoverEnabled` | boolean | no |  | Determines whether a read replica is automatically promoted to read/write primary if the existing primary encounters a failure.<br>Valid values: `true` \| `false` |
| `MultiAZEnabled` | boolean | no |  | A flag to indicate MultiAZ is enabled. |
| `NodeGroupId` | string | no | deprecated | Deprecated. This parameter is not used. |
| `CacheSecurityGroupNames` | list<string> | no |  | A list of cache security group names to authorize for the clusters in this replication group. This change is asynchronously applied as soon as possible.<br>This parameter can be used only with replication group containing clusters running outside of an Amazon Virtual Private Cloud (Amazon VPC).<br>Constraints: Must contain no more than 255 alphanumeric characters. Must not be `Default`. |
| `SecurityGroupIds` | list<string> | no |  | Specifies the VPC Security Groups associated with the clusters in the replication group.<br>This parameter can be used only with replication group containing clusters running in an Amazon Virtual Private Cloud (Amazon VPC). |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications are sent.<br>Note:<br>The Amazon SNS topic owner must be same as the replication group owner. |
| `CacheParameterGroupName` | string | no |  | The name of the cache parameter group to apply to all of the clusters in this replication group. This change is asynchronously applied as soon as possible for parameters when the `ApplyImmediately` parameter is specified as `true` for this request. |
| `NotificationTopicStatus` | string | no |  | The status of the Amazon SNS notification topic for the replication group. Notifications are sent only if the status is `active`.<br>Valid values: `active` \| `inactive` |
| `ApplyImmediately` | boolean | no |  | If `true`, this parameter causes the modifications in this request and any pending modifications to be applied, asynchronously and as soon as possible, regardless of the `PreferredMaintenanceWindow` setting for the replication group.<br>If `false`, changes to the nodes in the replication group are applied on the next maintenance reboot, or the next failure reboot, whichever occurs first.<br>Valid values: `true` \| `false`<br>Default: `false` |
| `Engine` | string | no |  | Modifies the engine listed in a replication group message. The options are valkey, memcached or redis. |
| `EngineVersion` | string | no |  | The upgraded version of the cache engine to be run on the clusters in the replication group.<br>Important: You can upgrade to a newer engine version (see [Selecting a Cache Engine and Version](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html#VersionManagement)), but you cannot downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing replication group and create it anew with the earlier engine version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey or Redis OSS engine version 6.0 or later, set this parameter to yes if you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic node group (shard) snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot that was taken today is retained for 5 days before being deleted.<br>Important If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of the node group (shard) specified by `SnapshottingClusterId`.<br>Example: `05:00-09:00`<br>If you do not specify this parameter, ElastiCache automatically chooses an appropriate time range. |
| `CacheNodeType` | string | no |  | A valid cache node type that you want to scale this replication group to. |
| `AuthToken` | string | no |  | Reserved parameter. The password used to access a password protected server. This parameter must be specified with the `auth-token-update-strategy` parameter. Password constraints:<br>- Must be only printable ASCII characters<br>- Must be at least 16 characters and no more than 128 characters in length<br>- Cannot contain any of the following characters: '/', '"', or '@', '%'<br>For more information, see AUTH password at [AUTH](http://redis.io/commands/AUTH). |
| `AuthTokenUpdateStrategy` | [AuthTokenUpdateStrategyType](shapes-1.md#authtokenupdatestrategytype) | no |  | Specifies the strategy to use to update the AUTH token. This parameter must be specified with the `auth-token` parameter. Possible values:<br>- ROTATE - default, if no update strategy is provided<br>- SET - allowed only after ROTATE<br>- DELETE - allowed only when transitioning to RBAC<br>For more information, see [Authenticating Users with AUTH](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/auth.html) |
| `UserGroupIdsToAdd` | list<string> | no |  | The ID of the user group you are associating with the replication group. |
| `UserGroupIdsToRemove` | list<string> | no |  | The ID of the user group to disassociate from the replication group, meaning the users in the group no longer can access the replication group. |
| `RemoveUserGroups` | boolean | no |  | Removes the user group associated with this replication group. |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfigurationRequest](shapes-1.md#logdeliveryconfigurationrequest)> | no |  | Specifies the destination, format and type of the logs. |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type you choose when modifying a cluster, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to true. If you are enabling in-transit encryption for an existing cluster, you must also set `TransitEncryptionMode` to `preferred`. |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime.<br>You must set `TransitEncryptionEnabled` to `true`, for your existing cluster, and set `TransitEncryptionMode` to `preferred` in the same request to allow both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or Redis OSS clients to use encrypted connections you can set the value to `required` to allow encrypted connections only.<br>Setting `TransitEncryptionMode` to `required` is a two-step process that requires you to first set the `TransitEncryptionMode` to `preferred`, after that you can set `TransitEncryptionMode` to `required`. |
| `ClusterMode` | [ClusterMode](shapes-1.md#clustermode) | no |  | Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then complete cluster mode configuration and set the cluster mode to Enabled. |
| `Durability` | [Durability](shapes-1.md#durability) | no |  | Specifies the durability setting for the replication group. Use this parameter to change the durability mode of an existing replication group, for example from `sync` to `async` or vice versa. For more information, see [Durability](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/durability.html). |

Response (`ModifyReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidCacheSecurityGroupStateFault`](shapes-1.md#invalidcachesecuritygroupstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyReplicationGroup`, lines 12241-12308 of the model file, verbatim): ModifyReplicationGroup

```json
          {
            "title": "ModifyReplicationGroup",
            "documentation": "",
            "input": {
              "ReplicationGroupId": "my-redis-rg",
              "ReplicationGroupDescription": "Modified replication group",
              "SnapshottingClusterId": "my-redis-rg-001",
              "ApplyImmediately": true,
              "SnapshotRetentionLimit": 30
            },
            "output": {
              "ReplicationGroup": {
                "Status": "available",
                "Description": "Modified replication group",
                "NodeGroups": [
                  {
                    "Status": "available",
                    "NodeGroupMembers": [
                      {
                        "CurrentRole": "primary",
                        "PreferredAvailabilityZone": "us-east-1b",
                        "CacheNodeId": "0001",
                        "ReadEndpoint": {
                          "Port": 6379,
                          "Address": "my-redis-rg-001.abcdef.0001.use1.cache.amazonaws.com"
                        },
                        "CacheClusterId": "my-redis-rg-001"
                      },
                      {
                        "CurrentRole": "replica",
                        "PreferredAvailabilityZone": "us-east-1a",
                        "CacheNodeId": "0001",
                        "ReadEndpoint": {
                          "Port": 6379,
                          "Address": "my-redis-rg-002.abcdef.0001.use1.cache.amazonaws.com"
                        },
                        "CacheClusterId": "my-redis-rg-002"
                      },
                      {
                        "CurrentRole": "replica",
                        "PreferredAvailabilityZone": "us-east-1c",
                        "CacheNodeId": "0001",
                        "ReadEndpoint": {
                          "Port": 6379,
                          "Address": "my-redis-rg-003.abcdef.0001.use1.cache.amazonaws.com"
                        },
                        "CacheClusterId": "my-redis-rg-003"
                      }
                    ],
                    "NodeGroupId": "0001",
                    "PrimaryEndpoint": {
                      "Port": 6379,
                      "Address": "my-redis-rg.abcdef.ng.0001.use1.cache.amazonaws.com"
                    }
                  }
                ],
                "ReplicationGroupId": "my-redis-rg",
                "AutomaticFailover": "enabled",
                "SnapshottingClusterId": "my-redis-rg-002",
                "MemberClusters": [
                  "my-redis-rg-001",
                  "my-redis-rg-002",
                  "my-redis-rg-003"
                ],
                "PendingModifiedValues": {}
              }
            }
          }
```

### `ModifyReplicationGroupShardConfiguration`

- Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or rebalance the keyspaces among existing shards.
- HTTP: `POST /` with `Action=ModifyReplicationGroupShardConfiguration`
- CLI: `aws elasticache modify-replication-group-shard-configuration`
- boto3: `modify_replication_group_shard_configuration` (client `elasticache`)
- IAM actions: `elasticache:ModifyReplicationGroupShardConfiguration`

Request (`ModifyReplicationGroupShardConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The name of the Valkey or Redis OSS (cluster mode enabled) cluster (replication group) on which the shards are to be configured. |
| `NodeGroupCount` | integer | yes |  | The number of node groups (shards) that results from the modification of the shard configuration. |
| `ApplyImmediately` | boolean | yes |  | Indicates that the shard reconfiguration process begins immediately. At present, the only permitted value for this parameter is `true`.<br>Value: true |
| `ReshardingConfiguration` | list<[ReshardingConfiguration](shapes-1.md#reshardingconfiguration)> | no |  | Specifies the preferred availability zones for each node group in the cluster. If the value of `NodeGroupCount` is greater than the current number of node groups (shards), you can use this parameter to specify the preferred availability zones of the cluster's shards. If you omit this parameter ElastiCache selects availability zones for you.<br>You can specify this parameter only if the value of `NodeGroupCount` is greater than the current number of node groups (shards). |
| `NodeGroupsToRemove` | list<string> | no |  | If the value of `NodeGroupCount` is less than the current number of node groups (shards), then either `NodeGroupsToRemove` or `NodeGroupsToRetain` is required. `NodeGroupsToRemove` is a list of `NodeGroupId`s to remove from the cluster.<br>ElastiCache will attempt to remove all node groups listed by `NodeGroupsToRemove` from the cluster. |
| `NodeGroupsToRetain` | list<string> | no |  | If the value of `NodeGroupCount` is less than the current number of node groups (shards), then either `NodeGroupsToRemove` or `NodeGroupsToRetain` is required. `NodeGroupsToRetain` is a list of `NodeGroupId`s to retain in the cluster.<br>ElastiCache will attempt to remove all node groups except those listed by `NodeGroupsToRetain` from the cluster. |

Response (`ModifyReplicationGroupShardConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeGroupsPerReplicationGroupQuotaExceededFault`](shapes-1.md#nodegroupsperreplicationgroupquotaexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault)

### `ModifyServerlessCache`

- This API modifies the attributes of a serverless cache.
- HTTP: `POST /` with `Action=ModifyServerlessCache`
- CLI: `aws elasticache modify-serverless-cache`
- boto3: `modify_serverless_cache` (client `elasticache`)
- IAM actions: `elasticache:ModifyServerlessCache`

Request (`ModifyServerlessCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | yes |  | User-provided identifier for the serverless cache to be modified. |
| `Description` | string | no |  | User provided description for the serverless cache. Default = NULL, i.e. the existing description is not removed/modified. The description has a maximum length of 255 characters. |
| `CacheUsageLimits` | [CacheUsageLimits](shapes-1.md#cacheusagelimits) | no |  | Modify the cache usage limit for the serverless cache. |
| `RemoveUserGroup` | boolean | no |  | The identifier of the UserGroup to be removed from association with the Valkey and Redis OSS serverless cache. Available for Valkey and Redis OSS only. Default is NULL. |
| `UserGroupId` | string | no |  | The identifier of the UserGroup to be associated with the serverless cache. Available for Valkey and Redis OSS only. Default is NULL - the existing UserGroup is not removed. |
| `SecurityGroupIds` | list<string> | no |  | The new list of VPC security groups to be associated with the serverless cache. Populating this list means the current VPC security groups will be removed. This security group is used to authorize traffic access for the VPC end-point (private-link). Default = NULL - the existing list of VPC security groups is not removed. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which Elasticache retains automatic snapshots before deleting them. Available for Valkey, Redis OSS and Serverless Memcached only. Default = NULL, i.e. the existing snapshot-retention-limit will not be removed or modified. The maximum value allowed is 35 days. |
| `DailySnapshotTime` | string | no |  | The daily time during which Elasticache begins taking a daily snapshot of the serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only. The default is NULL, i.e. the existing snapshot time configured for the cluster is not removed. |
| `Engine` | string | no |  | Modifies the engine listed in a serverless cache request. The options are valkey, memcached or redis. |
| `MajorEngineVersion` | string | no |  | Modifies the engine vesion listed in a serverless cache request. |

Response (`ModifyServerlessCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | The response for the attempt to modify the serverless cache. |

Errors: [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

### `ModifyUser`

- Changes user password(s) and/or access string.
- HTTP: `POST /` with `Action=ModifyUser`
- CLI: `aws elasticache modify-user`
- boto3: `modify_user` (client `elasticache`)
- IAM actions: `elasticache:ModifyUser`

Request (`ModifyUserMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The ID of the user. |
| `AccessString` | string | no | pattern `\S` | Access permissions string used for this user. |
| `AppendAccessString` | string | no | pattern `\S` | Adds additional user permissions to the access string. |
| `Passwords` | list<string> | no | length 1.. | The passwords belonging to the user. You are allowed up to two. |
| `NoPasswordRequired` | boolean | no |  | Indicates no password is required for the user. |
| `AuthenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | Specifies how to authenticate the user. |
| `Engine` | string | no | pattern `^[a-zA-Z]*$` | Modifies the engine listed for a user. The options are valkey or redis. |

Response (`User`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserId` | string |  | The ID of the user. |
| `UserName` | string |  | The username of the user. |
| `Status` | string |  | Indicates the user status. Can be "active", "modifying" or "deleting". |
| `Engine` | string | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `MinimumEngineVersion` | string |  | The minimum engine version required, which is Redis OSS 6.0 |
| `AccessString` | string |  | Access permissions string used for this user. |
| `UserGroupIds` | list<string> |  | Returns a list of the user group IDs the user belongs to. |
| `Authentication` | [Authentication](shapes-1.md#authentication) |  | Denotes whether the user requires a password to authenticate. |
| `ARN` | string |  | The Amazon Resource Name (ARN) of the user. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserStateFault`](shapes-1.md#invaliduserstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

### `ModifyUserGroup`

- Changes the list of users that belong to the user group.
- HTTP: `POST /` with `Action=ModifyUserGroup`
- CLI: `aws elasticache modify-user-group`
- boto3: `modify_user_group` (client `elasticache`)
- IAM actions: `elasticache:ModifyUserGroup`

Request (`ModifyUserGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupId` | string | yes |  | The ID of the user group. |
| `UserIdsToAdd` | list<string> | no | length 1.. | The list of user IDs to add to the user group. |
| `UserIdsToRemove` | list<string> | no | length 1.. | The list of user IDs to remove from the user group. |
| `Engine` | string | no | pattern `^[a-zA-Z]*$` | Modifies the engine listed in a user group. The options are valkey or redis. |

Response (`UserGroup`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserGroupId` | string |  | The ID of the user group. |
| `Status` | string |  | Indicates user group status. Can be "creating", "active", "modifying", "deleting". |
| `Engine` | string | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `UserIds` | list<string> |  | The list of user IDs that belong to the user group. |
| `MinimumEngineVersion` | string |  | The minimum engine version required, which is Redis OSS 6.0 |
| `PendingChanges` | [UserGroupPendingChanges](shapes-2.md#usergrouppendingchanges) |  | A list of updates being applied to the user group. |
| `ReplicationGroups` | list<string> |  | A list of replication groups that the user group can access. |
| `ServerlessCaches` | list<string> |  | Indicates which serverless caches the specified user group is associated with. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ARN` | string |  | The Amazon Resource Name (ARN) of the user group. |

Errors: [`DefaultUserRequired`](shapes-1.md#defaultuserrequired), [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

### `PrepareMigration`

- Prepares the serverless cache for data migration by validating the configuration and setting up the migration resources.
- HTTP: `POST /` with `Action=PrepareMigration`
- CLI: `aws elasticache prepare-migration`
- boto3: `prepare_migration` (client `elasticache`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PrepareMigrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | yes |  | The name of the serverless cache to prepare for migration. |
| `CustomerNodeEndpointList` | list<[CustomerNodeEndpoint](shapes-1.md#customernodeendpoint)> | yes |  | The list of endpoints from which to migrate data. For serverless cache migrations, the list should have only one element. |
| `SourceAuthenticationConfiguration` | [SourceAuthenticationConfiguration](shapes-2.md#sourceauthenticationconfiguration) | no |  | The authentication configuration for connecting to the source during migration. |
| `SourceTlsConfiguration` | [SourceTlsConfiguration](shapes-2.md#sourcetlsconfiguration) | no |  | The TLS configuration for connecting to the source during migration. |

Response (`PrepareMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | Provides the details of the serverless cache prepared for migration. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ServerlessCacheAlreadyUnderMigrationFault`](shapes-1.md#serverlesscachealreadyundermigrationfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault)

### `PurchaseReservedCacheNodesOffering`

- Allows you to purchase a reserved cache node offering. Reserved nodes are not eligible for cancellation and are non-refundable. For more information, see [Managing Costs with Reserved Nodes](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/reserved-nodes.html).
- HTTP: `POST /` with `Action=PurchaseReservedCacheNodesOffering`
- CLI: `aws elasticache purchase-reserved-cache-nodes-offering`
- boto3: `purchase_reserved_cache_nodes_offering` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:PurchaseReservedCacheNodesOffering`

Request (`PurchaseReservedCacheNodesOfferingMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCacheNodesOfferingId` | string | yes |  | The ID of the reserved cache node offering to purchase.<br>Example: `438012d3-4052-4cc7-b2e3-8d3372e0e706` |
| `ReservedCacheNodeId` | string | no |  | A customer-specified identifier to track this reservation.<br>Note:<br>The Reserved Cache Node ID is an unique customer-specified identifier to track this reservation. If this parameter is not specified, ElastiCache automatically generates an identifier for the reservation.<br>Example: myreservationID |
| `CacheNodeCount` | integer | no |  | The number of cache node instances to reserve.<br>Default: `1` |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`PurchaseReservedCacheNodesOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedCacheNode` | [ReservedCacheNode](shapes-1.md#reservedcachenode) |  |  |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedCacheNodeAlreadyExistsFault`](shapes-1.md#reservedcachenodealreadyexistsfault), [`ReservedCacheNodeQuotaExceededFault`](shapes-1.md#reservedcachenodequotaexceededfault), [`ReservedCacheNodesOfferingNotFoundFault`](shapes-1.md#reservedcachenodesofferingnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `PurchaseReservedCacheNodesOffering`, lines 13879-13885 of the model file, verbatim): PurchaseReservedCacheNodesOfferings

```json
          {
            "title": "PurchaseReservedCacheNodesOfferings",
            "documentation": "Allows you to purchase a reserved cache node offering.",
            "input": {
              "ReservedCacheNodesOfferingId": "1ef01f5b-94ff-433f-a530-61a56bfc8e7a"
            }
          }
```

### `RebalanceSlotsInGlobalReplicationGroup`

- Redistribute slots to ensure uniform distribution across existing shards in the cluster.
- HTTP: `POST /` with `Action=RebalanceSlotsInGlobalReplicationGroup`
- CLI: `aws elasticache rebalance-slots-in-global-replication-group`
- boto3: `rebalance_slots_in_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:RebalanceSlotsInGlobalReplicationGroup`

Request (`RebalanceSlotsInGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `ApplyImmediately` | boolean | yes |  | If `True`, redistribution is applied immediately. |

Response (`RebalanceSlotsInGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `RebootCacheCluster`

- Reboots some, or all, of the cache nodes within a provisioned cluster. This operation applies any modified cache parameter groups to the cluster. The reboot operation takes place as soon as possible, and results in a momentary outage to the cluster. During the reboot, the cluster status is set to REBOOTING.<br>The reboot causes the contents of the cache (for each cache node being rebooted) to be lost.<br>When the reboot is complete, a cluster event is created.<br>Rebooting a cluster is currently supported on Memcached, Valkey and Redis OSS (cluster mode disabled) clusters. Rebooting is not supported on Valkey or Redis OSS (cluster mode enabled) clusters.<br>If you make changes to parameters that require a Valkey or Redis OSS (cluster mode enabled) cluster reboot for the changes to be applied, see [Rebooting a Cluster](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/nodes.rebooting.html) for an alternate process.
- HTTP: `POST /` with `Action=RebootCacheCluster`
- CLI: `aws elasticache reboot-cache-cluster`
- boto3: `reboot_cache_cluster` (client `elasticache`)
- IAM actions: `elasticache:RebootCacheCluster`

Request (`RebootCacheClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | yes |  | The cluster identifier. This parameter is stored as a lowercase string. |
| `CacheNodeIdsToReboot` | list<string> | yes |  | A list of cache node IDs to reboot. A node ID is a numeric identifier (0001, 0002, etc.). To reboot an entire cluster, specify all of the cache node IDs. |

Response (`RebootCacheClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheCluster` | [CacheCluster](shapes-2.md#cachecluster) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault)

Example from the model (`smithy.api#examples` of `RebootCacheCluster`, lines 14012-14049 of the model file, verbatim): RebootCacheCluster

```json
          {
            "title": "RebootCacheCluster",
            "documentation": "Reboots the specified nodes in the names cluster.",
            "input": {
              "CacheClusterId": "custom-mem1-4  ",
              "CacheNodeIdsToReboot": [
                "0001",
                "0002"
              ]
            },
            "output": {
              "CacheCluster": {
                "Engine": "memcached",
                "CacheParameterGroup": {
                  "CacheNodeIdsToReboot": [],
                  "CacheParameterGroupName": "default.memcached1.4",
                  "ParameterApplyStatus": "in-sync"
                },
                "CacheClusterId": "my-mem-cluster",
                "PreferredAvailabilityZone": "Multiple",
                "ConfigurationEndpoint": {
                  "Port": 11211,
                  "Address": "my-mem-cluster.abcdef.cfg.use1.cache.amazonaws.com"
                },
                "CacheSecurityGroups": [],
                "CacheClusterCreateTime": "2016-12-21T21:59:43.794Z",
                "AutoMinorVersionUpgrade": true,
                "CacheClusterStatus": "rebooting cache cluster nodes",
                "NumCacheNodes": 2,
                "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                "CacheSubnetGroupName": "default",
                "EngineVersion": "1.4.24",
                "PendingModifiedValues": {},
                "PreferredMaintenanceWindow": "wed:06:00-wed:07:00",
                "CacheNodeType": "cache.t2.medium"
              }
            }
          }
```

### `RemoveTagsFromResource`

- Removes the tags identified by the `TagKeys` list from the named resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see [Resource-level permissions](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/IAM.ResourceLevelPermissions.html).
- HTTP: `POST /` with `Action=RemoveTagsFromResource`
- CLI: `aws elasticache remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `elasticache`)
- IAM actions: `elasticache:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Resource Name (ARN) of the resource from which you want the tags removed, for example `arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster` or `arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot`.<br>For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `TagKeys` | list<string> | yes |  | A list of `TagKeys` identifying the tags you want removed from the named resource. |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-2.md#tag)> |  | A list of tags as key-value pairs. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ReservedCacheNodeNotFoundFault`](shapes-1.md#reservedcachenodenotfoundfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault), [`TagNotFoundFault`](shapes-2.md#tagnotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

Example from the model (`smithy.api#examples` of `RemoveTagsFromResource`, lines 14232-14267 of the model file, verbatim): RemoveTagsFromResource

```json
          {
            "title": "RemoveTagsFromResource",
            "documentation": "Removes tags identified by a list of tag keys from the list of tags on the specified resource.",
            "input": {
              "ResourceName": "arn:aws:elasticache:us-east-1:1234567890:cluster:my-mem-cluster",
              "TagKeys": [
                "A",
                "C",
                "E"
              ]
            },
            "output": {
              "TagList": [
                {
                  "Value": "Banana",
                  "Key": "B"
                },
                {
                  "Value": "Dog",
                  "Key": "D"
                },
                {
                  "Value": "Fox",
                  "Key": "F"
                },
                {
                  "Value": "",
                  "Key": "I"
                },
                {
                  "Value": "Kite",
                  "Key": "K"
                }
              ]
            }
          }
```

### `ResetCacheParameterGroup`

- Modifies the parameters of a cache parameter group to the engine or system default value. You can reset specific parameters by submitting a list of parameter names. To reset the entire cache parameter group, specify the `ResetAllParameters` and `CacheParameterGroupName` parameters.
- HTTP: `POST /` with `Action=ResetCacheParameterGroup`
- CLI: `aws elasticache reset-cache-parameter-group`
- boto3: `reset_cache_parameter_group` (client `elasticache`)
- IAM actions: `elasticache:ResetCacheParameterGroup`

Request (`ResetCacheParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | yes |  | The name of the cache parameter group to reset. |
| `ResetAllParameters` | boolean | no |  | If `true`, all parameters in the cache parameter group are reset to their default values. If `false`, only the parameters listed by `ParameterNameValues` are reset to their default values.<br>Valid values: `true` \| `false` |
| `ParameterNameValues` | list<[ParameterNameValue](shapes-1.md#parameternamevalue)> | no |  | An array of parameter names to reset to their default values. If `ResetAllParameters` is `true`, do not use `ParameterNameValues`. If `ResetAllParameters` is `false`, you must specify the name of at least one parameter to reset. |

Response (`CacheParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheParameterGroupName` | string |  | The name of the cache parameter group. |

Errors: [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`InvalidCacheParameterGroupStateFault`](shapes-1.md#invalidcacheparametergroupstatefault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `ResetCacheParameterGroup`, lines 15002-15012 of the model file, verbatim): ResetCacheParameterGroup

```json
          {
            "title": "ResetCacheParameterGroup",
            "documentation": "Modifies the parameters of a cache parameter group to the engine or system default value.",
            "input": {
              "CacheParameterGroupName": "custom-mem1-4",
              "ResetAllParameters": true
            },
            "output": {
              "CacheParameterGroupName": "custom-mem1-4"
            }
          }
```

### `RevokeCacheSecurityGroupIngress`

- Revokes ingress from a cache security group. Use this operation to disallow access from an Amazon EC2 security group that had been previously authorized.
- HTTP: `POST /` with `Action=RevokeCacheSecurityGroupIngress`
- CLI: `aws elasticache revoke-cache-security-group-ingress`
- boto3: `revoke_cache_security_group_ingress` (client `elasticache`)
- IAM actions: `elasticache:RevokeCacheSecurityGroupIngress`

Request (`RevokeCacheSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | yes |  | The name of the cache security group to revoke ingress from. |
| `EC2SecurityGroupName` | string | yes |  | The name of the Amazon EC2 security group to revoke access from. |
| `EC2SecurityGroupOwnerId` | string | yes |  | The Amazon account number of the Amazon EC2 security group owner. Note that this is not the same thing as an Amazon access key ID - you must provide a valid Amazon account number for this parameter. |

Response (`RevokeCacheSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheSecurityGroup` | [CacheSecurityGroup](shapes-1.md#cachesecuritygroup) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InvalidCacheSecurityGroupStateFault`](shapes-1.md#invalidcachesecuritygroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `RevokeCacheSecurityGroupIngress`, lines 15116-15124 of the model file, verbatim): DescribeCacheSecurityGroups

```json
          {
            "title": "DescribeCacheSecurityGroups",
            "documentation": "Returns a list of cache security group descriptions. If a cache security group name is specified, the list contains only the description of that group.",
            "input": {
              "CacheSecurityGroupName": "my-sec-grp",
              "EC2SecurityGroupName": "my-ec2-sec-grp",
              "EC2SecurityGroupOwnerId": "1234567890"
            }
          }
```

### `StartMigration`

- Starts the migration of data.
- HTTP: `POST /` with `Action=StartMigration`
- CLI: `aws elasticache start-migration`
- boto3: `start_migration` (client `elasticache`)
- IAM actions: `elasticache:StartMigration`

Request (`StartMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | no |  | The name of the serverless cache to which data is being migrated. |
| `ReplicationGroupId` | string | no |  | The ID of the replication group to which data should be migrated. |
| `CustomerNodeEndpointList` | list<[CustomerNodeEndpoint](shapes-1.md#customernodeendpoint)> | no |  | The list of endpoints from which to migrate data. For Valkey or Redis OSS (cluster mode disabled), the list should have only one element. For serverless cache migrations, ElastiCache uses the endpoint that you provided in `PrepareMigration`. |
| `AutoCutover` | boolean | no |  | Specifies whether ElastiCache automatically attempts to complete the migration after data sync is established. |
| `ClearTargetCacheData` | boolean | no |  | Specifies whether ElastiCache deletes existing data in the serverless cache before migration begins. After `StopMigration`, `StartMigration` requires this option to restart the data sync. |

Response (`StartMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | Provides the details of the serverless cache to which ElastiCache is migrating data. |

Errors: [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`MigrationHealthFault`](shapes-1.md#migrationhealthfault), [`ReplicationGroupAlreadyUnderMigrationFault`](shapes-1.md#replicationgroupalreadyundermigrationfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheNotUnderMigrationFault`](shapes-1.md#serverlesscachenotundermigrationfault)

### `StopMigration`

- Stops an ongoing data sync between the source and the serverless cache. The migration remains open and the data sync can be restarted. This operation is valid only while the migration is syncing; during cutover it returns `InvalidServerlessCacheStateFault`.
- HTTP: `POST /` with `Action=StopMigration`
- CLI: `aws elasticache stop-migration`
- boto3: `stop_migration` (client `elasticache`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StopMigrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | yes |  | The name of the serverless cache for which to stop the data sync. |

Response (`StopMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | Provides the details of the serverless cache for which the data sync stopped. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheNotUnderMigrationFault`](shapes-1.md#serverlesscachenotundermigrationfault)

### `TestFailover`

- Represents the input of a `TestFailover` operation which tests automatic failover on a specified node group (called shard in the console) in a replication group (called cluster in the console).<br>This API is designed for testing the behavior of your application in case of ElastiCache failover. It is not designed to be an operational tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in certain conditions such as large-scale operational events, Amazon may block this API.<br>Note the following<br>- A customer can use this operation to test automatic failover on up to 15 shards (called node groups in the ElastiCache API and Amazon CLI) in any rolling 24-hour period.<br>- If calling this operation on shards in different clusters (called replication groups in the API and CLI), the calls can be made concurrently.<br>- If calling this operation multiple times on different shards in the same Valkey or Redis OSS (cluster mode enabled) replication group, the first node replacement must complete before a subsequent call can be made.<br>- To determine whether the node replacement is complete you can check Events using the Amazon ElastiCache console, the Amazon CLI, or the ElastiCache API. Look for the following automatic failover related events, listed here in order of occurrance:<br>- Replication group message: `Test Failover API called for node group <node-group-id>`<br>- Cache cluster message: `Failover from primary node <primary-node-id> to replica node <node-id> completed`<br>- Replication group message: `Failover from primary node <primary-node-id> to replica node <node-id> completed`<br>- Cache cluster message: `Recovering cache nodes <node-id>`<br>- Cache cluster message: `Finished recovery for cache nodes <node-id>`<br>For more information see:<br>- [Viewing ElastiCache Events](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ECEvents.Viewing.html) in the ElastiCache User Guide<br>- [DescribeEvents](https://docs.aws.amazon.com/AmazonElastiCache/latest/APIReference/API_DescribeEvents.html) in the ElastiCache API Reference<br>Also see, [Testing Multi-AZ](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/AutoFailover.html#auto-failover-test) in the ElastiCache User Guide.
- HTTP: `POST /` with `Action=TestFailover`
- CLI: `aws elasticache test-failover`
- boto3: `test_failover` (client `elasticache`)
- IAM actions: `elasticache:TestFailover`

Request (`TestFailoverMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The name of the replication group (console: cluster) whose automatic failover is being tested by this operation. |
| `NodeGroupId` | string | yes | length 1..4; pattern `^\d+$` | The name of the node group (called shard in the console) in this replication group on which automatic failover is to be tested. You may test automatic failover on up to 15 node groups in any rolling 24-hour period. |

Response (`TestFailoverResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`APICallRateForCustomerExceededFault`](shapes-1.md#apicallrateforcustomerexceededfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`NodeGroupNotFoundFault`](shapes-1.md#nodegroupnotfoundfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`TestFailoverNotAvailableFault`](shapes-2.md#testfailovernotavailablefault)

### `TestMigration`

- Async API to test connection between source and target replication group.
- HTTP: `POST /` with `Action=TestMigration`
- CLI: `aws elasticache test-migration`
- boto3: `test_migration` (client `elasticache`)
- IAM actions: `elasticache:TestMigration`

Request (`TestMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The ID of the replication group to which data is to be migrated. |
| `CustomerNodeEndpointList` | list<[CustomerNodeEndpoint](shapes-1.md#customernodeendpoint)> | yes |  | List of endpoints from which data should be migrated. List should have only one element. |

Response (`TestMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`ReplicationGroupAlreadyUnderMigrationFault`](shapes-1.md#replicationgroupalreadyundermigrationfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `ModifyReplicationGroup`: `NodeGroupId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticache/2015-02-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticache/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
